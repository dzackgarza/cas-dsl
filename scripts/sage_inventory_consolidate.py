#!/usr/bin/env python3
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
versions is a reconciliation item for the later check against the running
engine (`scripts/sage_functionality_inventory.py`), not a reason to drop a
source. This script interprets nothing mathematically; it only joins rows by
`<module>:<qualified name>` and records which sources assert each row.

The observer's source pass parses Cython, so `build` runs in an environment that
has the Cython compiler (the lean-sage-port `tools/inventory` environment);
`diff` and `check` need the standard library only. Output is deterministic for
fixed inputs.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import importlib
import json
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from typing import Any, NotRequired, TypedDict, cast

SCHEMA = 2
SCRIPTS = Path(__file__).resolve().parent
RUNTIME_PENDING = "unknown: runtime reconciliation pending"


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
    stub_signatures: NotRequired[list[Any]]
    category_census: NotRequired[dict[str, Any]]
    lattice_checklist: NotRequired[dict[str, bool]]
    bindings: NotRequired[list[dict[str, Any]]]
    paths: NotRequired[list[str]]
    receivers: NotRequired[list[str]]
    dispatch_owners: NotRequired[list[str]]
    relations: NotRequired[list[dict[str, str]]]
    status: NotRequired[str]
    exclusions: NotRequired[list[str]]
    diagnostics: NotRequired[list[str]]
    runtime: NotRequired[str]
    content_sha256: NotRequired[str]


class Stub(TypedDict):
    kind: str
    signatures: list[Any]


ChecklistItem = TypedDict("ChecklistItem", {"module": str, "class": str | None, "name": str, "tested": bool})


def git_head(path: Path) -> str:
    return subprocess.run(
        ["git", "-C", str(path), "rev-parse", "HEAD"], check=True, capture_output=True, text=True
    ).stdout.strip()


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# --- lean-sage-port index -------------------------------------------------------------------


def read_index(index: Path) -> tuple[dict[str, Any], dict[str, Row]]:
    summary = cast(dict[str, Any], json.loads((index / "summary.json").read_text()))
    rows: dict[str, Row] = {}
    with gzip.open(index / "entities.jsonl.gz", "rt") as handle:
        for line in handle:
            entity = cast(dict[str, Any], json.loads(line))
            rows[entity["id"]] = {
                "id": entity["id"],
                "module": entity["module"],
                "qualname": entity["qualname"],
                "kind": entity["kind"],
                "public": entity["public"],
                "sources": ["lean-sage-port"],
                "source_line": entity["line"],
                "bases": entity["bases"],
                "doctests": entity["doctests"],
            }
    return summary, rows


# --- sage-stubs -----------------------------------------------------------------------------


STUB_KINDS = {"constructor", "constructor-method", "method", "function"}


def read_stubs(root: Path) -> dict[str, Stub]:
    """`<module>:<qualname>` -> kind and signatures of every `.pyi` under `root`.

    The stubs are read by the vendored raw observer's Python pass (`py_scan`), the same
    parser that reads the `.py` source, at the path the stub stands for under `sage/`.
    """
    observer = observer_module()
    found: dict[str, Stub] = {}
    for path in sorted(root.rglob("*.pyi")):
        collector = observer.FileRows(root, f"sage/{path.relative_to(root).as_posix()}")
        observer.py_scan(path, collector)
        for binding in cast(list[dict[str, Any]], collector.rows):
            if binding["kind"] not in STUB_KINDS:
                continue
            record = found.setdefault(
                f"{binding['module']}:{binding['qualified_binding']}",
                {"kind": cast(str, binding["kind"]), "signatures": []},
            )
            signature = cast(Any, binding["signature"])
            if signature is not None and signature not in record["signatures"]:
                record["signatures"].append(signature)
    return found


# --- research sage.categories census --------------------------------------------------------


def census_id(category: dict[str, Any]) -> str:
    """`additive_groups.AdditiveGroups` -> `sage.categories.additive_groups:AdditiveGroups`."""
    module = cast(str, category["module"]).replace("/", ".")
    qualname = cast(str, category["category_id"])[len(module) + 1 :]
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


# --- source pass of the vendored raw observer ------------------------------------------------


def observer_module() -> Any:
    # scripts/ is not a package; the observer is loaded from beside this script.
    sys.path.insert(0, str(SCRIPTS))
    return importlib.import_module("sage_functionality_inventory")


