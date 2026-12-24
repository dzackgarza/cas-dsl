#!/usr/bin/env python3
"""Check the task documents of this repository and the view that is derived from them.

    python3 scripts/check_task_document.py              check documents and view
    python3 scripts/check_task_document.py --write      write the view into workflow.md
    python3 scripts/check_task_document.py --self-test  run the negative controls on a small fixture

Every `specs/<feature>/tasks.md` is one itree v1 task document. The parser of check_plan.py reads
the records, the units with `Paths:` and `Budget:`, and the milestones with `Deliverable:`,
`Inspect:` and `Acceptance:`. This program adds the rules that concern this repository alone:

- a document uses LF line endings and has no other checkbox line;
- a local prerequisite exists and precedes its consumer; a prerequisite in another feature of this
  repository exists. References to other repositories are checked by check_plan.py;
- no task id occurs in two documents;
- a task names at least one requirement; its own feature's spec.md defines it or takes it over by
  name from the spec.md of the first feature, or the register docs/owner-requirements.md defines it;
- a record file that a description names exists and has the section of the task.

The view in workflow.md is generated from the documents, from the version sections of owner-tasks.md
and from the case sections of quickstart.md. A stale view is an error.
"""

import argparse
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_plan  # noqa: E402

REPOSITORY = "cas-dsl"
FIRST = "001-categorical-research-language"
FEATURE = f"specs/{FIRST}"
WORKFLOW_PATH = f"{FEATURE}/workflow.md"
QUICKSTART_PATH = f"{FEATURE}/quickstart.md"
OWNER_PATH = f"{FEATURE}/owner-tasks.md"
REGISTER_PATH = "docs/owner-requirements.md"
VIEW_START = "<!-- derived-task-view:start -->"
VIEW_END = "<!-- derived-task-view:end -->"
RECORD_LINK = re.compile(r"\]\((records/[^)#\s]+)\), section (T\d+[a-z]?)")


def read(path):
    return path.read_text(encoding="utf-8") if path.exists() else ""


def load_documents(root):
    """The task documents in feature order; raises ValueError for the first malformed one."""
    documents = []
    for path in sorted(root.glob("specs/*/tasks.md")):
        text = path.read_bytes().decode("utf-8")
        feature = path.parent.name
        where = f"specs/{feature}/tasks.md"
        if "\r" in text:
            raise ValueError(f"{where}: must use LF line endings")
        document = check_plan.parse_document(text, REPOSITORY, feature)
        if not document.wrapped:
            raise ValueError(f"{where}: holds no itree task document")
        if document.errors:
            raise ValueError(f"{where}: {document.errors[0]}")
        if not document.milestones:
            raise ValueError(f"{where}: declares no milestones")
        boxes = re.findall(r"(?m)^\s*[-*] \[.\].*$", text)
        if len(boxes) != len(document.tasks):
            raise ValueError(f"{where}: {len(boxes)} checkbox lines for {len(document.tasks)} records")
        documents.append(document)
    if not documents:
        raise ValueError("no specs/*/tasks.md found")
    return documents


def requirement_ids(root, feature):
    """The ids that a task of the feature may name: those that its spec.md defines, those of the first
    feature that its spec.md takes over by name, and the entries of the register."""
    definition = re.compile(r"(?m)^\s*[-*] \*\*([A-Z]{2,3}-\d{2,3}[a-z]?)\b")
    own = read(root / "specs" / feature / "spec.md")
    first = set(definition.findall(read(root / FEATURE / "spec.md")))
    named = set(re.findall(r"\b[A-Z]{2,3}-\d{2,3}[a-z]?\b", own))
    return set(definition.findall(own)) | (first & named) | set(re.findall(r"(?m)^\*\*(R\d+)\. ", read(root / REGISTER_PATH)))


