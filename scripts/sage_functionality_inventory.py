#!/usr/bin/env python3
"""Versioned source and runtime observations, without mathematical classification.

Run with the selected Sage interpreter. Source declarations are parsed before
runtime imports. Runtime absence never deletes a source declaration.
"""

from __future__ import annotations

import argparse
import ast
from collections import Counter, defaultdict
import gzip
import hashlib
import importlib
import importlib.metadata
import inspect
import json
import multiprocessing as mp
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import time

from sage_inventory_raw import unparse, parse_lazy_import, dump_runtime_probe
from sage_engine_identity import (
    OBSERVED_MODULES,
    expected_installed_root,
    evaluate_engine_identity,
    observed_engine,
    probe_leaf_launch,
)
from sage_source_identity import (
    SUFFIXES,
    build_source_manifest,
    file_scope,
    inspect_installed_artifacts,
    runtime_relations,
    source_and_artifacts,
)

SCHEMA = 2
SPECIAL = {
    "__call__",
    "__new__",
    "__init__",
    "__getitem__",
    "__iter__",
    "__len__",
    "__contains__",
    "__add__",
    "__sub__",
    "__mul__",
    "__truediv__",
    "__pow__",
    "__neg__",
    "__invert__",
    "__eq__",
    "__lt__",
    "__le__",
    "__ge__",
    "__gt__",
    "__bool__",
    "__hash__",
    "__matmul__",
    "__radd__",
    "__rmul__",
    "__rsub__",
}


def stable_id(path, qualified, kind, ordinal):
    key = [path, qualified, kind, ordinal]
    return hashlib.sha256(json.dumps(key, separators=(",", ":")).encode()).hexdigest()


def public_path(qualified):
    return all(not p.startswith("_") or p in SPECIAL for p in qualified.split("."))


def module_name(path):
    p = Path(path).with_suffix("")
    if p.name == "__init__":
        p = p.parent
    return ".".join(p.parts)


def literal(n):
    try:
        return ast.literal_eval(n)
    except (ValueError, TypeError, SyntaxError):
        return None


class FileRows:
    def __init__(self, root, path):
        self.root = root
        self.path = path
        self.module = module_name(path)
        self.rows = []
        self.discriminators = Counter()

    def add(
        self,
        name,
        kind,
        line,
        column,
        signature=None,
        receiver=None,
        *,
        private=False,
        details=None,
        doc=None,
    ):
        ordinal = self.discriminators[name, kind]
        self.discriminators[name, kind] += 1
        excluded = file_scope(self.path) or (
            "non-public-helper" if private or not public_path(name) else None
        )
        detail = details or {}
        doc_text = doc or ""
        raw_spellings = [
            spelling
            for spelling in ("functorial construction", "functorial_construction")
            if spelling in doc_text
        ]
        if raw_spellings:
            detail["functorial_construction_raw_spellings"] = raw_spellings
        item = {
            "id": stable_id(self.path, name, kind, ordinal),
            "source_path": self.path,
            "module": self.module,
            "qualified_binding": name,
            "kind": kind,
            "overload": ordinal,
            "line": line,
            "column": column,
            "signature": signature,
            "receiver": receiver,
            "dispatch_owner": (self.module + "." + receiver)
            if receiver
            else self.module,
            "status": "excluded" if excluded else "source-observed",
            "exclusion": excluded,
            "details": detail,
        }
        if raw_spellings:
            item["raw_spellings"] = raw_spellings
        self.rows.append(item)


