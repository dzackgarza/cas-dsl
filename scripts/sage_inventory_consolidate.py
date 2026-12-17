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
  method coverage.

Each input keeps its own Sage version as provenance. A difference between
versions is a reconciliation item for the later check against the running
engine (`scripts/sage_functionality_inventory.py`), not a reason to drop a
source. This script interprets nothing mathematically; it only joins rows by
`<module>:<qualified name>` and records which sources assert each row.

Standard library only. Output is deterministic for fixed inputs.
"""

from __future__ import annotations

import argparse
import ast
import gzip
import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

SCHEMA = 1


def git_head(path: Path) -> str:
    return subprocess.run(
        ["git", "-C", str(path), "rev-parse", "HEAD"], check=True, capture_output=True, text=True
    ).stdout.strip()


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# --- lean-sage-port index -------------------------------------------------------------------


def read_index(index: Path) -> tuple[dict, dict[str, dict]]:
    summary = json.loads((index / "summary.json").read_text())
    rows: dict[str, dict] = {}
    with gzip.open(index / "entities.jsonl.gz", "rt") as handle:
        for line in handle:
            entity = json.loads(line)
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


def stub_module(path: Path, root: Path) -> str:
    parts = list(path.relative_to(root).with_suffix("").parts)
    if parts[-1] == "__init__":
        parts = parts[:-1]
    return ".".join(["sage", *parts])


def signature(node: ast.FunctionDef | ast.AsyncFunctionDef) -> str:
    returns = f" -> {ast.unparse(node.returns)}" if node.returns is not None else ""
    return f"({ast.unparse(node.args)}){returns}"


def read_stubs(root: Path) -> dict[str, dict]:
    """`<module>:<qualname>` -> kind and signatures, from every `.pyi` under `root`."""
    found: dict[str, dict] = {}

    def visit(body: list[ast.stmt], module: str, prefix: str) -> None:
        for node in body:
            if isinstance(node, ast.ClassDef):
                qualname = f"{prefix}{node.name}"
                found.setdefault(f"{module}:{qualname}", {"kind": "class", "signatures": []})
                visit(node.body, module, f"{qualname}.")
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                qualname = f"{prefix}{node.name}"
                record = found.setdefault(
                    f"{module}:{qualname}",
                    {"kind": "method" if prefix else "function", "signatures": []},
                )
                text = signature(node)
                if text not in record["signatures"]:
                    record["signatures"].append(text)

    for path in sorted(root.rglob("*.pyi")):
        visit(ast.parse(path.read_text()).body, stub_module(path, root), "")
    return found


# --- research sage.categories census --------------------------------------------------------


def census_id(category: dict) -> str:
    """`additive_groups.AdditiveGroups` -> `sage.categories.additive_groups:AdditiveGroups`."""
    module = category["module"].replace("/", ".")
    qualname = category["category_id"][len(module) + 1 :]
    return f"sage.categories.{module}:{qualname}"


# --- research lattice checklist -------------------------------------------------------------

MODULE_HEADING = re.compile(r"^## Module: (sage\.[\w.]+)(?: \(([A-Z]\w*)\))?")
ITEM = re.compile(r"^- \[([ x])\] `([A-Za-z_]\w*)")


def read_checklist(path: Path) -> list[dict]:
    items: list[dict] = []
    module = owner = None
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


# --- consolidation --------------------------------------------------------------------------


def consolidate(args: argparse.Namespace) -> None:
    out: Path = args.output
    out.mkdir(parents=True, exist_ok=True)

    summary, rows = read_index(args.lsp_index)

    stubs = read_stubs(args.stubs / "sage-stubs")
    stub_only = 0
    for key, stub in stubs.items():
        row = rows.get(key)
        if row is None:
            module, _, qualname = key.partition(":")
            rows[key] = row = {
                "id": key,
                "module": module,
                "qualname": qualname,
                "kind": stub["kind"],
                "public": not any(part.startswith("_") for part in qualname.split(".")),
                "sources": [],
            }
            stub_only += 1
        row["sources"].append("sage-stubs")
        row["stub_signatures"] = stub["signatures"]

    census = json.loads(args.census.read_text())
    census_matched = 0
    for category in census["categories"]:
        key = census_id(category)
        row = rows.get(key)
        if row is None:
            module, _, qualname = key.partition(":")
            rows[key] = row = {
                "id": key, "module": module, "qualname": qualname, "kind": "class",
                "public": not qualname.startswith("_"), "sources": [],
            }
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

    checklist_unmatched = []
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

    ordered = [rows[key] for key in sorted(rows)]
    with gzip.GzipFile(out / "inventory.jsonl.gz", "wb", mtime=0) as handle:
        for row in ordered:
            handle.write((json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n").encode())

    (out / "categories-10.9.json").write_text(
        json.dumps(
            {key: census[key] for key in ("metadata", "functorial_constructions", "axioms", "aliases")},
            indent=1, sort_keys=True, ensure_ascii=False,
        ) + "\n"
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
    }
    (out / "sources.json").write_text(
        json.dumps({"schema": SCHEMA, "sources": sources, "totals": totals}, indent=1, sort_keys=True) + "\n"
    )
    print(json.dumps(totals, indent=1, sort_keys=True))


def read_inventory(path: Path) -> dict[str, dict]:
    with gzip.open(path, "rt") as handle:
        return {row["id"]: row for row in map(json.loads, handle)}


def diff(args: argparse.Namespace) -> None:
    """Report rows added, removed, or changed in kind, bases or signatures between two snapshots."""
    old, new = read_inventory(args.old), read_inventory(args.new)
    fields = ("kind", "bases", "stub_signatures")
    changed = {
        key: {field: [old[key].get(field), new[key].get(field)] for field in fields
              if old[key].get(field) != new[key].get(field)}
        for key in sorted(old.keys() & new.keys())
    }
    print(json.dumps({
        "added": sorted(new.keys() - old.keys()),
        "removed": sorted(old.keys() - new.keys()),
        "changed": {key: value for key, value in changed.items() if value},
    }, indent=1, sort_keys=True))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("build", help="consolidate the sources into the snapshot")
    build.add_argument("--lsp-index", type=Path, required=True, help="output directory of `sage-inventory index`")
    build.add_argument("--lsp-repo", type=Path, required=True, help="lean-sage-port checkout that produced it")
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
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
