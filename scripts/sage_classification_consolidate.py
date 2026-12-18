#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.12"
# dependencies = [
#   "cyclopts>=3,<4",
#   "cython==3.3.1",
# ]
# ///
"""Classify the T190 Sage inventory by the existing many-to-many correspondence.

The correspondence already exists in dzackgarza/lean-sage-port: its capability
records (`inventory/capabilities/*.toml`) state each operation at its natural
generality with hypotheses, contract and lean-categories catalogue ids, and
select the Sage entities that realize it; its category and operation records
(`inventory/categories/sage-categories.toml`) state every class and every
`ParentMethods`/`ElementMethods`/`MorphismMethods`/`SubcategoryMethods` method of
`sage.categories` against the catalogue; its exclusions give the non-mathematical
entities with their reasons; and its per-entity ledger
(`inventory/reconnaissance-entities.jsonl.gz`) records which records select each
entity and whether a source-reconciled batch has read its module.

This adapter joins those records to every row of the committed T190 snapshot
(`data/sage-functionality/inventory.jsonl.gz`) by `<module>:<qualified name>`.
It adds no record of its own and matches no names: a row that the ledger does
not hold is decided by the snapshot's own relations (an import, alias, lazy
import, re-export, inherited or category-provided member follows its target),
by the snapshot's exclusions, or is recorded as the exact missing input with
its owner. Every gap (a capability or category record without a catalogue
declaration, an unread module, an entity no record selects) is listed with the
owner that receives it.
"""

from __future__ import annotations

import builtins
import gzip
import hashlib
import importlib.util
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Annotated, Any, cast

import tomllib
from cyclopts import App, Parameter

SCRIPTS = Path(__file__).resolve().parent
DATA = Path("data/sage-functionality")
SCHEMA = 1
RECON_OWNER = "dzackgarza/lean-sage-port#1"
CATALOGUE_OWNER = "dzackgarza/lean-categories"

_spec = importlib.util.spec_from_file_location("sage_inventory_consolidate", SCRIPTS / "sage_inventory_consolidate.py")
assert _spec is not None and _spec.loader is not None
inventory = importlib.util.module_from_spec(_spec)
sys.modules["sage_inventory_consolidate"] = inventory
_spec.loader.exec_module(inventory)

type Record = dict[str, Any]

FOLLOW_LINKS = ("inherited-from", "reexport-of", "lazy-import-of", "import-of", "alias-of", "attached-value", "value-of")
CATALOGUE_RELATIONS = {"same", "sage-narrower", "sage-wider", "specialization-of", "generalization-of"}
IDENTIFIER = re.compile(r"^[A-Za-z_][\w.]*$")
LAZY = re.compile(r"""^(?:LazyImport|lazy_import)\(\s*['"]([\w.]+)['"]\s*,\s*['"](\w+)['"]""")
REGISTRATION = re.compile(r"^(?:[\w.]+\.)?register\(")
_PACKAGES: dict[int, set[str]] = {}


FILE_MODULES: dict[str, str | None] = {}
"""Every module of the Sage source tree (from `files.jsonl.gz`) with its file exclusion, and every package."""
PACKAGES: set[str] = set()
INVENTORY_OWNER = "dzackgarza/cas-dsl#20"


MODULE_FILES: dict[str, list[tuple[str, str]]] = {}
"""Every module of the Sage source tree with its files (path, sha256) in the snapshot."""
SAGE_SOURCE: list[Path] = []
"""The Sage `src` directory read for source decisions, when the build was given one."""


def load_modules(data: Path) -> None:
    for record in inventory.read_files(data / "files.jsonl.gz"):
        path = record["path"]
        stem = re.sub(r"\.(py|pyx|pxd|pxi|py\.in)$", "", path).replace("/", ".")
        MODULE_FILES.setdefault(stem.removesuffix(".__init__"), []).append((path, record["sha256"]))
        if stem.endswith(".__init__"):
            stem = stem.removesuffix(".__init__")
            PACKAGES.add(stem)
        FILE_MODULES.setdefault(stem, record.get("exclusion"))
    for module in list(FILE_MODULES):
        parts = module.split(".")
        PACKAGES.update(".".join(parts[:i]) for i in range(1, len(parts)))


def sage_modules(rows: dict[str, Record]) -> set[str]:
    """Every module of the source tree, every module that has rows, and every package."""
    key = id(rows)
    if key not in _PACKAGES:
        _PACKAGES[key] = set(FILE_MODULES) | PACKAGES | inventory.modules_of(rows)
    return _PACKAGES[key]


def absolute(module: str, target_module: str) -> str:
    """`target_module` made absolute; a relative import in a package's `__init__` is relative to that package."""
    if target_module.startswith(".") and module in PACKAGES:
        return inventory.absolute(module + "._", target_module)
    return inventory.absolute(module, target_module)