def py_scan(path, collector):
    tree = ast.parse(path.read_bytes(), filename=str(path), type_comments=True)

    def q(scope, name):
        return ".".join((*scope, name))

    def visit(stmts, scope=(), receiver=None, guard=()):
        for n in stmts:
            pos = (n.lineno, n.col_offset)
            if isinstance(n, ast.ClassDef):
                name = q(scope, n.name)
                collector.add(
                    name,
                    "constructor",
                    *pos,
                    signature={
                        "bases": [unparse(x) for x in n.bases],
                        "keywords": [unparse(x) for x in n.keywords],
                    },
                    receiver=receiver,
                    details={
                        "decorators": [unparse(x) for x in n.decorator_list],
                        "guard": guard,
                    },
                    doc=ast.get_docstring(n),
                )
                visit(n.body, (*scope, n.name), name, guard)
            elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
                name = q(scope, n.name)
                kind = "method" if receiver else "function"
                if receiver and n.name in {"__init__", "__new__"}:
                    kind = "constructor-method"
                collector.add(
                    name,
                    kind,
                    *pos,
                    signature={
                        "arguments": unparse(n.args),
                        "returns": unparse(n.returns),
                        "type_parameters": [
                            unparse(x) for x in getattr(n, "type_params", [])
                        ],
                    },
                    receiver=receiver,
                    details={
                        "decorators": [unparse(x) for x in n.decorator_list],
                        "async": isinstance(n, ast.AsyncFunctionDef),
                        "guard": guard,
                    },
                    doc=ast.get_docstring(n),
                )
                for local in ast.walk(n):
                    if local is not n and isinstance(
                        local, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
                    ):
                        collector.add(
                            name + ".<locals>." + local.name,
                            "local-definition",
                            local.lineno,
                            local.col_offset,
                            receiver=receiver,
                            private=True,
                            details={"enclosing_binding": name},
                        )
            elif isinstance(n, (ast.Import, ast.ImportFrom)):
                for a in n.names:
                    name = a.asname or (
                        a.name.split(".")[0] if isinstance(n, ast.Import) else a.name
                    )
                    target = (
                        a.name
                        if isinstance(n, ast.Import)
                        else "." * n.level + (n.module or "") + ":" + a.name
                    )
                    collector.add(
                        q(scope, name),
                        "import-binding",
                        *pos,
                        receiver=receiver,
                        details={
                            "target": target,
                            "guard": guard,
                            "star_import": a.name == "*",
                        },
                    )
            elif isinstance(n, (ast.Assign, ast.AnnAssign)):
                value = n.value
                targets = n.targets if isinstance(n, ast.Assign) else [n.target]
                for target in targets:
                    if isinstance(target, (ast.Name, ast.Attribute)):
                        name = q(scope, unparse(target))
                        if isinstance(target, ast.Attribute):
                            kind = "attribute-attachment"
                        elif isinstance(value, (ast.Name, ast.Attribute)):
                            kind = "alias"
                        elif isinstance(value, ast.Call) and unparse(value.func).split(
                            "."
                        )[-1] in {"LazyImport", "lazy_import"}:
                            kind = "lazy-binding"
                        else:
                            kind = "value-binding"
                        collector.add(
                            name,
                            kind,
                            *pos,
                            receiver=receiver,
                            details={
                                "expression": unparse(value),
                                "annotation": unparse(getattr(n, "annotation", None)),
                                "guard": guard,
                            },
                        )
            elif isinstance(n, ast.Expr) and isinstance(n.value, ast.Call):
                call = n.value
                lazy = parse_lazy_import(call)
                if lazy or unparse(call.func).split(".")[-1] == "lazy_import":
                    m = literal(call.args[0]) if call.args else None
                    names = literal(call.args[1]) if len(call.args) > 1 else None
                    aliases = (
                        literal(call.args[2])
                        if len(call.args) > 2
                        else next(
                            (literal(x.value) for x in call.keywords if x.arg == "as_"),
                            None,
                        )
                    )
                    names = [names] if isinstance(names, str) else names
                    aliases = [aliases] if isinstance(aliases, str) else aliases
                    if isinstance(names, (list, tuple)) and all(
                        isinstance(x, str) for x in names
                    ):
                        for i, name in enumerate(names):
                            alias = (
                                aliases[i]
                                if isinstance(aliases, (tuple, list))
                                and i < len(aliases)
                                else name
                            )
                            collector.add(
                                q(scope, alias),
                                "lazy-binding",
                                *pos,
                                receiver=receiver,
                                details={
                                    "target_module": m,
                                    "target_name": name,
                                    "expression": unparse(call),
                                    "guard": guard,
                                },
                            )
                    else:
                        collector.add(
                            q(scope, "<lazy-import>"),
                            "dynamic-binding",
                            *pos,
                            receiver=receiver,
                            details={"expression": unparse(call), "guard": guard},
                        )
                elif unparse(call.func).split(".")[-1] in {
                    "setattr",
                    "register",
                    "register_method",
                    "register_action",
                }:
                    collector.add(
                        q(scope, "<attachment>"),
                        "dynamic-binding",
                        *pos,
                        receiver=receiver,
                        details={"expression": unparse(call), "guard": guard},
                    )
            else:
                for field in ("body", "orelse", "finalbody"):
                    body = getattr(n, field, None)
                    if isinstance(body, list) and all(
                        isinstance(x, ast.stmt) for x in body
                    ):
                        condition = (
                            unparse(getattr(n, "test", None)) or type(n).__name__
                        )
                        visit(body, scope, receiver, (*guard, f"{condition}:{field}"))
                for handler in getattr(n, "handlers", []):
                    visit(
                        handler.body, scope, receiver, (*guard, unparse(handler.type))
                    )
                for case in getattr(n, "cases", []):
                    visit(case.body, scope, receiver, (*guard, unparse(case.pattern)))

    visit(tree.body)


