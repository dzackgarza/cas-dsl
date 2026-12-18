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

SUFFIXES = {".py", ".pyx", ".pxd", ".pxi"}
SCHEMA = 1
SPECIAL = {
    "__call__",
    "__new__",
    "__init__",
    "__classcall__",
    "__classcall_private__",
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


def file_scope(path):
    parts = Path(path).parts
    stem = Path(path).stem
    if "tests" in parts or "test" in parts or stem.startswith("test_"):
        return "test-machinery"
    if "doctest" in parts:
        return "doctest-machinery"
    if "doc" in parts or "docs" in parts:
        return "documentation-machinery"
    if stem in {"setup", "conftest"} or "sage_setup" in parts:
        return "build-machinery"
    return None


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
        self.included = set()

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
        exclusion=None,
    ):
        ordinal = self.discriminators[name, kind]
        self.discriminators[name, kind] += 1
        excluded = file_scope(self.path) or exclusion or (
            "non-public-helper" if private or not public_path(name) else None
        )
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
            "details": details or {},
        }
        if doc:
            item["doc"] = doc
        self.rows.append(item)


def extern_only(path):
    """Whether every top-level statement of a Cython declaration file is `cdef extern from`.

    Python's tokenizer reads the statement structure of Cython declaration files; an
    extern block declares C names and binds no Python attribute."""
    import tokenize

    starts, depth, line_start = [], 0, True
    with path.open("rb") as f:
        for token in tokenize.tokenize(f.readline):
            if token.type == tokenize.INDENT:
                depth += 1
            elif token.type == tokenize.DEDENT:
                depth -= 1
            elif token.type in {tokenize.NEWLINE, tokenize.NL}:
                line_start = True
                continue
            elif token.type in {tokenize.COMMENT, tokenize.ENCODING, tokenize.ENDMARKER}:
                continue
            elif line_start and depth == 0:
                starts.append([token.string])
            elif starts and depth == 0 and len(starts[-1]) < 3:
                starts[-1].append(token.string)
            line_start = False
    return bool(starts) and all(s == ["cdef", "extern", "from"] for s in starts)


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
                if receiver and n.name in {"__init__", "__new__", "__classcall__", "__classcall_private__"}:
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
        descriptor = pos[0]
        filename = getattr(descriptor, "filename", None)
        if isinstance(filename, str) and Path(filename).resolve() != path.resolve():
            collector.included.add(Path(filename).resolve())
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
            if receiver and name in {"__init__", "__new__", "__cinit__", "__classcall__", "__classcall_private__"}:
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
        if t == "CImportStatNode":
            module_name = getattr(n, "module_name", None)
            as_name = getattr(n, "as_name", None)
            if isinstance(module_name, str):
                collector.add(
                    q(scopes, as_name if isinstance(as_name, str) else module_name.split(".")[0]),
                    "cimport-binding",
                    line,
                    col,
                    receiver=receiver,
                    private=local,
                    details={"target": module_name if isinstance(as_name, str) else module_name.split(".")[0]},
                    exclusion="compile-time-cimport",
                )
            return
        if t == "FromCImportStatNode":
            module_name = getattr(n, "module_name", None)
            for entry in getattr(n, "imported_names", None) or []:
                bits = [x for x in entry if isinstance(x, str)] if isinstance(entry, tuple) else []
                if not bits or not isinstance(module_name, str):
                    continue
                collector.add(
                    q(scopes, bits[-1]),
                    "cimport-binding",
                    line,
                    col,
                    receiver=receiver,
                    private=local,
                    details={"target": f"{module_name}:{bits[0]}"},
                    exclusion="compile-time-cimport",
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


def source_observations(root, dest):
    manifest, all_rows = [], []
    includers = {}
    for path in sorted(root.joinpath("sage").rglob("*")):
        if not path.is_file() or path.suffix not in SUFFIXES:
            continue
        rel = path.relative_to(root).as_posix()
        h = hashlib.sha256(path.read_bytes()).hexdigest()
        row = {"path": rel, "sha256": h, "exclusion": file_scope(rel)}
        collector = FileRows(root, rel)
        if row["exclusion"]:
            row["status"] = "excluded"
        else:
            try:
                if path.suffix == ".py":
                    py_scan(path, collector)
                elif path.suffix == ".pxi":
                    cy_scan(path, collector)
                else:
                    cy_scan(path, collector)
                row["status"] = "parsed"
            except BaseException as e:
                if isinstance(e, (KeyboardInterrupt, SystemExit)):
                    raise
                if path.suffix == ".pxd" and extern_only(path):
                    row["status"] = "excluded"
                    row["exclusion"] = "c-extern-declarations"
                    row["diagnostic"] = f"{type(e).__name__}: {e}"
                else:
                    row["status"] = "unknown"
                    row["diagnostic"] = f"{type(e).__name__}: {e}"
        for included in collector.included:
            if included.is_relative_to(root):
                includers.setdefault(included.relative_to(root).as_posix(), set()).add(rel)
        row["declarations"] = len(collector.rows)
        manifest.append(row)
        all_rows.extend(collector.rows)
    # A template that its includers parse in place is observed as part of each includer.
    for row in manifest:
        if row["status"] == "unknown" and row["path"] in includers:
            row["status"] = "parsed-in-includers"
            row["included_by"] = sorted(includers[row["path"]])
    write_jsonl(dest / "source-files.jsonl.gz", manifest)
    write_jsonl(dest / "source-bindings.jsonl.gz", all_rows)
    print(
        "source",
        len(manifest),
        len(all_rows),
        Counter(x["status"] for x in manifest),
        flush=True,
    )
    return manifest, all_rows


def normalize_path(value, root):
    if not value:
        return None
    try:
        return Path(value).resolve().relative_to(root.resolve()).as_posix()
    except (ValueError, OSError):
        return str(value)


def runtime_binding(obj, name, owner, root):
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
            row["source_path"] = normalize_path(sage_getfile(obj), root)
        except Exception as e:
            diagnostics["file"] = type(e).__name__
        try:
            _, lineno = sage_getsourcelines(obj)
            row["line"] = lineno
        except Exception as e:
            diagnostics["line"] = type(e).__name__
        row["diagnostics"] = diagnostics
    return row


def module_worker(module, names, root, out):
    result = {"module": module, "bindings": [], "status": "observed"}
    try:
        m = importlib.import_module(module)
        result["file"] = normalize_path(getattr(m, "__file__", None), root)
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
                    result["bindings"].append(runtime_binding(obj, qual, module, root))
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
                            obs = runtime_binding(bound, qual + "." + attr, owner, root)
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

    names = defaultdict(set)
    for row in rows:
        if row["status"] == "source-observed":
            names[row["module"]].add(row["qualified_binding"])
    modules = sorted(
        {
            module_name(x["path"])
            for x in manifest
            if x["status"] != "excluded" and Path(x["path"]).suffix in {".py", ".pyx"}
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
                    target=module_worker, args=(mod, sorted(names[mod]), root, path)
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
    write_jsonl(dest / "runtime-modules.jsonl.gz", [completed[m] for m in modules])
    return completed


def constructions(rows, probe):
    classes = []
    tags = []
    attachments = []
    for r in rows:
        doc = r.get("doc", "")
        raw = [
            s
            for s in ("functorial construction", "functorial_construction")
            if s in doc
        ]
        sig = json.dumps(r.get("signature"), ensure_ascii=False)
        if r["kind"] == "constructor" and (
            "FunctorialConstructionCategory" in sig
            or "CovariantConstructionCategory" in sig
            or "RegressiveCovariantConstructionCategory" in sig
            or "ConstructionCategory" in sig
            or raw
        ):
            classes.append(r["id"])
        if r["qualified_binding"].endswith("._functor_category"):
            tags.append(r["id"])
        if raw or r["qualified_binding"].endswith(".category_of"):
            attachments.append(
                {
                    "source_id": r["id"],
                    "raw_spellings": raw,
                    "normalized": "functorial_construction" if raw else None,
                }
            )
    return {
        "source_class_candidates": sorted(classes),
        "source_tags": sorted(tags),
        "source_attachments": attachments,
        "loaded_construction_classes": probe["constructions"],
    }


def reconcile(rows, runtime):
    index = {}
    for mod, observations in runtime.items():
        for r in observations["bindings"]:
            index[mod, r["binding"]] = r
    relations = []
    for row in rows:
        if row["status"] == "excluded":
            continue
        obs = index.get((row["module"], row["qualified_binding"]))
        rel = {"source_id": row["id"], "status": "unknown"}
        if obs:
            rel["runtime_module"] = row["module"]
            rel["runtime_binding"] = obs["binding"]
            if obs.get("status") == "unknown":
                rel["diagnostic"] = obs.get("diagnostic")
            elif obs.get("source_path") == row["source_path"]:
                if obs.get("line") == row["line"]:
                    rel["status"] = "exact-source-coordinate"
                else:
                    rel["status"] = "same-file-coordinate-unresolved"
            else:
                rel["status"] = "observed-binding-source-unresolved"
                rel["observed_source"] = obs.get("source_path")
                rel["observed_line"] = obs.get("line")
        else:
            rel["diagnostic"] = "runtime binding not observed"
        relations.append(rel)
    return relations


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
    p.add_argument("--jobs", type=int, default=3)
    p.add_argument("--resume-source", action="store_true")
    p.add_argument("--previous", type=Path)
    args = p.parse_args()
    root = args.source_root.resolve()
    from sage.version import version
    import sage

    commit = subprocess.check_output(
        ["git", "-C", str(root), "rev-parse", "HEAD"], text=True
    ).strip()
    dest = args.out / f"sage-{version}-{commit[:12]}"
    dest.mkdir(parents=True, exist_ok=True)
    tuple_ = {
        "schema": SCHEMA,
        "sage_version": str(version),
        "source_commit": commit,
        "python": platform.python_version(),
        "interpreter": sys.executable,
        "sage_path": list(sage.__path__),
        "source_root": str(root),
        "distributions": sorted(
            (d.metadata["Name"], d.version)
            for d in importlib.metadata.distributions()
            if d.metadata["Name"]
        ),
        "source_dirty": bool(
            subprocess.check_output(
                ["git", "-C", str(root), "status", "--porcelain", "--", "sage"],
                text=True,
            )
        ),
    }
    if args.resume_source:
        assert json.loads((dest / "tuple.json").read_text()) == json.loads(
            json.dumps(tuple_)
        )
        manifest, rows = (
            list(read_jsonl(dest / n))
            for n in ("source-files.jsonl.gz", "source-bindings.jsonl.gz")
        )
        for f in manifest:
            assert (
                hashlib.sha256((root / f["path"]).read_bytes()).hexdigest()
                == f["sha256"]
            ), f["path"]
    else:
        write_json(dest / "tuple.json", tuple_)
        manifest, rows = source_observations(root, dest)
    runtime = runtime_observations(root, dest, manifest, rows, args.jobs)
    probe = dump_runtime_probe()
    write_json(dest / "category-runtime-sample.json", probe)
    write_json(dest / "constructions.json", constructions(rows, probe))
    relations = reconcile(rows, runtime)
    write_jsonl(dest / "source-runtime-relations.jsonl.gz", relations)
    write_json(
        dest / "counts.json",
        {
            "files": dict(Counter(x["status"] for x in manifest)),
            "bindings": dict(Counter(x["status"] for x in rows)),
            "runtime_modules": dict(Counter(x["status"] for x in runtime.values())),
            "relations": dict(Counter(x["status"] for x in relations)),
            "classification": "not part of the raw observer",
        },
    )
    if args.previous:
        write_json(dest / "diff.json", diff(args.previous, dest))
    print(dest, flush=True)


if __name__ == "__main__":
    main()
