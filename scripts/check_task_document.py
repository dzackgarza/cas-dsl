#!/usr/bin/env python3
"""Validate the itree records of tasks.md and the derived workflow.md tables.

tasks.md is the authority for task records, units, order and prerequisites.
This check validates the record layout, the order and unit membership, the
local prerequisites, and the requirement IDs against spec.md. It then renders
the derived task-by-task and issue tables of workflow.md from tasks.md, the
version rows of category-versions.md and the task sections of quickstart.md,
and rejects a stale copy. It does not
replace the itree reader that the shared workflow uses.
"""

import argparse
import json
import re
import tempfile
from pathlib import Path

FEATURE = "specs/001-categorical-research-language"
TASKS_PATH = f"{FEATURE}/tasks.md"
SPEC_PATH = f"{FEATURE}/spec.md"
VERSIONS_PATH = f"{FEATURE}/category-versions.md"
QUICKSTART_PATH = f"{FEATURE}/quickstart.md"
WORKFLOW_PATH = f"{FEATURE}/workflow.md"
START = "<!-- itree-task-document:v1:start -->"
END = "<!-- itree-task-document:v1:end -->"
VIEW_START = "<!-- derived-task-view:start -->"
VIEW_END = "<!-- derived-task-view:end -->"
FIELDS = ["order", "prerequisites", "requirements", "evidence", "goals", "description", "acceptance"]
EXTRA_REQUIREMENTS = {"spec.md#assumptions"}
REPO_ISSUES = "https://github.com/dzackgarza/cas-dsl/issues/"
BOX = re.compile(r'- \[([ x])\] (T\d{3}) id = "(T\d{3})"')
UNIT = re.compile(r"### Unit (\S+): (.+)")


def parse_tasks(text):
    title = re.findall(re.escape(REPO_ISSUES) + r"(\d+)", text.partition("\n")[0])
    if len(title) != 1:
        raise ValueError("tasks.md title must link exactly one owning issue")
    if "\r" in text:
        raise ValueError("tasks.md must use LF line endings")
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError("tasks.md must hold one itree task block")
    lines = text.split(START, 1)[1].split(END, 1)[0].split("\n")
    records, units, section, index = [], [], None, 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("## "):
            section = line[3:].strip()
        elif unit := UNIT.fullmatch(line):
            units.append({"unit": unit[1], "tasks": [task.strip() for task in unit[2].split(",")],
                          "paths": None, "members": []})
        elif line.startswith("Paths:") and units and units[-1]["paths"] is None:
            units[-1]["paths"] = line.removeprefix("Paths:").strip()
        elif line.startswith("- [") and not BOX.fullmatch(line):
            raise ValueError(f"checkbox line outside the record layout: {line}")
        elif box := BOX.fullmatch(line):
            if box[2] != box[3]:
                raise ValueError(f"{box[2]}: checkbox and id differ")
            if not units:
                raise ValueError(f"{box[2]} has no unit heading")
            record = {"id": box[2], "complete": box[1] == "x", "unit": units[-1]["unit"], "section": section}
            for offset, field in enumerate(FIELDS, start=1):
                prefix = f"    {field} = "
                if index + offset >= len(lines) or not lines[index + offset].startswith(prefix):
                    raise ValueError(f"{box[2]}: line {offset + 1} of the record must set {field}")
                record[field] = json.loads(lines[index + offset].removeprefix(prefix))
            records.append(record)
            units[-1]["members"].append(box[2])
            index += len(FIELDS)
        index += 1
    return int(title[0]), records, units


def spec_requirements(text):
    return set(re.findall(r"^- \*\*((?:FR|SC)-\d{3})\b", text, flags=re.M))