def cy_ast(node, depth=0):
    """Deterministic structured compiler syntax; no object addresses."""
    if node is None or isinstance(node, (str, int, bool, float)):
        return node
    if isinstance(node, bytes):
        return {"bytes": node.hex()}
    if isinstance(node, (list, tuple)):
        return [cy_ast(x, depth + 1) for x in node]
    if depth > 18:
        return {"node": type(node).__name__, "depth_limit": True}
    typ = type(node).__name__
    out = {"node": typ}
    for k in (
        "name",
        "class_name",
        "as_name",
        "module_name",
        "value",
        "operator",
        "is_basic_c_type",
        "signed",
        "longness",
        "visibility",
        "overridable",
        "not_none",
        "or_none",
        "kw_only",
        "has_varargs",
        "nogil",
        "with_gil",
        "exception_check",
        "api",
        "cname",
        "num_posonly_args",
        "num_kwonly_args",
    ):
        if hasattr(node, k):
            v = getattr(node, k)
            if isinstance(v, (str, int, bool, float, type(None))):
                out[k] = v
    for k in getattr(node, "child_attrs", []):
        if k not in {"body", "doc_node", "py_func_stat", "classobj", "class_result"}:
            out[k] = cy_ast(getattr(node, k, None), depth + 1)
    return out


def declarator_name(node):
    while node is not None:
        if isinstance(getattr(node, "name", None), str):
            return node.name
        node = getattr(node, "base", None)
    return None


def cy_scan(path, collector):
    from Cython.Compiler.Main import Context, CompilationOptions, default_options
    from Cython.Compiler.Scanning import FileSourceDescriptor
    from Cython.Compiler import Errors

    options = CompilationOptions(default_options)
    ctx = Context(
        [str(collector.root), str(path.parent)], {}, language_level=3, options=options
    )
    parts = collector.module.split(".")
    scope = ctx.find_submodule(parts[0])
    for part in parts[1:]:
        scope = scope.find_submodule(part)
    Errors.init_thread()
    tree = ctx.parse(
        FileSourceDescriptor(str(path)), scope, path.suffix == ".pxd", collector.module
    )

    def q(scope, name):
        return ".".join((*scope, name))

    def visit(n, scopes=(), receiver=None, local=False):
        t = type(n).__name__
        pos = getattr(n, "pos", None)
        if not pos:
            pos = (None, 0, 0)
        line, col = pos[1:]
        doc = getattr(n, "doc", None)
        if not isinstance(doc, str):
            doc = None
        if t in {"CClassDefNode", "PyClassDefNode"}:
            name = getattr(n, "class_name", None) or getattr(n, "name", None)
            if not name:
                raise ValueError(f"unresolved {t} name at {line}")
            qual = q(scopes, name)
            collector.add(
                qual,
                "constructor",
                line,
                col,
                signature={"bases": cy_ast(getattr(n, "bases", None))},
                receiver=receiver,
                private=local,
                details={
                    "cython_node": t,
                    "visibility": getattr(n, "visibility", None),
                },
                doc=doc,
            )
            visit(n.body, (*scopes, name), qual, local)
            return
        if t in {"DefNode", "CFuncDefNode"}:
            dec = getattr(n, "declarator", None)
            name = getattr(n, "name", None) or declarator_name(dec)
            if not name:
                raise ValueError(f"unresolved {t} name at {line}")
            kind = "method" if receiver else "function"
            if receiver and name in {"__init__", "__new__", "__cinit__"}:
                kind = "constructor-method"
            c_only = t == "CFuncDefNode" and not getattr(n, "overridable", False)
            if c_only:
                kind = "c-" + kind
            collector.add(
                q(scopes, name),
                kind,
                line,
                col,
                signature=cy_ast(n),
                receiver=receiver,
                private=local or c_only,
                details={"cython_node": t, "python_callable": not c_only},
                doc=doc,
            )
            return
        if t == "CVarDefNode":
            for d in n.declarators:
                name = declarator_name(d)
                if not name:
                    continue
                fn = type(d).__name__ == "CFuncDeclaratorNode"
                kind = "c-function-declaration" if fn else "c-variable-declaration"
                visible = getattr(n, "visibility", "") in {
                    "public",
                    "readonly",
                } or getattr(n, "overridable", False)
                collector.add(
                    q(scopes, name),
                    kind,
                    line,
                    col,
                    signature={
                        "base_type": cy_ast(n.base_type),
                        "declarator": cy_ast(d),
                    },
                    receiver=receiver,
                    private=local or not visible,
                    details={
                        "cython_node": t,
                        "visibility": getattr(n, "visibility", None),
                        "python_callable": bool(getattr(n, "overridable", False)),
                    },
                )
            return
        if t in {
            "FromImportStatNode",
            "ImportNode",
            "SingleAssignmentNode",
            "CImportStatNode",
            "FromCImportStatNode",
        }:
            sig = cy_ast(n)
            lhs = getattr(n, "lhs", None)
            name = getattr(lhs, "name", None) or getattr(n, "module_name", None)
            items = getattr(n, "items", None)
            if isinstance(items, list):
                for item in items:
                    bits = (
                        [x for x in item if isinstance(x, str)]
                        if isinstance(item, tuple)
                        else []
                    )
                    name = bits[-1] if bits else "<import>"
                    collector.add(
                        q(scopes, name),
                        "import-binding",
                        line,
                        col,
                        receiver=receiver,
                        private=local,
                        details={"compiler_node": sig, "entry": bits},
                    )
            else:
                collector.add(
                    q(scopes, name or "<binding>"),
                    "cython-binding",
                    line,
                    col,
                    receiver=receiver,
                    private=local,
                    details={"compiler_node": sig},
                )
            return
        for k in getattr(n, "child_attrs", []):
            v = getattr(n, k, None)
            for child in v if isinstance(v, list) else [v]:
                if hasattr(child, "child_attrs"):
                    visit(child, scopes, receiver, local)

    visit(tree)