def split_target(rows: dict[str, Record], module: str, target: str) -> tuple[str, str]:
    """`(module, name)` of an import target: `M:n`, or a dotted `M.n` whose head is a module."""
    if ":" in target:
        head, _, name = target.partition(":")
        return absolute(module, head), name
    head, _, name = target.rpartition(".")
    if head and absolute(module, head) in sage_modules(rows):
        return absolute(module, head), name
    return absolute(module, target), ""


def bound_module(rows: dict[str, Record], module: str, target: str) -> str | None:
    """The module that an import binding binds as a namespace (`import M`, `from P import m` for a module m)."""
    target_module, colon, name = target.partition(":")
    target_module = absolute(module, target_module)
    if not colon:
        return target_module
    candidate = f"{target_module}.{name}"
    return candidate if candidate in sage_modules(rows) else None


def git_head(path: Path) -> str:
    return subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], check=True, capture_output=True,
                          text=True).stdout.strip()


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[Record]:
    with gzip.open(path, "rt") as handle:
        return [cast(Record, json.loads(line)) for line in handle]


def write_jsonl(path: Path, records: list[Record]) -> None:
    with gzip.GzipFile(path, "wb", mtime=0) as handle:
        for record in records:
            _ = handle.write((json.dumps(record, sort_keys=True, ensure_ascii=False) + "\n").encode())


def write_json(path: Path, value: object) -> None:
    _ = path.write_text(json.dumps(value, indent=1, sort_keys=True, ensure_ascii=False) + "\n")


class Correspondence:
    """The lean-sage-port records, indexed by Sage entity."""

    def __init__(self, repo: Path) -> None:
        root = repo / "inventory"
        self.revision = git_head(repo)
        self.ledger = {text["id"]: text for text in read_jsonl(root / "reconnaissance-entities.jsonl.gz")}
        self.capabilities: dict[str, Record] = {}
        self.exclusions: dict[str, Record] = {}
        for path in sorted((root / "capabilities").glob("*.toml")):
            document = tomllib.loads(path.read_text())
            for record in document.get("capability", []):
                self.capabilities[record["id"]] = {**record, "file": path.name}
            for record in document.get("exclusion", []):
                self.exclusions[record["id"]] = {**record, "file": path.name}
        self.excluded_by: dict[str, list[str]] = {}
        for record in self.exclusions.values():
            for selector in record.get("sage", []):
                self.excluded_by.setdefault(selector, []).append(record["id"])
        categories = tomllib.loads((root / "categories" / "sage-categories.toml").read_text())
        self.category = {r["sage"]: r for r in categories["category"]}
        self.operation = {r["sage"]: r for r in categories["operation"]}
        reuse = tomllib.loads((root / "reuse" / "lean-categories.toml").read_text())
        self.catalogue_sources = {s["name"]: s["revision"] for s in reuse["source"]}
        self.catalogue_ids = {c["id"].removeprefix("catalogue.") for c in reuse["component"]}


def category_disposition(record: Record, kind: str) -> Record:
    relation = record["relation"]
    found: Record = {
        "disposition": kind, "relation": relation, "catalogue": [record["catalogue"]] if record["catalogue"] else [],
        "statement": record.get("statement") or record.get("mathematics"), "evidence": record["evidence"],
        "source_reconciled": True,
    }
    if relation == "not-a-category":
        found["disposition"] = "exclusion"
        found["reason"] = "not-a-category"
        found["by"] = "lean-sage-port categories"
    elif relation == "absent":
        found["gaps"] = [{"owner": CATALOGUE_OWNER, "input": "catalogue declaration for this "
                          + ("category" if kind == "category" else "operation")}]
    return found


def ledger_disposition(entity: Record, corr: Correspondence, row_id: str) -> Record:
    state = entity["state"]
    if state == "category-record":
        if row_id in corr.category:
            return category_disposition(corr.category[row_id], "category")
        return category_disposition(corr.operation[row_id], "category-operation")
    if state == "excluded":
        ids = corr.excluded_by.get(row_id, [])
        return {"disposition": "exclusion", "by": "lean-sage-port", "exclusions": ids,
                "reason": min({corr.exclusions[i]["reason"] for i in ids}) if ids else "excluded"}
    if state == "unaccounted":
        return {"disposition": "missing-input", "gaps": [
            {"owner": RECON_OWNER, "input": "a capability record or exclusion that selects this entity"}]}
    records = entity.get("records", [])
    catalogue = sorted({c for r in records if r in corr.capabilities for c in corr.capabilities[r].get("catalogue", [])})
    gaps = [{"owner": CATALOGUE_OWNER, "input": f"catalogue declaration for capability {r}"}
            for r in records if r in corr.capabilities and not corr.capabilities[r].get("catalogue")]
    if state == "scoped":
        gaps.insert(0, {"owner": RECON_OWNER, "input": f"source-reconciled batch for module {row_id.split(':')[0]}"})
    found: Record = {"disposition": "operation", "records": records, "catalogue": catalogue,
                     "source_reconciled": state == "reconciled"}
    if gaps:
        found["gaps"] = gaps
    return found


