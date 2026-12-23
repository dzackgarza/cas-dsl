#!/usr/bin/env python3
"""Focused checks and retained negative controls for Sage parity artifacts.

Run from the repository root (host Python is sufficient for the pure-Python
fixtures; Cython parser fixtures run when Cython is importable in the selected
Sage interpreter):

    PYTHONPATH=scripts python3 scripts/check_sage_parity.py --self-test

or in the pinned Sage container:

    PYTHONPATH=scripts /sage/.venv/bin/python3 scripts/check_sage_parity.py --self-test
"""

from __future__ import annotations

import argparse
from collections import Counter
import gzip
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from sage_engine_identity import (  # noqa: E402
    evaluate_engine_identity,
    probe_leaf_launch,
)
from sage_functionality_inventory import (  # noqa: E402
    FileRows,
    construction_census,
    cy_scan,
    diff,
    py_scan,
    read_jsonl,
    write_jsonl,
)
from sage_source_identity import source_and_artifacts  # noqa: E402

FIXTURES = ROOT / "tests" / "sage-functionality" / "fixtures"
DATA = ROOT / "data" / "sage-functionality"


def assert_true(condition, message):
    if not condition:
        raise AssertionError(message)


def _read_jsonl_gz(path: Path):
    with gzip.open(path, "rt") as fp:
        return [json.loads(line) for line in fp]


def test_source_parsing_fixtures():
    fixture_root = FIXTURES / "source_tree"
    rows = []
    for rel in ("sage/demo.py",):
        collector = FileRows(fixture_root, rel)
        py_scan(fixture_root / rel, collector)
        rows.extend(collector.rows)
    by_binding = {}
    for row in rows:
        by_binding.setdefault((row["qualified_binding"], row["kind"]), []).append(row)
    assert_true(
        ("rank", "function") in by_binding,
        "free function fixture row missing",
    )
    assert_true(
        ("FreeModule_generic.rank", "method") in by_binding,
        "method fixture row missing",
    )
    assert_true(
        ("FreeModule_generic", "constructor") in by_binding,
        "constructor fixture row missing",
    )
    assert_true(
        ("FreeModule_generic.alias", "alias") in by_binding,
        "alias fixture row missing",
    )
    collision = by_binding.get(("Collision.collide", "method"), [])
    assert_true(len(collision) == 2, "overload collision fixture must retain two rows")
    assert_true(
        collision[0]["id"] != collision[1]["id"]
        and sorted(row["overload"] for row in collision) == [0, 1],
        "overload collision rows must retain distinct stable IDs and ordinals",
    )
    rank_ids = {
        row["id"]
        for row in rows
        if row["qualified_binding"].endswith(".rank")
        or row["qualified_binding"] == "rank"
    }
    assert_true(len(rank_ids) >= 3, "rank collision fixture must retain distinct rows")
    census = construction_census(rows, {"constructions": {}})
    assert_true(
        census["defined_constructions"],
        "functorial construction fixture cannot be empty",
    )
    raw = set()
    for item in census["source_attachments"]:
        raw.update(item["raw_spellings"])
    assert_true(
        {"functorial construction", "functorial_construction"} <= raw,
        f"both construction spellings must be preserved, observed {sorted(raw)}",
    )
    spelling_rows = [
        {
            "id": "spelling-fixture",
            "source_path": "sage/spelling.py",
            "module": "sage.spelling",
            "qualified_binding": "SpellingConstruction",
            "kind": "constructor",
            "overload": 0,
            "line": 1,
            "column": 0,
            "signature": {"bases": ["FunctorialConstructionCategory"]},
            "receiver": None,
            "dispatch_owner": "sage.spelling",
            "status": "source-observed",
            "exclusion": None,
            "details": {
                "functorial_construction_raw_spellings": ["functorial_construction"]
            },
            "raw_spellings": ["functorial_construction"],
        }
    ]
    census_spelling = construction_census(spelling_rows, {"constructions": {}})
    assert_true(
        census_spelling["defined_constructions"],
        "single-spelling functorial_construction fixture cannot empty defined_constructions",
    )
    return {"python_rows": len(rows), "rank_rows": len(rank_ids)}