def read_source_observer(source: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]], dict[str, Any]]:
    """Manifest, bindings and construction candidates of the observer's source pass over `source`."""
    observer = observer_module()
    with tempfile.TemporaryDirectory() as scratch:
        manifest, bindings = cast(
            tuple[list[dict[str, Any]], list[dict[str, Any]]],
            observer.source_observations(source, Path(scratch)),
        )
    constructions = cast(dict[str, Any], observer.constructions(bindings, {"constructions": RUNTIME_PENDING}))
    return manifest, bindings, constructions


BINDING_FIELDS = (
    "kind", "overload", "source_path", "line", "column", "signature",
    "receiver", "dispatch_owner", "status", "exclusion", "details",
)


def relations_of(binding: dict[str, Any]) -> list[dict[str, str]]:
    """The explicit relation that a binding states: alias, lazy import, import, value or attachment."""
    details = cast(dict[str, Any], binding["details"])
    kind = cast(str, binding["kind"])
    if kind == "alias":
        return [{"type": "alias-of", "target": cast(str, details["expression"])}]
    if kind == "lazy-binding":
        if "target_module" in details:
            return [{"type": "lazy-import-of", "target": f"{details['target_module']}:{details['target_name']}"}]
        return [{"type": "lazy-import-of", "target": cast(str, details["expression"])}]
    if kind == "import-binding":
        if "target" in details:
            return [{"type": "import-of", "target": cast(str, details["target"])}]
        # A Cython `from M import n`: the compiler node names M; `entry` names n.
        node = cast(dict[str, Any], details["compiler_node"])
        module = cast(str, cast(dict[str, Any], cast(dict[str, Any], node["module"])["module_name"])["value"])
        entry = cast(list[str], details["entry"])
        return [{"type": "import-of", "target": f"{module}:{entry[0]}" if entry else module}]
    if kind == "value-binding":
        return [{"type": "value-of", "target": cast(str, details["expression"])}]
    if kind == "attribute-attachment":
        return [{"type": "attached-value", "target": cast(str, details["expression"])}]
    return []


def join_observer(rows: dict[str, Row], bindings: list[dict[str, Any]], commit: str) -> int:
    """Attach every observer binding to its row by `<module>:<qualified name>`; return new rows."""
    grouped: dict[str, list[dict[str, Any]]] = {}
    for binding in bindings:
        grouped.setdefault(f"{binding['module']}:{binding['qualified_binding']}", []).append(binding)
    added = 0
    for key, group in grouped.items():
        row = rows.get(key)
        if row is None:
            module, _, qualname = key.partition(":")
            row = Row(
                id=key, module=module, qualname=qualname, kind=cast(str, group[0]["kind"]),
                public=not any(part.startswith("_") for part in qualname.split(".")), sources=[],
            )
            rows[key] = row
            added += 1
        row["sources"].append("source-observer")
        ordered = sorted(group, key=lambda b: (b["source_path"], b["line"], b["column"], b["kind"], b["overload"]))
        row["bindings"] = [
            {"observer_id": b["id"], **{field: b.get(field) for field in BINDING_FIELDS}} for b in ordered
        ]
    for row in rows.values():
        group = row.get("bindings", [])
        relations = [{"type": "inherits", "target": base} for base in row.get("bases", [])]
        for binding in group:
            relations.extend(relations_of(binding))
        unique_relations = {json.dumps(r, sort_keys=True): r for r in relations}
        row["relations"] = [unique_relations[k] for k in sorted(unique_relations)]
        row["paths"] = sorted({cast(str, b["source_path"]) for b in group})
        row["receivers"] = sorted({cast(str, b["receiver"]) for b in group if b["receiver"]})
        row["dispatch_owners"] = sorted({cast(str, b["dispatch_owner"]) for b in group})
        row["exclusions"] = sorted({cast(str, b["exclusion"]) for b in group if b["exclusion"]})
        if any(b["status"] == "source-observed" for b in group):
            row["status"] = "source-observed"
            row["diagnostics"] = []
        elif group:
            row["status"] = "excluded"
            row["diagnostics"] = []
        else:
            row["status"] = "unknown"
            row["diagnostics"] = [f"no source binding in the Sage source at {commit[:12]}"]
        row["runtime"] = RUNTIME_PENDING
    return added