def validate(root, documents):
    home = {}
    for document in documents:
        for task in document.tasks:
            if task.id in home:
                raise ValueError(f"{task.id} is in {home[task.id]} and in {document.feature}")
            home[task.id] = document.feature
    issues = {document.issue: document for document in documents}
    for document in documents:
        where = f"specs/{document.feature}/tasks.md"
        defined = requirement_ids(root, document.feature)
        earlier = set()
        for task in document.tasks:
            for reference in task.prerequisites:
                if qualified := check_plan.QUALIFIED.fullmatch(reference):
                    _, repo, issue, name = qualified.groups()
                    if repo != REPOSITORY:
                        continue
                    other = issues.get(int(issue))
                    if other is None or home.get(name) != other.feature:
                        raise ValueError(f"{where}: {task.id} requires {reference}, which no document holds")
                elif home.get(reference) != document.feature:
                    raise ValueError(f"{where}: {task.id} requires missing {reference}")
                elif reference not in earlier:
                    raise ValueError(f"{where}: {task.id} requires {reference}, which does not precede it")
            earlier.add(task.id)
            if not task.requirements:
                raise ValueError(f"{where}: {task.id} names no requirement")
            for name in task.requirements:
                if name not in defined:
                    raise ValueError(f"{where}: {task.id} names {name}, which spec.md does not define")
            for record, section in RECORD_LINK.findall(task.description):
                if section != task.id:
                    raise ValueError(f"{where}: {task.id} points to the record of {section}")
                if not re.search(rf"(?m)^## {task.id}: ", read(root / "specs" / document.feature / record)):
                    raise ValueError(f"{where}: {record} has no section {task.id}")


def github_slug(heading):
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def quickstart_sections(text):
    """Task id -> anchor of its section in quickstart.md; `T182–T184` names a range."""
    sections = {}
    for heading in re.findall(r"^#+ (T\d{3}.*)$", text, flags=re.M):
        subject = heading.split(":")[0]
        ids = [int(number) for number in re.findall(r"T(\d{3})", subject)]
        for number in range(ids[0], ids[-1] + 1) if len(ids) == 2 and "–" in subject else ids:
            sections.setdefault(f"T{number:03d}", github_slug(heading))
    return sections


def version_rows(text):
    """Task id -> category version, from the sections `### T004` of owner-tasks.md."""
    rows = {}
    for part in re.split(r"(?m)^### ", text)[1:]:
        identifier, _, body = part.partition("\n")
        domain = re.search(r"\*\*Domain:\*\* `([^`]+)`", body)
        if domain and re.fullmatch(r"T\d{3}", identifier.strip()):
            rows[identifier.strip()] = domain[1]
    return rows


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


def subject(task):
    """Title and role: a description begins `Title. Role: x.`"""
    match = re.match(r"(.*?)\.\s+Role: ([a-z]+)", task.description, re.S)
    return (match[1], match[2]) if match else (task.description.split(". ")[0].rstrip("."), "—")


def outside(reference):
    match = check_plan.QUALIFIED.fullmatch(reference)
    return f"{match[2]}#{match[3]} {match[4]}" if match else ""


