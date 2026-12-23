#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#   "cyclopts>=3,<4",
#   "cython==3.3.1",
# ]
# ///
"""Consolidate the existing Sage enumerations into one functionality inventory.

The inputs are enumerations that already exist in the owner's repositories:

* the lean-sage-port `sage-inventory index` output (every class, function and
  method of the `.py`/`.pyx` files of `src/sage`), the base row set;
* the sage-stubs `.pyi` stubs, for signatures and for names that the index
  does not list;
* the research Sage 10.9 `sage.categories` census, for category roles,
  axioms, aliases and functorial constructions;
* the research lattice method checklist, for curated lattice/quadratic-form
  method coverage;
* the source pass of the vendored raw observer
  (`scripts/sage_functionality_inventory.py`, `source_observations`), run on the
  same Sage checkout as the lean-sage-port index, for what the index does not
  enumerate: the file manifest with its exclusions and parse diagnostics,
  `.pxd`/`.pxi` declarations, lazy imports, import, alias, value and attribute
  bindings, receivers, dispatch owners, every overload's signature and the
  functorial-construction candidates.

Each input keeps its own Sage version as provenance. A difference between
versions shows in the diff of source snapshots, not as a reason to drop a source.
This script interprets nothing mathematically; it joins rows by
`<module>:<qualified name>`, records which sources assert each row, and resolves
each row that no binding defines from the source alone: excluded files, star
re-exports, inherited members, Python built-in bases, members that the
category framework supplies (`CategoryObject.__getattr__`, `Element.__getattr__`)
and names that the parsed source does not bind. No Sage is launched.

The observer's source pass parses Cython with the pinned Cython compiler named in
the script metadata. Output is deterministic for fixed inputs.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import re
import subprocess
import tempfile
from collections import Counter
from pathlib import Path
from typing import Annotated, NotRequired, TypedDict, cast

from cyclopts import App, Parameter
from sage_functionality_inventory import (
    FileRows,
    constructions,
    py_scan,
    source_observations,
)

SCHEMA = 3
NO_RUNTIME_PROBE = "none: static source analysis, no runtime probe"
SCRIPTS = Path(__file__).resolve().parent
DATA = Path("data/sage-functionality")

type Json = None | bool | int | float | str | list[Json] | dict[str, Json]
type JsonObject = dict[str, Json]


# --- JSON boundary: every value read from a file or from the observer is checked here --------


def as_json(value: object) -> Json:
    """`value` as JSON data; a value that JSON cannot carry is a `TypeError`."""
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, (list, tuple)):
        return [as_json(item) for item in cast(list[object], value)]
    if isinstance(value, dict):
        items = cast(dict[object, object], value).items()
        if not all(isinstance(key, str) for key, _ in items):
            raise TypeError("a JSON object key is not a string")
        return {cast(str, key): as_json(item) for key, item in items}
    raise TypeError(f"{type(value).__name__} is not JSON data")


def load_json(text: str) -> Json:
    return as_json(cast(object, json.loads(text)))


def obj(value: Json) -> JsonObject:
    if not isinstance(value, dict):
        raise TypeError(f"expected a JSON object, found {type(value).__name__}")
    return value


def objs(value: Json) -> list[JsonObject]:
    if not isinstance(value, list):
        raise TypeError(f"expected a JSON array, found {type(value).__name__}")
    return [obj(item) for item in value]


def text(record: JsonObject, key: str) -> str:
    value = record.get(key)
    if not isinstance(value, str):
        raise TypeError(f"{key!r} is not a string")
    return value


def optional_text(record: JsonObject, key: str) -> str | None:
    value = record.get(key)
    if value is not None and not isinstance(value, str):
        raise TypeError(f"{key!r} is not a string or null")
    return value


def integer(record: JsonObject, key: str) -> int:
    value = record.get(key)
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{key!r} is not an integer")
    return value


def boolean(record: JsonObject, key: str) -> bool:
    value = record.get(key)
    if not isinstance(value, bool):
        raise TypeError(f"{key!r} is not a boolean")
    return value


def texts(value: Json) -> list[str]:
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise TypeError("expected a JSON array of strings")
    return cast(list[str], value)


class Row(TypedDict):
    """One inventory row; the optional fields are present when a source supplies them."""

    id: str
    module: str
    qualname: str
    kind: str
    public: bool
    sources: list[str]
    source_line: NotRequired[int]
    bases: NotRequired[list[str]]
    doctests: NotRequired[int]
    stub_signatures: NotRequired[list[Json]]
    category_census: NotRequired[JsonObject]
    lattice_checklist: NotRequired[dict[str, bool]]
    bindings: NotRequired[list[JsonObject]]
    paths: NotRequired[list[str]]
    receivers: NotRequired[list[str]]
    dispatch_owners: NotRequired[list[str]]
    relations: NotRequired[list[dict[str, str]]]
    status: NotRequired[str]
    exclusions: NotRequired[list[str]]
    diagnostics: NotRequired[list[str]]
    content_sha256: NotRequired[str]


class Stub(TypedDict):
    kind: str
    signatures: list[Json]


ChecklistItem = TypedDict("ChecklistItem", {"module": str, "class": str | None, "name": str, "tested": bool})


def git_head(path: Path) -> str:
    return subprocess.run(
        ["git", "-C", str(path), "rev-parse", "HEAD"], check=True, capture_output=True, text=True
    ).stdout.strip()


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# --- lean-sage-port index -------------------------------------------------------------------


def read_index(index: Path) -> tuple[JsonObject, dict[str, Row]]:
    summary = obj(load_json((index / "summary.json").read_text()))
    rows: dict[str, Row] = {}
    with gzip.open(index / "entities.jsonl.gz", "rt") as handle:
        for line in handle:
            entity = obj(load_json(line))
            key = text(entity, "id")
            rows[key] = {
                "id": key,
                "module": text(entity, "module"),
                "qualname": text(entity, "qualname"),
                "kind": text(entity, "kind"),
                "public": boolean(entity, "public"),
                "sources": ["lean-sage-port"],
                "source_line": integer(entity, "line"),
                "bases": texts(entity["bases"]),
                "doctests": integer(entity, "doctests"),
            }
    return summary, rows


def revision(summary: JsonObject, key: str) -> str:
    return text(obj(summary["revision"]), key)


# --- the vendored raw observer ----------------------------------------------------------------


def observer_constructions(bindings: list[JsonObject]) -> JsonObject:
    """The observer's construction candidates for `bindings`; the inventory is static, so no runtime probe."""
    return obj(as_json(constructions(bindings, {"constructions": NO_RUNTIME_PROBE})))