def follow_target(rows: dict[str, Record], row_id: str, link: str, target: str) -> str | None:
    """The row that a relation of `row_id` names, resolved in the row's own module and class scope."""
    module, _, qualname = row_id.partition(":")
    if link == "value-of":
        callee = target.split("(", 1)[0].strip()
        if not IDENTIFIER.match(callee) or callee == target.strip() and not IDENTIFIER.match(target.strip()):
            return None
        target = callee
    lazy = LAZY.match(target)
    if lazy is not None:
        target = f"{lazy.group(1)}:{lazy.group(2)}"
    if ":" in target or "." in target and split_target(rows, module, target)[1]:
        target_module, name = split_target(rows, module, target)
        found = f"{target_module}:{name}"
        if found in rows and found != row_id:
            return found
        found = inventory.reexport(rows, target_module, name, set()) if name != "*" else None
        if found is not None or ":" in target:
            return found
    if not IDENTIFIER.match(target):
        return None
    owner = qualname.rpartition(".")[0]
    scopes = [f"{module}:{owner}.{target}"] if owner else []
    scopes.append(f"{module}:{target}")
    for candidate in scopes:
        if candidate in rows and candidate != row_id:
            return candidate
    head, dot, rest = target.partition(".")
    if not dot:
        found = inventory.reexport(rows, module, target, set())
        return found if found != row_id else None
    if dot:
        holder = chase_imports(rows, inventory.resolve_class(rows, module, head) or instance_class(rows, module, head))
        if holder is not None:
            for owner_class in inventory.class_lineage(rows, holder)[0]:
                if f"{owner_class}.{rest}" in rows and f"{owner_class}.{rest}" != row_id:
                    return f"{owner_class}.{rest}"
        module_name = inventory.module_target(rows, module, f"{module}:{head}") if f"{module}:{head}" in rows else None
        for relation in rows.get(f"{module}:{head}", {}).get("relations", []):
            if relation["type"] in {"import-of", "lazy-import-of", "cimport-of"}:
                module_name = inventory.module_target(rows, module, relation["target"])
                if module_name is not None and f"{module_name}:{rest}" in rows:
                    return f"{module_name}:{rest}"
    return None


def chase_imports(rows: dict[str, Record], row_id: str | None) -> str | None:
    """The definition that an import row binds, following import links; the row itself when it binds none."""
    seen: set[str] = set()
    while row_id is not None and row_id not in seen:
        seen.add(row_id)
        relations = [r for r in (rows.get(row_id) or {}).get("relations") or []
                     if r["type"] in {"import-of", "lazy-import-of", "cimport-of"}]
        if not relations:
            return row_id
        found = follow_target(rows, row_id, relations[0]["type"], relations[0]["target"])
        if found is None:
            return row_id
        row_id = found
    return row_id


def module_source(module: str) -> str | None:
    """The source text of `module` at the snapshot (its files' sha256 checked), or None without a source tree."""
    if not SAGE_SOURCE or module not in MODULE_FILES:
        return None
    texts = []
    for path, digest in sorted(MODULE_FILES[module]):
        data = (SAGE_SOURCE[0] / path).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise SystemExit(f"{path} differs from the snapshot; give the Sage source at the snapshot's revision")
        texts.append(data.decode())
    return "\n".join(texts)


def source_decision(module: str, target: str) -> Record | None:
    """What the target module's own source makes of a name the snapshot has no row for."""
    target_module, _, name = target.partition(":")
    if not name or name == "*" or target_module.split(".")[0] != "sage" or not IDENTIFIER.match(name):
        return None
    text = module_source(target_module)
    if text is None:
        return None
    word = re.escape(name)
    if re.search(rf"^[ \t]+global\b[^\n]*\b{word}\b", text, re.MULTILINE):
        late = re.search(rf"^[ \t]+from[ \t]+([\w.]+)[ \t]+import[ \t][^\n]*\b{word}\b", text, re.MULTILINE)
        if late is not None:
            return {"disposition": "follows", "via": "global-import-of", "targets": [f"{absolute(target_module, late.group(1))}:{name}"]}
        return {"disposition": "exclusion", "by": "source", "reason": "data", "targets": [target],
                "evidence": f"a module global of {target_module} that its functions assign"}
    defined = re.search(rf"^[ \t]*(?:(?:cp?def|async[ \t]+def|def|class|cdef[ \t]+class)[ \t]+(?:[\w.]+[ \t]+)*{word}\b"
                        rf"|{word}[ \t]*(?:[:=]|,[^\n]*=)|[^\n]*=[ \t]*{word}[ \t]*=)"
                        rf"|^(?:from|import|cimport)[^\n]*\b{word}\b|lazy_import\([^)]*\b{word}\b", text, re.MULTILINE)
    if defined is not None:
        return None
    stars = [m.group(1) for m in re.finditer(r"^from[ \t]+([\w.]+)[ \t]+c?import[ \t]+\*", text, re.MULTILINE)]
    outside = [m for m in stars if m.split(".")[0] not in {"sage", ""} and not m.startswith(".")]
    if stars and stars == outside:
        return {"disposition": "exclusion", "by": "source", "reason": "external-interface",
                "targets": [f"{m}.{name}" for m in outside], "evidence": f"{target_module} star-imports {', '.join(outside)}"}
    if not stars:
        return {"disposition": "exclusion", "by": "source", "reason": "dangling-import", "targets": [target],
                "evidence": f"{target_module} defines and imports no {name}"}
    return None