def write_json(path, data):
    path.write_text(
        json.dumps(data, sort_keys=True, ensure_ascii=False, indent=2) + "\n"
    )


def write_jsonl(path, rows):
    with (
        path.open("wb") as fp,
        gzip.GzipFile(filename="", fileobj=fp, mtime=0, mode="wb") as g,
    ):
        for row in rows:
            g.write(
                (
                    json.dumps(
                        row, sort_keys=True, ensure_ascii=False, separators=(",", ":")
                    )
                    + "\n"
                ).encode()
            )


def read_jsonl(path):
    with gzip.open(path, "rt") as f:
        for line in f:
            yield json.loads(line)


def source_observations(root, dest, source_manifest):
    all_rows = []
    for entry in source_manifest:
        path = root / entry["path"]
        if entry["exclusion"]:
            entry["status"] = "excluded"
            entry["parse_status"] = "excluded"
        elif entry["source_relation"] == "missing-from-worktree":
            entry["status"] = "unknown"
            entry["parse_status"] = "missing-from-worktree"
            entry["diagnostic"] = "source file absent from worktree"
        else:
            collector = FileRows(root, entry["path"])
            try:
                if path.suffix == ".py":
                    py_scan(path, collector)
                else:
                    cy_scan(path, collector)
                entry["parse_status"] = "parsed"
                entry["status"] = "parsed"
            except BaseException as e:
                if isinstance(e, (KeyboardInterrupt, SystemExit)):
                    raise
                entry["parse_status"] = "unknown"
                entry["status"] = "unknown"
                entry["diagnostic"] = f"{type(e).__name__}: {e}"
            for row in collector.rows:
                row["source_relation"] = entry.get("artifact_relation")
            all_rows.extend(collector.rows)
            entry["declarations"] = len(collector.rows)
        if "declarations" not in entry:
            entry["declarations"] = 0
    write_jsonl(dest / "source-bindings.jsonl.gz", all_rows)
    print(
        "source",
        len(source_manifest),
        len(all_rows),
        Counter(x.get("parse_status") for x in source_manifest),
        flush=True,
    )
    return source_manifest, all_rows


def normalize_path(value, root):
    if not value:
        return None
    try:
        return Path(value).resolve().relative_to(root.resolve()).as_posix()
    except (ValueError, OSError):
        return str(value)


def runtime_binding(obj, name, owner, site_packages):
    from sage.misc.sageinspect import sage_getargspec, sage_getfile, sage_getsourcelines

    row = {
        "binding": name,
        "owner": owner,
        "python_type": type(obj).__module__ + "." + type(obj).__qualname__,
        "object_module": getattr(obj, "__module__", None),
        "object_qualname": getattr(obj, "__qualname__", None),
    }
    if callable(obj):
        diagnostics = {}
        try:
            row["argspec"] = str(sage_getargspec(obj))
        except Exception as e:
            diagnostics["argspec"] = type(e).__name__
        try:
            raw = sage_getfile(obj)
            row["observed_source_file"] = str(Path(raw).resolve()) if raw else raw
            row["source_path"] = normalize_path(raw, site_packages)
        except Exception as e:
            diagnostics["file"] = type(e).__name__
        try:
            _, lineno = sage_getsourcelines(obj)
            row["line"] = lineno
        except Exception as e:
            diagnostics["line"] = type(e).__name__
        row["diagnostics"] = diagnostics
    return row


