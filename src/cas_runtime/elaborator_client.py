"""Persistent stdio JSON-line client for the Lean 4 CasElaborator worker."""

from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

from pydantic import JsonValue

from cas_runtime.models import (
    AnfProgram,
    BindingExport,
    CasRuntimeError,
    WorkerErrorResponse,
    WorkerOkResponse,
    WorkerPingResponse,
)

_CONTAINER_BIN = "/repos/cas-dsl/.lake/build/bin/cas-elaborator"


def _in_sage_container() -> bool:
    return Path("/opt/elan").is_dir() or Path("/sage/.venv/bin/python3").is_file()


class ElaboratorClient:
    """Manages one persistent cas-elaborator worker process."""

    def __init__(self, extra_imports: list[str] | None = None) -> None:
        imports = extra_imports if extra_imports is not None else []
        import_flags: list[str] = []
        for mod in imports:
            import_flags.extend(["--import", mod])

        if _in_sage_container():
            cmd = [_CONTAINER_BIN, *import_flags]
            env = dict(os.environ)
            lean_lib = "/repos/cas-dsl/.lake/build/lib/lean"
            existing_lp = env.get("LEAN_PATH", "")
            env["LEAN_PATH"] = f"{lean_lib}:{existing_lp}" if existing_lp else lean_lib
            self._proc = subprocess.Popen(
                cmd,
                cwd="/repos/cas-dsl",
                env=env,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
            )
        else:
            docker_bin = str(Path.home() / "bin" / "docker")
            uid = os.getuid()
            env = dict(os.environ)
            env["DOCKER_HOST"] = f"unix:///run/user/{uid}/docker.sock"
            flags_str = " ".join(import_flags)
            inner = f"cd /repos/cas-dsl && lake env {_CONTAINER_BIN} {flags_str}".strip()
            self._proc = subprocess.Popen(
                [docker_bin, "exec", "-i", "sage-research", "bash", "-c", inner],
                env=env,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
            )
        ping_raw = self._request({"op": "ping"})
        WorkerPingResponse.model_validate(ping_raw)

    def _request(self, payload: dict[str, JsonValue]) -> dict[str, JsonValue]:
        assert self._proc.stdin is not None
        assert self._proc.stdout is not None
        line = json.dumps(payload, separators=(",", ":"), allow_nan=False)
        self._proc.stdin.write(line + "\n")
        self._proc.stdin.flush()
        resp_line = self._proc.stdout.readline()
        if not resp_line:
            stderr_text = ""
            if self._proc.stderr is not None:
                stderr_text = self._proc.stderr.read()
            raise CasRuntimeError("unavailable", f"cas-elaborator exited unexpectedly: {stderr_text}")
        parsed: JsonValue = json.loads(resp_line)
        if not isinstance(parsed, dict):
            raise CasRuntimeError("malformed", "cas-elaborator returned non-object JSON")
        return parsed

    def elaborate_cell(
        self,
        source: str,
        context: list[BindingExport],
        next_counter: int,
    ) -> AnfProgram:
        ctx_json: list[JsonValue] = [exp.model_dump(mode="json") for exp in context]
        raw = self._request(
            {
                "op": "elaborate_cell",
                "source": source,
                "context": ctx_json,
                "next_counter": next_counter,
            }
        )
        if raw.get("status") == "error":
            err = WorkerErrorResponse.model_validate(raw)
            raise CasRuntimeError(err.stratum, err.message)
        ok = WorkerOkResponse.model_validate(raw)
        return ok.program

    def check_unagreed_diamond(self) -> None:
        raw = self._request({"op": "check_unagreed_diamond"})
        if raw.get("status") == "error":
            err = WorkerErrorResponse.model_validate(raw)
            raise CasRuntimeError(err.stratum, err.message)

    def close(self) -> None:
        if self._proc.poll() is None:
            if self._proc.stdin is not None:
                self._proc.stdin.close()
            try:
                self._proc.wait(timeout=5.0)
            except subprocess.TimeoutExpired:
                self._proc.kill()
                self._proc.wait()