def render(root, documents):
    cases = quickstart_sections(read(root / QUICKSTART_PATH))
    versions = version_rows(read(root / OWNER_PATH))
    placed = {task.id: (document, task) for document in documents for task in document.tasks}
    out = [VIEW_START, "",
           "Generated by `python3 scripts/check_task_document.py --write`; do not edit by hand.", "",
           "## Milestones", "",
           "| Milestone | Title | Tasks | Hours | Deliverable |", "|---|---|---:|---:|---|"]
    for document in documents:
        link = "tasks.md" if document.feature == FIRST else f"../{document.feature}/tasks.md"
        for name, milestone in document.milestones.items():
            members = [task for task in document.tasks if task.milestone == name]
            out.append("| " + " | ".join([
                f"[{name}]({link})", cell(milestone["title"]), str(len(members)),
                f"{sum(task.budget for task in members):g}", cell(milestone["fields"]["Deliverable"]),
            ]) + " |")
    for document in documents:
        if document.feature != FIRST:
            continue
        out += ["", "## Tasks of version 1", "",
                "The order is the order of the task document. *After* lists the prerequisites in this repository, "
                "*Elsewhere* those in other repositories as `repository#issue task`. A struck task is complete. A task "
                "id links to the fixed cases of [quickstart.md](quickstart.md) where they exist."]
        for name, milestone in document.milestones.items():
            out += ["", f"### {name}: {milestone['title']}", "",
                    "| Task | Title | Role | Budget | After | Elsewhere | Requirements |", "|---|---|---|---:|---|---|---|"]
            for task in document.tasks:
                if task.milestone != name:
                    continue
                title, role = subject(task)
                shown = f"[{task.id}](quickstart.md#{cases[task.id]})" if task.id in cases else task.id
                out.append("| " + " | ".join([
                    f"~~{shown}~~" if task.done else shown, cell(title), role, f"{task.budget:g} h",
                    ", ".join(p for p in task.prerequisites if not outside(p)) or "—",
                    ", ".join(filter(None, map(outside, task.prerequisites))) or "—",
                    ", ".join(task.requirements),
                ]) + " |")
    out += ["", "## Category versions", "",
            "Each category version is closed by one task. The first link leads to its fixed formal statement.", "",
            "| Category version | Statement | Milestone |", "|---|---|---|"]
    for identifier, domain in versions.items():
        if identifier in placed:
            document, task = placed[identifier]
            link = "tasks.md" if document.feature == FIRST else f"../{document.feature}/tasks.md"
            milestone = f"[{task.milestone}]({link})"
        else:
            raise ValueError(f"{identifier} ({domain}) is in no task document")
        out.append(f"| `{domain}` | [{identifier}](owner-tasks.md#{identifier.lower()}) | {milestone} |")
    out += ["", VIEW_END]
    return "\n".join(out)


def replace_view(text, view):
    if text.count(VIEW_START) != 1 or text.count(VIEW_END) != 1:
        raise ValueError(f"{WORKFLOW_PATH} must hold one derived view block")
    before, rest = text.split(VIEW_START, 1)
    return before + view + rest.split(VIEW_END, 1)[1]


def check(root, write=False):
    documents = load_documents(root)
    validate(root, documents)
    path = root / WORKFLOW_PATH
    text = read(path)
    current = replace_view(text, render(root, documents))
    if write:
        path.write_text(current, encoding="utf-8")
    elif current != text:
        raise ValueError(f"{WORKFLOW_PATH} is stale relative to the task documents; run --write")
    return documents


FIXTURE = {
    f"{FEATURE}/tasks.md": """# Tasks for [first](https://github.com/dzackgarza/cas-dsl/issues/2)

<!-- itree-task-document:v1:start -->
## Milestone v1.1: a sum
Deliverable: the sum is printed.
Inspect: run it.
Acceptance: just accept

### Unit 1: T001
Paths: a.lean
Budget: 2h
- [ ] T001 id = "T001"
    order = 0
    prerequisites = ["dzackgarza/lean-categories#9:T007"]
    requirements = ["FR-001"]
    evidence = {"pending": "output"}
    goals = []
    description = "Write the sum. Role: core. Full text: [records/v1.1.md](records/v1.1.md), section T001."
    acceptance = "just accept"

### Unit 2: T002
Paths: b.cas
Budget: 1h
- [ ] T002 id = "T002"
    order = 1
    prerequisites = ["T001"]
    requirements = ["FR-001", "R1"]
    evidence = {"pending": "output"}
    goals = []
    description = "Seal the sum. Role: test."
    acceptance = "just accept"
<!-- itree-task-document:v1:end -->
""",
    f"{FEATURE}/records/v1.1.md": "# Milestone v1.1: a sum\n\n## T001: Write the sum\n",
    f"{FEATURE}/spec.md": "- **FR-001**: sums.\n",
    f"{FEATURE}/quickstart.md": "### T001\n\nOne sum.\n",
    f"{FEATURE}/owner-tasks.md": "### T004\n\n**Domain:** `cat.sets@0`.\n",
    f"{FEATURE}/workflow.md": f"# Workflow\n\n{VIEW_START}\n{VIEW_END}\n",
    "specs/002-version-2/tasks.md": """# Tasks for [second](https://github.com/dzackgarza/cas-dsl/issues/5)

<!-- itree-task-document:v1:start -->
## Milestone v2.1: sets
Deliverable: sets.
Inspect: run it.
Acceptance: just accept

### Unit 1: T004
Paths: c.cas
Budget: 1h
- [ ] T004 id = "T004"
    order = 0
    prerequisites = ["dzackgarza/cas-dsl#2:T002"]
    requirements = ["FR-001"]
    evidence = {"pending": "output"}
    goals = []
    description = "Close the version. Role: integration."
    acceptance = "just accept"
<!-- itree-task-document:v1:end -->
""",
    "specs/002-version-2/spec.md": "- **FR-001**: sets.\n",
    REGISTER_PATH: "**R1. One.** Text.\n",
}


