#!/usr/bin/env python3
"""Check the traceability table of the owner requirements register.

    python3 scripts/check_requirements.py [--repo NAME=DIR]...
    python3 scripts/check_requirements.py --self-test

The table docs/owner-requirements-traceability.tsv is tab-separated with the header

    id  status  owner document and clause  realised by

and has one row for each R, E and A entry of the register. The status of an R entry is `required`,
of an E entry `example`, of an A entry `adopted` or `rejected: reason`. The third column of an R
entry begins with the one document and clause that states the rule. References are read from the
last two columns and may stand in running text:

  docs/dsl.md             a path of this repository; it must exist
  docs/dsl.md "Outcomes"  the file must have a heading or a bold paragraph title with this text;
                          several titles are separated by commas
  docs/dsl.md#some-title  the file must have a heading with that GitHub anchor
  docs/dsl.md#FR-003      a fragment that starts with a capital letter may also be a clause id
  T160, T160-T163         tasks of this repository; each needs a record in specs/*/tasks*.md or
                          in specs/*/records/*.md
  other-repo:docs/x.md    a path of another repository, with the same forms of clause
  other-repo 010 T011     a task of feature 010 of another repository

A reference to another repository is checked when `--repo other-repo=DIR` names a checkout, and is
counted as not checked otherwise. A path is a word that ends in a known file extension, or any word
in backticks that contains a slash. The word `justfile` is also a path. A path in backticks that
starts with `tests/`, `releases/` or `scripts/` and does not exist is accepted when a task record
names it, because the task creates it.
"""

import argparse
import csv
import re
import sys
import tempfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTER = "docs/owner-requirements.md"
TRACEABILITY = "docs/owner-requirements-traceability.tsv"
COLUMNS = ["id", "status", "owner document and clause", "realised by"]

ENTRY = re.compile(r"(?m)^(~~)?\*\*([REA][0-9]+)\. ")
TASK_RECORD = re.compile(r"(?m)^\s*(?:[-*]\s+\[[^\]]\]|#+)\s+\W*(T[0-9]{3,}[a-z]?)\b")

URL = re.compile(r"https?://[^\s;|`]+")
FRAGMENT = r"(?:#(?P<fragment>[^\s`;|()\[\]\"]+))?"
TITLES = r'(?P<titles>(?:,?\s+"[^"]+")*)'
EXTENSIONS = "cas|cells|dot|jl|json|lean|md|py|pyi|sh|sha256|svg|toml|tsv|txt|yaml|yml"
REPO = r"(?:(?P<repo>[A-Za-z0-9][\w.-]*):)?"
PATH = re.compile(
    rf"(?<![\w./:-]){REPO}"
    rf"(?P<path>(?:[\w.-]+/)*[\w.-]+\.(?:{EXTENSIONS})(?![\w/-])|justfile\b)" + FRAGMENT + TITLES
)
TICKED_PATH = re.compile(rf"`{REPO}" + r"(?P<path>[\w.-]*/[\w./-]*)" + FRAGMENT + "`" + TITLES)
OTHER_TASK = re.compile(
    r"\b(?P<repo>[a-z][a-z0-9]*(?:-[a-z0-9]+)*) (?P<feature>[0-9]{3}) (?P<tasks>T[0-9]{3,}[a-z]?(?:(?:, | and )T[0-9]{3,}[a-z]?(?!\w))*)"
)
TASK = re.compile(
    r"(?<![\w#/.-])T(?P<first>[0-9]{3,})(?P<suffix>[a-z]?)(?:\s*[-\u2013]\s*T?(?P<last>[0-9]{3,}))?\b"
)


def outside_fences(text):
    fence = None
    for line in text.splitlines():
        mark = re.match(r"\s{0,3}(```+|~~~+)", line)
        if mark:
            if fence is None:
                fence = mark.group(1)
            elif mark.group(1).startswith(fence):
                fence = None
        elif fence is None:
            yield line