def instance_class(rows: dict[str, Record], module: str, name: str) -> str | None:
    """The class of a module-level instance `name = C(...)`, resolved in `module`."""
    row = rows.get(f"{module}:{name}") or {}
    for relation in row.get("relations") or []:
        if relation["type"] == "value-of":
            callee = relation["target"].split("(", 1)[0].strip()
            if IDENTIFIER.match(callee):
                return inventory.resolve_class(rows, module, callee)
    return None


def external_attribute(rows: dict[str, Record], module: str, target: str) -> str | None:
    """`M.n` for a dotted name whose head is a module-level import of a non-Sage module `M`."""
    head, dot, rest = target.partition(".")
    if not dot:
        return None
    for relation in (rows.get(f"{module}:{head}") or {}).get("relations") or []:
        if relation["type"] in {"import-of", "lazy-import-of", "cimport-of"}:
            named = relation["target"]
            if named.split(":")[0].split(".")[0] not in {"sage", ""}:
                return f"{named.replace(':', '.')}.{rest}"
    return None


def python_inherited(rows: dict[str, Record], module: str, target: str) -> str | None:
    """`C.n` for a dotted name whose class has no Sage definition of `n` and inherits it from Python."""
    head, dot, rest = target.partition(".")
    holder = inventory.resolve_class(rows, module, head) if dot else None
    if holder is None:
        return None
    _, external, _ = inventory.class_lineage(rows, holder)
    owner = next((cls for cls in external if hasattr(cls, rest)), None)
    return f"{owner.__module__}.{owner.__qualname__}.{rest}" if owner is not None else None


