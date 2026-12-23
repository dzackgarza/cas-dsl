"""Raw observation functions vendored from research PR #278, 6d3c445.
Paths, timestamps, category interpretations and fixed counts are not authority.
"""

from __future__ import annotations
import ast
import sys
from typing import Any

PROBE_VERSION = "1.0.0"


def unparse(node: ast.AST | None) -> str:
    if node is None:
        return ""
    try:
        return ast.unparse(node)
    except Exception:
        return ""


def simple_base_name(expr: str) -> str:
    """Get the leading class name from a base expression."""
    head = expr
    for separator in ("[", "(", "."):
        head = head.split(separator, maxsplit=1)[0]
    return head.split(".")[-1]


def parse_lazy_import(call: ast.AST) -> tuple[str, str] | None:
    if not isinstance(call, ast.Call):
        return None
    if unparse(call.func).split(".")[-1] not in {"LazyImport", "lazy_import"}:
        return None
    if len(call.args) < 2:
        return None
    if not isinstance(call.args[0], ast.Constant) or not isinstance(
        call.args[1], ast.Constant
    ):
        return None
    module = call.args[0].value
    target = call.args[1].value
    if not isinstance(module, str) or not isinstance(target, str):
        return None
    return module, target


def _cls_key(name: str) -> str:
    return name.removesuffix("_with_category")


def dump_runtime_probe() -> dict[str, Any]:
    """Enumerate ``category_sample()`` under the running Sage kernel."""
    import importlib

    importlib.import_module("sage.categories.all")
    from sage.categories.category import JoinCategory, category_sample
    from sage.categories.category_with_axiom import CategoryWithAxiom, all_axioms
    from sage.categories.covariant_functorial_construction import (
        FunctorialConstructionCategory,
    )
    from sage.version import version

    cats = sorted(set(category_sample()), key=str)
    instances: list[dict[str, Any]] = []
    for c in cats:
        supers = list(c.super_categories())
        kind = "category_instance"
        if isinstance(c, JoinCategory):
            kind = "join_category"
        elif isinstance(c, CategoryWithAxiom):
            kind = "category_with_axiom"
        instances.append(
            {
                "repr": str(c),
                "cls": type(c).__name__,
                "cls_key": _cls_key(type(c).__name__),
                "module": type(c).__module__,
                "kind": kind,
                "supers": [
                    {
                        "repr": str(s),
                        "cls": type(s).__name__,
                        "cls_key": _cls_key(type(s).__name__),
                        "module": type(s).__module__,
                    }
                    for s in supers
                ],
                "axioms": sorted(c.axioms()),
                "probe": "super_categories",
            }
        )

    constructions: dict[str, list[str]] = {}
    stack = [FunctorialConstructionCategory]
    seen: set[type] = set()
    while stack:
        base = stack.pop()
        for sub in base.__subclasses__():
            if sub in seen:
                continue
            seen.add(sub)
            stack.append(sub)
            tag = sub.__dict__.get("_functor_category")
            if tag:
                constructions.setdefault(str(tag), []).append(
                    f"{sub.__module__}.{sub.__name__}"
                )

    return {
        "probe": {
            "schema_version": 1,
            "probe_version": PROBE_VERSION,
            "sage_version": str(version),
            "python_version": sys.version.split()[0],
            "category_sample_count": len(instances),
            "note": (
                "Runtime axis from category_sample(). Parameterized categories appear via representative instances."
            ),
        },
        "instances": instances,
        "all_axioms": sorted(all_axioms),
        "constructions": {k: sorted(v) for k, v in sorted(constructions.items())},
    }
