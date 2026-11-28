"""Length-prefixed stdio client for untrusted leaf backend programs."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path
from typing import IO

from pydantic import JsonValue

from cas_runtime.models import CasRuntimeError, LeafBackendSpec, LeafManifest

_CONTAINER_CONTRACT_PYTHON = "/repos/cas-dsl/src"
_CONTAINER_LEAVES_DIR = "/repos/lean-cas-dsl-leaves"


def _write_frame(stream: IO[bytes], payload_obj: dict[str, JsonValue]) -> None:
    encoded = json.dumps(payload_obj, separators=(",", ":"), allow_nan=False).encode("utf-8")
    header = f"{len(encoded)}\n".encode("ascii")
    stream.write(header + encoded)
    stream.flush()


def _read_exact(stream: IO[bytes], count: int) -> bytes:
    buf = bytearray()
    while len(buf) < count:
        chunk = stream.read(count - len(buf))
        if not chunk:
            raise CasRuntimeError("unavailable", f"EOF mid-frame from backend (wanted {count} bytes)")
        buf.extend(chunk)
    return bytes(buf)


def _read_frame(stream: IO[bytes]) -> dict[str, JsonValue]:
    line = bytearray()
    while True:
        ch = stream.read(1)
        if not ch:
            raise CasRuntimeError("unavailable", "EOF waiting for frame header from backend")
        if ch == b"\n":
            break
        line.extend(ch)
    if not line or any(b < 48 or b > 57 for b in line):
        raise CasRuntimeError("malformed", f"invalid frame length header: {line!r}")
    size = int(line.decode("ascii"))
    raw = _read_exact(stream, size)
    parsed: JsonValue = json.loads(raw.decode("utf-8"))
    if not isinstance(parsed, dict):
        raise CasRuntimeError("malformed", "backend frame payload must be a JSON object")
    return parsed


def _in_sage_container() -> bool:
    return Path("/sage/.venv/bin/python3").is_file()


class _RunningBackend:
    """Single live stdio backend process."""

    def __init__(self, spec: LeafBackendSpec, manifest_dir: Path) -> None:
        self.spec = spec
        self._next_request_id = 1
        if _in_sage_container():
            cwd = str(manifest_dir)
            py_cmd = "/sage/.venv/bin/python3" if spec.command in {"python", "python3"} else spec.command
            env = dict(os.environ)
            existing_pp = env.get("PYTHONPATH", "")
            contract_pp = env.get("CAS_LEAF_CONTRACT_PYTHON", _CONTAINER_CONTRACT_PYTHON)
            env["PYTHONPATH"] = f"{contract_pp}:{cwd}" if not existing_pp else f"{contract_pp}:{cwd}:{existing_pp}"
            cmd = [py_cmd, *spec.args]
            self._proc = subprocess.Popen(
                cmd,
                cwd=cwd,
                env=env,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
        else:
            docker_bin = str(Path.home() / "bin" / "docker")
            uid = os.getuid()
            env = dict(os.environ)
            env["DOCKER_HOST"] = f"unix:///run/user/{uid}/docker.sock"
            args_joined = " ".join(spec.args)
            inner = (
                f"cd {_CONTAINER_LEAVES_DIR} && "
                f"PYTHONPATH={_CONTAINER_CONTRACT_PYTHON}:{_CONTAINER_LEAVES_DIR} "
                f"/sage/.venv/bin/python3 {args_joined}"
            )
            self._proc = subprocess.Popen(
                [docker_bin, "exec", "-i", "sage-research", "bash", "-c", inner],
                env=env,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
            )
        assert self._proc.stdin is not None
        assert self._proc.stdout is not None
        try:
            ready = _read_frame(self._proc.stdout)
        except CasRuntimeError as exc:
            err_out = ""
            if self._proc.stderr is not None and self._proc.poll() is not None:
                err_out = self._proc.stderr.read().decode("utf-8", errors="replace").strip()
            self.close()
            detail = f"{exc.detail}: {err_out}" if err_out else exc.detail
            raise CasRuntimeError(exc.stratum, detail) from exc
        if ready.get("op") != "ready":
            self.close()
            raise CasRuntimeError("malformed", f"backend {spec.name} did not send ready frame")
        self.protocol = ready.get("protocol", 1)
        if self.protocol == 2:
            hello: dict[str, JsonValue] = {
                "op": "hello",
                "protocol": 2,
                "contract": "cas-computation/2",
            }
            _write_frame(self._proc.stdin, hello)
            ack = _read_frame(self._proc.stdout)
            if ack.get("op") != "hello" or ack.get("status") != "ok":
                self.close()
                raise CasRuntimeError("unavailable", f"backend {spec.name} failed v2 handshake")

    def invoke(self, operation: str, input_form: str, args: JsonValue) -> JsonValue:
        assert self._proc.stdin is not None
        assert self._proc.stdout is not None
        rid = self._next_request_id
        self._next_request_id += 1
        if self.protocol == 2:
            req: dict[str, JsonValue] = {
                "protocol": 2,
                "request_id": rid,
                "op": operation,
                "input": input_form,
                "scope_id": "session",
                "args": args,
            }
        else:
            req = {
                "request_id": rid,
                "op": operation,
                "args": args,
            }
        _write_frame(self._proc.stdin, req)
        reply = _read_frame(self._proc.stdout)
        if reply.get("request_id") != rid:
            raise CasRuntimeError("malformed", f"mismatched request_id from {self.spec.name}")
        status = reply.get("status")
        if status == "ok":
            val = reply.get("value")
            if isinstance(val, dict) and val.get("ctor") == "valueData":
                inner = val.get("args")
                if isinstance(inner, list) and len(inner) == 1:
                    return inner[0]
            return val
        if status == "unsupported":
            raise CasRuntimeError("no_implementation", f"backend {self.spec.name} unsupported op {operation}")
        if status == "error":
            msg = reply.get("message", "backend execution error")
            raise CasRuntimeError("unavailable", f"{self.spec.name}: {msg}")
        raise CasRuntimeError("malformed", f"unknown reply status {status!r} from {self.spec.name}")

    def close(self) -> None:
        if self._proc.poll() is None:
            if self._proc.stdin is not None:
                self._proc.stdin.close()
            try:
                self._proc.wait(timeout=3.0)
            except subprocess.TimeoutExpired:
                self._proc.kill()
                self._proc.wait()


class LeafBackendPool:
    """Lazy pool of registered untrusted leaf backends for one session."""

    def __init__(self, manifest_path: Path) -> None:
        resolved = self._resolve_manifest_path(manifest_path)
        self._manifest_dir = resolved.parent
        raw_manifest = json.loads(resolved.read_text(encoding="utf-8"))
        self._manifest = LeafManifest.model_validate(raw_manifest)
        self._specs: dict[str, LeafBackendSpec] = {b.name: b for b in self._manifest.backends}
        self._routes: dict[tuple[str, str], str] = {
            (r.operation, r.input): r.backend for r in self._manifest.registrations
        }
        self._live: dict[str, _RunningBackend] = {}

    @staticmethod
    def _resolve_manifest_path(manifest_path: Path) -> Path:
        if manifest_path.is_file():
            return manifest_path
        s_str = str(manifest_path)
        if s_str.startswith("/repos/"):
            host_equiv = Path.home() / ".local/share/docker/volumes/sage-repos/_data" / s_str.removeprefix("/repos/")
            if host_equiv.is_file():
                return host_equiv
        raise FileNotFoundError(f"leaves manifest not found: {manifest_path}")

    def select_registration(self, operation: str, candidate_inputs: list[str]) -> tuple[str, str] | None:
        for inp in candidate_inputs:
            backend_name = self._routes.get((operation, inp))
            if backend_name is not None:
                return inp, backend_name
        return None

    def has_implementation(self, operation: str, candidate_inputs: list[str]) -> bool:
        return self.select_registration(operation, candidate_inputs) is not None

    def call(self, operation: str, candidate_inputs: list[str], args: JsonValue) -> JsonValue:
        matched = self.select_registration(operation, candidate_inputs)
        if matched is None:
            raise CasRuntimeError(
                "no_implementation",
                f"no registered leaf for ({operation}, {candidate_inputs})",
            )
        chosen_input, backend_name = matched
        spec = self._specs.get(backend_name)
        if spec is None:
            raise CasRuntimeError("unavailable", f"manifest missing backend spec '{backend_name}'")
        live = self._live.get(backend_name)
        if live is None:
            live = _RunningBackend(spec, self._manifest_dir)
            self._live[backend_name] = live
        return live.invoke(operation, chosen_input, args)

    def close(self) -> None:
        for live in self._live.values():
            live.close()
        self._live.clear()