def validate(records, units, defined):
    position = {}
    for index, record in enumerate(records):
        if record["id"] in position:
            raise ValueError(f"{record['id']} is repeated")
        if record["order"] != index:
            raise ValueError(f"{record['id']}: order {record['order']} differs from its position {index}")
        position[record["id"]] = index
    names = set()
    for unit in units:
        if unit["unit"] in names:
            raise ValueError(f"unit {unit['unit']} is repeated")
        names.add(unit["unit"])
        if unit["members"] != unit["tasks"]:
            raise ValueError(f"unit {unit['unit']} lists {unit['tasks']} but holds {unit['members']}")
        if not unit["paths"]:
            raise ValueError(f"unit {unit['unit']} has no Paths line")
    for record in records:
        for prerequisite in record["prerequisites"]:
            if not isinstance(prerequisite, str) or prerequisite not in position:
                raise ValueError(f"{record['id']} requires missing {prerequisite}")
            if position[prerequisite] >= position[record["id"]]:
                raise ValueError(f"{record['id']} requires {prerequisite}, which does not precede it")
        if not record["requirements"]:
            raise ValueError(f"{record['id']} names no requirement")
        for requirement in record["requirements"]:
            if requirement not in defined and requirement not in EXTRA_REQUIREMENTS:
                raise ValueError(f"{record['id']} names {requirement}, which spec.md does not define")


def versions_of(record):
    return re.findall(r"(?:Deliver|Extend) `([^`]+)`", record["description"])


def issue_links(text):
    return {int(number) for number in re.findall(re.escape(REPO_ISSUES) + r"(\d+)", text)}


def version_citations(text):
    cited = {}
    for line in text.splitlines():
        row = re.match(r"\|\s*`([^`]+)`\s*\|", line)
        if row:
            numbers = set(re.findall(r"(?<![\w.-])#(\d+)\b", line)) | {str(n) for n in issue_links(line)}
            cited.setdefault(row[1], set()).update(int(n) for n in numbers)
    return cited


def github_slug(heading):
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def quickstart_sections(text):
    sections = {}
    for heading in re.findall(r"^#+ (T\d{3}.*)$", text, flags=re.M):
        ids = re.findall(r"T(\d{3})", heading.split(":")[0])
        span = range(int(ids[0]), int(ids[-1]) + 1) if len(ids) == 2 and "–" in heading.split(":")[0] else map(int, ids)
        for number in span:
            sections.setdefault(f"T{number:03d}", github_slug(heading))
    return sections


def scope(record, sections):
    versions = versions_of(record)
    if versions:
        return ", ".join(f"`{version}`" for version in versions)
    owning = re.search(r"Owning issue: \[#(\d+)\]", record["description"])
    if owning:
        return f"[#{owning[1]}]({REPO_ISSUES}{owning[1]})"
    if record["id"] in sections:
        return f"[quickstart](quickstart.md#{sections[record['id']]})"
    return "—"


def focused_check(record):
    check = re.search(r"\*\*(?:Workflow-owned )?[Ff]ocused (?:semantic )?check:\*\* `([^`]+)`", record["description"])
    return f"`{check[1]}`" if check else "the acceptance"


def cell(text):
    return text.replace("|", "\\|")


def render(title_issue, records, citations, sections):
    referencing = {}
    for record in records:
        numbers = issue_links(record["description"])
        for version in versions_of(record):
            numbers |= citations.get(version, set())
        for number in numbers:
            referencing.setdefault(number, []).append(record["id"])
    out = [VIEW_START, "", "## Units in list order", "",
           "Generated from tasks.md; do not edit by hand. *#* is the `order` of the record. *Scope* is the category "
           "version that the task delivers or extends, else its owning issue, else its section of "
           "[quickstart.md](quickstart.md). *After* lists the local prerequisites; prerequisites at other repositories "
           "are in the description and in [owner-tasks.md](owner-tasks.md). A struck task is complete."]
    section = None
    for record in records:
        if record["section"] != section:
            section = record["section"]
            out += ["", f"### {section}", "",
                    "| # | Task | Unit | Scope | After | Requirements | Focused check |",
                    "|---:|---|---|---|---|---|---|"]
        out.append("| " + " | ".join([
            str(record["order"]),
            ("~~" + record["id"] + "~~") if record["complete"] else record["id"],
            record["unit"],
            cell(scope(record, sections)),
            ", ".join(record["prerequisites"]) or "—",
            ", ".join(record["requirements"]),
            cell(focused_check(record)),
        ]) + " |")
    out += ["", "## Issues named by tasks", "",
            f"Every unit runs under the title issue #{title_issue} of tasks.md. A task is listed under an issue when "
            "its description links the issue or the row of its version in category-versions.md cites it. Tasks are in "
            "list order.", "",
            "| Issue | Tasks |", "|---|---|"]
    for number in sorted(referencing):
        out.append(f"| [#{number}]({REPO_ISSUES}{number}) | {', '.join(referencing[number])} |")
    out += ["", VIEW_END]
    return "\n".join(out)