def snapshot_disposition(row: Record, rows: dict[str, Record]) -> Record:
    """A row that the ledger does not hold, decided by the snapshot's own relations and exclusions."""
    status = row.get("status")
    relations = row.get("relations") or []
    kinds = {b["kind"] for b in row.get("bindings") or []}
    if status == "category-provided":
        targets = sorted(r["target"] for r in relations if r["type"] == "category-candidate")
        return {"disposition": "follows", "via": "category-candidate", "targets": targets}
    for link in FOLLOW_LINKS:
        for relation in relations:
            if relation["type"] != link:
                continue
            found = follow_target(rows, row["id"], link, relation["target"])
            if found is not None:
                return {"disposition": "follows", "via": link, "targets": [found]}
    if status == "excluded":
        return {"disposition": "exclusion", "by": "inventory", "reason": ",".join(row.get("exclusions") or ["excluded"])}
    if status == "absent":
        return {"disposition": "exclusion", "by": "inventory", "reason": "absent-from-source"}
    if status == "inherited":
        target = next(r["target"] for r in relations if r["type"] == "inherited-from")
        return {"disposition": "exclusion", "by": "inventory", "reason": "inherited-from-python", "target": target}
    if status == "unknown":
        return {"disposition": "missing-input", "gaps": [
            {"owner": RECON_OWNER, "input": "the member that the class's own __getattr__ or __getattribute__ answers"}]}
    linked = {r["type"] for r in relations} & set(FOLLOW_LINKS) | ({"cimport-of"} & {r["type"] for r in relations})
    if linked:
        targets = sorted(r["target"] for r in relations if r["type"] in linked)
        module = row["id"].partition(":")[0]
        lazy = [m for t in targets if (m := LAZY.match(t))]
        named = [f"{m.group(1)}:{m.group(2)}" for m in lazy] or targets
        absolute = [":".join(part for part in split_target(rows, module, t) if part) for t in named]
        if linked <= {"import-of", "lazy-import-of", "cimport-of"}:
            namespaces = [a.partition(":")[0] if a.endswith(":*") else bound_module(rows, module, t)
                          for t, a in zip(named, absolute, strict=True)]
            if all(n is not None for n in namespaces):
                names = sorted({n for n in namespaces if n is not None})
                if all(n.split(".")[0] == "sage" for n in names):
                    return {"disposition": "exclusion", "by": "inventory", "reason": "module-binding", "targets": names}
                return {"disposition": "exclusion", "by": "inventory", "reason": "external-module", "targets": names}
        if all(t in {"True", "False", "None", "NotImplemented", "Ellipsis"} for t in targets):
            return {"disposition": "exclusion", "by": "inventory", "reason": "data", "targets": targets}
        if all(IDENTIFIER.match(t) and "." not in t and hasattr(builtins, t) for t in targets):
            return {"disposition": "exclusion", "by": "inventory", "reason": "python-builtin", "targets": targets}
        excluded_files = {FILE_MODULES.get(t.partition(":")[0]) for t in absolute}
        if None not in excluded_files:
            return {"disposition": "exclusion", "by": "inventory", "reason": ",".join(sorted(map(str, excluded_files))),
                    "targets": absolute}
        if all(t.partition(":")[0] == "sage.config" for t in absolute):
            return {"disposition": "exclusion", "by": "inventory", "reason": "build-configuration", "targets": absolute}
        if linked <= {"alias-of", "value-of"}:
            names = [r["target"] for r in relations if r["type"] in linked]
            outside = [external_attribute(rows, module, t) for t in names]
            if all(outside):
                return {"disposition": "exclusion", "by": "inventory", "reason": "external-interface", "targets": outside}
            inherited = [python_inherited(rows, module, t) for t in names]
            if all(inherited):
                return {"disposition": "exclusion", "by": "inventory", "reason": "inherited-from-python",
                        "targets": inherited}
        imported = linked <= {"import-of", "lazy-import-of", "cimport-of"}
        external = all((imported or ":" in t) and IDENTIFIER.match(t.replace(":", "."))
                       and t.split(":")[0].split(".")[0] not in {"sage", ""} for t in absolute)
        if external:
            return {"disposition": "exclusion", "by": "inventory", "reason": "external-interface", "targets": targets}
        if "value-of" in linked or "attached-value" in linked:
            return {"disposition": "exclusion", "by": "inventory", "reason": "data", "targets": targets}
        missing = [t for t in absolute if t.split(".")[0] == "sage" and t.partition(":")[0] not in sage_modules(rows)]
        remaining = [t for t in absolute if t not in missing]
        if missing and remaining and all(IDENTIFIER.match(t) and "." not in t and hasattr(builtins, t) for t in remaining):
            return {"disposition": "exclusion", "by": "source", "reason": "python-builtin", "targets": remaining,
                    "evidence": f"the guarded import from {', '.join(missing)} is absent from this source tree"}
        decided = [source_decision(module, t) for t in absolute]
        if decided and all(d is not None for d in decided) and len({json.dumps(d, sort_keys=True) for d in decided}) == 1:
            decision = cast(Record, decided[0])
            if decision["disposition"] != "follows" or decision["targets"][0] in rows:
                return decision
        return {"disposition": "missing-input", "gaps": [
            {"owner": INVENTORY_OWNER, "input": f"a row for the binding target {absolute[0]}: an observer gap, "
             "or a binding that the target module does not define"}]}
    if kinds == {"dynamic-binding"}:
        expressions = [(b.get("details") or {}).get("expression", "") for b in row["bindings"]]
        if all(REGISTRATION.match(e) for e in expressions):
            return {"disposition": "exclusion", "by": "inventory", "reason": "registration", "expressions": expressions}
        if all((m := LAZY.match(e.replace("f'", "'"))) and m.group(1).startswith("sage.interfaces.") for e in expressions):
            return {"disposition": "exclusion", "by": "inventory", "reason": "external-interface", "expressions": expressions}
    if kinds <= {"c-variable-declaration"}:
        return {"disposition": "exclusion", "by": "inventory", "reason": "data"}
    if "cython-binding" in kinds:
        for binding in row["bindings"]:
            rhs = ((binding.get("details") or {}).get("compiler_node") or {}).get("rhs") or {}
            if rhs.get("node") == "NameNode":
                found = follow_target(rows, row["id"], "alias-of", rhs["name"])
                if found is not None:
                    return {"disposition": "follows", "via": "alias-of", "targets": [found]}
        return {"disposition": "exclusion", "by": "inventory", "reason": "data"}
    return {"disposition": "missing-input", "gaps": [
        {"owner": RECON_OWNER, "input": "an index entity for this source definition, and its record"}]}


def terminal(classified: dict[str, Record], row_id: str) -> str:
    seen: set[str] = set()
    current = row_id
    while classified[current]["disposition"] == "follows" and current not in seen:
        seen.add(current)
        current = classified[current]["targets"][0]
    return "cycle" if current in seen else classified[current]["disposition"]