def anchors(text):
    """GitHub heading anchors and explicit HTML anchors of a Markdown text."""
    found = set(re.findall(r"""<a\s+(?:id|name)=["']([^"']+)["']""", text))
    seen = Counter()
    for line in outside_fences(text):
        heading = re.match(r"\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$", line)
        if not heading:
            continue
        title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading.group(1))
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        found.add(f"{slug}-{seen[slug]}" if seen[slug] else slug)
        seen[slug] += 1
    return found


def clause_titles(text):
    """Headings, and the bold text that opens a paragraph or a list item, which may cross a line."""
    body = "\n".join(outside_fences(text))
    found = [match for match in re.findall(r"(?m)^\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$", body)]
    found += re.findall(r"(?m)^\s*(?:[-*]\s+|\d+\.\s+)?\*\*([^*]+?)\*\*", body)
    return {re.sub(r"[`\s]+", " ", title).strip().rstrip(".:") for title in found}


class Repository:
    def __init__(self, root):
        self.root = root.resolve()
        self.texts = {}
        self.features = {}
        self.record_text = ""
        for pattern in ("specs/*/tasks*.md", "specs/*/records/*.md"):
            for path in sorted(self.root.glob(pattern)):
                text = path.read_text(encoding="utf-8")
                feature = path.relative_to(self.root).parts[1]
                self.features.setdefault(feature, set()).update(TASK_RECORD.findall(text))
                self.record_text += text
        self.tasks = set().union(*self.features.values())

    def path_errors(self, path, fragment, titles, ticked):
        target = (self.root / path).resolve()
        if not target.is_relative_to(self.root):
            return [f"path leaves the repository: {path}"]
        if not target.exists():
            planned = ticked and path.startswith(("tests/", "releases/", "scripts/")) and path in self.record_text
            return [] if planned else [f"path does not exist: {path}"]
        if not fragment and not titles:
            return []
        if not target.is_file():
            return [f"clause of a directory: {path}"]
        if target not in self.texts:
            text = target.read_text(encoding="utf-8")
            self.texts[target] = text, anchors(text), clause_titles(text)
        text, headings, known = self.texts[target]
        parts = fragment.rstrip(".,:").split(",") if fragment else []
        errors = [
            f"no heading anchor or clause id {part!r} in {path}"
            for part in parts
            if part not in headings
            and not (part[:1].isupper() and re.search(rf"(?<![\w-]){re.escape(part)}(?![\w-])", text))
        ]
        return errors + [
            f"no heading or clause titled {title!r} in {path}"
            for title in titles if title.strip().rstrip(".:") not in known
        ]

    def task_errors(self, feature, names):
        homes = [tasks for name, tasks in self.features.items() if name.startswith(feature)]
        known = set().union(*homes)
        return [f"feature {feature} has no record of {name}" for name in names if name not in known]


def check_references(cell, repository, others, counts):
    errors = []

    def other(name):
        """The checkout of another repository, or None when it is not given."""
        if name in others:
            counts["checked"] += 1
            return others[name]
        counts["external"] += 1
        return None

    def path(match):
        titles = re.findall(r'"([^"]+)"', match["titles"] or "")
        home, prefix = repository, ""
        if match["repo"]:
            home, prefix = other(match["repo"]), f"{match['repo']}: "
        else:
            counts["paths"] += 1
        if home:
            ticked = match[0].startswith("`")
            errors.extend(prefix + e for e in home.path_errors(match["path"], match["fragment"], titles, ticked))
        return " "

    def other_task(match):
        if home := other(match["repo"]):
            names = re.findall(r"T[0-9]{3,}[a-z]?", match["tasks"])
            errors.extend(f"{match['repo']}: {e}" for e in home.task_errors(match["feature"], names))
        return " "

    def url(_match):
        counts["external"] += 1
        return " "

    # Each kind of reference is removed once read, so nothing is read twice.
    rest = URL.sub(url, cell)
    rest = TICKED_PATH.sub(path, rest)
    rest = PATH.sub(path, rest)
    rest = OTHER_TASK.sub(other_task, rest)
    for match in TASK.finditer(rest):
        first, last = match["first"], match["last"]
        names = [f"T{first}{match['suffix']}"]
        if last:
            if int(last) < int(first):
                errors.append(f"task range runs backwards: {match[0]}")
            names = [f"T{n:0{len(first)}d}" for n in range(int(first), int(last) + 1)]
        counts["tasks"] += len(names)
        errors.extend(f"task has no record in specs/: {name}" for name in names if name not in repository.tasks)
    return errors