def seal(row: Row) -> None:
    """Set `content_sha256`, the hash of the row's canonical JSON without that field."""
    body = {key: value for key, value in row.items() if key != "content_sha256"}
    row["content_sha256"] = hashlib.sha256(
        json.dumps(body, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()


# --- consolidation --------------------------------------------------------------------------


def consolidate(args: argparse.Namespace) -> None:
    out: Path = args.output
    out.mkdir(parents=True, exist_ok=True)

    summary, rows = read_index(args.lsp_index)
    source_root = cast(Path, args.sage_source)
    source_commit = git_head(source_root)
    if source_commit != summary["revision"]["commit"]:
        raise SystemExit(
            f"--sage-source is at {source_commit}; the lean-sage-port index is of {summary['revision']['commit']}"
        )
    manifest, bindings, constructions = read_source_observer(source_root / "src")

    stubs = read_stubs(args.stubs / "sage-stubs")
    stub_only = 0
    for key, stub in stubs.items():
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

    census = cast(dict[str, Any], json.loads(args.census.read_text()))
    census_matched = 0
    for category in cast(list[dict[str, Any]], census["categories"]):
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
    for item in read_checklist(args.checklist):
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
    ordered = [rows[key] for key in sorted(rows)]
    for row in ordered:
        seal(row)
    with gzip.GzipFile(out / "inventory.jsonl.gz", "wb", mtime=0) as handle:
        for row in ordered:
            handle.write((json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n").encode())

    (out / "categories-10.9.json").write_text(
        json.dumps(
            {key: census[key] for key in ("metadata", "functorial_constructions", "axioms", "aliases")},
            indent=1, sort_keys=True, ensure_ascii=False,
        ) + "\n"
    )
    with gzip.GzipFile(out / "files.jsonl.gz", "wb", mtime=0) as handle:
        for entry in sorted(manifest, key=lambda e: cast(str, e["path"])):
            handle.write((json.dumps(entry, sort_keys=True, ensure_ascii=False) + "\n").encode())
    (out / "constructions.json").write_text(
        json.dumps(constructions, indent=1, sort_keys=True, ensure_ascii=False) + "\n"
    )
    (out / "checklist-unmatched.json").write_text(
        json.dumps(checklist_unmatched, indent=1, sort_keys=True) + "\n"
    )

    by_sources = Counter("+".join(row["sources"]) for row in ordered)
    sources = {
        "lean-sage-port": {
            "repository": "dzackgarza/lean-sage-port",
            "revision": git_head(args.lsp_repo),
            "tool": "tools/inventory `sage-inventory index`",
            "sage_version": summary["revision"]["version"],
            "sage_commit": summary["revision"]["commit"],
            "scope": "classes, module-level functions and methods of src/sage .py/.pyx (ast, Cython parser)",
            "rows": summary["entities"],
        },
        "sage-stubs": {
            "repository": "dzackgarza/sage-stubs",
            "revision": git_head(args.stubs),
            "sage_version": args.stubs_sage_version,
            "scope": "sage-stubs/**/*.pyi classes, functions and methods with signatures",
            "rows": len(stubs),
            "rows_not_in_lean_sage_port": stub_only,
        },
        "research-categories-10.9": {
            "repository": "dzackgarza/research",
            "revision": git_head(args.census.parent),
            "path": "writing/data/sage-source-audit-10.9/sagemath-10.9-category-inventory.json",
            "sha256": sha256(args.census),
            "sage_version": census["metadata"]["sage_version"],
            "sage_commit": census["metadata"]["sage_commit"],
            "scope": census["metadata"]["scope"],
            "categories": len(census["categories"]),
            "categories_matched_to_rows": census_matched,
            "functorial_constructions": len(census["functorial_constructions"]),
            "axioms": len(census["axioms"]),
            "aliases": len(census["aliases"]),
        },
        "source-observer": {
            "repository": "dzackgarza/cas-dsl",
            "tool": "scripts/sage_functionality_inventory.py `source_observations` (vendored from research PR 278 at 6d3c445)",
            "tool_sha256": sha256(SCRIPTS / "sage_functionality_inventory.py"),
            "sage_version": summary["revision"]["version"],
            "sage_commit": source_commit,
            "scope": "every .py/.pyx/.pxd/.pxi file of src/sage: manifest, exclusions, diagnostics and bindings",
            "files": dict(sorted(Counter(cast(str, e["status"]) for e in manifest).items())),
            "bindings": len(bindings),
            "rows_not_in_other_sources": observer_only,
            "construction_class_candidates": len(constructions["source_class_candidates"]),
        },
        "research-lattice-checklist": {
            "repository": "dzackgarza/research",
            "revision": git_head(args.checklist.parent),
            "path": "references/lattice-engines/method-inventories/sage_methods_checklist.md",
            "sha256": sha256(args.checklist),
            "sage_version": None,
            "scope": "hand-curated lattice and quadratic-form methods from the Sage documentation",
            "items_unmatched": len(checklist_unmatched),
        },
    }
    totals = {
        "schema": SCHEMA,
        "rows": len(ordered),
        "public_rows": sum(row["public"] for row in ordered),
        "kinds": dict(sorted(Counter(row["kind"] for row in ordered).items())),
        "rows_by_sources": dict(sorted(by_sources.items())),
        "modules": len({row["module"] for row in ordered}),
        "rows_by_status": dict(sorted(Counter(row.get("status", "unknown") for row in ordered).items())),
        "files_unknown": sum(e["status"] == "unknown" for e in manifest),
        "runtime": RUNTIME_PENDING,
        "complete": False,
        "completeness_blocked_by": [
            "source files whose parse status is unknown (files.jsonl.gz)",
            "runtime reconciliation against the registered engine has not run",
        ],
        "classification": "none: the inventory asserts no category correspondence or classification",
    }
    (out / "sources.json").write_text(
        json.dumps({"schema": SCHEMA, "sources": sources, "totals": totals}, indent=1, sort_keys=True) + "\n"
    )
    print(json.dumps(totals, indent=1, sort_keys=True))


def read_inventory(path: Path) -> dict[str, dict[str, Any]]:
    with gzip.open(path, "rt") as handle:
        rows = [cast(dict[str, Any], json.loads(line)) for line in handle]
    return {cast(str, row["id"]): row for row in rows}


DIFF_FIELDS = ("kind", "bases", "stub_signatures", "signatures", "dispatch_owners", "receivers", "status")


def comparable(row: dict[str, Any], field: str) -> Any:
    """A row field for the diff; `signatures` are the distinct signatures of the row's bindings."""
    if field != "signatures":
        return row.get(field)
    found = {
        json.dumps(binding["signature"], sort_keys=True)
        for binding in cast(list[dict[str, Any]], row.get("bindings", []))
        if binding.get("signature")
    }
    return sorted(found)


def diff_rows(old: dict[str, dict[str, Any]], new: dict[str, dict[str, Any]]) -> dict[str, Any]:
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


def diff(args: argparse.Namespace) -> None:
    """Report the difference between two snapshots."""
    print(json.dumps(diff_rows(read_inventory(args.old), read_inventory(args.new)), indent=1, sort_keys=True))


# --- fixtures over the committed snapshot -----------------------------------------------------

# Regression anchors of the historical 10.9 census: functorial constructions, their declaration
# rows (specialized implementations and interface declarations), the rows attached in a class body
# (nested category classes and category methods) and the categories that declare them.
OVERLOAD_FIXTURE = "sage.arith.misc:CRT_list"
CENSUS_ANCHORS = {"constructions": 17, "rows": 193, "attachments": 148, "categories": 74}


def census_counts(census: dict[str, Any]) -> dict[str, int]:
    def split(text: str | None) -> list[str]:
        return [part.strip() for part in (text or "").split(";") if part.strip()]

    constructions = cast(list[dict[str, Any]], census["functorial_constructions"])
    declarations = [
        entry for construction in constructions
        for field in ("specialized_implementation_declarations", "interface_declarations")
        for entry in split(cast(str | None, construction.get(field)))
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


def check(args: argparse.Namespace) -> None:
    """The fixtures of #20 against the committed snapshot; exit 1 on the first failed set."""
    data = cast(Path, args.data)
    rows = read_inventory(data / "inventory.jsonl.gz")
    failures: list[str] = []

    def row(key: str) -> dict[str, Any]:
        found = rows.get(key)
        require(found is not None, f"missing row {key}", failures)
        return found or {}

    def binding_kinds(key: str) -> set[str]:
        return {cast(str, b["kind"]) for b in cast(list[dict[str, Any]], row(key).get("bindings", []))}

    def relation(key: str, kind: str, target: str) -> bool:
        return {"type": kind, "target": target} in cast(list[dict[str, str]], row(key).get("relations", []))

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
    overloaded = rows.get(cast(str, args.overload_fixture), {})
    require(max((cast(int, b["overload"]) for b in overloaded.get("bindings", [])), default=0) >= 1,
            f"{args.overload_fixture} does not keep its repeated definitions", failures)
    # Every row is sealed by its content hash.
    require(all("content_sha256" in r for r in rows.values()), "a row has no content_sha256", failures)

    # Functorial constructions: the candidates of the current source, the 10.9 anchors, the spellings.
    constructions = cast(dict[str, Any], json.loads((data / "constructions.json").read_text()))
    candidates = set(cast(list[str], constructions["source_class_candidates"]))
    candidate_rows = {
        key for key, found in rows.items()
        if any(b["observer_id"] in candidates for b in cast(list[dict[str, Any]], found.get("bindings", [])))
    }
    census = cast(dict[str, Any], json.loads((data / "categories-10.9.json").read_text()))
    census_classes = {
        "sage.categories." + cast(str, c["category_implementation_class"]).replace(".", ":", 1)
        for c in cast(list[dict[str, Any]], census["functorial_constructions"])
    }
    require(census_classes <= candidate_rows,
            f"construction classes not enumerated: {sorted(census_classes - candidate_rows)}", failures)
    require(census_counts(census) == CENSUS_ANCHORS,
            f"10.9 census anchors {census_counts(census)} != {CENSUS_ANCHORS}", failures)
    observer = observer_module()
    spellings = [
        {"id": f"fixture-{n}", "kind": "constructor", "qualified_binding": f"C{n}", "signature": None,
         "doc": f"A {text} of something."}
        for n, text in enumerate(("functorial construction", "functorial_construction"))
    ]
    found = cast(dict[str, Any], observer.constructions(spellings, {"constructions": RUNTIME_PENDING}))
    require(sorted(found["source_class_candidates"]) == ["fixture-0", "fixture-1"]
            and all(a["normalized"] == "functorial_construction" for a in found["source_attachments"]),
            "a spelling of 'functorial construction' empties the construction candidates", failures)

    # A version change: added, removed, signature-changed and owner-changed rows.
    base = {"id": "m:f", "kind": "function", "bindings": [{"signature": {"arguments": "x"}}], "dispatch_owners": ["m"]}
    old = {"m:f": base, "m:gone": {"id": "m:gone", "kind": "function"},
           "m:g": {**base, "id": "m:g"}}
    new = {"m:f": {**base, "bindings": [{"signature": {"arguments": "x, y"}}]},
           "m:new": {"id": "m:new", "kind": "function"},
           "m:g": {**base, "id": "m:g", "dispatch_owners": ["m.C"]}}
    change = diff_rows(old, new)
    require(change["added"] == ["m:new"] and change["removed"] == ["m:gone"]
            and set(change["changed"]) == {"m:f", "m:g"}
            and "signatures" in change["changed"]["m:f"] and "dispatch_owners" in change["changed"]["m:g"],
            "the version-change fixture is not reported", failures)

    # No completeness claim while files or bindings are unreconciled; no classification.
    totals = cast(dict[str, Any], json.loads((data / "sources.json").read_text()))["totals"]
    require(totals["complete"] is False and totals["files_unknown"] > 0 and totals["runtime"] == RUNTIME_PENDING,
            "the snapshot claims completeness with unreconciled files or bindings", failures)
    forbidden = {"category_correspondence", "classification", "route", "semantic_id"}
    require(not any(forbidden & r.keys() for r in rows.values()), "a row asserts a classification", failures)

    if failures:
        print("\n".join(failures))
        raise SystemExit(1)
    print(f"sage inventory fixtures: ok ({len(rows)} rows)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("build", help="consolidate the sources into the snapshot")
    build.add_argument("--lsp-index", type=Path, required=True, help="output directory of `sage-inventory index`")
    build.add_argument("--lsp-repo", type=Path, required=True, help="lean-sage-port checkout that produced it")
    build.add_argument("--sage-source", type=Path, required=True, help="the Sage checkout that the index scanned")
    build.add_argument("--stubs", type=Path, required=True, help="sage-stubs checkout")
    build.add_argument("--stubs-sage-version", required=True, help="Sage version the stubs cover")
    build.add_argument("--census", type=Path, required=True, help="sagemath-10.9-category-inventory.json")
    build.add_argument("--checklist", type=Path, required=True, help="sage_methods_checklist.md")
    build.add_argument("--output", type=Path, default=Path("data/sage-functionality"))
    build.set_defaults(run=consolidate)
    compare = commands.add_parser("diff", help="added, removed and changed rows between two snapshots")
    compare.add_argument("old", type=Path)
    compare.add_argument("new", type=Path)
    compare.set_defaults(run=diff)
    fixtures = commands.add_parser("check", help="the #20 fixtures against the committed snapshot")
    fixtures.add_argument("--data", type=Path, default=Path("data/sage-functionality"))
    fixtures.add_argument("--overload-fixture", default=OVERLOAD_FIXTURE)
    fixtures.set_defaults(run=check)
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
