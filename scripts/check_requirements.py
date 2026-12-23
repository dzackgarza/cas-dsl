#!/usr/bin/env python3
"""Check the traceability table of the owner requirements register.

The table is tab-separated with the header

    id  status  owner document and clause  realised by

and one row for each R, E and A entry of the register. References are read from
the last two columns and may stand in running text:

  docs/dsl.md             a path of this repository; it must exist
  docs/dsl.md#some-title  the file must have a heading with that GitHub anchor
  docs/dsl.md#FR-003      a fragment that starts with a capital letter may also
                          be a clause id; it must occur in the file
  docs/dsl.md#C04,C05     several fragments of one file
  T160, T160-T163         tasks; each must be a record in specs/*/tasks*.md
  other-repo:docs/x.md    a path or task of another repository; it is counted
  other-repo:T011         and not checked, like a URL

A path is a word that ends in a known file extension, or any word in backticks
that contains a slash. The word `justfile` is also a path.
"""

import argparse
import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTER = "docs/owner-requirements.md"
TRACEABILITY = "docs/owner-requirements-traceability.tsv"
COLUMNS = ["id", "status", "owner document and clause", "realised by"]

ENTRY = re.compile(r"(?m)^(?:~~)?\*\*([REA][0-9]+)\. ")
TASK_RECORD = re.compile(r"(?m)^\s*(?:[-*]\s+\[[^\]]\]|#+)\s+\W*(T[0-9]{3,}[a-z]?)\b")

URL = re.compile(r"https?://[^\s;|`]+")
FRAGMENT = r"(?:#(?P<fragment>[^\s`;|()\[\]]+))?"
EXTENSIONS = "cas|dot|jl|json|lean|md|py|pyi|sh|svg|toml|tsv|txt|yaml|yml"
PATH = re.compile(
    r"(?<![\w./:-])(?P<repo>[A-Za-z0-9][\w.-]*:)?"
    rf"(?P<path>(?:[\w.-]+/)*[\w.-]+\.(?:{EXTENSIONS})(?![\w/-])|justfile\b)" + FRAGMENT
)
TICKED_PATH = re.compile(
    r"`(?P<repo>[A-Za-z0-9][\w.-]*:)?(?P<path>[\w.-]*/[\w./-]*)" + FRAGMENT + "`"
)
TASK = re.compile(
    r"(?<![\w#/.-])(?P<repo>[A-Za-z0-9][\w.-]*:)?"
    r"T(?P<first>[0-9]{3,})(?P<suffix>[a-z]?)(?:\s*[-\u2013]\s*T?(?P<last>[0-9]{3,}))?\b"
)


def anchors(text):
    """GitHub heading anchors and explicit HTML anchors of a Markdown text."""
    found = set(re.findall(r"""<a\s+(?:id|name)=["']([^"']+)["']""", text))
    seen = Counter()
    fence = None
    for line in text.splitlines():
        mark = re.match(r"\s{0,3}(```+|~~~+)", line)
        if mark:
            if fence is None:
                fence = mark.group(1)
            elif mark.group(1).startswith(fence):
                fence = None
            continue
        heading = re.match(r"\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$", line)
        if fence is not None or not heading:
            continue
        title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading.group(1))
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        found.add(f"{slug}-{seen[slug]}" if seen[slug] else slug)
        seen[slug] += 1
    return found


class Repository:
    def __init__(self, root):
        self.root = root.resolve()
        self.texts = {}
        self.tasks = set()
        for path in sorted(self.root.glob("specs/*/tasks*.md")):
            self.tasks.update(TASK_RECORD.findall(path.read_text(encoding="utf-8")))

    def path_errors(self, path, fragment):
        target = (self.root / path).resolve()
        if not target.is_relative_to(self.root):
            return [f"path leaves the repository: {path}"]
        if not target.exists():
            return [f"path does not exist: {path}"]
        if not fragment:
            return []
        if not target.is_file():
            return [f"fragment on a directory: {path}#{fragment}"]
        if target not in self.texts:
            text = target.read_text(encoding="utf-8")
            self.texts[target] = text, anchors(text)
        text, headings = self.texts[target]
        return [
            f"no heading anchor or clause id {part!r} in {path}"
            for part in fragment.rstrip(".,:").split(",")
            if part not in headings
            and not (
                part[:1].isupper()
                and re.search(rf"(?<![\w-]){re.escape(part)}(?![\w-])", text)
            )
        ]