def read_rows(path):
    if not path.is_file():
        raise ValueError(f"the traceability table is missing: {path}")
    with path.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.reader(stream, delimiter="\t", quoting=csv.QUOTE_NONE))
    if not rows or [cell.strip() for cell in rows[0]] != COLUMNS:
        raise ValueError(f"{path}: the header must be the columns {', '.join(COLUMNS)}")
    return [(number, row) for number, row in enumerate(rows[1:], 2) if any(map(str.strip, row))]


def status_errors(name, status, struck):
    if name[0] == "R":
        return [] if status == "required" else [f"status {status!r} is not `required`"]
    if name[0] == "E":
        return [] if status == "example" else [f"status {status!r} is not `example`"]
    if status == "adopted":
        return ["the register strikes this proposal through; its status must be `rejected: reason`"] if struck else []
    return [] if re.fullmatch(r"rejected: \S.*", status) else [f"status {status!r} is not `adopted` or `rejected: reason`"]


def check(register, traceability, root, others=None):
    """Return the errors and the counts for one register and its table."""
    errors = []
    counts = Counter()
    found = ENTRY.findall(register.read_text(encoding="utf-8"))
    entries = Counter(name for _, name in found)
    struck = {name for mark, name in found if mark}
    if not entries:
        errors.append(f"{register}: no R, E or A entries found")
    errors += [f"{register}: {name} is defined {n} times" for name, n in entries.items() if n > 1]
    repository = Repository(root)
    others = {name: Repository(path) for name, path in (others or {}).items()}
    traced = Counter()

    for number, row in read_rows(traceability):
        where = f"{traceability.name}:{number}"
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
            continue
        counts[f"{name[0]} {status.split(':')[0]}"] += 1
        errors += [f"{where}: {e}" for e in status_errors(name, status, name in struck)]
        if name[0] == "R":
            owner = TICKED_PATH.match(clause) or PATH.match(clause)
            if not owner or not (owner["titles"] or owner["fragment"]):
                errors.append(f"{where}: the third column does not begin with a document and its clause")
        for cell in (clause, realised):
            errors += [f"{where}: {e}" for e in check_references(cell, repository, others, counts)]

    for name in entries:
        if traced[name] != 1:
            errors.append(f"{traceability.name}: {name} occurs {traced[name]} times instead of once")
    counts.update(name[0] for name in entries)
    return errors, counts