def test_cython_parser_fixture():
    try:
        import Cython  # noqa: F401
    except ModuleNotFoundError:
        return {"status": "skipped-no-cython"}
    fixture_root = FIXTURES / "source_tree"
    found = {}
    for rel in ("sage/demo.pyx", "sage/demo.pxd"):
        collector = FileRows(fixture_root, rel)
        cy_scan(fixture_root / rel, collector)
        found[rel] = len(collector.rows)
        names = {row["qualified_binding"] for row in collector.rows}
        if rel.endswith(".pyx"):
            assert_true(
                "free_function" in names, "Cython free function fixture missing"
            )
            assert_true("DemoType" in names, "Cython class fixture missing")
            assert_true(
                "DemoType.method" in names,
                "Cython method fixture missing",
            )
        else:
            assert_true("DemoDeclared" in names, "Cython pxd class fixture missing")
            assert_true(
                "DemoDeclared.declared_method" in names,
                "Cython pxd method fixture missing",
            )
    return {"status": "ran", "rows": found}


def _snapshot_from_fixture(source_dir: Path, dest: Path):
    dest.mkdir(parents=True, exist_ok=True)
    all_rows = []
    for path in sorted(source_dir.rglob("*.py")):
        rel = path.relative_to(source_dir).as_posix()
        collector = FileRows(source_dir, rel)
        py_scan(path, collector)
        all_rows.extend(collector.rows)
    write_jsonl(dest / "source-bindings.jsonl.gz", all_rows)
    return all_rows


def test_version_drift_fixture():
    base = FIXTURES / "version_change"
    with tempfile.TemporaryDirectory(prefix="sage-drift-") as tmp:
        old = Path(tmp) / "old"
        new = Path(tmp) / "new"
        _snapshot_from_fixture(base / "old", old)
        _snapshot_from_fixture(base / "new", new)
        report = diff(old, new)
        assert_true(report["added"], "drift fixture must report added rows")
        assert_true(report["removed"], "drift fixture must report removed rows")
        changed_fields = {
            field for item in report["changed"] for field in item["fields"]
        }
        assert_true(
            "signature" in changed_fields,
            f"drift fixture must report signature changes, got {changed_fields}",
        )
        old_owner = Path(tmp) / "owner-old"
        new_owner = Path(tmp) / "owner-new"
        old_owner.mkdir()
        new_owner.mkdir()
        base_row = {
            "id": "owner-fixture",
            "source_path": "sage/demo.py",
            "qualified_binding": "C.m",
            "kind": "method",
            "signature": {"arguments": "self"},
            "dispatch_owner": "sage.old.C",
            "receiver": "C",
            "status": "source-observed",
        }
        write_jsonl(old_owner / "source-bindings.jsonl.gz", [base_row])
        write_jsonl(
            new_owner / "source-bindings.jsonl.gz",
            [{**base_row, "dispatch_owner": "sage.new.C"}],
        )
        owner_report = diff(old_owner, new_owner)
        owner_fields = {
            field for item in owner_report["changed"] for field in item["fields"]
        }
        assert_true(
            "dispatch_owner" in owner_fields,
            f"drift fixture must report owner-changed rows, got {owner_fields}",
        )
        changed_fields |= owner_fields
        return {
            "added": len(report["added"]),
            "removed": len(report["removed"]),
            "changed": len(report["changed"]),
            "fields": sorted(changed_fields),
        }


def _write_repo(root: Path):
    (root / "src" / "sage").mkdir(parents=True, exist_ok=True)
    (root / "VERSION.txt").write_text("11.0.beta5\n")
    (root / "src" / "sage" / "demo.py").write_text("def f():\n    return 1\n")
    subprocess.run(["git", "-C", str(root), "init", "-q"], check=True)
    subprocess.run(
        ["git", "-C", str(root), "config", "user.email", "dzackgarza@gmail.com"],
        check=True,
    )
    subprocess.run(
        ["git", "-C", str(root), "config", "user.name", "Fixture"],
        check=True,
    )
    subprocess.run(
        ["git", "-C", str(root), "config", "core.hooksPath", "/dev/null"],
        check=True,
    )
    subprocess.run(["git", "-C", str(root), "add", "."], check=True)
    subprocess.run(
        ["git", "-C", str(root), "commit", "-q", "-m", "fixture"],
        check=True,
    )
    return subprocess.check_output(
        ["git", "-C", str(root), "rev-parse", "HEAD"], text=True
    ).strip()