def construction_accounting(data: Path, rows: dict[str, Record], classified: dict[str, Record]) -> Record:
    """Every functorial construction of the source, its classes and attachments, and the inputs it still needs.

    A construction is named by the `_functor_category` tag of its classes; the 10.9 census
    (`categories-10.9.json`) gives the historical 17 for the diff. Each class row and each attachment
    row keeps its own disposition and is marked with the construction it realizes. The construction
    itself (source and target, parameters, variance, defining maps, next use) has no record in the
    correspondence or the catalogue yet, so it carries both gaps.
    """
    census = {c["construction"]: c for c in json.loads((data / "categories-10.9.json").read_text())["functorial_constructions"]}
    observed = json.loads((data / "constructions.json").read_text())
    by_observer = {b["observer_id"]: r["id"] for r in rows.values() for b in r.get("bindings") or []}
    tags: dict[str, list[str]] = {}
    for row_id, row in rows.items():
        if row_id.endswith("._functor_category"):
            expression = next((b.get("details") or {}).get("expression", "") for b in row["bindings"])
            tags.setdefault(expression.strip("'\""), []).append(row_id.removesuffix("._functor_category"))
    candidates = sorted(by_observer[i] for i in observed["source_class_candidates"])
    tagged = {c for classes in tags.values() for c in classes}
    attachments = sorted({by_observer[a["source_id"]] for a in observed["source_attachments"]})
    found = []
    for name in sorted(tags):
        classes = sorted(tags[name])
        realized = [a for a in attachments if a.rpartition(".")[2] == name or a.rpartition(":")[2] == name]
        for row_id in classes + realized:
            classified[row_id]["construction"] = name
        found.append({
            "construction": name, "flavor": census.get(name, {}).get("flavor"), "classes": classes,
            "class_dispositions": {c: classified[c]["disposition"] for c in classes},
            "attachments": len(realized),
            "attachment_dispositions": dict(sorted(Counter(classified[a]["disposition"] for a in realized).items())),
            "gaps": [
                {"owner": RECON_OWNER, "input": f"a construction record for {name}: source and target, parameters, "
                 "structures, variance, defining maps and next use, with the Sage classes and attachments it selects"},
                {"owner": CATALOGUE_OWNER, "input": f"catalogue declaration of the functorial construction {name}"},
            ],
        })
    return {
        "census_10_9": sorted(census), "source": sorted(tags),
        "added_since_10_9": sorted(set(tags) - set(census)), "removed_since_10_9": sorted(set(census) - set(tags)),
        "class_candidates": len(candidates),
        "candidates_without_tag": [{"class": c, "disposition": classified[c]["disposition"],
                                    "reason": classified[c].get("reason") or classified[c].get("relation")}
                                   for c in candidates if c not in tagged],
        "attachments": len(attachments),
        "attachment_dispositions": dict(sorted(Counter(classified[a]["disposition"] for a in attachments).items())),
        "attachment_rows": [{"row": a, "disposition": classified[a]["disposition"],
                             "construction": classified[a].get("construction")} for a in attachments],
        "constructions": found,
    }


app = App(help="Classify the T190 Sage inventory by the lean-sage-port correspondence.")


