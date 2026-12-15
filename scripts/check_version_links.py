#!/usr/bin/env python3
"""Validate CAS version selections against the pinned formal authority.

The formal owner's downstream-owners.md is the single version-selection
authority. This checker reads it at the exact pinned revision and verifies that
every CAS owner-mapping entry and integration task references the same pin,
version anchor, domain and cumulative row count.
"""

import argparse
import re
import subprocess
from pathlib import Path

FORMAL_PATH = "specs/010-public-api-functorial-transport/downstream-owners.md"
TASKS_PATH = "specs/001-categorical-research-language/tasks.md"
OWNER_PATH = "specs/001-categorical-research-language/owner-tasks.md"


def github_slug(heading):
    value = heading.strip().lower()
    value = re.sub(r"[^\w \-]", "", value)
    return value.replace(" ", "-")


def formal_selection(root, pin):
    text = (root / FORMAL_PATH).read_text()
    selection = {}
    for section in re.split(r"(?m)^### ", text)[1:]:
        lines = section.splitlines()
        heading = lines[0].strip()
        body = "\n".join(lines[1:])
        consumer = re.search(r"Consumer: cas-dsl 001 (T\d+) \(`([^`]+)`\)", body)
        if not consumer:
            continue
        task, domain = consumer.groups()
        declared = re.search(r"\*\*(\d+) cumulative API rows\*\*", body)
        row_line = next(
            (line for line in lines if line.startswith("**Fixed mathematical rows:**")),
            "",
        )
        rows = re.findall(r"\]\(api-obligations\.md#[^)]+\)", row_line)
        if not declared:
            raise ValueError(f"{task}: missing cumulative API row count")
        if len(rows) != int(declared.group(1)):
            raise ValueError(
                f"{task}: declared {declared.group(1)} rows, found {len(rows)}"
            )
        if task in selection:
            raise ValueError(f"{task}: duplicate CAS consumer in formal authority")
        selection[task] = {
            "pin": pin,
            "anchor": github_slug(heading),
            "domain": domain,
            "rows": len(rows),
        }
    if not selection:
        raise ValueError("no CAS version selections in formal authority")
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


def validate(root, formal, pin):
    links = owner_links(root)
    projection = formal_selection(formal, pin)
    if set(links) != set(projection):
        raise ValueError(
            f"version IDs differ: missing {sorted(set(projection) - set(links))}; "
            f"extra {sorted(set(links) - set(projection))}"
        )
    task_text = (root / TASKS_PATH).read_text()
    for task, expected in projection.items():
        actual = links[task]
        if actual != {key: expected[key] for key in ("pin", "anchor", "domain")}:
            raise ValueError(f"{task}: formal pin, version anchor or domain mismatch")
        task_lines = re.findall(rf"(?m)^- \[[ xX]\] {re.escape(task)}\b.*$", task_text)
        if len(task_lines) != 1:
            raise ValueError(f"{task}: expected one integration task")
        if f"(owner-tasks.md#{task.lower()})" not in task_lines[0]:
            raise ValueError(
                f"{task}: integration task does not consume its version authority"
            )
    return len(projection), sum(value["rows"] for value in projection.values())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "formal_checkout",
        type=Path,
        help="clean checkout of the exact published lean-categories authority",
    )
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[1]
    )
    args = parser.parse_args()
    formal = args.formal_checkout.resolve()
    pin = subprocess.check_output(
        ["git", "-C", str(formal), "rev-parse", "HEAD"], text=True
    ).strip()
    pins = {value["pin"] for value in owner_links(args.root).values()}
    if pins != {pin}:
        raise ValueError(
            f"formal checkout {pin} does not match consumer pins {sorted(pins)}"
        )
    changes = subprocess.check_output(
        [
            "git",
            "-C",
            str(formal),
            "status",
            "--porcelain",
            "--untracked-files=all",
            "--",
            "specs/010-public-api-functorial-transport",
        ],
        text=True,
    )
    if changes:
        raise ValueError(
            f"formal version authority has uncommitted changes:\n{changes}"
        )
    count, rows = validate(args.root, formal, pin)
    print(
        f"Validated {count} version references and {rows} cumulative row memberships at {pin}"
    )


if __name__ == "__main__":
    main()