def test_source_identity_controls():
    with tempfile.TemporaryDirectory(prefix="sage-identity-") as tmp:
        repo = Path(tmp) / "source"
        commit = _write_repo(repo)
        installed = Path(tmp) / "installed" / "sage"
        installed.mkdir(parents=True)
        (installed / "demo.py").write_text("def f():\n    return 1\n")
        rows, installed_rows, identity = source_and_artifacts(
            repo / "src",
            installed,
            expected_version="11.0.beta5",
            git_repo=repo,
            git_commit=commit,
            git_path="src/sage",
        )
        assert_true(identity["consistent"], f"clean fixture rejected: {identity}")
        # Same version string, mismatched source content.
        (repo / "src" / "sage" / "demo.py").write_text("def f():\n    return 2\n")
        _, _, mutated = source_and_artifacts(
            repo / "src",
            installed,
            expected_version="11.0.beta5",
            git_repo=repo,
            git_commit=commit,
            git_path="src/sage",
        )
        assert_true(not mutated["consistent"], "mutated source tree accepted")
        assert_true(
            any(
                reason.startswith("modified-source-file:")
                for reason in mutated["reasons"]
            )
            or any(
                reason.startswith("installed-content-mismatch:")
                for reason in mutated["reasons"]
            ),
            f"mismatched-source control missing reason: {mutated['reasons']}",
        )
        # Restore source and mutate installed artifact at the same version.
        (repo / "src" / "sage" / "demo.py").write_text("def f():\n    return 1\n")
        (installed / "demo.py").write_text("def f():\n    return 3\n")
        _, _, installed_mismatch = source_and_artifacts(
            repo / "src",
            installed,
            expected_version="11.0.beta5",
            git_repo=repo,
            git_commit=commit,
            git_path="src/sage",
        )
        assert_true(not installed_mismatch["consistent"], "installed mismatch accepted")
        assert_true(
            any(
                reason.startswith("installed-content-mismatch:")
                for reason in installed_mismatch["reasons"]
            ),
            "installed-content-mismatch reason missing",
        )
        return {
            "clean": True,
            "mutated_reasons": mutated["reasons"],
            "installed_reasons": installed_mismatch["reasons"],
        }


def _module_record(path: str):
    return {
        "module": "sage",
        "status": "observed",
        "file": path,
        "origin": path,
        "package_paths": [],
        "sha256": "abc",
        "loader": "SourceFileLoader",
    }


def test_engine_identity_controls():
    expected_root = "/sage/.venv/lib/python3.14/site-packages/sage"
    engine = {
        "python": "3.14.10",
        "prefix": "/sage/.venv",
        "modules": {
            "sage": _module_record(expected_root + "/__init__.py"),
            "sage.all": _module_record(expected_root + "/all.py"),
            "sage.version": _module_record(expected_root + "/version.py"),
            "sage.categories": _module_record(
                expected_root + "/categories/__init__.py"
            ),
            "sage.categories.category": _module_record(
                expected_root + "/categories/category.py"
            ),
        },
    }
    matched_launch = {
        "status": "observed",
        "sys_prefix": "/sage/.venv",
        "python": "3.14.10",
        "modules": engine["modules"],
        "imported_module": "sage.all",
    }
    admitted = evaluate_engine_identity(
        engine,
        matched_launch,
        [expected_root],
        source_installed_roots=[expected_root],
    )
    assert_true(admitted["admitted"], f"matched engine rejected: {admitted}")
    shadow_root = "/tmp/shadow-site/sage"
    shadow_modules = {
        name: _module_record(shadow_root + "/" + name.replace(".", "/") + ".py")
        for name in engine["modules"]
    }
    shadow_launch = {
        "status": "observed",
        "sys_prefix": "/usr",
        "python": "3.14.10",
        "modules": shadow_modules,
        "imported_module": "sage.all",
    }
    rejected = evaluate_engine_identity(
        engine,
        shadow_launch,
        [expected_root],
        source_installed_roots=[expected_root],
    )
    assert_true(not rejected["admitted"], "shadow sage engine accepted")
    assert_true(
        any("outside-expected-root" in reason for reason in rejected["reasons"]),
        f"shadow-origin reason missing: {rejected['reasons']}",
    )
    mismatch_launch = dict(matched_launch)
    mismatch_launch["modules"] = {
        **matched_launch["modules"],
        "sage": {**matched_launch["modules"]["sage"], "sha256": "different"},
    }
    mismatch = evaluate_engine_identity(
        engine,
        mismatch_launch,
        [expected_root],
        source_installed_roots=[expected_root],
    )
    assert_true(not mismatch["admitted"], "content-mismatched launch accepted")
    missing = evaluate_engine_identity(engine, None, [expected_root])
    assert_true(not missing["admitted"], "unobserved registered launch accepted")
    # Run the actual registered launch resolver against a shadow Sage package.
    leaf_root = (
        Path("/home/dzack/gitclones/lean-cas-dsl-leaves")
        if Path("/home/dzack/gitclones/lean-cas-dsl-leaves/leaves.json").is_file()
        else FIXTURES / "leaf_fixture"
    )
    if not (leaf_root / "backends" / "engine_python.py").is_file():
        leaf_root = FIXTURES / "leaf_fixture"
    with tempfile.TemporaryDirectory(prefix="shadow-sage-") as tmp:
        fake_pkg = Path(tmp) / "sage"
        fake_pkg.mkdir()
        (fake_pkg / "__init__.py").write_text(
            "version = '0.0-shadow'\n__path__ = [__path__[0]]\n"
        )
        (fake_pkg / "all.py").write_text("SHADOW = True\n")
        old_pythonpath = os.environ.get("PYTHONPATH")
        os.environ["PYTHONPATH"] = tmp
        try:
            probe = probe_leaf_launch(leaf_root, timeout=90)
        finally:
            if old_pythonpath is None:
                os.environ.pop("PYTHONPATH", None)
            else:
                os.environ["PYTHONPATH"] = old_pythonpath
        assert_true(
            probe.get("status") == "observed", f"leaf launch probe failed: {probe}"
        )
        sage_origin = probe.get("modules", {}).get("sage", {})
        assert_true(
            sage_origin.get("file", "").startswith(tmp),
            f"shadow Sage origin not identified: {sage_origin}",
        )
        shadow_eval = evaluate_engine_identity(
            engine,
            probe,
            [expected_root],
            source_installed_roots=[expected_root],
        )
        assert_true(not shadow_eval["admitted"], "actual shadow launch accepted")
    return {
        "shadow_origin": sage_origin.get("file"),
        "shadow_reasons": shadow_eval["reasons"],
    }