def module_worker(module, names, site_packages, out):
    result = {"module": module, "bindings": [], "status": "observed"}
    try:
        m = importlib.import_module(module)
        raw_file = getattr(m, "__file__", None)
        result["file"] = normalize_path(raw_file, site_packages)
        result["observed_file"] = str(Path(raw_file).resolve()) if raw_file else None
        wanted = set(names) | {n for n in vars(m) if public_path(n)}
        visited = set()
        for qual in sorted(wanted):
            if not public_path(qual) or "<" in qual or "*" in qual:
                continue
            try:
                obj = m
                for part in qual.split("."):
                    obj = getattr(obj, part)
                if qual not in visited:
                    result["bindings"].append(
                        runtime_binding(obj, qual, module, site_packages)
                    )
                    visited.add(qual)
                if isinstance(obj, type) and "." not in qual:
                    for attr in sorted(set(dir(obj))):
                        if not public_path(attr) or qual + "." + attr in visited:
                            continue
                        try:
                            bound = getattr(obj, attr)
                            owner = next(
                                (
                                    c.__module__ + "." + c.__qualname__
                                    for c in obj.__mro__
                                    if attr in vars(c)
                                ),
                                module + "." + qual,
                            )
                            obs = runtime_binding(
                                bound, qual + "." + attr, owner, site_packages
                            )
                            obs["inherited"] = (
                                owner != obj.__module__ + "." + obj.__qualname__
                            )
                            result["bindings"].append(obs)
                            visited.add(qual + "." + attr)
                        except Exception as e:
                            result["bindings"].append(
                                {
                                    "binding": qual + "." + attr,
                                    "status": "unknown",
                                    "diagnostic": type(e).__name__,
                                }
                            )
            except Exception as e:
                result["bindings"].append(
                    {
                        "binding": qual,
                        "status": "unknown",
                        "diagnostic": type(e).__name__,
                    }
                )
    except BaseException as e:
        result["status"] = "unknown"
        result["diagnostic"] = type(e).__name__ + ": " + str(e)
    write_json(out, result)


def runtime_observations(root, dest, manifest, rows, jobs=3, timeout=90):
    import sage.all
    import sage

    site_packages = Path(sage.__path__[0]).resolve().parent
    names = defaultdict(set)
    for row in rows:
        if row["status"] == "source-observed":
            names[row["module"]].add(row["qualified_binding"])
    modules = sorted(
        {
            module_name(x["path"])
            for x in manifest
            if x.get("parse_status") != "excluded"
            and Path(x["path"]).suffix in {".py", ".pyx"}
        }
    )
    ctx = mp.get_context("fork")
    running, completed = {}, {}
    with tempfile.TemporaryDirectory(prefix="sage-observer-") as tmp:
        tmp = Path(tmp)
        pending = iter(modules)
        exhausted = False
        while not exhausted or running:
            while not exhausted and len(running) < jobs:
                try:
                    mod = next(pending)
                except StopIteration:
                    exhausted = True
                    break
                path = (
                    tmp
                    / f"{len(completed) + len(running)}-{hashlib.sha256(mod.encode()).hexdigest()}.json"
                )
                proc = ctx.Process(
                    target=module_worker,
                    args=(mod, sorted(names[mod]), site_packages, path),
                )
                proc.start()
                running[mod] = (proc, path, time.monotonic())
            for mod, (proc, path, start) in list(running.items()):
                if proc.is_alive() and time.monotonic() - start <= timeout:
                    continue
                if proc.is_alive():
                    proc.terminate()
                    proc.join(2)
                    if proc.is_alive():
                        proc.kill()
                proc.join()
                if proc.exitcode == 0 and path.exists():
                    completed[mod] = json.loads(path.read_text())
                else:
                    completed[mod] = {
                        "module": mod,
                        "status": "unknown",
                        "bindings": [],
                        "diagnostic": f"worker exit {proc.exitcode}",
                    }
                del running[mod]
                if len(completed) % 100 == 0:
                    print(
                        "runtime modules", len(completed), "/", len(modules), flush=True
                    )
            if running:
                time.sleep(0.05)
    compact_modules = []
    for mod in modules:
        item = completed[mod]
        compact_modules.append(
            {
                "module": mod,
                "status": item.get("status"),
                "file": item.get("file"),
                "observed_file": item.get("observed_file"),
                "binding_count": len(item.get("bindings", [])),
                "diagnostic": item.get("diagnostic"),
            }
        )
    write_jsonl(dest / "runtime-modules.jsonl.gz", compact_modules)
    return completed


