#!/usr/bin/env python3
"""Validate CAS version links against the pinned formal authority projection.

The formal owner's version selection at the pinned revision is the single
authority: its downstream-owners.md version sections and exact receiving-task
table, with each version's cumulative rows projected from the
"first required at version N" statements in api-obligations.md. The owner
publishes that projection as scripts/category_version_projection.py; this
script runs the owner's tool on the pinned checkout and never re-parses the
owner's documents itself. The committed projection is the derived view; the
hook check validates CAS evidence offline against it, and --formal-checkout
regenerates and compares it against the exact formal revision before
publication.

The integration task of a version has the id of its section in owner-tasks.md. It
stands in the task document of one feature, and the generated workflow.md links
the two.
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

FORMAL_REPOSITORY = "dzackgarza/lean-categories"
FORMAL_PATH = "specs/010-public-api-functorial-transport/downstream-owners.md"
FORMAL_ROWS_PATH = "specs/010-public-api-functorial-transport/api-obligations.md"
FORMAL_TOOL_PATH = "scripts/category_version_projection.py"
FORMAL_SOURCES = (FORMAL_PATH, FORMAL_ROWS_PATH, FORMAL_TOOL_PATH)
PROJECTION_PATH = (
    "specs/001-categorical-research-language/formal-version-projection.json"
)
TASKS_GLOB = "specs/*/tasks.md"
OWNER_PATH = "specs/001-categorical-research-language/owner-tasks.md"
SCHEMA = 2


def github_slug(heading):
    value = heading.strip().lower()
    value = re.sub(r"[^\w \-]", "", value)
    return value.replace(" ", "-")


def from_owner_projection(owner):
    """Map the owner's projection to the CAS view: GitHub row anchors."""
    if not isinstance(owner, dict) or not owner:
        raise ValueError("no CAS version selections in formal authority")
    selection = {}
    for task, value in owner.items():
        if not re.fullmatch(r"T\d{3}", task):
            raise ValueError(f"{task}: malformed consumer task in formal authority")
        rows = [github_slug(row) for row in value["rows"]]
        if not rows:
            raise ValueError(f"{task}: empty row membership")
        if len(set(rows)) != len(rows):
            raise ValueError(f"{task}: duplicate row memberships")
        selection[task] = {
            "anchor": value["anchor"],
            "domain": value["domain"],
            "rows": rows,
        }
    anchors = [value["anchor"] for value in selection.values()]
    if len(set(anchors)) != len(anchors):
        raise ValueError("duplicate version anchors in formal authority")
    return selection


def owner_links(root):
    text = (root / OWNER_PATH).read_text()
    links = {}
    pattern = re.compile(
        r"\*\*Fixed mathematical statements and release:\*\* "
        r"\[Complete pinned formal version\]\(https://github\.com/dzackgarza/"
        r"lean-categories/blob/([0-9a-f]{40})/" + re.escape(FORMAL_PATH) + r"#([^)]*)\)"
    )
    for part in re.split(r"(?m)^### ", text)[1:]:
        task, _, body = part.partition("\n")
        refs = pattern.findall(body)
        if not refs:
            continue
        if len(refs) != 1 or task in links:
            raise ValueError(f"{task}: duplicate formal selection reference")
        domains = re.findall(r"\*\*Domain:\*\* `([^`]+)`", body)
        if len(domains) != 1:
            raise ValueError(f"{task}: expected one domain")
        links[task] = {"pin": refs[0][0], "anchor": refs[0][1], "domain": domains[0]}
    if not links:
        raise ValueError("no pinned formal selection references in owner map")
    return links