def test_snapshot_structure():
    if not DATA.is_dir():
        return {"status": "no-data"}
    snapshots = sorted(
        path
        for path in DATA.iterdir()
        if path.is_dir() and (path / "tuple.json").is_file()
    )
    assert_true(snapshots, "no versioned Sage snapshot found")
    snapshot = snapshots[0]
    tuple_data = json.loads((snapshot / "tuple.json").read_text())
    assert_true(tuple_data.get("schema") == 2, "snapshot schema must be 2")
    assert_true(
        tuple_data.get("engine_identity", {}).get("admitted") is True,
        "committed snapshot must bind an admitted registered launch",
    )
    assert_true(
        tuple_data.get("source_identity", {}).get("consistent") is True,
        "committed snapshot source/installed identity must be consistent",
    )
    source_rows = _read_jsonl_gz(snapshot / "source-files.jsonl.gz")
    binding_rows = _read_jsonl_gz(snapshot / "source-bindings.jsonl.gz")
    ids = [row["id"] for row in binding_rows]
    assert_true(len(ids) == len(set(ids)), "source binding IDs must be unique")
    assert_true(
        all(len(row["id"]) == 64 for row in binding_rows),
        "stable IDs must be SHA-256 hex digests",
    )
    constructions = json.loads((snapshot / "constructions.json").read_text())
    assert_true(
        constructions.get("defined_constructions"),
        "defined_constructions must not be empty",
    )
    assert_true(
        len(constructions.get("loaded_construction_classes", {})) == 17,
        "pinned runtime must expose the 17 functorial construction classes",
    )
    assert_true(
        constructions.get("source_attachments"),
        "construction source attachments must be enumerated",
    )
    assert_true(
        all(
            row.get("exclusion") is not None
            or row.get("parse_status") in {"parsed", "unknown"}
            for row in source_rows
        ),
        "every source file must have an explicit disposition",
    )
    counts = json.loads((snapshot / "counts.json").read_text())
    completeness = counts.get("completeness", {})
    assert_true(
        completeness.get("claim_allowed") == (not completeness.get("blockers")),
        "completeness claim must be refused whenever blockers exist",
    )
    return {
        "snapshot": snapshot.name,
        "source_files": len(source_rows),
        "binding_rows": len(binding_rows),
        "construction_classes": len(constructions["loaded_construction_classes"]),
        "completeness": completeness.get("status"),
        "blockers": completeness.get("blockers"),
    }