def self_test():
    register = "**R1. One.** Text.\n\n**E1. Two.** Text.\n\n**A1. Three.** Text.\n\n~~**A2. Four.** Text.~~\n"
    head = "\t".join(COLUMNS)
    good = [
        "R1\trequired\tdocs/rules.md \"Roadmap\", \"Sizes of a task\"\tT001-T002, other 010 T003, other:docs/o.md#fr-1",
        "E1\texample\tdocs/rules.md#FR-001\t`tests/one.cas`, T001",
        "A1\tadopted\tdocs/rules.md#limits\tother:docs/o.md \"FR 1\"",
        "A2\trejected: superseded by R1\tdocs/rules.md\tnone",
    ]
    controls = [
        ("T001-T002", "T001-T003", "task has no record in specs/: T003"),
        ("\"Roadmap\"", "\"Road\"", "no heading or clause titled 'Road'"),
        ("#FR-001", "#FR-002", "no heading anchor or clause id 'FR-002'"),
        ("docs/rules.md#limits", "docs/rule.md#limits", "path does not exist: docs/rule.md"),
        ("`tests/one.cas`", "`tests/two.cas`", "path does not exist: tests/two.cas"),
        ("other 010 T003", "other 010 T004", "other: feature 010 has no record of T004"),
        ("other:docs/o.md \"FR 1\"", "other:docs/p.md", "other: path does not exist: docs/p.md"),
        ("rejected: superseded by R1", "rejected", "is not `adopted` or `rejected: reason`"),
        ("rejected: superseded by R1", "adopted", "strikes this proposal through"),
        ("docs/rules.md \"Roadmap\"", "the \"Roadmap\"", "does not begin with a document and its clause"),
        (good[1] + "\n", "", "E1 occurs 0 times instead of once"),
        ("E1\texample", "E2\texample", "not an entry of the register"),
        ("id\tstatus", "id\tstate", "the header must be the columns"),
    ]
    with tempfile.TemporaryDirectory() as directory:
        root, other = Path(directory) / "here", Path(directory) / "other"
        files = {
            root / REGISTER: register,
            root / "docs/rules.md": "# Rules\n\n**Roadmap.** Text.\n\n- **Sizes of\n  a task.** Text.\n\n## Limits\n\nFR-001 holds.\n",
            root / "specs/001-a/tasks.md": "- [ ] T001 id = \"T001\"\n",
            root / "specs/001-a/records/v1.1.md": "## T002: Two\nPaths: tests/one.cas\n",
            other / "docs/o.md": "## FR 1\n",
            other / "specs/010-b/tasks.md": "- [ ] T003 id = \"T003\"\n",
        }
        for path, text in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        table = root / TRACEABILITY

        def errors_of(text):
            table.write_text(text, encoding="utf-8")
            try:
                return check(root / REGISTER, table, root, {"other": other})[0]
            except ValueError as error:
                return [str(error)]

        text = head + "\n" + "\n".join(good) + "\n"
        if errors := errors_of(text):
            raise AssertionError(f"the good fixture is rejected: {errors}")
        for old, new, message in controls:
            changed = text.replace(old, new)
            if changed == text:
                raise AssertionError(f"self-test could not locate {old!r}")
            if not any(message in error for error in errors_of(changed)):
                raise AssertionError(f"self-test was not rejected: {message}; got {errors_of(changed)}")
        table.unlink()
        try:
            check(root / REGISTER, table, root)
        except ValueError as error:
            assert "is missing" in str(error)
        else:
            raise AssertionError("a missing table was not rejected")
    return f"self-test ok: {len(controls) + 1} negative controls"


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
    parser.add_argument(
        "--repo", action="append", default=[], metavar="NAME=DIR",
        help="checkout of another repository; its references are then checked",
    )
    parser.add_argument("--self-test", action="store_true", help="run the negative controls")
    args = parser.parse_args(argv)
    if args.self_test:
        print(self_test())
        return 0

    try:
        others = {}
        for entry in args.repo:
            name, separator, directory = entry.partition("=")
            if not separator or not Path(directory).is_dir():
                raise ValueError(f"--repo {entry}: expected NAME=DIR with an existing directory")
            others[name] = Path(directory)
        errors, counts = check(args.register, args.traceability, args.root, others)
    except (OSError, UnicodeError, ValueError) as error:
        errors, counts = [str(error)], Counter()
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    print(f"entries: {counts['R']} R, {counts['E']} E, {counts['A']} A")
    print(f"proposals: {counts['A adopted']} adopted, {counts['A rejected']} rejected")
    print(
        f"references: {counts['paths']} paths, {counts['tasks']} tasks, {counts['checked']} in other "
        f"repositories checked, {counts['external']} not checked"
    )
    print(f"errors: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