def load(root):
    title_issue, records, units = parse_tasks((root / TASKS_PATH).read_bytes().decode("utf-8"))
    validate(records, units, spec_requirements((root / SPEC_PATH).read_text()))
    citations = version_citations((root / VERSIONS_PATH).read_text())
    sections = quickstart_sections((root / QUICKSTART_PATH).read_text())
    return title_issue, records, render(title_issue, records, citations, sections)


def replace_view(text, view):
    if text.count(VIEW_START) != 1 or text.count(VIEW_END) != 1:
        raise ValueError(f"{WORKFLOW_PATH} must hold one derived view block")
    before, rest = text.split(VIEW_START, 1)
    return before + view + rest.split(VIEW_END, 1)[1]


def check(root):
    title_issue, records, view = load(root)
    text = (root / WORKFLOW_PATH).read_text()
    if replace_view(text, view) != text:
        raise ValueError(f"{WORKFLOW_PATH} is stale relative to {TASKS_PATH}; run --write")
    return title_issue, records


def write(root):
    _, _, view = load(root)
    path = root / WORKFLOW_PATH
    path.write_text(replace_view(path.read_text(), view))


def expect_rejection(root, path, original, old, new, message):
    changed = original.replace(old, new, 1)
    if changed == original:
        raise AssertionError(f"self-test could not locate {old!r}")
    (root / path).write_text(changed)
    try:
        check(root)
    except ValueError as error:
        assert message in str(error), str(error)
    else:
        raise AssertionError(f"self-test was not rejected: {message}")
    (root / path).write_text(original)


def self_test(root):
    with tempfile.TemporaryDirectory() as directory:
        temp = Path(directory)
        (temp / FEATURE).mkdir(parents=True)
        files = {}
        for path in (TASKS_PATH, SPEC_PATH, VERSIONS_PATH, QUICKSTART_PATH, WORKFLOW_PATH):
            files[path] = (root / path).read_text()
            (temp / path).write_text(files[path])
        check(temp)
        tasks = files[TASKS_PATH]
        expect_rejection(temp, TASKS_PATH, tasks, '    requirements = ["FR-002","FR-005","FR-009"]',
                         "    requirements = []", "T002 names no requirement")
        expect_rejection(temp, TASKS_PATH, tasks, '    requirements = ["FR-002","FR-005","FR-009"]',
                         '    requirements = ["FR-099"]', "T002 names FR-099, which spec.md does not define")
        expect_rejection(temp, TASKS_PATH, tasks, '    prerequisites = ["T160"]\n',
                         '    prerequisites = ["T162"]\n', "T161 requires T162, which does not precede it")
        expect_rejection(temp, TASKS_PATH, tasks, "    order = 1\n", "    order = 2\n",
                         "T161: order 2 differs from its position 1")
        expect_rejection(temp, TASKS_PATH, tasks, "### Unit 2: T161\n", "### Unit 1: T161\n",
                         "unit 1 is repeated")
        expect_rejection(temp, TASKS_PATH, tasks, "\n### Unit 2: T161\n", "\n- [ ] note\n### Unit 2: T161\n",
                         "checkbox line outside the record layout")
        expect_rejection(temp, TASKS_PATH, tasks, "\n", "\r\n", "tasks.md must use LF line endings")
        expect_rejection(temp, WORKFLOW_PATH, files[WORKFLOW_PATH], "| 0 | T160 |", "| 0 | T161 |",
                         "is stale relative to")
    return "self-test ok"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.self_test:
        print(self_test(root))
        return
    if args.write:
        write(root)
        print(f"Wrote the derived view of {WORKFLOW_PATH}")
        return
    title_issue, records = check(root)
    print(f"Validated {len(records)} task records under #{title_issue} and the derived view of {WORKFLOW_PATH}")


if __name__ == "__main__":
    main()
