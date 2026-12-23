#!/usr/bin/env python3
"""Bind the Sage observer and registered leaf launch to observed engine origins.

This module records facts only.  In particular it never assumes that a module
name resolves to a particular installation: the importable origin and the
actual executable path are recorded and compared against an expected installed
root.  An inconsistent or unobserved tuple is rejected for completeness.
"""

from __future__ import annotations

import hashlib
import importlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile

OBSERVED_MODULES = (
    "sage",
    "sage.all",
    "sage.version",
    "sage.categories",
    "sage.categories.category",
)

LEAF_ENGINE_MODULES = ("sage.all__sagemath_modules", "sage.all")
PROBE_MARKER = "__SAGE_LEAF_LAUNCH_PROBE__"


def _sha256_file(path: Path) -> str | None:
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return None


def _module_origin(name: str) -> dict:
    record = {"module": name}
    try:
        module = importlib.import_module(name)
    except BaseException as exc:
        if isinstance(exc, (KeyboardInterrupt, SystemExit)):
            raise
        record.update({"status": "unobserved", "diagnostic": type(exc).__name__})
        return record
    spec = getattr(module, "__spec__", None)
    origin = getattr(spec, "origin", None) if spec is not None else None
    file_value = getattr(module, "__file__", None)
    package_paths = [str(Path(p).resolve()) for p in getattr(module, "__path__", [])]
    paths = [str(Path(p).resolve()) for p in package_paths]
    resolved = None
    if file_value:
        resolved = str(Path(file_value).resolve())
    elif origin and origin not in {"built-in", "frozen"}:
        resolved = str(Path(origin).resolve())
    record.update(
        {
            "status": "observed",
            "file": resolved,
            "origin": str(origin) if origin is not None else None,
            "package_paths": paths,
            "sha256": _sha256_file(Path(resolved)) if resolved else None,
            "loader": type(getattr(spec, "loader", None)).__name__
            if spec is not None
            else None,
        }
    )
    return record


def observed_engine(
    module_names: tuple[str, ...] | list[str] = OBSERVED_MODULES,
) -> dict:
    return {
        "python": platform.python_version(),
        "implementation": platform.python_implementation(),
        "executable": sys.executable,
        "executable_realpath": os.path.realpath(sys.executable),
        "prefix": sys.prefix,
        "base_prefix": sys.base_prefix,
        "cwd": os.getcwd(),
        "sys_path": list(sys.path),
        "modules": {name: _module_origin(name) for name in module_names},
    }


def _find_backend_engine_python(leaf_root: Path, args: list[str]) -> Path:
    candidates = [leaf_root / "backends" / "engine_python.py"]
    for arg in args:
        p = (leaf_root / arg).resolve()
        if p.suffix == ".py":
            candidates.append(p.parent / "engine_python.py")
    for candidate in candidates:
        if candidate.is_file():
            return candidate.resolve()
    raise FileNotFoundError(f"engine_python.py not found under {leaf_root}")