def read_source_observer(source: Path) -> tuple[list[JsonObject], list[JsonObject], JsonObject]:
    """Manifest, bindings and construction candidates of the observer's source pass over `source`."""
    with tempfile.TemporaryDirectory() as scratch:
        result = as_json(source_observations(source, Path(scratch)))
    if not isinstance(result, list) or len(result) != 2:
        raise TypeError("source_observations did not return (manifest, bindings)")
    manifest, bindings = objs(result[0]), objs(result[1])
    return manifest, bindings, observer_constructions(bindings)


# --- sage-stubs -----------------------------------------------------------------------------


STUB_KINDS = {"constructor", "constructor-method", "method", "function"}


def read_stubs(root: Path) -> dict[str, Stub]:
    """`<module>:<qualname>` -> kind and signatures of every `.pyi` under `root`.

    The stubs are read by the vendored raw observer's Python pass (`py_scan`), the same
    parser that reads the `.py` source, at the path the stub stands for under `sage/`.
    """
    found: dict[str, Stub] = {}
    for path in sorted(root.rglob("*.pyi")):
        collector = FileRows(root, f"sage/{path.relative_to(root).as_posix()}")
        _ = py_scan(path, collector)
        for binding in objs(as_json(collector.rows)):
            kind = text(binding, "kind")
            if kind not in STUB_KINDS:
                continue
            record = found.setdefault(
                f"{text(binding, 'module')}:{text(binding, 'qualified_binding')}", {"kind": kind, "signatures": []}
            )
            signature = binding.get("signature")
            if signature is not None and signature not in record["signatures"]:
                record["signatures"].append(signature)
    return found


# --- research sage.categories census --------------------------------------------------------


def census_id(category: JsonObject) -> str:
    """`additive_groups.AdditiveGroups` -> `sage.categories.additive_groups:AdditiveGroups`."""
    module = text(category, "module").replace("/", ".")
    qualname = text(category, "category_id")[len(module) + 1 :]
    return f"sage.categories.{module}:{qualname}"


# --- research lattice checklist -------------------------------------------------------------

MODULE_HEADING = re.compile(r"^## Module: (sage\.[\w.]+)(?: \(([A-Z]\w*)\))?")
ITEM = re.compile(r"^- \[([ x])\] `([A-Za-z_]\w*)")


def read_checklist(path: Path) -> list[ChecklistItem]:
    items: list[ChecklistItem] = []
    module: str | None = None
    owner: str | None = None
    for line in path.read_text().splitlines():
        if line.startswith("## "):
            heading = MODULE_HEADING.match(line)
            module, owner = (heading.group(1), heading.group(2)) if heading else (None, None)
            continue
        item = ITEM.match(line)
        if item and module:
            items.append({
                "module": module, "class": owner, "name": item.group(2), "tested": item.group(1) == "x",
            })
    return items


# --- joining the observer's bindings ----------------------------------------------------------


BINDING_FIELDS = (
    "kind", "overload", "source_path", "line", "column", "signature",
    "receiver", "dispatch_owner", "status", "exclusion", "details",
)


def relations_of(binding: JsonObject) -> list[dict[str, str]]:
    """The explicit relation that a binding states: alias, lazy import, import, value or attachment."""
    details = obj(binding["details"])
    kind = text(binding, "kind")
    if kind == "alias":
        return [{"type": "alias-of", "target": text(details, "expression")}]
    if kind == "lazy-binding":
        if "target_module" in details:
            target = f"{text(details, 'target_module')}:{text(details, 'target_name')}"
            return [{"type": "lazy-import-of", "target": target}]
        return [{"type": "lazy-import-of", "target": text(details, "expression")}]
    if kind == "cimport-binding":
        return [{"type": "cimport-of", "target": text(details, "target")}]
    if kind == "import-binding":
        if "target" in details:
            return [{"type": "import-of", "target": text(details, "target")}]
        # A Cython `from M import n`: the compiler node names M; `entry` names n.
        node = obj(details["compiler_node"])
        module = text(obj(obj(node["module"])["module_name"]), "value")
        entry = texts(details["entry"])
        return [{"type": "import-of", "target": f"{module}:{entry[0]}" if entry else module}]
    if kind == "value-binding":
        return [{"type": "value-of", "target": text(details, "expression")}]
    if kind == "attribute-attachment":
        return [{"type": "attached-value", "target": text(details, "expression")}]
    return []


def binding_order(binding: JsonObject) -> tuple[str, int, int, str, int]:
    return (
        text(binding, "source_path"), integer(binding, "line"), integer(binding, "column"),
        text(binding, "kind"), integer(binding, "overload"),
    )


def join_observer(rows: dict[str, Row], bindings: list[JsonObject], commit: str) -> int:
    """Attach every observer binding to its row by `<module>:<qualified name>`; return new rows."""
    grouped: dict[str, list[JsonObject]] = {}
    for binding in bindings:
        key = f"{text(binding, 'module')}:{text(binding, 'qualified_binding')}"
        grouped.setdefault(key, []).append(binding)
    added = 0
    for key, group in grouped.items():
        row = rows.get(key)
        if row is None:
            module, _, qualname = key.partition(":")
            row = Row(
                id=key, module=module, qualname=qualname, kind=text(group[0], "kind"),
                public=not any(part.startswith("_") for part in qualname.split(".")), sources=[],
            )
            rows[key] = row
            added += 1
        row["sources"].append("source-observer")
        row["bindings"] = [
            {"observer_id": b["id"], **{field: b.get(field) for field in BINDING_FIELDS}}
            for b in sorted(group, key=binding_order)
        ]
    for row in rows.values():
        group = row.get("bindings", [])
        relations = [{"type": "inherits", "target": base} for base in row.get("bases", [])]
        for binding in group:
            relations.extend(relations_of(binding))
        unique_relations = {json.dumps(r, sort_keys=True): r for r in relations}
        row["relations"] = [unique_relations[k] for k in sorted(unique_relations)]
        row["paths"] = sorted({text(b, "source_path") for b in group})
        row["receivers"] = sorted({r for b in group if (r := optional_text(b, "receiver"))})
        row["dispatch_owners"] = sorted({text(b, "dispatch_owner") for b in group})
        row["exclusions"] = sorted({e for b in group if (e := optional_text(b, "exclusion"))})
        if any(b.get("status") == "source-observed" for b in group):
            row["status"] = "source-observed"
            row["diagnostics"] = []
        elif group:
            row["status"] = "excluded"
            row["diagnostics"] = []
        else:
            row["status"] = "unknown"
            row["diagnostics"] = [f"no source binding in the Sage source at {commit[:12]}"]
    return added