def check_references(cell, repository, counts):
    errors = []

    def external(_match):
        counts["external"] += 1
        return " "

    def path(match):
        if match["repo"]:
            return external(match)
        counts["paths"] += 1
        errors.extend(repository.path_errors(match["path"], match["fragment"]))
        return " "

    # Each kind of reference is removed once read, so nothing is read twice.
    rest = URL.sub(external, cell)
    rest = TICKED_PATH.sub(path, rest)
    rest = PATH.sub(path, rest)
    for match in TASK.finditer(rest):
        if match["repo"]:
            external(match)
            continue
        first, last = match["first"], match["last"]
        names = [f"T{first}{match['suffix']}"]
        if last:
            if int(last) < int(first):
                errors.append(f"task range runs backwards: {match[0]}")
            names = [f"T{n:0{len(first)}d}" for n in range(int(first), int(last) + 1)]
        counts["tasks"] += len(names)
        errors.extend(
            f"task has no record in specs/*/tasks*.md: {name}"
            for name in names
            if name not in repository.tasks
        )
    return errors


def read_rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.reader(stream, delimiter="\t", quoting=csv.QUOTE_NONE))
    if not rows or [cell.strip() for cell in rows[0]] != COLUMNS:
        raise ValueError(f"{path}: the header must be the columns {', '.join(COLUMNS)}")
    return [(number, row) for number, row in enumerate(rows[1:], 2) if any(map(str.strip, row))]


def check(register, traceability, root):
    """Return the errors and the counts for one register and its table."""
    errors = []
    counts = Counter()
    entries = Counter(ENTRY.findall(register.read_text(encoding="utf-8")))
    if not entries:
        errors.append(f"{register}: no R, E or A entries found")
    errors += [f"{register}: {name} is defined {n} times" for name, n in entries.items() if n > 1]
    repository = Repository(root)
    traced = Counter()

    for number, row in read_rows(traceability):
        where = f"{traceability}:{number}"
        if len(row) != len(COLUMNS):
            errors.append(f"{where}: {len(row)} columns instead of {len(COLUMNS)}")
            continue
        name, status, clause, realised = (cell.strip() for cell in row)
        where += f" ({name})"
        traced[name] += 1
        errors += [
            f"{where}: empty field {column!r}"
            for column, cell in zip(COLUMNS, (name, status, clause, realised))
            if not cell
        ]
        if name not in entries:
            errors.append(f"{where}: not an entry of the register")
        if name.startswith("A"):
            counts[status] += 1
            if status not in ("adopted", "rejected"):
                errors.append(f"{where}: status {status!r} is not adopted or rejected")
        for cell in (clause, realised):
            errors += [f"{where}: {e}" for e in check_references(cell, repository, counts)]

    for name in entries:
        if traced[name] != 1:
            errors.append(f"{traceability}: {name} occurs {traced[name]} times instead of once")
    counts.update(name[0] for name in entries)
    return errors, counts


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "register", nargs="?", type=Path, default=ROOT / REGISTER,
        help=f"register of requirements (default: {REGISTER})",
    )
    parser.add_argument(
        "traceability", nargs="?", type=Path, default=ROOT / TRACEABILITY,
        help=f"traceability table (default: {TRACEABILITY})",
    )
    parser.add_argument(
        "--root", type=Path, default=ROOT,
        help="repository that the references are resolved in (default: this one)",
    )
    args = parser.parse_args(argv)

    try:
        errors, counts = check(args.register, args.traceability, args.root)
    except (OSError, UnicodeError, ValueError) as error:
        errors, counts = [str(error)], Counter()
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    print(f"entries: {counts['R']} R, {counts['E']} E, {counts['A']} A")
    print(f"proposals: {counts['adopted']} adopted, {counts['rejected']} rejected")
    print(
        f"references: {counts['paths']} paths, {counts['tasks']} tasks, "
        f"{counts['external']} in other repositories (not checked)"
    )
    print(f"errors: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