def construction_census(rows, probe):
    classes = []
    tags = []
    attachments = []
    raw_spellings_seen = set()
    tag_names = set()
    for r in rows:
        raw = list(r.get("raw_spellings") or [])
        raw_spellings_seen.update(raw)
        sig = json.dumps(r.get("signature"), ensure_ascii=False)
        if r["kind"] == "constructor" and (
            "FunctorialConstructionCategory" in sig
            or "CovariantConstructionCategory" in sig
            or "RegressiveCovariantConstructionCategory" in sig
            or "ConstructionCategory" in sig
            or raw
        ):
            classes.append(r)
        if r["qualified_binding"].endswith("._functor_category"):
            tags.append(r)
            expr = (r.get("details") or {}).get("expression")
            try:
                tag_value = ast.literal_eval(expr) if expr else None
            except (ValueError, SyntaxError):
                tag_value = None
            if isinstance(tag_value, str) and tag_value:
                tag_names.add(tag_value)
        if raw or r["qualified_binding"].endswith(".category_of"):
            attachments.append(
                {
                    "source_id": r["id"],
                    "source_path": r["source_path"],
                    "qualified_binding": r["qualified_binding"],
                    "kind": r["kind"],
                    "raw_spellings": raw,
                    "normalized": sorted({"functorial_construction" for s in raw if s}),
                }
            )
    loaded = probe.get("constructions", {})
    tag_names.update(loaded.keys())
    if not tag_names and raw_spellings_seen:
        tag_names.add("functorial_construction")
    defined = {}
    for name in sorted(tag_names):
        defined[name] = {
            "name": name,
            "loaded_classes": loaded.get(name, []),
            "source_tag_ids": sorted(
                r["id"]
                for r in tags
                if ast.literal_eval(
                    (r.get("details") or {}).get("expression") or "'__none__'"
                )
                == name
                if isinstance(
                    ast.literal_eval(
                        (r.get("details") or {}).get("expression") or "'__none__'"
                    ),
                    str,
                )
            ),
            "source_class_ids": sorted(
                r["id"]
                for r in classes
                if not loaded.get(name)
                or r["qualified_binding"].split(".")[-1]
                in {cls.split(".")[-1] for cls in loaded.get(name, [])}
            ),
            "raw_spellings": sorted(raw_spellings_seen),
            "normalized_spellings": sorted(
                {s.replace(" ", "_") for s in raw_spellings_seen}
            ),
        }
    class_records = [
        {
            "id": r["id"],
            "source_path": r["source_path"],
            "line": r["line"],
            "column": r["column"],
            "qualified_binding": r["qualified_binding"],
            "receiver": r.get("receiver"),
            "kind": r["kind"],
            "signature": r.get("signature"),
            "raw_spellings": r.get("raw_spellings", []),
        }
        for r in sorted(
            classes, key=lambda x: (x["source_path"], x["line"], x["overload"])
        )
    ]
    tag_records = [
        {
            "id": r["id"],
            "source_path": r["source_path"],
            "line": r["line"],
            "qualified_binding": r["qualified_binding"],
            "expression": (r.get("details") or {}).get("expression"),
        }
        for r in sorted(
            tags, key=lambda x: (x["source_path"], x["line"], x["overload"])
        )
    ]
    return {
        "defined_constructions": defined,
        "construction_classes": class_records,
        "source_class_candidates": sorted(r["id"] for r in classes),
        "source_tags": tag_records,
        "source_attachments": sorted(
            attachments, key=lambda x: (x["source_path"], x["source_id"])
        ),
        "loaded_construction_classes": loaded,
        "spelling_normalization": {
            "functorial construction": "functorial_construction",
            "functorial_construction": "functorial_construction",
        },
    }