@app.command(name="build")
def build(
    *,
    lsp_repo: Annotated[Path, Parameter(help="lean-sage-port checkout")],
    sage_src: Annotated[Path, Parameter(help="the Sage `src` directory at the snapshot's revision")],
    data: Path = DATA,
) -> None:
    """Write classification.jsonl.gz, classification-accounting.json and catalogue-gaps.json beside the snapshot."""
    rows = {r["id"]: r for r in read_jsonl(data / "inventory.jsonl.gz")}
    load_modules(data)
    SAGE_SOURCE[:] = [sage_src]
    corr = Correspondence(lsp_repo)
    snapshot = json.loads((data / "sources.json").read_text())
    if snapshot["sources"]["lean-sage-port"]["revision"] != corr.revision:
        raise SystemExit(f"lean-sage-port is at {corr.revision}; the snapshot joined "
                         + snapshot["sources"]["lean-sage-port"]["revision"])
    unknown_ledger = sorted(set(corr.ledger) - set(rows))
    if unknown_ledger:
        raise SystemExit(f"{len(unknown_ledger)} ledger entities are not inventory rows, e.g. {unknown_ledger[:3]}")
    classified: dict[str, Record] = {}
    for row_id, row in rows.items():
        entity = corr.ledger.get(row_id)
        if entity and entity["state"] == "unaccounted" and row.get("status") == "excluded":
            # The source decides it (T190 exclusion); the ledger has yet to record that decision.
            entity = None
        found = ledger_disposition(entity, corr, row_id) if entity else snapshot_disposition(row, rows)
        if entity is None and row_id in corr.ledger:
            found["ledger_state"] = "unaccounted"
            found.setdefault("gaps", []).append(
                {"owner": RECON_OWNER, "input": "the ledger record of this inventory exclusion"})
        classified[row_id] = {"id": row_id, "public": row["public"], "source": "lean-sage-port" if entity else "inventory",
                              **found}
    counts: Counter[str] = Counter()
    for row_id, record in classified.items():
        if record["disposition"] == "follows":
            record["resolves_to"] = terminal(classified, row_id)
        scope = "public" if record["public"] else "underscore"
        counts[f"{scope}:{record['disposition']}"] += 1
    gaps: Counter[str] = Counter(g["owner"] for r in classified.values() for g in r.get("gaps", []))
    catalogue_unknown = sorted({c for r in classified.values() for c in r.get("catalogue", [])} - corr.catalogue_ids)
    selected: Counter[str] = Counter(r for e in corr.ledger.values() for r in e.get("records", []))
    gap_records = {
        "catalogue_revisions": corr.catalogue_sources,
        "capabilities": [
            {"id": c["id"], "title": c["title"], "statement": c["statement"], "domain": c["domain"], "file": c["file"],
             "entities": selected[c["id"]]}
            for c in sorted(corr.capabilities.values(), key=lambda c: c["id"]) if not c.get("catalogue")
        ],
        "categories": [
            {"sage": r["sage"], "mathematics": r["mathematics"]}
            for r in sorted(corr.category.values(), key=lambda r: r["sage"]) if r["relation"] == "absent"
        ],
        "operations": [
            {"sage": r["sage"], "category": r["category"], "statement": r["statement"]}
            for r in sorted(corr.operation.values(), key=lambda r: r["sage"]) if r["relation"] == "absent"
        ],
    }
    constructions = construction_accounting(data, rows, classified)
    gap_records["constructions"] = [
        {"construction": c["construction"], "flavor": c["flavor"], "classes": c["classes"]}
        for c in constructions["constructions"]]
    write_jsonl(data / "classification.jsonl.gz", [classified[k] for k in sorted(classified)])
    write_json(data / "catalogue-gaps.json", gap_records)
    write_json(data / "classification-accounting.json", {
        "schema": SCHEMA,
        "inputs": {
            "inventory": {"sha256": sha256(data / "inventory.jsonl.gz"),
                          "sage_commit": snapshot["sources"]["lean-sage-port"]["sage_commit"]},
            "lean-sage-port": {"revision": corr.revision, "url": "https://github.com/dzackgarza/lean-sage-port"},
            "catalogue": corr.catalogue_sources,
        },
        "rows": len(classified),
        "by_disposition": dict(sorted(counts.items())),
        "follows_resolve_to": dict(sorted(Counter(r["resolves_to"] for r in classified.values()
                                                  if r["disposition"] == "follows").items())),
        "gaps_by_owner": dict(sorted(gaps.items())),
        "catalogue_gap_records": {k: len(v) for k, v in gap_records.items() if isinstance(v, list)},
        "catalogue_ids_not_in_catalogue": catalogue_unknown,
        "constructions": constructions,
    })
    print(json.dumps({"rows": len(classified), "by_disposition": dict(sorted(counts.items())),
                      "gaps_by_owner": dict(gaps)}, indent=1))


DISPOSITIONS = {"operation", "category", "category-operation", "exclusion", "follows", "missing-input"}
FIXTURES: dict[str, Record] = {
    # Cardinality: a category's `.cardinality()` is the one operation Core(Sets) -> Disc(Card), specialized.
    "sage.categories.finite_groups:FiniteGroups.ParentMethods.cardinality": {
        "disposition": "category-operation", "relation": "specialization-of", "catalogue": ["meth.cardinality"]},
    # Many entry points, one operation: two definitions selected by one capability record.
    "sage.arith.misc:gcd": {"disposition": "operation", "records": ["euclidean.gcd"], "catalogue": ["mor.sets.gcd"]},
    "sage.rings.integer:GCD_list": {"disposition": "operation", "records": ["euclidean.gcd"]},
    "sage.arith.misc:GCD": {"disposition": "follows", "targets": ["sage.arith.misc:gcd"], "resolves_to": "operation"},
    "sage.arith.all:gcd": {"disposition": "follows", "targets": ["sage.arith.misc:gcd"]},
    # A lazy import follows its target; a module binding and an external module are namespaces.
    "sage.categories.additive_groups:Groups": {"disposition": "follows", "via": "lazy-import-of",
                                               "targets": ["sage.categories.groups:Groups"], "resolves_to": "category"},
    "sage.combinat.root_system.type_A:ambient_space": {
        "disposition": "exclusion", "reason": "module-binding", "targets": ["sage.combinat.root_system.ambient_space"]},
    "sage.all:os": {"disposition": "exclusion", "reason": "external-module", "targets": ["os"]},
    # A literal is data; an attribute of an imported non-Sage module is an external interface.
    "sage.categories.pushout:CompletionFunctor.rank": {"disposition": "exclusion", "reason": "data", "targets": ["4"]},
    "sage.repl.preparse:in_single_quote": {"disposition": "exclusion", "reason": "data", "targets": ["False"]},
    "sage.misc.misc:set_trace": {"disposition": "exclusion", "reason": "external-interface",
                                 "targets": ["pdb.set_trace"]},
    # An attribute alias follows the definition in its class's lineage, through the class's import.
    "sage.topology.simplicial_complex:SimplicialComplex.n_faces": {
        "disposition": "follows", "via": "alias-of", "targets": ["sage.topology.cell_complex:GenericCellComplex.n_cells"]},
    # A name a star import re-exports follows the re-exported row.
    "sage.all:oo": {"disposition": "follows", "targets": ["sage.rings.all:infinity"]},
    # The target module's own source decides a name the snapshot has no row for.
    "sage.schemes.riemann_surfaces.riemann_surface:CDF": {
        "disposition": "follows", "via": "global-import-of", "targets": ["sage.rings.complex_double:CDF"]},
    "sage.interfaces.all:SnapPyHP": {"disposition": "exclusion", "reason": "dangling-import"},
    "sage.libs.all:libgiac": {"disposition": "exclusion", "reason": "external-interface",
                              "targets": ["sagemath_giac.giac.libgiac"]},
    "sage.crypto.ed25519:DigitalSignatureBase": {"disposition": "exclusion", "reason": "python-builtin",
                                                 "targets": ["object"]},
    # The source decides an entity that the ledger has yet to record.
    "sage.arith.misc:__GCD_sequence": {"disposition": "exclusion", "reason": "non-public-helper",
                                       "ledger_state": "unaccounted"},
    # A member answered only by a dynamic __getattr__ stays the exact missing input.
    "sage.rings.real_lazy:LazyFieldElement.__float__": {"disposition": "missing-input"},
}