def formal_projection(formal_checkout):
    checkout = formal_checkout.resolve()
    local = subprocess.check_output(["git", "rev-parse", "--local-env-vars"], text=True).splitlines()
    env = {key: value for key, value in os.environ.items() if key not in local}
    pin = subprocess.check_output(
        ["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True, env=env
    ).strip()
    changes = subprocess.check_output(
        [
            "git",
            "-C",
            str(checkout),
            "status",
            "--porcelain",
            "--untracked-files=all",
            "--",
            "specs/010-public-api-functorial-transport",
            FORMAL_TOOL_PATH,
        ],
        text=True,
        env=env,
    )
    if changes:
        raise ValueError(
            f"formal version authority has uncommitted changes:\n{changes}"
        )
    digests = {}
    for path in FORMAL_SOURCES:
        source = checkout / path
        if not source.is_file():
            raise ValueError(f"missing formal authority: {source}")
        digests[path] = hashlib.sha256(source.read_bytes()).hexdigest()
    owner = subprocess.run(
        [
            sys.executable,
            "-I",
            str(checkout / FORMAL_TOOL_PATH),
            "--root",
            str(checkout),
        ],
        capture_output=True,
        text=True,
        cwd=tempfile.gettempdir(),
        env=env,
    )
    if owner.returncode != 0:
        raise ValueError(
            f"formal owner projection failed: {owner.stderr.strip() or owner.returncode}"
        )
    versions = from_owner_projection(json.loads(owner.stdout))
    return {
        "schema": SCHEMA,
        "formal_repository": FORMAL_REPOSITORY,
        "formal_revision": pin,
        "formal_path": FORMAL_PATH,
        "formal_sources": digests,
        "row_memberships": sum(len(value["rows"]) for value in versions.values()),
        "versions": versions,
    }


def load_projection(path):
    projection = json.loads(path.read_text())
    if projection.get("schema") != SCHEMA:
        raise ValueError("unsupported formal projection schema")
    pin = projection.get("formal_revision", "")
    if not re.fullmatch(r"[0-9a-f]{40}", pin):
        raise ValueError("formal projection has no full revision pin")
    if projection.get("formal_repository") != FORMAL_REPOSITORY:
        raise ValueError("formal projection repository mismatch")
    if projection.get("formal_path") != FORMAL_PATH:
        raise ValueError("formal projection path mismatch")
    sources = projection.get("formal_sources")
    if not isinstance(sources, dict) or set(sources) != set(FORMAL_SOURCES) or not all(
        re.fullmatch(r"[0-9a-f]{64}", str(value)) for value in sources.values()
    ):
        raise ValueError("formal projection has no complete source digests")
    versions = projection.get("versions")
    if not isinstance(versions, dict) or not versions:
        raise ValueError("formal projection has no versions")
    for task, value in versions.items():
        if set(value) != {"anchor", "domain", "rows"}:
            raise ValueError(f"{task}: malformed formal projection entry")
        if not isinstance(value["rows"], list) or not all(
            isinstance(row, str) and row for row in value["rows"]
        ):
            raise ValueError(f"{task}: malformed row membership")
    total = sum(len(value["rows"]) for value in versions.values())
    if projection.get("row_memberships") != total:
        raise ValueError("formal projection row total mismatch")
    return projection


def compare_projection(committed, generated):
    if committed != generated:
        diffs = []
        if committed.get("formal_revision") != generated["formal_revision"]:
            diffs.append("revision")
        if committed.get("formal_sources") != generated["formal_sources"]:
            diffs.append("source digests")
        if committed.get("versions") != generated["versions"]:
            diffs.append("version selections/row memberships")
        raise ValueError(
            "committed formal projection is stale against the pinned authority"
            + (": " + ", ".join(diffs) if diffs else "")
        )


def validate_owner_and_tasks(root, projection):
    links = owner_links(root)
    versions = projection["versions"]
    if set(links) != set(versions):
        raise ValueError(
            f"version IDs differ: missing {sorted(set(versions) - set(links))}; "
            f"extra {sorted(set(links) - set(versions))}"
        )
    task_text = "\n".join(path.read_text() for path in sorted(root.glob(TASKS_GLOB)))
    for task, expected in versions.items():
        actual = links[task]
        wanted = {
            "pin": projection["formal_revision"],
            "anchor": expected["anchor"],
            "domain": expected["domain"],
        }
        if actual != wanted:
            raise ValueError(f"{task}: formal pin, version anchor or domain mismatch")
        records = re.findall(
            rf"(?m)^- \[[ xX]\] {re.escape(task)} id = .*\n(?:    .*\n){{7}}",
            task_text,
        )
        if len(records) != 1:
            raise ValueError(f"{task}: expected one integration task, found {len(records)}")
        cited = set(re.findall(r"owner-tasks\.md#(t\d{3})\b", records[0]))
        if cited and task.lower() not in cited:
            raise ValueError(f"{task}: integration task cites the version authority of {sorted(cited)}")
    return len(links), sum(len(value["rows"]) for value in versions.values())


def self_test():
    owner = {
        "T004": {
            "anchor": "001-sets-version-0",
            "domain": "cat.sets@0",
            "rows": ["001-sets-A01", "001-sets-A02"],
            "stage_symbols": [],
        }
    }
    parsed = from_owner_projection(owner)
    assert parsed["T004"]["rows"] == ["001-sets-a01", "001-sets-a02"]
    duplicate = json.loads(json.dumps(owner))
    duplicate["T004"]["rows"] = ["001-sets-A01", "001-sets-A01"]
    try:
        from_owner_projection(duplicate)
    except ValueError as error:
        assert "duplicate row memberships" in str(error)
    else:
        raise AssertionError("duplicate row membership self-test was not rejected")
    generated = {
        "schema": SCHEMA,
        "formal_repository": FORMAL_REPOSITORY,
        "formal_revision": "0" * 40,
        "formal_path": FORMAL_PATH,
        "formal_sources": {path: "1" * 64 for path in FORMAL_SOURCES},
        "row_memberships": 2,
        "versions": parsed,
    }
    mutated = json.loads(json.dumps(generated))
    mutated["versions"]["T004"]["rows"] = ["001-sets-a01", "001-sets-a99"]
    try:
        compare_projection(generated, mutated)
    except ValueError as error:
        assert "stale against the pinned authority" in str(error)
    else:
        raise AssertionError("stale projection self-test was not rejected")
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        owner = root / OWNER_PATH
        tasks = root / "specs/002-version-2/tasks.md"
        owner.parent.mkdir(parents=True)
        tasks.parent.mkdir(parents=True)
        owner.write_text(
            "### T004\n\n"
            f"**Domain:** `cat.sets@0`.\n\n"
            "**Fixed mathematical statements and release:** "
            f"[Complete pinned formal version](https://github.com/dzackgarza/lean-categories/blob/{'0' * 40}/"
            f"{FORMAL_PATH}#001-sets-version-0).\n\n"
            "**Historical source:** "
            f"[earlier statement](https://github.com/dzackgarza/lean-categories/blob/{'9' * 40}/"
            f"{FORMAL_PATH}#001-sets-version-0).\n"
        )
        tasks.write_text(
            '- [ ] T004 id = "T004"\n'
            "    order = 0\n"
            "    prerequisites = []\n"
            "    requirements = []\n"
            '    evidence = {"pending":"version link"}\n'
            "    goals = []\n"
            '    description = "**Task:** [authority](owner-tasks.md#t004)."\n'
            '    acceptance = "The complete requirement in the description."\n'
        )
        count, rows = validate_owner_and_tasks(root, generated)
        assert (count, rows) == (1, 2)
        record = tasks.read_text()
        for changed, message in (
            (record.replace("T004", "T005"), "expected one integration task, found 0"),
            (record + record, "expected one integration task, found 2"),
            (record.replace("#t004", "#t005"), "cites the version authority of"),
        ):
            tasks.write_text(changed)
            try:
                validate_owner_and_tasks(root, generated)
            except ValueError as error:
                assert message in str(error), str(error)
            else:
                raise AssertionError(f"self-test was not rejected: {message}")
        tasks.write_text(record)
        owner.write_text(
            owner.read_text().replace("#001-sets-version-0", "#001-sets-version-9")
        )
        try:
            validate_owner_and_tasks(root, generated)
        except ValueError as error:
            assert "version anchor" in str(error)
        else:
            raise AssertionError("stale anchor self-test was not rejected")
    return "self-test ok"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[1]
    )
    parser.add_argument("--projection", type=Path)
    parser.add_argument("--formal-checkout", type=Path)
    parser.add_argument("--write-projection", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        print(self_test())
        return
    root = args.root.resolve()
    projection_path = args.projection or root / PROJECTION_PATH
    if args.formal_checkout:
        generated = formal_projection(args.formal_checkout)
        if args.write_projection:
            projection_path.write_text(
                json.dumps(generated, sort_keys=True, indent=2, ensure_ascii=False)
                + "\n"
            )
            print(
                f"Wrote {len(generated['versions'])} version references and "
                f"{generated['row_memberships']} row memberships at {generated['formal_revision']}"
            )
            return
        projection = load_projection(projection_path)
        compare_projection(projection, formal_projection(args.formal_checkout))
        count, rows = validate_owner_and_tasks(root, projection)
    else:
        projection = load_projection(projection_path)
        count, rows = validate_owner_and_tasks(root, projection)
    print(
        f"Validated {count} version references and {rows} cumulative row memberships at "
        f"{projection['formal_revision']}"
    )


if __name__ == "__main__":
    main()