def self_test():
    first, second = f"{FEATURE}/tasks.md", "specs/002-version-2/tasks.md"
    controls = [
        (first, '["FR-001", "R1"]', "[]", "T002 names no requirement"),
        (first, '["FR-001", "R1"]', '["FR-099"]', "T002 names FR-099"),
        (first, '["T001"]', '["T009"]', "T002 requires missing T009"),
        (first, '["dzackgarza/lean-categories#9:T007"]', '["T002"]', "T001 requires T002, which does not precede it"),
        (first, "    order = 1\n", "    order = 2\n", "order 2 is not its position 1"),
        (first, "### Unit 2: T002", "### Unit 1: T002", "repeated unit 1"),
        (first, "Budget: 2h", "Budget: 9h", "needs a Budget of at most 4h"),
        (first, "Inspect: run it.\n", "", "does not declare Inspect"),
        (first, "\n### Unit 2", "\n- [ ] note\n### Unit 2", "expected one complete eight-line task item"),
        (first, "\n", "\r\n", "must use LF line endings"),
        (first, "Write the sum. Role", "Write a sum. Role", "is stale relative to"),
        (second, "#2:T002", "#2:T004", "which no document holds"),
        (second, "T004", "T002", "T002 is in"),
        (f"{FEATURE}/records/v1.1.md", "## T001", "## T003", "has no section T001"),
        (f"{FEATURE}/owner-tasks.md", "T004", "T005", "is in no task document"),
        (f"{FEATURE}/workflow.md", "Write the sum", "Write it", "is stale relative to"),
    ]
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        for name, text in FIXTURE.items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text, encoding="utf-8")
        check(root, write=True)
        check(root)
        for name, old, new, message in controls:
            original = read(root / name)
            changed = original.replace(old, new)
            if changed == original:
                raise AssertionError(f"self-test could not locate {old!r}")
            (root / name).write_bytes(changed.encode("utf-8"))
            try:
                check(root)
            except ValueError as error:
                if message not in str(error):
                    raise AssertionError(f"expected {message!r}, got {error}") from error
            else:
                raise AssertionError(f"self-test was not rejected: {message}")
            (root / name).write_text(original, encoding="utf-8")
        check(root)
    return f"self-test ok: {len(controls)} negative controls"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    options = parser.parse_args()
    if options.self_test:
        print(self_test())
        return 0
    try:
        documents = check(options.root.resolve(), options.write)
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    tasks = sum(len(document.tasks) for document in documents)
    verb = "Wrote the view of" if options.write else "Validated"
    print(f"{verb} {tasks} task records in {len(documents)} documents")
    return 0


if __name__ == "__main__":
    sys.exit(main())