def test_classification_artifacts():
    classification = DATA / "classification-v1"
    if not classification.is_dir():
        return {"status": "no-classification"}
    required = [
        "README.md",
        "rulings.json",
        "formal-questions.json",
        "callable-correspondences.json",
        "constructions-classification.json",
        "accounting.json",
        "observations.json",
        "fixtures.json",
    ]
    for name in required:
        assert_true(
            (classification / name).is_file(), f"missing classification artifact {name}"
        )
    rulings = json.loads((classification / "rulings.json").read_text())
    assert_true(rulings.get("rulings"), "classification rulings must not be empty")
    formal_questions = json.loads(
        (classification / "formal-questions.json").read_text()
    )
    question_ids = {item["id"] for item in formal_questions.get("questions", [])}
    for ruling in rulings["rulings"]:
        assert_true(
            ruling.get("statement"), f"ruling {ruling.get('id')} lacks statement"
        )
        assert_true(ruling.get("evidence"), f"ruling {ruling.get('id')} lacks evidence")
        accepted = ruling.get("accepted_declarations") or []
        questions = ruling.get("formal_questions") or []
        assert_true(
            accepted or questions,
            f"ruling {ruling.get('id')} lacks accepted declaration/formal question",
        )
        for question in questions:
            assert_true(
                question.get("id") in question_ids,
                f"ruling {ruling.get('id')} references absent formal question {question.get('id')}",
            )
    snapshot = sorted(
        path
        for path in DATA.iterdir()
        if path.is_dir() and (path / "tuple.json").is_file()
    )[0]
    constructions = json.loads((snapshot / "constructions.json").read_text())
    construction_classes = {
        row["qualified_binding"]
        for row in constructions.get("construction_classes", [])
    }
    attachment_ids = {
        row["source_id"] for row in constructions.get("source_attachments", [])
    }
    classified = json.loads(
        (classification / "constructions-classification.json").read_text()
    )
    accounting = classified.get("accounting", {})
    assert_true(
        accounting.get("every_construction_accounted") is True,
        "construction accounting must be complete",
    )
    disposition_counts = Counter(
        row.get("disposition") for row in classified.get("construction_classes", [])
    )
    assert_true(disposition_counts, "construction classification list empty")
    assert_true(
        any(
            row.get("disposition") in {"classified", "unresolved-formal-input"}
            for row in classified.get("construction_classes", [])
        ),
        "construction classification has no substantive disposition",
    )
    listed = {
        row.get("qualified_binding")
        for row in classified.get("construction_classes", [])
    } | {row.get("source_id") for row in classified.get("attachments", [])}
    assert_true(
        construction_classes <= listed,
        f"unclassified construction classes: {sorted(construction_classes - listed)[:5]}",
    )
    assert_true(
        attachment_ids <= listed,
        f"unclassified construction attachments: {len(attachment_ids - listed)}",
    )
    observations = json.loads((classification / "observations.json").read_text())
    fixtures = json.loads((classification / "fixtures.json").read_text())
    assert_true(
        fixtures.get("assertions"), "classification fixtures must carry assertions"
    )
    for key in (
        "module_neighbourhood",
        "constructions",
        "cardinality",
        "index",
        "forms_lattices",
    ):
        assert_true(key in observations, f"classification observations lack {key}")
    mn = observations["module_neighbourhood"]
    assert_true(mn["Modules_QQ_is_VS"] is True, "Modules(QQ) dispatch fixture failed")
    assert_true(
        mn["VectorSpaces_QQ_base_ring"] == "Rational Field",
        "VectorSpaces(QQ) parameter control failed",
    )
    assert_true(
        mn["noncomm"]["FreeAlgebra"]["rs_ne_sr"] is True,
        "noncommutative fixture failed",
    )
    assert_true(
        mn["noncomm"]["MatrixSpace"]["rs_ne_sr"] is True, "matrix ring fixture failed"
    )
    obs_assertions = fixtures["assertions"]
    for assertion in obs_assertions:
        parts = assertion["path"].split(".")
        value = observations
        for part in parts:
            if isinstance(value, list):
                value = value[int(part)]
            else:
                value = value[part]
        assert_true(
            value == assertion["expected"],
            f"fixture assertion failed: {assertion['path']} expected {assertion['expected']!r}, got {value!r}",
        )
    return {
        "rulings": len(rulings["rulings"]),
        "formal_questions": len(formal_questions["questions"]),
        "construction_dispositions": dict(disposition_counts),
        "assertions": len(obs_assertions),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if not args.self_test:
        parser.error("use --self-test")
    results = {}
    for name, fn in [
        ("source_parsing_fixtures", test_source_parsing_fixtures),
        ("cython_parser_fixture", test_cython_parser_fixture),
        ("version_drift_fixture", test_version_drift_fixture),
        ("source_identity_controls", test_source_identity_controls),
        ("engine_identity_controls", test_engine_identity_controls),
        ("snapshot_structure", test_snapshot_structure),
        ("classification_artifacts", test_classification_artifacts),
    ]:
        results[name] = fn()
    print(json.dumps({"self_test": "ok", "results": results}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