def diff(old, new):
    a, b = (
        {r["id"]: r for r in read_jsonl(p / "source-bindings.jsonl.gz")}
        for p in (old, new)
    )
    return {
        "added": sorted(b.keys() - a.keys()),
        "removed": sorted(a.keys() - b.keys()),
        "changed": [
            {
                "id": i,
                "fields": [
                    k
                    for k in ("signature", "dispatch_owner", "receiver", "status")
                    if a[i].get(k) != b[i].get(k)
                ],
            }
            for i in sorted(a.keys() & b.keys())
            if any(
                a[i].get(k) != b[i].get(k)
                for k in ("signature", "dispatch_owner", "receiver", "status")
            )
        ],
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source-root", type=Path, required=True, help="Sage src directory")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--installed-root", type=Path, default=None)
    p.add_argument("--source-git-repo", type=Path, default=None)
    p.add_argument("--source-commit", default=None)
    p.add_argument("--source-git-path", default=None)
    p.add_argument("--leaf-root", type=Path, default=None)
    p.add_argument("--leaf-manifest", default="leaves.json")
    p.add_argument("--expected-sage-root", action="append", default=[])
    p.add_argument("--jobs", type=int, default=3)
    p.add_argument("--runtime-timeout", type=int, default=90)
    p.add_argument("--skip-runtime", action="store_true")
    p.add_argument("--runtime-only", action="store_true")
    p.add_argument("--resume-source", action="store_true")
    p.add_argument("--previous", type=Path)
    args = p.parse_args()
    root = args.source_root.resolve()
    from sage.version import version
    import sage

    installed_root = (
        args.installed_root.resolve()
        if args.installed_root is not None
        else Path(sage.__path__[0]).resolve()
    )
    if args.runtime_only:
        existing = sorted(
            path
            for path in (args.out / f"sage-{version}-{args.source_commit[:12]}",)
            if (path / "tuple.json").is_file()
        )
        if not existing and args.source_commit is None:
            existing = sorted(
                path
                for path in args.out.iterdir()
                if path.is_dir() and (path / "tuple.json").is_file()
            )
        if not existing:
            raise SystemExit("--runtime-only requires an existing versioned snapshot")
        dest = existing[0]
        tuple_ = json.loads((dest / "tuple.json").read_text())
        manifest = list(read_jsonl(dest / "source-files.jsonl.gz"))
        rows = list(read_jsonl(dest / "source-bindings.jsonl.gz"))
        runtime = runtime_observations(
            root, dest, manifest, rows, args.jobs, args.runtime_timeout
        )
        relations, runtime_only, runtime_file_data = runtime_relations(
            manifest,
            rows,
            [runtime[m] for m in sorted(runtime)],
            installed_root,
            root,
        )
        probe = dump_runtime_probe()
        write_json(dest / "category-runtime-sample.json", probe)
        write_json(dest / "constructions.json", construction_census(rows, probe))
        write_jsonl(dest / "runtime-binding-relations.jsonl.gz", relations)
        write_jsonl(dest / "runtime-only-bindings.jsonl.gz", runtime_only)
        write_jsonl(dest / "runtime-source-files.jsonl.gz", runtime_file_data["files"])
        manifest_counts = dict(Counter(x.get("parse_status") for x in manifest))
        binding_counts = dict(Counter(x["status"] for x in rows))
        relation_counts = dict(Counter(x["status"] for x in relations))
        unreconciled_relations = {
            status: count
            for status, count in relation_counts.items()
            if status not in {"exact-definition", "observed-alias-or-inheritance"}
        }
        unknown_files = manifest_counts.get("unknown", 0)
        blockers = []
        if unknown_files:
            blockers.append(f"unknown-source-files:{unknown_files}")
        if unreconciled_relations:
            blockers.append(
                "unreconciled-runtime-bindings:"
                + str(sum(unreconciled_relations.values()))
            )
        if runtime and any(m.get("status") != "observed" for m in runtime.values()):
            blockers.append(
                "unknown-runtime-modules:"
                + str(sum(1 for m in runtime.values() if m.get("status") != "observed"))
            )
        write_json(
            dest / "counts.json",
            {
                "files": manifest_counts,
                "bindings": binding_counts,
                "runtime_modules": dict(
                    Counter(x.get("status") for x in runtime.values())
                ),
                "runtime_binding_relations": relation_counts,
                "runtime_source_files": runtime_file_data["counts"].get("files", {}),
                "runtime_only_bindings": len(runtime_only),
                "completeness": {
                    "claim_allowed": not blockers,
                    "status": "complete" if not blockers else "incomplete",
                    "blockers": blockers,
                },
                "classification": "owned by data/sage-functionality/classification-v1; not part of the raw observer",
            },
        )
        print(dest, flush=True)
        return
    expected_roots = args.expected_sage_root or expected_installed_root(root)
    if str(installed_root) not in expected_roots:
        expected_roots.append(str(installed_root))
    source_rows, installed_rows, artifact_identity = source_and_artifacts(
        root,
        installed_root,
        expected_version=str(version),
        git_repo=args.source_git_repo,
        git_commit=args.source_commit,
        git_path=args.source_git_path,
    )
    source_commit = artifact_identity["source"]["source_commit"]
    suffix = (source_commit or artifact_identity["source"]["manifest_digest_sha256"])[
        :12
    ]
    dest = args.out / f"sage-{version}-{suffix}"
    dest.mkdir(parents=True, exist_ok=True)
    engine_observation = observed_engine(OBSERVED_MODULES)
    launch_probe = None
    if args.leaf_root is not None:
        launch_probe = probe_leaf_launch(
            args.leaf_root,
            manifest_name=args.leaf_manifest,
        )
    engine_identity = evaluate_engine_identity(
        engine_observation,
        launch_probe,
        expected_roots,
        source_installed_roots=[str(installed_root)],
    )
    distributions = sorted(
        {
            (d.metadata["Name"], d.version)
            for d in importlib.metadata.distributions()
            if d.metadata["Name"]
        }
    )
    tuple_ = {
        "schema": SCHEMA,
        "sage_version": str(version),
        "python": platform.python_version(),
        "interpreter": sys.executable,
        "interpreter_realpath": os.path.realpath(sys.executable),
        "sys_prefix": sys.prefix,
        "sage_path": [str(Path(p).resolve()) for p in sage.__path__],
        "source_root": str(root),
        "source_commit": source_commit,
        "installed_root": str(installed_root),
        "distributions": [list(item) for item in distributions],
        "distributions_count": len(distributions),
        "source_identity": artifact_identity,
        "engine_identity": engine_identity,
        "engine_observation": engine_observation,
        "registered_launch": launch_probe,
    }
    write_json(
        dest / "identity.json",
        {
            "source": artifact_identity,
            "engine": engine_identity,
            "registered_launch": launch_probe,
        },
    )
    write_json(dest / "tuple.json", tuple_)
    if not engine_identity["admitted"] or not artifact_identity["consistent"]:
        write_json(
            dest / "counts.json",
            {
                "completeness": {
                    "claim_allowed": False,
                    "status": "refused-inconsistent-tuple",
                    "reasons": sorted(
                        set(engine_identity["reasons"])
                        + set(artifact_identity["reasons"])
                    ),
                }
            },
        )
        print(
            "refused incomplete tuple:",
            sorted(set(engine_identity["reasons"]) | set(artifact_identity["reasons"])),
            file=sys.stderr,
            flush=True,
        )
        raise SystemExit(2)
    if args.resume_source:
        assert json.loads((dest / "tuple.json").read_text()) == json.loads(
            json.dumps(tuple_)
        )
        manifest = list(read_jsonl(dest / "source-files.jsonl.gz"))
        rows = list(read_jsonl(dest / "source-bindings.jsonl.gz"))
        for f in manifest:
            assert (
                hashlib.sha256((root / f["path"]).read_bytes()).hexdigest()
                == f["sha256"]
            ), f["path"]
    else:
        write_jsonl(dest / "installed-artifacts.jsonl.gz", installed_rows)
        manifest, rows = source_observations(root, dest, source_rows)
        write_jsonl(dest / "source-files.jsonl.gz", manifest)
    if args.skip_runtime:
        runtime = {}
        relations = []
        runtime_only = []
        runtime_file_data = {"files": [], "counts": {}}
    else:
        runtime = runtime_observations(
            root, dest, manifest, rows, args.jobs, args.runtime_timeout
        )
        relations, runtime_only, runtime_file_data = runtime_relations(
            manifest,
            rows,
            [runtime[m] for m in sorted(runtime)],
            installed_root,
            root,
        )
    probe = dump_runtime_probe()
    write_json(dest / "category-runtime-sample.json", probe)
    write_json(dest / "constructions.json", construction_census(rows, probe))
    write_jsonl(dest / "runtime-binding-relations.jsonl.gz", relations)
    write_jsonl(dest / "runtime-only-bindings.jsonl.gz", runtime_only)
    write_jsonl(dest / "runtime-source-files.jsonl.gz", runtime_file_data["files"])
    manifest_counts = dict(Counter(x.get("parse_status") for x in manifest))
    binding_counts = dict(Counter(x["status"] for x in rows))
    relation_counts = dict(Counter(x["status"] for x in relations))
    unreconciled_relations = {
        status: count
        for status, count in relation_counts.items()
        if status not in {"exact-definition", "observed-alias-or-inheritance"}
    }
    unknown_files = manifest_counts.get("unknown", 0)
    blockers = []
    if unknown_files:
        blockers.append(f"unknown-source-files:{unknown_files}")
    if unreconciled_relations:
        blockers.append(
            "unreconciled-runtime-bindings:" + str(sum(unreconciled_relations.values()))
        )
    if runtime and any(m.get("status") != "observed" for m in runtime.values()):
        blockers.append(
            "unknown-runtime-modules:"
            + str(sum(1 for m in runtime.values() if m.get("status") != "observed"))
        )
    completeness = {
        "claim_allowed": not blockers,
        "status": "complete" if not blockers else "incomplete",
        "blockers": blockers,
    }
    write_json(
        dest / "counts.json",
        {
            "files": manifest_counts,
            "bindings": binding_counts,
            "runtime_modules": dict(Counter(x.get("status") for x in runtime.values())),
            "runtime_binding_relations": relation_counts,
            "runtime_source_files": runtime_file_data["counts"].get("files", {}),
            "runtime_only_bindings": len(runtime_only),
            "completeness": completeness,
            "classification": "owned by data/sage-functionality/classification-v1; not part of the raw observer",
        },
    )
    if args.previous:
        write_json(dest / "diff.json", diff(args.previous, dest))
    print(dest, flush=True)


if __name__ == "__main__":
    main()