@app.command(name="check")
def check(*, data: Path = DATA) -> None:
    """Check the committed classification against the snapshot, its inputs and the fixtures."""
    failures: list[str] = []

    def require(condition: bool, message: str) -> None:
        if not condition:
            failures.append(message)

    rows = read_jsonl(data / "inventory.jsonl.gz")
    classified = {r["id"]: r for r in read_jsonl(data / "classification.jsonl.gz")}
    accounting = json.loads((data / "classification-accounting.json").read_text())
    snapshot = json.loads((data / "sources.json").read_text())
    require({r["id"] for r in rows} == set(classified), "the classification does not hold exactly the inventory rows")
    require(accounting["inputs"]["inventory"]["sha256"] == sha256(data / "inventory.jsonl.gz"),
            "the classification was built from another inventory snapshot")
    require(accounting["inputs"]["lean-sage-port"]["revision"] == snapshot["sources"]["lean-sage-port"]["revision"],
            "the classification read another lean-sage-port revision than the snapshot")
    require(set(accounting["inputs"]) == {"inventory", "lean-sage-port", "catalogue"},
            f"unexpected classification inputs {sorted(accounting['inputs'])}")
    for record in classified.values():
        row_id, kind = record["id"], record["disposition"]
        require(kind in DISPOSITIONS, f"{row_id}: unknown disposition {kind}")
        if kind == "follows":
            require(record.get("targets", [None])[0] in classified and record.get("resolves_to") not in {None, "cycle"},
                    f"{row_id}: follows no classified row")
        if kind == "operation":
            require(bool(record.get("records")), f"{row_id}: operation without a capability record")
        if kind in {"category", "category-operation"}:
            require(bool(record.get("statement")) and bool(record.get("evidence")),
                    f"{row_id}: category claim without statement and evidence")
        if kind == "exclusion":
            require(bool(record.get("reason")), f"{row_id}: exclusion without reason")
        if kind == "missing-input":
            require(bool(record.get("gaps")), f"{row_id}: missing input without its owner")
        for gap in record.get("gaps", []):
            require(bool(gap.get("owner")) and bool(gap.get("input")), f"{row_id}: gap without owner or input")
    counts = Counter(("public" if r["public"] else "underscore") + ":" + r["disposition"] for r in classified.values())
    require(dict(sorted(counts.items())) == accounting["by_disposition"], "accounting counts differ from the rows")
    require(not accounting["catalogue_ids_not_in_catalogue"], "a record cites a catalogue id the catalogue lacks")
    constructions = accounting["constructions"]
    require(constructions["source"] == constructions["census_10_9"] and len(constructions["source"]) == 17,
            "the source's functorial constructions differ from the 17 of the 10.9 census")
    require(all(len(c["gaps"]) == 2 for c in constructions["constructions"]), "a construction lacks its routed inputs")
    require(len(constructions["attachment_rows"]) == constructions["attachments"], "an attachment is not accounted")
    for row_id, expected in FIXTURES.items():
        record = classified.get(row_id, {})
        for key, value in expected.items():
            require(record.get(key) == value, f"fixture {row_id}: {key} is {record.get(key)!r}, expected {value!r}")
    if failures:
        raise SystemExit("\n".join(failures[:40]) + (f"\n... {len(failures) - 40} more" if len(failures) > 40 else ""))
    print(f"ok: {len(classified)} rows classified")


if __name__ == "__main__":
    app()