NAME_LINKS = {"import-of", "lazy-import-of", "alias-of", "value-of", "cimport-of", "reexport-of"}
CLASS_KINDS = {"class", "constructor"}
DEFINED = {"source-observed", "excluded"}


_MODULES: dict[int, set[str]] = {}


def modules_of(rows: dict[str, Row]) -> set[str]:
    """The modules that have rows, computed once per row table."""
    key = id(rows)
    if key not in _MODULES:
        _MODULES[key] = {row["module"] for row in rows.values()}
    return _MODULES[key]


def absolute(module: str, target: str) -> str:
    """`target` as an absolute module name, if it is relative (`.x`, `..x`) to `module`'s package."""
    if not target.startswith("."):
        return target
    dots = len(target) - len(target.lstrip("."))
    package = module.split(".")[:-dots]
    rest = target[dots:]
    return ".".join([*package, rest] if rest else package)


def module_target(rows: dict[str, Row], module: str, target: str) -> str | None:
    """The module that an import binding names: `M` for `import M`, `M.n` for `from M import n`."""
    target_module, colon, name = target.partition(":")
    target_module = absolute(module, target_module)
    if not colon:
        return target_module
    return f"{target_module}.{name}" if f"{target_module}.{name}" in modules_of(rows) else None


def resolve_class(rows: dict[str, Row], module: str, name: str, depth: int = 0) -> str | None:
    """The row ID of the class that `name` denotes in `module`, following import, alias and value bindings."""
    if depth > 12:
        return None
    head, dot, rest = name.partition(".")
    if dot and head == "sage":
        # A fully qualified name: the longest module prefix that has rows.
        parts = name.split(".")
        for cut in range(len(parts) - 1, 0, -1):
            prefix = ".".join(parts[:cut])
            if prefix in modules_of(rows):
                return resolve_class(rows, prefix, ".".join(parts[cut:]), depth + 1)
        return None
    if dot:
        outer = resolve_class(rows, module, head, depth + 1)
        if outer is not None and f"{outer}.{rest}" in rows:
            return f"{outer}.{rest}"
        holder = rows.get(f"{module}:{head}")
        modules = [
            found for r in (holder.get("relations", []) if holder else [])
            if r["type"] in {"import-of", "lazy-import-of", "cimport-of"}
            and (found := module_target(rows, module, r["target"])) is not None
        ]
        return resolve_class(rows, modules[0], rest, depth + 1) if modules else None
    row = rows.get(f"{module}:{name}")
    if row is None:
        return None
    if row["kind"] in CLASS_KINDS and row.get("status") in DEFINED:
        return row["id"]
    for relation in row.get("relations", []):
        if relation["type"] in NAME_LINKS:
            target_module, colon, target = relation["target"].partition(":")
            target_module = absolute(module, target_module)
            found = (
                resolve_class(rows, target_module, target, depth + 1) if colon
                else resolve_class(rows, module, relation["target"], depth + 1)
            )
            if found is not None:
                return found
    return row["id"] if row["kind"] in CLASS_KINDS else None


def class_bases(rows: dict[str, Row], class_id: str) -> list[str]:
    """The row IDs of a class's bases, as its source, index and stub signatures name them."""
    row = rows.get(class_id)
    if row is None:
        return []
    named = list(row.get("bases", []))
    signatures: list[Json] = [b.get("signature") for b in row.get("bindings", [])]
    signatures.extend(row.get("stub_signatures", []))
    for signature in signatures:
        bases = signature.get("bases") if isinstance(signature, dict) else None
        if isinstance(bases, list):
            named.extend(base for base in bases if isinstance(base, str))
    module = row["module"]
    found = (resolve_class(rows, module, base.partition("[")[0]) for base in dict.fromkeys(named))
    return [base for base in dict.fromkeys(found) if base is not None and base != class_id]


def resolve_inherited(rows: dict[str, Row]) -> int:
    """Statically resolve unknown members to the definition their class's bases provide; return the count."""
    resolved = 0
    for row in rows.values():
        if row.get("status") != "unknown" or "." not in row["qualname"]:
            continue
        owner, _, member = row["qualname"].rpartition(".")
        start = f"{row['module']}:{owner}"
        if start not in rows:
            continue
        seen: set[str] = set()
        queue = class_bases(rows, start)
        target: str | None = None
        while queue and target is None:
            current = queue.pop(0)
            if current in seen:
                continue
            seen.add(current)
            candidate = rows.get(f"{current}.{member}")
            if candidate is not None and candidate.get("status") in DEFINED:
                target = candidate["id"]
            queue.extend(class_bases(rows, current))
        if target is None:
            continue
        relations = [*row.get("relations", []), {"type": "inherited-from", "target": target}]
        row["relations"] = sorted(relations, key=lambda r: json.dumps(r, sort_keys=True))
        row["status"] = "inherited"
        row["diagnostics"] = []
        resolved += 1
    return resolved


# The category framework's attribute hooks: a member that the class and its bases do not
# define is looked up in the category's nested classes of these names.
CATEGORY_ROOTS = {
    "sage.structure.category_object:CategoryObject": ("ParentMethods",),
    "sage.structure.element:Element": ("ElementMethods",),
    "sage.categories.map:Map": ("MorphismMethods", "ElementMethods"),
    "sage.categories.category:Category": ("SubcategoryMethods",),
}
CATEGORY_HOOKS = {
    "sage.structure.category_object:CategoryObject.__getattr__",
    "sage.structure.element:Element.__getattr__",
}
TYPING_BASES = {"Generic", "Protocol", "ABC"}
DYNAMIC = {"__getattr__", "__getattribute__"}
RESOLVED = {"source-observed", "excluded", "inherited", "reexported", "category-provided"}