def _git_revision(path: Path) -> str | None:
    try:
        return subprocess.check_output(
            ["git", "-C", str(path), "rev-parse", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=20,
        ).strip()
    except Exception:
        return None


def _probe_driver() -> str:
    return r"""
import json, os, platform, sys, importlib, importlib.util, hashlib
engine_path = sys.argv[1]
modules = tuple(sys.argv[2:])
sys.path.insert(0, os.path.dirname(engine_path))
import engine_python

def origin(name):
    try:
        m = importlib.import_module(name)
    except BaseException as e:
        if isinstance(e, (KeyboardInterrupt, SystemExit)):
            raise
        return {"module": name, "status": "unobserved", "diagnostic": type(e).__name__}
    spec = getattr(m, "__spec__", None)
    origin_attr = getattr(spec, "origin", None) if spec is not None else None
    file_value = getattr(m, "__file__", None)
    if file_value:
        resolved = os.path.realpath(file_value)
    elif origin_attr and origin_attr not in {"built-in", "frozen"}:
        resolved = os.path.realpath(origin_attr)
    else:
        resolved = None
    paths = [os.path.realpath(p) for p in getattr(m, "__path__", [])]
    sha = None
    if resolved and os.path.isfile(resolved):
        with open(resolved, "rb") as fp:
            sha = hashlib.sha256(fp.read()).hexdigest()
    return {
        "module": name,
        "status": "observed",
        "file": resolved,
        "origin": str(origin_attr) if origin_attr is not None else None,
        "package_paths": paths,
        "sha256": sha,
        "loader": type(getattr(spec, "loader", None)).__name__ if spec is not None else None,
    }

env_override = os.environ.get("CAS_SAGE_PYTHON")
required = modules
module = engine_python.require_engine(env_override or "CAS_SAGE_PYTHON", required)
names = ["sage", "sage.all", "sage.version", "sage.categories", "sage.categories.category"]
imported_name = getattr(module, "__name__", None)
if imported_name and imported_name not in names:
    names.append(imported_name)
result = {
    "reexec_flag": os.environ.get("CAS_LEAVES_ENGINE_REEXEC"),
    "sys_executable": sys.executable,
    "sys_executable_realpath": os.path.realpath(sys.executable),
    "sys_prefix": sys.prefix,
    "base_prefix": sys.base_prefix,
    "python": platform.python_version(),
    "required_modules": list(required),
    "imported_module": imported_name,
    "imported_module_file": os.path.realpath(module.__file__) if getattr(module, "__file__", None) else None,
    "imported_module_path": [os.path.realpath(p) for p in getattr(module, "__path__", [])],
    "env_CAS_SAGE_PYTHON": env_override,
    "sys_path": list(sys.path),
    "modules": {name: origin(name) for name in names},
}
print("__SAGE_LEAF_LAUNCH_PROBE__" + json.dumps(result, sort_keys=True))
"""


def probe_leaf_launch(
    leaf_root: Path | str,
    manifest_name: str = "leaves.json",
    backend_name: str = "sage",
    engine_modules: tuple[str, ...] = LEAF_ENGINE_MODULES,
    timeout: int = 180,
) -> dict:
    leaf_root = Path(leaf_root).resolve()
    manifest_path = leaf_root / manifest_name
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    backend = next(
        (b for b in manifest.get("backends", []) if b.get("name") == backend_name),
        None,
    )
    if backend is None:
        raise ValueError(f"backend {backend_name!r} absent from {manifest_path}")
    engine_python = _find_backend_engine_python(
        leaf_root, list(backend.get("args", []))
    )
    result = {
        "leaf_root": str(leaf_root),
        "leaf_git_revision": _git_revision(leaf_root),
        "manifest_path": str(manifest_path),
        "manifest_sha256": hashlib.sha256(manifest_bytes).hexdigest(),
        "engine_python_path": str(engine_python),
        "engine_python_sha256": _sha256_file(engine_python),
        "backend": {
            "name": backend.get("name"),
            "command": backend.get("command"),
            "args": list(backend.get("args", [])),
        },
        "requested_modules": list(engine_modules),
    }
    with tempfile.TemporaryDirectory(prefix="sage-leaf-probe-") as tmp:
        driver = Path(tmp) / "driver.py"
        driver.write_text(_probe_driver())
        raw_command = [
            str(backend.get("command", "python3")),
            str(driver),
            str(engine_python),
            *engine_modules,
        ]
        command = [part.replace(tmp, "<leaf-probe-temp>") for part in raw_command]
        env = dict(os.environ)
        env.pop("CAS_LEAVES_ENGINE_REEXEC", None)
        try:
            completed = subprocess.run(
                raw_command,
                cwd=str(leaf_root),
                env=env,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            result.update(
                {"status": "timeout", "diagnostic": f"probe exceeded {timeout}s"}
            )
            return result
    result["command"] = command
    result["returncode"] = completed.returncode
    result["stderr_tail"] = completed.stderr.replace(tmp, "<leaf-probe-temp>")[-2000:]
    payload = None
    for line in reversed(completed.stdout.splitlines()):
        if line.startswith(PROBE_MARKER):
            try:
                payload = json.loads(line[len(PROBE_MARKER) :])
            except json.JSONDecodeError:
                payload = None
            break
    if completed.returncode != 0 or payload is None:
        result.update(
            {
                "status": "failed",
                "diagnostic": "registered launch probe produced no observation",
                "stdout_tail": completed.stdout.replace(tmp, "<leaf-probe-temp>")[
                    -2000:
                ],
            }
        )
        return result

    def sanitize(value):
        if isinstance(value, str):
            return value.replace(tmp, "<leaf-probe-temp>")
        if isinstance(value, list):
            return [sanitize(item) for item in value]
        if isinstance(value, dict):
            return {key: sanitize(item) for key, item in value.items()}
        return value

    result.update({"status": "observed", **sanitize(payload)})
    return result


def expected_installed_root(source_root: Path | str | None = None) -> list[str]:
    roots = []
    if source_root is not None:
        base = Path(source_root).resolve()
        for ancestor in (base, base.parent, base.parent.parent):
            for site in sorted(ancestor.glob(".venv/lib/python*/site-packages/sage")):
                roots.append(str(site.resolve()))
    for site in sorted(Path("/sage/.venv/lib").glob("python*/site-packages/sage")):
        roots.append(str(site.resolve()))
    deduped = []
    for root in roots:
        if root not in deduped:
            deduped.append(root)
    return deduped


def _under_any(path: str | None, roots: list[str]) -> bool:
    if not path:
        return False
    resolved = Path(path).resolve()
    for root in roots:
        root_path = Path(root).resolve()
        if resolved == root_path or root_path in resolved.parents:
            return True
    return False


def evaluate_engine_identity(
    engine: dict,
    launch: dict | None,
    expected_sage_roots: list[str],
    source_installed_roots: list[str] | None = None,
) -> dict:
    reasons: list[str] = []
    roots = [str(Path(r).resolve()) for r in expected_sage_roots]
    if not roots:
        reasons.append("expected-installed-root-unavailable")
    if launch is None:
        reasons.append("registered-launch-not-probed")
    else:
        if launch.get("status") != "observed":
            reasons.append(
                "registered-launch-probe-failed:"
                + str(launch.get("diagnostic") or launch.get("status"))
            )
        else:
            if launch.get("sys_prefix") != engine.get("prefix"):
                reasons.append(
                    f"registered-launch-prefix-mismatch:{launch.get('sys_prefix')}!={engine.get('prefix')}"
                )
            if launch.get("python") != engine.get("python"):
                reasons.append(
                    f"registered-launch-python-mismatch:{launch.get('python')}!={engine.get('python')}"
                )
            probe_modules = launch.get("modules", {})
            observer_modules = engine.get("modules", {})
            for name in ("sage", "sage.all", "sage.categories"):
                obs = observer_modules.get(name, {})
                prb = probe_modules.get(name, {})
                if obs.get("status") != "observed":
                    reasons.append(f"observer-module-unobserved:{name}")
                    continue
                for path in [obs.get("file"), *obs.get("package_paths", [])]:
                    if not _under_any(path, roots):
                        reasons.append(
                            f"observer-module-outside-expected-root:{name}:{path}"
                        )
                if prb.get("status") != "observed":
                    reasons.append(f"registered-launch-module-unobserved:{name}")
                    continue
                for path in [prb.get("file"), *prb.get("package_paths", [])]:
                    if not _under_any(path, roots):
                        reasons.append(
                            f"registered-launch-module-outside-expected-root:{name}:{path}"
                        )
                if obs.get("file") != prb.get("file"):
                    reasons.append(
                        f"registered-launch-origin-mismatch:{name}:{prb.get('file')}!={obs.get('file')}"
                    )
                if (
                    obs.get("sha256")
                    and prb.get("sha256")
                    and obs.get("sha256") != prb.get("sha256")
                ):
                    reasons.append(f"registered-launch-content-mismatch:{name}")
            if launch.get("imported_module"):
                imported = probe_modules.get(launch["imported_module"], {})
                for path in [imported.get("file"), *imported.get("package_paths", [])]:
                    if not _under_any(path, roots):
                        reasons.append(
                            "registered-launch-imported-module-outside-expected-root:"
                            + str(path)
                        )
    if source_installed_roots is not None:
        obs_root = engine.get("modules", {}).get("sage", {})
        for path in [obs_root.get("file"), *obs_root.get("package_paths", [])]:
            if not any(
                Path(path).resolve() == Path(r).resolve()
                or Path(r).resolve() in Path(path).resolve().parents
                for r in source_installed_roots
            ):
                reasons.append(f"source-installed-root-mismatch:{path}")
    return {
        "admitted": not reasons,
        "reasons": sorted(set(reasons)),
        "expected_sage_roots": roots,
        "source_installed_roots": source_installed_roots or [],
    }