def module_files(manifest: list[JsonObject]) -> dict[str, list[JsonObject]]:
    """The manifest entries of each module (`.py`, `.pyx`, `.pxd`, `.pxi` share a module name)."""
    found: dict[str, list[JsonObject]] = {}
    for entry in manifest:
        path = text(entry, "path")
        stem = path.rsplit(".", 1)[0]
        module = stem.removesuffix("/__init__")
        found.setdefault(module.replace("/", "."), []).append(entry)
    return found


def named_bases(row: Row) -> list[str]:
    """The base names that a class row states: from its source and index, or from its stubs
    when the source has no binding of it (stub base names follow the stubs' own imports)."""
    named = list(row.get("bases", []))
    signatures: list[Json] = [b.get("signature") for b in row.get("bindings", [])]
    if not named and not row.get("bindings"):
        signatures.extend(row.get("stub_signatures", []))
    for signature in signatures:
        bases = signature.get("bases") if isinstance(signature, dict) else None
        if isinstance(bases, list):
            named.extend(base for base in bases if isinstance(base, str))
    return [base.partition("[")[0] for base in dict.fromkeys(named)]


def external_base(rows: dict[str, Row], module: str, name: str) -> type | None:
    """A Python built-in or standard-library class that `name` denotes in `module`."""
    import builtins
    import importlib
    import sys

    found = getattr(builtins, name, None)
    if isinstance(found, type):
        return found
    head, dot, attribute = name.partition(".")
    holder = rows.get(f"{module}:{head}")
    if dot:
        for relation in holder.get("relations", []) if holder else []:
            target = relation["target"]
            if relation["type"] == "import-of" and ":" not in target and target.split(".")[0] in sys.stdlib_module_names:
                found = getattr(importlib.import_module(target), attribute, None)
                if isinstance(found, type):
                    return found
        return None
    for relation in holder.get("relations", []) if holder else []:
        target_module, colon, target = relation["target"].partition(":")
        if relation["type"] == "import-of" and colon and target_module.split(".")[0] in sys.stdlib_module_names:
            found = getattr(importlib.import_module(target_module), target, None)
            if isinstance(found, type):
                return found
    return None


def class_lineage(rows: dict[str, Row], class_id: str) -> tuple[list[str], list[type], list[str]]:
    """The class and its source bases, transitively; the external classes; the unresolved base names."""
    order: list[str] = []
    external: list[type] = [object]
    unresolved: list[str] = []
    queue = [class_id]
    while queue:
        current = queue.pop(0)
        if current in order:
            continue
        order.append(current)
        row = rows[current]
        for name in named_bases(row):
            found = resolve_class(rows, row["module"], name)
            if found is not None and found in rows:
                queue.append(found)
            elif (cls := external_base(rows, row["module"], name)) is not None:
                external.append(cls)
            elif name.rpartition(".")[2] not in TYPING_BASES:
                unresolved.append(f"{row['id']}: {name}")
    return order, external, unresolved


def category_index(rows: dict[str, Row]) -> dict[tuple[str, str], list[str]]:
    """(nested class name, member) -> the category rows that define it under that nested class."""
    index: dict[tuple[str, str], list[str]] = {}
    for row in rows.values():
        parts = row["qualname"].split(".")
        if (
            row["module"].startswith("sage.categories.") and len(parts) >= 3
            and parts[-2] in {"ParentMethods", "ElementMethods", "MorphismMethods", "SubcategoryMethods"}
            and row.get("status") in {"source-observed", "excluded"}
        ):
            index.setdefault((parts[-2], parts[-1]), []).append(row["id"])
    return {key: sorted(value) for key, value in index.items()}


def settle(row: Row, status: str, relations: list[dict[str, str]], diagnostics: list[str]) -> None:
    row["status"] = status
    merged = {json.dumps(r, sort_keys=True): r for r in [*row.get("relations", []), *relations]}
    row["relations"] = [merged[k] for k in sorted(merged)]
    row["diagnostics"] = diagnostics


def resolve_static(rows: dict[str, Row], manifest: list[JsonObject], commit: str) -> Counter[str]:
    """Resolve each row that no binding defines from the source alone; return the outcomes."""
    files = module_files(manifest)
    categories = category_index(rows)
    outcomes: Counter[str] = Counter()
    asserted = "asserted only by " + "{}"
    for key in sorted(rows):
        row = rows[key]
        if row.get("status") != "unknown":
            continue
        module, qualname = row["module"], row["qualname"]
        entries = files.get(module, [])
        by = asserted.format(", ".join(row["sources"]))
        statuses = {text(e, "status") for e in entries}
        if entries and statuses == {"excluded"}:
            reasons = sorted({e for x in entries if (e := optional_text(x, "exclusion"))})
            settle(row, "excluded", [], [])
            row["exclusions"] = reasons
            outcomes["excluded file"] += 1
            continue
        if not entries:
            settle(row, "absent", [], [f"module {module} has no file in the Sage source at {commit[:12]}; {by}"])
            outcomes["absent: no such module"] += 1
            continue
        owner_name, dot, member = qualname.rpartition(".")
        if not dot:
            target = reexport(rows, module, qualname, set())
            if target is not None:
                settle(row, "reexported", [{"type": "reexport-of", "target": target}], [])
                outcomes["star re-export"] += 1
            elif f"{module}:__getattr__" in rows:
                row["diagnostics"] = [f"{module} defines a module __getattr__; {by}"]
                outcomes["unknown: module __getattr__"] += 1
            elif "unknown" in statuses:
                row["diagnostics"] = [f"a file of {module} is not parsed; {by}"]
                outcomes["unknown: unparsed file"] += 1
            else:
                settle(row, "absent", [], [f"the parsed source of {module} at {commit[:12]} binds no Python name {qualname}; {by}"])
                outcomes["absent: module name"] += 1
            continue
        owner = resolve_class(rows, module, owner_name)
        if owner is None or rows[owner].get("status") not in RESOLVED:
            if owner is not None and rows[owner].get("status") == "unknown":
                row["diagnostics"] = [f"its class {owner} is not resolved; {by}"]
                outcomes["unknown: class unresolved"] += 1
            else:
                settle(row, "absent", [], [f"the parsed source of {module} at {commit[:12]} defines no class {owner_name}; {by}"])
                outcomes["absent: no such class"] += 1
            continue
        lineage, external, unresolved = class_lineage(rows, owner)
        hits = [
            f"{c}.{member}" for c in lineage
            if (base := rows.get(f"{c}.{member}")) is not None and base.get("status") in {"source-observed", "excluded"}
        ]
        if hits:
            settle(row, "inherited", [{"type": "inherited-from", "target": hits[0]}], [])
            outcomes["inherited"] += 1
            continue
        builtin = next((k for cls in external for k in cls.__mro__ if member in vars(k)), None)
        if builtin is not None:
            target = f"{builtin.__module__}:{builtin.__qualname__}.{member}"
            settle(row, "inherited", [{"type": "inherited-from", "target": target}], [])
            outcomes["inherited from Python"] += 1
            continue
        hooks = [c for c in lineage if c in CATEGORY_ROOTS]
        nested = sorted({n for c in hooks for n in CATEGORY_ROOTS[c]})
        candidates = sorted({c for n in nested for c in categories.get((n, member), [])})
        if candidates:
            settle(row, "category-provided", [{"type": "category-candidate", "target": c} for c in candidates], [])
            outcomes["category-provided"] += 1
            continue
        dynamic = [
            f"{c}.{d}" for c in lineage for d in DYNAMIC
            if f"{c}.{d}" in rows and f"{c}.{d}" not in CATEGORY_HOOKS
        ]
        if dynamic:
            row["diagnostics"] = [f"attribute lookup is dynamic in {', '.join(dynamic)}; {by}"]
            outcomes["unknown: dynamic lookup"] += 1
        elif unresolved:
            row["diagnostics"] = [f"unresolved base {'; '.join(unresolved)}; {by}"]
            outcomes["unknown: unresolved base"] += 1
        else:
            where = "its class, its bases" + (" and its categories" if hooks else "")
            settle(row, "absent", [], [f"{where} define no {member} in the source at {commit[:12]}; {by}"])
            outcomes["absent: member"] += 1
    return outcomes


def reexport(rows: dict[str, Row], module: str, name: str, seen: set[str]) -> str | None:
    """The definition that `module` re-exports as `name` through its star imports."""
    if module in seen:
        return None
    seen.add(module)
    star = rows.get(f"{module}:*")
    for relation in star.get("relations", []) if star else []:
        target_module, _, rest = relation["target"].partition(":")
        if relation["type"] != "import-of" or rest != "*":
            continue
        found = rows.get(f"{target_module}:{name}")
        if found is not None and found.get("status") in RESOLVED:
            return found["id"]
        deeper = reexport(rows, target_module, name, seen)
        if deeper is not None:
            return deeper
    return None


def seal(row: Row) -> None:
    """Set `content_sha256`, the hash of the row's canonical JSON without that field."""
    body = {key: value for key, value in row.items() if key != "content_sha256"}
    row["content_sha256"] = hashlib.sha256(
        json.dumps(body, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()


def completeness_blockers(files_unknown: int, rows_unknown: int) -> list[str]:
    """What blocks a completeness claim: unknown files and rows without a source or inherited definition."""
    blockers: list[str] = []
    if files_unknown:
        blockers.append(f"{files_unknown} source files whose parse status is unknown (files.jsonl.gz)")
    if rows_unknown:
        blockers.append(
            f"{rows_unknown} rows that the source leaves undecided: no binding, inherited or category-provided"
            + " definition, and a dynamic __getattr__ or __getattribute__ or an unresolved base (status unknown)"
        )
    return blockers


# --- consolidation --------------------------------------------------------------------------


app = App(help="Consolidate the existing Sage enumerations into one functionality inventory.")


def write_jsonl(path: Path, records: list[Row] | list[JsonObject]) -> None:
    with gzip.GzipFile(path, "wb", mtime=0) as handle:
        for record in records:
            _ = handle.write((json.dumps(record, sort_keys=True, ensure_ascii=False) + "\n").encode())


@app.command(name="build")
def consolidate(
    *,
    lsp_index: Annotated[Path, Parameter(help="output directory of `sage-inventory index`")],
    lsp_repo: Annotated[Path, Parameter(help="lean-sage-port checkout that produced it")],
    sage_source: Annotated[Path, Parameter(help="the Sage checkout that the index scanned")],
    stubs: Annotated[Path, Parameter(help="sage-stubs checkout")],
    stubs_sage_version: Annotated[str, Parameter(help="Sage version the stubs cover")],
    census_path: Annotated[Path, Parameter(name="--census", help="sagemath-10.9-category-inventory.json")],
    checklist: Annotated[Path, Parameter(help="sage_methods_checklist.md")],
    output: Path = DATA,
) -> None:
    """Consolidate the sources into the snapshot."""
    out = output
    out.mkdir(parents=True, exist_ok=True)

    summary, rows = read_index(lsp_index)
    source_root = sage_source
    source_commit = git_head(source_root)
    if source_commit != revision(summary, "commit"):
        raise SystemExit(
            f"--sage-source is at {source_commit}; the lean-sage-port index is of {revision(summary, 'commit')}"
        )
    manifest, bindings, candidates = read_source_observer(source_root / "src")

    stub_rows = read_stubs(stubs / "sage-stubs")
    stub_only = 0
    for key, stub in stub_rows.items():
        row = rows.get(key)
        if row is None:
            module, _, qualname = key.partition(":")
            row = Row(
                id=key,
                module=module,
                qualname=qualname,
                kind=stub["kind"],
                public=not any(part.startswith("_") for part in qualname.split(".")),
                sources=[],
            )
            rows[key] = row
            stub_only += 1
        row["sources"].append("sage-stubs")
        row["stub_signatures"] = stub["signatures"]

    census = obj(load_json(census_path.read_text()))
    categories = objs(census["categories"])
    census_matched = 0
    for category in categories:
        key = census_id(category)
        row = rows.get(key)
        if row is None:
            module, _, qualname = key.partition(":")
            row = Row(
                id=key, module=module, qualname=qualname, kind="class",
                public=not qualname.startswith("_"), sources=[],
            )
            rows[key] = row
        else:
            census_matched += 1
        row["sources"].append("research-categories-10.9")
        row["category_census"] = {
            "role": category["role"],
            "implementation_kind": category["implementation_kind"],
            "defining_relation": category["defining_relation"],
            "defining_axiom": category["direct_defining_axiom"],
            "defining_functorial_construction": category["defining_functorial_construction"],
            "source": category["source"],
        }

    checklist_unmatched: list[ChecklistItem] = []
    for item in read_checklist(checklist):
        prefix = f"{item['module']}:"
        if item["class"]:
            wanted = {f"{prefix}{item['class']}.{item['name']}", f"{prefix}{item['name']}"}
            hits = sorted(key for key in wanted if key in rows)
        else:
            hits = sorted(
                key for key in rows
                if key.startswith(prefix)
                and (key[len(prefix):] == item["name"] or key.endswith(f".{item['name']}"))
            )
        if not hits:
            checklist_unmatched.append(item)
        for key in hits:
            row = rows[key]
            if "research-lattice-checklist" not in row["sources"]:
                row["sources"].append("research-lattice-checklist")
            row["lattice_checklist"] = {"tested": item["tested"]}

    observer_only = join_observer(rows, bindings, source_commit)
    _ = resolve_inherited(rows)
    # A row's class may be resolved by a later row of the same pass: repeat to a fixed point.
    outcomes: Counter[str] = Counter()
    while True:
        step = resolve_static(rows, manifest, source_commit)
        settled = sum(n for k, n in step.items() if not k.startswith("unknown"))
        outcomes.update({k: n for k, n in step.items() if not k.startswith("unknown")})
        if not settled:
            outcomes.update(step)
            break
    ordered = [rows[key] for key in sorted(rows)]
    for row in ordered:
        seal(row)
    write_jsonl(out / "inventory.jsonl.gz", ordered)
    _ = (out / "categories-10.9.json").write_text(
        json.dumps(
            {key: census[key] for key in ("metadata", "functorial_constructions", "axioms", "aliases")},
            indent=1, sort_keys=True, ensure_ascii=False,
        ) + "\n"
    )
    write_jsonl(out / "files.jsonl.gz", sorted(manifest, key=lambda entry: text(entry, "path")))
    _ = (out / "constructions.json").write_text(
        json.dumps(candidates, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
    )
    _ = (out / "checklist-unmatched.json").write_text(
        json.dumps(checklist_unmatched, indent=1, sort_keys=True) + "\n"
    )

    metadata = obj(census["metadata"])
    by_sources = Counter("+".join(row["sources"]) for row in ordered)
    sources: JsonObject = {
        "lean-sage-port": {
            "repository": "dzackgarza/lean-sage-port",
            "revision": git_head(lsp_repo),
            "tool": "tools/inventory `sage-inventory index`",
            "sage_version": revision(summary, "version"),
            "sage_commit": revision(summary, "commit"),
            "scope": "classes, module-level functions and methods of src/sage .py/.pyx (ast, Cython parser)",
            "rows": summary["entities"],
        },
        "sage-stubs": {
            "repository": "dzackgarza/sage-stubs",
            "revision": git_head(stubs),
            "sage_version": stubs_sage_version,
            "scope": "sage-stubs/**/*.pyi classes, functions and methods with signatures",
            "rows": len(stub_rows),
            "rows_not_in_lean_sage_port": stub_only,
        },
        "research-categories-10.9": {
            "repository": "dzackgarza/research",
            "revision": git_head(census_path.parent),
            "path": "writing/data/sage-source-audit-10.9/sagemath-10.9-category-inventory.json",
            "sha256": sha256(census_path),
            "sage_version": metadata["sage_version"],
            "sage_commit": metadata["sage_commit"],
            "scope": metadata["scope"],
            "categories": len(categories),
            "categories_matched_to_rows": census_matched,
            "functorial_constructions": len(objs(census["functorial_constructions"])),
            "axioms": len(objs(census["axioms"])),
            "aliases": len(objs(census["aliases"])),
        },
        "source-observer": {
            "repository": "dzackgarza/cas-dsl",
            "tool": "scripts/sage_functionality_inventory.py `source_observations` (vendored from research PR 278 at 6d3c445)",
            "tool_sha256": sha256(SCRIPTS / "sage_functionality_inventory.py"),
            "sage_version": revision(summary, "version"),
            "sage_commit": source_commit,
            "scope": "every .py/.pyx/.pxd/.pxi file of src/sage: manifest, exclusions, diagnostics and bindings",
            "files": dict(sorted(Counter(text(e, "status") for e in manifest).items())),
            "bindings": len(bindings),
            "rows_not_in_other_sources": observer_only,
            "construction_class_candidates": len(texts(candidates["source_class_candidates"])),
        },
        "research-lattice-checklist": {
            "repository": "dzackgarza/research",
            "revision": git_head(checklist.parent),
            "path": "references/lattice-engines/method-inventories/sage_methods_checklist.md",
            "sha256": sha256(checklist),
            "sage_version": None,
            "scope": "hand-curated lattice and quadratic-form methods from the Sage documentation",
            "items_unmatched": len(checklist_unmatched),
        },
    }
    status_counts = Counter(row.get("status", "unknown") for row in ordered)
    rows_by_status: dict[str, Json] = dict(sorted(status_counts.items()))
    files_unknown = sum(text(e, "status") == "unknown" for e in manifest)
    blockers = completeness_blockers(files_unknown, status_counts["unknown"])
    totals: JsonObject = {
        "schema": SCHEMA,
        "rows": len(ordered),
        "public_rows": sum(row["public"] for row in ordered),
        "kinds": dict(sorted(Counter(row["kind"] for row in ordered).items())),
        "rows_by_sources": dict(sorted(by_sources.items())),
        "modules": len({row["module"] for row in ordered}),
        "rows_by_status": rows_by_status,
        "files_unknown": files_unknown,
        "static_resolution": dict(sorted(outcomes.items())),
        "complete": not blockers,
        "completeness_blocked_by": list[Json](blockers),
        "classification": "none: the inventory asserts no category correspondence or classification",
    }
    _ = (out / "sources.json").write_text(
        json.dumps({"schema": SCHEMA, "sources": sources, "totals": totals}, indent=1, sort_keys=True) + "\n"
    )
    print(json.dumps(totals, indent=1, sort_keys=True))


def read_inventory(path: Path) -> dict[str, JsonObject]:
    with gzip.open(path, "rt") as handle:
        rows = [obj(load_json(line)) for line in handle]
    return {text(row, "id"): row for row in rows}


def read_files(path: Path) -> list[JsonObject]:
    with gzip.open(path, "rt") as handle:
        return [obj(load_json(line)) for line in handle]


DIFF_FIELDS = ("kind", "bases", "stub_signatures", "signatures", "dispatch_owners", "receivers", "status")


def comparable(row: JsonObject, field: str) -> Json:
    """A row field for the diff; `signatures` are the distinct signatures of the row's bindings."""
    if field != "signatures":
        return row.get(field)
    found: set[Json] = {
        json.dumps(binding["signature"], sort_keys=True)
        for binding in objs(row.get("bindings", []))
        if binding.get("signature")
    }
    return sorted(found, key=str)


class Diff(TypedDict):
    added: list[str]
    removed: list[str]
    changed: dict[str, dict[str, list[Json]]]


def diff_rows(old: dict[str, JsonObject], new: dict[str, JsonObject]) -> Diff:
    """Rows added, removed, or changed in kind, bases, signatures, owner, receiver or status."""
    changed = {
        key: {field: [comparable(old[key], field), comparable(new[key], field)] for field in DIFF_FIELDS
              if comparable(old[key], field) != comparable(new[key], field)}
        for key in sorted(old.keys() & new.keys())
    }
    return {
        "added": sorted(new.keys() - old.keys()),
        "removed": sorted(old.keys() - new.keys()),
        "changed": {key: value for key, value in changed.items() if value},
    }


@app.command
def diff(old: Path, new: Path, /) -> None:
    """Added, removed and changed rows between two snapshots."""
    print(json.dumps(diff_rows(read_inventory(old), read_inventory(new)), indent=1, sort_keys=True))


# --- fixtures over the committed snapshot -----------------------------------------------------

# Regression anchors of the historical 10.9 census: functorial constructions, their declaration
# rows (specialized implementations and interface declarations), the rows attached in a class body
# (nested category classes and category methods) and the categories that declare them.
OVERLOAD_FIXTURE = "sage.arith.misc:CRT_list"
CENSUS_ANCHORS = {"constructions": 17, "rows": 193, "attachments": 148, "categories": 74}


def census_counts(census: JsonObject) -> dict[str, int]:
    def split(value: str | None) -> list[str]:
        return [part.strip() for part in (value or "").split(";") if part.strip()]

    constructions = objs(census["functorial_constructions"])
    declarations = [
        entry for construction in constructions
        for field in ("specialized_implementation_declarations", "interface_declarations")
        for entry in split(optional_text(construction, field))
    ]
    return {
        "constructions": len(constructions),
        "rows": len(declarations),
        "attachments": sum(
            entry.endswith(("[nested category class]", "[category method]")) for entry in declarations
        ),
        "categories": len({entry.split(":")[0] for entry in declarations}),
    }


def require(condition: bool, message: str, failures: list[str]) -> None:
    if not condition:
        failures.append(message)


@app.command
def check(*, data: Path = DATA, overload_fixture: str = OVERLOAD_FIXTURE) -> None:
    """The fixtures of #20 against the committed snapshot; exit 1 if any fails."""
    rows = read_inventory(data / "inventory.jsonl.gz")
    failures: list[str] = []

    def row(key: str) -> JsonObject:
        found = rows.get(key)
        require(found is not None, f"missing row {key}", failures)
        return found or {}

    def bindings(key: str) -> list[JsonObject]:
        return objs(row(key).get("bindings", []))

    def binding_kinds(key: str) -> set[str]:
        return {text(b, "kind") for b in bindings(key)}

    def relation(key: str, kind: str, target: str) -> bool:
        return {"type": kind, "target": target} in objs(row(key).get("relations", []))

    # A method, a free function and their real name collision: separate rows, one per qualified name.
    method, function = "sage.modules.free_module:FreeModule_generic.rank", "sage.misc.functional:rank"
    require("method" in binding_kinds(method), f"{method} is not a method binding", failures)
    require("function" in binding_kinds(function), f"{function} is not a function binding", failures)
    require(row(method).get("dispatch_owners") == ["sage.modules.free_module.FreeModule_generic"],
            f"{method} dispatch owner", failures)
    # A constructor, an alias and a lazy import, with their explicit relations.
    require("constructor" in binding_kinds("sage.modules.free_module:FreeModule_generic"),
            "FreeModule_generic has no constructor binding", failures)
    require(relation("sage.algebras.askey_wilson:AskeyWilsonAlgebra.rho", "alias-of", "permutation_automorphism"),
            "AskeyWilsonAlgebra.rho is not an alias of permutation_automorphism", failures)
    require(relation("sage.algebras.all:GroupAlgebra", "lazy-import-of", "sage.algebras.group_algebra:GroupAlgebra"),
            "sage.algebras.all:GroupAlgebra is not a lazy import", failures)
    # An overload collision: repeated definitions of one qualified name stay one row with every binding.
    require(max((integer(b, "overload") for b in bindings(overload_fixture)), default=0) >= 1,
            f"{overload_fixture} does not keep its repeated definitions", failures)
    # Static inheritance: a member that its class only inherits names the base definition.
    require(relation("sage.algebras.askey_wilson:AskeyWilsonAlgebra.monomial", "inherited-from",
                     "sage.combinat.free_module:CombinatorialFreeModule.monomial"),
            "AskeyWilsonAlgebra.monomial is not resolved to CombinatorialFreeModule.monomial", failures)
    # Static resolution: a compile-time cimport, a member inherited from a Python built-in, a member the
    # category framework provides (with its ParentMethods/ElementMethods candidates), a re-export through a
    # star import, a stub-only name the source does not define, and a member left to a dynamic __getattr__.
    require(row("sage.matrix.matrix_dense:matrix").get("status") == "excluded"
            and relation("sage.matrix.matrix_dense:matrix", "cimport-of", "sage.matrix.matrix"),
            "sage.matrix.matrix_dense:matrix is not an excluded cimport of sage.matrix.matrix", failures)
    require(relation("sage.calculus.ode:ode_system.__init__", "inherited-from", "builtins:object.__init__"),
            "ode_system.__init__ is not inherited from builtins:object.__init__", failures)
    lift = "sage.rings.padics.padic_ZZ_pX_element:pAdicZZpXElement.lift_to_precision"
    require(row(lift).get("status") == "category-provided" and relation(
        lift, "category-candidate",
        "sage.categories.complete_discrete_valuation:CompleteDiscreteValuationRings.ElementMethods.lift_to_precision"),
        f"{lift} is not category-provided by CompleteDiscreteValuationRings.ElementMethods", failures)
    require(row("sage.all_cmdline:RealNumber").get("status") == "reexported"
            and relation("sage.all_cmdline:RealNumber", "reexport-of", "sage.rings.all:RealNumber"),
            "sage.all_cmdline:RealNumber is not a re-export of sage.rings.all:RealNumber", failures)
    require(row("sage.combinat.designs.block_design:BlockDesign.arc").get("status") == "absent",
            "BlockDesign.arc, which only sage-stubs asserts, is not absent", failures)
    require(row("sage.structure.sequence:Sequence_generic.__getslice__").get("status") == "unknown",
            "Sequence_generic.__getslice__, left to __getattr__, is not unknown", failures)
    # The manifest: a template included by other files is parsed in its includers; a C extern block is excluded.
    manifest = {text(f, "path"): f for f in read_files(data / "files.jsonl.gz")}
    no_file: JsonObject = {}
    require(manifest.get("sage/rings/padics/CA_template.pxi", no_file).get("status") == "parsed-in-includers",
            "CA_template.pxi is not parsed in its includers", failures)
    require(manifest.get("sage/geometry/triangulation/data.pxd", no_file).get("exclusion") == "c-extern-declarations",
            "data.pxd is not excluded as C extern declarations", failures)
    require(not any(f.get("status") == "unknown" for f in manifest.values()), "a file's parse status is unknown",
            failures)
    # The module neighbourhood, from the source: both super_categories methods, the Modules(K) -> VectorSpaces(K)
    # dispatch entry point, the field parameter K of VectorSpaces(K) and the MatrixSpace constructor, whose
    # square case takes the category Algebras(base) (a noncommutative provider).
    for key in ("sage.categories.modules:Modules.super_categories",
                "sage.categories.vector_spaces:VectorSpaces.super_categories"):
        require(row(key).get("status") == "source-observed", f"{key} is not source-observed", failures)
    for key, arguments in (
        ("sage.categories.modules:Modules.__classcall_private__", "cls, base_ring, dispatch=True"),
        ("sage.categories.vector_spaces:VectorSpaces.__classcall_private__", "cls, K, check=True"),
        ("sage.matrix.matrix_space:MatrixSpace.__init__", "self, base_ring, nrows, ncols, sparse, implementation"),
    ):
        require(row(key).get("status") == "source-observed" and any(
            text(b, "kind") == "constructor-method" and obj(b["signature"]).get("arguments") == arguments
            for b in bindings(key)), f"{key} is not a source-observed constructor entry point", failures)
    # Every row is sealed by its content hash.
    require(all("content_sha256" in r for r in rows.values()), "a row has no content_sha256", failures)

    # Functorial constructions: the candidates of the current source, the 10.9 anchors, the spellings.
    constructions = obj(load_json((data / "constructions.json").read_text()))
    candidates = set(texts(constructions["source_class_candidates"]))
    candidate_rows = {
        key for key, found in rows.items()
        if any(b["observer_id"] in candidates for b in objs(found.get("bindings", [])))
    }
    census = obj(load_json((data / "categories-10.9.json").read_text()))
    census_classes = {
        "sage.categories." + text(c, "category_implementation_class").replace(".", ":", 1)
        for c in objs(census["functorial_constructions"])
    }
    require(census_classes <= candidate_rows,
            f"construction classes not enumerated: {sorted(census_classes - candidate_rows)}", failures)
    require(census_counts(census) == CENSUS_ANCHORS,
            f"10.9 census anchors {census_counts(census)} != {CENSUS_ANCHORS}", failures)
    spellings: list[JsonObject] = [
        {"id": f"fixture-{n}", "kind": "constructor", "qualified_binding": f"C{n}", "signature": None,
         "doc": f"A {spelling} of something."}
        for n, spelling in enumerate(("functorial construction", "functorial_construction"))
    ]
    found = observer_constructions(spellings)
    require(sorted(texts(found["source_class_candidates"])) == ["fixture-0", "fixture-1"]
            and all(a.get("normalized") == "functorial_construction" for a in objs(found["source_attachments"])),
            "a spelling of 'functorial construction' empties the construction candidates", failures)

    # A version change: added, removed, signature-changed and owner-changed rows.
    base: JsonObject = {
        "id": "m:f", "kind": "function", "bindings": [{"signature": {"arguments": "x"}}], "dispatch_owners": ["m"],
    }
    old: dict[str, JsonObject] = {
        "m:f": base, "m:gone": {"id": "m:gone", "kind": "function"}, "m:g": {**base, "id": "m:g"},
    }
    new: dict[str, JsonObject] = {
        "m:f": {**base, "bindings": [{"signature": {"arguments": "x, y"}}]},
        "m:new": {"id": "m:new", "kind": "function"},
        "m:g": {**base, "id": "m:g", "dispatch_owners": ["m.C"]},
    }
    change = diff_rows(old, new)
    require(change["added"] == ["m:new"] and change["removed"] == ["m:gone"]
            and set(change["changed"]) == {"m:f", "m:g"}
            and "signatures" in change["changed"]["m:f"] and "dispatch_owners" in change["changed"]["m:g"],
            "the version-change fixture is not reported", failures)

    # The completeness claim follows the rule from the snapshot's own counts; no classification.
    totals = obj(obj(load_json((data / "sources.json").read_text()))["totals"])
    rows_unknown = sum(r.get("status") == "unknown" for r in rows.values())
    blockers = completeness_blockers(integer(totals, "files_unknown"), rows_unknown)
    require(totals.get("complete") is (not blockers) and texts(totals["completeness_blocked_by"]) == blockers,
            f"the completeness claim does not follow from the snapshot: blocked by {blockers}", failures)
    forbidden = {"category_correspondence", "classification", "route", "semantic_id"}
    require(not any(forbidden & r.keys() for r in rows.values()), "a row asserts a classification", failures)

    if failures:
        print("\n".join(failures))
        raise SystemExit(1)
    print(f"sage inventory fixtures: ok ({len(rows)} rows)")


if __name__ == "__main__":
    app()
