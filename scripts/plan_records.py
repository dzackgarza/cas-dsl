"""Task records of the plan: the parser of record files and the renderer of itree v1 task documents.

A record file `specs/<feature>/records/<name>.md` holds milestones and tasks in this shape:

    # Milestone v1.4: <title>          (or `# Milestone {V3-SYM.1}: <title>` before numbering)
    Deliverable: …                     Inspect: …      Acceptance: just …
    ## T202: <title>
    Role: test                         and the fields of TASK_FIELDS, one per line
    ### Write  …                       ### Accept  …

`plan_versions.py` uses this module; it has no command of its own.
"""
from __future__ import annotations

import json
import re
from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path

import check_plan

OWNER = check_plan.OWNER
MILESTONE_FIELDS = check_plan.FIELDS
BEFORE = "Before"  # optional: the milestone of the same document that a run must reach later than this one
TASK_FIELDS = (
    "Role", "Agent", "Budget", "Prerequisites", "Paths", "Focused preparation", "Formal milestone", "Leaves milestone",
    "Requirements", "Catalogue items", "Proves", "Category", "Scope",
)
# A correction is the task that a contribution review adds after the plan was made (check_plan.Task.planned).
ROLES = ("core", "test", "formalization", "contract", "leaf", "integration", "correction")
LABEL = r"\{V\d-[A-Z0-9-]+(?:\.[A-Z]?\d+[a-z]?)?\}"
MILESTONE_HEADING = re.compile(rf"# Milestone ({LABEL}|v\d+\.\d+[a-z]?): (.+)")
TASK_HEADING = re.compile(rf"## ({check_plan.TASK_ID}): (.+)")
NOTICE = (
    "The tasks below are the authority for the work of this feature. {origin} Boxes and evidence are changed by the "
    "workflow only; ids are never reused. The [roadmap]({roadmap}) lists the milestones of all versions, and "
    "[plan/milestones.tsv]({milestones}) has one row for each milestone with its title, its features and its task counts. "
    "The repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point."
)
PLAN_URL = "https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/"

Key = tuple[str, str, str]  # repository, feature directory, task id


@dataclass
class Planned:
    """One task ready for a task document."""

    id: str
    title: str
    role: str
    budget: float
    paths: list[str]
    acceptance: str
    body: str = ""
    prerequisites: list[Key] = field(default_factory=list)
    requirements: list[str] = field(default_factory=list)
    items: list[str] = field(default_factory=list)
    preparation: str = ""  # the just recipe that the workflow runs before the focused tests of the unit


@dataclass
class Section:
    number: str
    title: str
    fields: dict[str, str]
    tasks: list[Planned] = field(default_factory=list)

    @property
    def hours(self) -> float:
        return sum(task.budget for task in self.tasks)


@dataclass
class Record:
    id: str
    title: str
    fields: dict[str, str]
    write: str
    accept: str
    file: str

    @property
    def budget(self) -> float:
        match = re.match(r"(\d+(?:\.\d+)?)\s*h", self.fields.get("Budget", ""))
        return float(match[1]) if match else 0.0

    @property
    def role(self) -> str:
        return self.fields.get("Role", "").split()[0].lower() if self.fields.get("Role") else ""


@dataclass
class RecordMilestone:
    label: str
    title: str
    fields: dict[str, str]
    tasks: list[Record]


class RecordError(ValueError):
    """A record file or a reference in it does not have the required form."""


def _outside_fences(text: str):
    """The lines of a Markdown text with a flag that is true inside a fenced block."""
    fence = ""
    for line in text.splitlines():
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        inside = bool(fence)
        if mark and not fence:
            fence, inside = mark[1], True
        elif mark and mark[1].startswith(fence) and line.strip() == mark[1]:
            fence = ""
        yield line, inside


def parse_records(text: str, file: str) -> tuple[list[RecordMilestone], list[Record]]:
    """Milestones with their tasks, and the tasks that stand before any milestone heading."""
    milestones: list[RecordMilestone] = []
    loose: list[Record] = []
    task: Record | None = None
    part = ""  # "", "fields", "write", "accept"
    buffers: dict[str, list[str]] = {}

    def close() -> None:
        if task is not None:
            task.write = "\n".join(buffers.get("write", [])).strip()
            task.accept = "\n".join(buffers.get("accept", [])).strip()

    for line, fenced in _outside_fences(text):
        if not fenced and (heading := MILESTONE_HEADING.fullmatch(line.rstrip())):
            close()
            task, part = None, "fields"
            milestones.append(RecordMilestone(heading[1], heading[2].strip(), {}, []))
        elif not fenced and (heading := TASK_HEADING.fullmatch(line.rstrip())):
            close()
            task, part, buffers = Record(heading[1], heading[2].strip().rstrip("."), {}, "", "", file), "fields", {}
            (milestones[-1].tasks if milestones else loose).append(task)
        elif not fenced and line.startswith("# Milestone"):
            raise RecordError(f"{file}: milestone heading not understood: {line}")
        elif not fenced and re.match(r"### (Write|Accept)\b", line) and task:
            part = line.split()[1].lower()
        elif part == "fields":
            name, colon, value = line.partition(":")
            known = TASK_FIELDS if task else [*MILESTONE_FIELDS, BEFORE]
            if colon and name in known:
                (task or milestones[-1]).fields[name] = value.strip()
        elif part in ("write", "accept"):
            buffers.setdefault(part, []).append(line)
    close()
    for milestone in milestones:
        missing = [name for name in MILESTONE_FIELDS if not milestone.fields.get(name)]
        if missing:
            raise RecordError(f"{file}: milestone {milestone.label} lacks {', '.join(missing)}")
        if not milestone.tasks:
            raise RecordError(f"{file}: milestone {milestone.label} has no task")
    for record in loose + [entry for milestone in milestones for entry in milestone.tasks]:
        missing = [name for name in ("Role", "Budget", "Prerequisites", "Paths") if not record.fields.get(name)]
        if missing:
            raise RecordError(f"{file}: {record.id} lacks {', '.join(missing)}")
        if record.role not in ROLES:
            raise RecordError(f"{file}: {record.id} has the unknown role {record.fields['Role']}")
        if not 0 < record.budget <= check_plan.UNIT_HOURS:
            raise RecordError(f"{file}: {record.id} has the budget {record.fields['Budget']}")
        if not record.accept:
            raise RecordError(f"{file}: {record.id} has no `### Accept` text")
    return milestones, loose


def split_list(value: str) -> list[str]:
    """Comma-separated entries outside parentheses and braces; `none` and prose about none give []."""
    entries, depth, current = [], 0, ""
    for character in value:
        depth += (character in "({[") - (character in ")}]")
        if character == "," and depth == 0:
            entries.append(current)
            current = ""
        else:
            current += character
    entries.append(current)
    cleaned = [entry.strip().strip("`").rstrip(".").strip() for entry in entries]
    return [] if cleaned[0].lower().startswith("none") else [entry for entry in cleaned if entry]


def expand_braces(path: str) -> list[str]:
    """`a/{0,1}.cas` as `a/0.cas`, `a/1.cas`: the Paths line separates its entries by commas."""
    match = re.search(r"\{([^{}]*,[^{}]*)\}", path)
    if not match:
        return [path]
    return [
        result
        for option in match[1].split(",")
        for result in expand_braces(path[:match.start()] + option.strip() + path[match.end():])
    ]


@dataclass
class Issues:
    """plan/issues.tsv: the owning issue and the name of every feature document."""

    rows: dict[tuple[str, str], tuple[int, str]]

    @classmethod
    def read(cls, path: Path) -> "Issues":
        rows = {}
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines()[1:], start=1):
            repo, feature, issue, name = line.split("\t")
            rows[repo, feature] = (int(issue) or check_plan.PLACEHOLDER_ISSUE + number, name)
        return cls(rows)

    def feature(self, repo: str, prefix: str) -> str:
        found = [feature for owner, feature in self.rows if owner == repo and feature.startswith(prefix)]
        if len(found) != 1:
            raise RecordError(f"{repo} {prefix}: {len(found)} features in plan/issues.tsv")
        return found[0]

    def titled(self, text: str, repo: str, feature: str) -> str:
        """A hand-written task document whose title links to issue 0 or to an earlier placeholder gets the listed number."""
        first, _, rest = text.partition("\n")
        number = self.rows.get((repo, feature), (0, ""))[0]
        found = re.search(r"/issues/(\d+)\)$", first)
        if number and found and (int(found[1]) == 0 or int(found[1]) >= check_plan.PLACEHOLDER_ISSUE):
            first = f"{first[:found.start()]}/issues/{number})"
        return f"{first}\n{rest}"

    def reference(self, key: Key, repo: str, feature: str) -> str:
        """How a task of (repo, feature) cites the task `key`."""
        if key[:2] == (repo, feature):
            return key[2]
        if key[:2] not in self.rows:
            raise RecordError(f"{key[0]} {key[1]} is not in plan/issues.tsv")
        return f"{OWNER}/{key[0]}#{self.rows[key[:2]][0]}:{key[2]}"


@dataclass
class Index:
    """Every known task of every repository, by feature and milestone section."""

    issues: Issues
    sections: dict[tuple[str, str], dict[str, list[str]]] = field(default_factory=dict)
    partial: bool = False  # drop a reference to a milestone that has no records yet, and note it
    dropped: list[str] = field(default_factory=list)
    items: dict[str, Key] = field(default_factory=dict)  # catalogue item -> the task that formalizes it

    def add(self, repo: str, feature: str, number: str, tasks: list[str]) -> None:
        self.sections.setdefault((repo, feature), {}).setdefault(number, []).extend(tasks)

    def _home(self, repo: str, identifier: str, feature: str) -> str:
        homes = [name for (owner, name), numbers in self.sections.items()
                 if owner == repo and any(identifier in tasks for tasks in numbers.values())]
        if feature and (feature in homes or repo != "cas-dsl"):
            return feature  # a bare id belongs to its own feature; only cas-dsl numbers its tasks across features
        if len(homes) == 1:
            return homes[0]
        if not homes and repo == "cas-dsl":
            # A cas-dsl task id determines its feature; version 1 holds every id not placed later.
            return self.issues.feature(repo, "001")
        raise RecordError(f"{repo} {identifier}: found in {len(homes)} features; name the feature")

    def section(self, repo: str, number: str, feature: str = "") -> tuple[str, str]:
        """(feature, section) of the last section of `repo` that has this milestone number."""
        wanted = re.fullmatch(r"(v\d+\.\d+)([a-z]?)", number)
        found = [
            (name, candidate) for (owner, name), numbers in self.sections.items()
            for candidate in numbers
            if owner == repo and name.startswith(feature)
            and (candidate == number or (not wanted[2] and re.fullmatch(re.escape(number) + "[a-z]", candidate)))
        ]
        if not found:
            raise RecordError(f"{repo} {feature + ' ' if feature else ''}{number}: no such milestone")
        return max(found, key=lambda entry: (entry[0], entry[1]))

    def resolve(self, value: str, repo: str, feature: str, items: Iterable[str] = ()) -> list[Key]:
        """The tasks named by a `Prerequisites:` line of a record of (repo, feature).

        The entry `catalogue items` stands for the task that formalizes each entry of the line `Catalogue items:`.
        A milestone would stand for its last task, which can have another subject.
        """
        keys = []
        for entry in split_list(value):
            if entry == "catalogue items":
                if unknown := [item for item in items if item not in self.items]:
                    raise RecordError(f"{repo} {feature}: no task formalizes {', '.join(unknown)}")
                keys += [self.items[item] for item in items]
                continue
            entry = re.sub(r"\s*\(.*\)$", "", entry)
            if " published at " in entry:
                continue
            match = re.fullmatch(rf"(?:([a-z][\w-]*)\s+)?(?:(\d{{3}})[\w-]*\s+)?(?:({check_plan.TASK_ID})|(v\d+\.\d+[a-z]?))", entry)
            if not match and self.partial and re.search(LABEL, entry):
                self.dropped.append(f"{repo} {feature}: prerequisite {entry} is left out: the scope has no milestone")
                continue
            if not match:
                raise RecordError(f"{repo} {feature}: prerequisite not understood: {entry}")
            try:
                keys.append(self._named_task(match, repo, feature))
            except RecordError as error:
                if not self.partial:
                    raise RecordError(f"{repo} {feature}: {error}") from error
                self.dropped.append(f"{repo} {feature}: prerequisite {entry} is left out: {error}")
        return list(dict.fromkeys(keys))

    def _named_task(self, match: re.Match, repo: str, feature: str) -> Key:
        """The task of an entry `[repository] [feature] T…`, or the last task of `[repository] [feature] v…`."""
        owner = match[1] or repo
        if match[4]:
            home, number = self.section(owner, match[4], match[2] or "")
            tasks = self.sections[owner, home][number]
            if not tasks:
                raise RecordError(f"{owner} {number}: the milestone has no task yet; name the task that is needed")
            return owner, home, tasks[-1]
        home = self.issues.feature(owner, match[2]) if match[2] else self._home(owner, match[3], feature if owner == repo else "")
        return owner, home, match[3]


def planned_task(record: Record, index: Index, repo: str, feature: str, extra: tuple[str, str] | None = None) -> Planned:
    """The task of a record. `extra` gives the default formal and leaves milestones of a cas-dsl task."""
    fields = dict(record.fields)
    if extra:
        fields.setdefault("Formal milestone", extra[0])
        fields.setdefault("Leaves milestone", extra[1])
    for name in ("Formal milestone", "Leaves milestone"):  # a task stands for the milestone that publishes it
        if named := re.fullmatch(rf"(\S+) (\d{{3}}) ({check_plan.TASK_ID})\.?", fields.get(name, "")):
            home = index.sections.get((named[1], index.issues.feature(named[1], named[2])), {})
            fields[name] = next((f"{named[1]} {named[2]} {number}" for number, tasks in home.items() if named[3] in tasks), fields[name])
    items = [re.split(r"\s", entry)[0] for entry in split_list(fields.get("Catalogue items", "none"))]
    items = [entry for entry in items if re.fullmatch(r"[\w-]+\.[\w*-]+", entry)]
    parts = []
    if fields.get("Agent"):
        parts.append(f"Agent: {fields['Agent'].rstrip('.')}.")
    if fields.get("Proves"):
        parts.append(f"Proves: {fields['Proves'].rstrip('.')}.")
    links = [f"{name}: {fields[name].rstrip('.')}" for name in ("Formal milestone", "Leaves milestone") if fields.get(name)]
    text = f"Full text: [records/{record.file}](records/{record.file}), section {record.id}."
    if links:
        parts += [text, "; ".join(links) + "."]
    else:
        parts.append(text)
    return Planned(
        record.id, record.title, record.role, record.budget,
        [path for entry in split_list(fields["Paths"]) for path in expand_braces(re.sub(r"\s*\(.*\)$", "", entry).strip("`"))],
        record.accept, " ".join(parts),
        index.resolve(fields["Prerequisites"], repo, feature, items),
        [re.split(r"\s", entry)[0] for entry in split_list(fields.get("Requirements", "none"))],
        items,
        fields.get("Focused preparation", ""),
    )


def describe(task: Planned) -> str:
    """The description member: title, role and items in the form that check_plan.py reads, then the body."""
    parts = [f"{task.title}.", f"Role: {task.role}."]
    if task.items:
        parts.append("Items: " + ", ".join(entry if "`" in entry else f"`{entry}`" for entry in task.items) + ".")
    return " ".join([*parts, task.body]).strip()


def hours(value: float) -> str:
    return f"{value:g}h"


def number_key(number: str) -> tuple[int, int, str]:
    match = re.fullmatch(r"v(\d+)\.(\d+)([a-z]?)", number)
    if not match:
        raise RecordError(f"{number} is not a milestone number; run `plan_versions.py generate` before `render`")
    return int(match[1]), int(match[2]), match[3]


def in_order(sections: list[Section]) -> list[Section]:
    """The sections by milestone number; one with the field `Before` stands directly before the milestone it names.

    A run takes the first unfinished task of a document, so a milestone that others wait for can need an earlier place
    than its number gives.
    """
    ordered = sorted((s for s in sections if BEFORE not in s.fields), key=lambda s: number_key(s.number))
    for section in sorted((s for s in sections if BEFORE in s.fields), key=lambda s: number_key(s.number)):
        places = [i for i, other in enumerate(ordered) if other.number == section.fields[BEFORE]]
        if not places:
            raise RecordError(f"{section.number} stands before {section.fields[BEFORE]}, which is no milestone placed by its number")
        ordered.insert(places[0], section)
    return ordered


def recorded_state(text: str) -> dict[str, tuple[bool, object]]:
    """Checkbox and evidence of every task of an existing document."""
    document = check_plan.parse_document(text, "", "")
    return {task.id: (task.done, task.evidence) for task in document.tasks}


def render_document(
    repo: str, feature: str, sections: list[Section], issues: Issues, origin: str,
    state: dict[str, tuple[bool, object]] | None = None,
) -> str:
    issue, name = issues.rows[repo, feature]
    state = state or {}
    out = [
        f"# Tasks for [{name}](https://github.com/{OWNER}/{repo}/issues/{issue})", "",
        NOTICE.format(origin=origin, roadmap=PLAN_URL + "roadmap.md", milestones=PLAN_URL + "plan/milestones.tsv"), "", check_plan.START.rstrip("\n"),
    ]
    position = 0
    for section in sections:
        out.append(f"## Milestone {section.number}: {section.title}")
        out += [f"{label}: {section.fields[label]}" for label in MILESTONE_FIELDS]
        out.append("")
        for task in section.tasks:
            done, evidence = state.get(task.id, (False, None))
            evidence = evidence or {"pending": "Output of the acceptance commands at the commit of this task."}
            members = {
                "order": position,
                "prerequisites": [issues.reference(key, repo, feature) for key in task.prerequisites],
                "requirements": task.requirements,
                "evidence": evidence,
                "goals": [],
                "description": describe(task),
                "acceptance": task.acceptance,
            }
            position += 1
            out += [
                f"### Unit {position}: {task.id}",
                f"Paths: {', '.join(task.paths)}",
                *([f"Focused preparation: {task.preparation}"] if task.preparation else []),
                f"Budget: {hours(task.budget)}",
                f'- [{"x" if done else " "}] {task.id} id = "{task.id}"',
                *(f"    {label} = {json.dumps(value, ensure_ascii=False)}" for label, value in members.items()),
                "",
            ]
    out.append(check_plan.END)
    return "\n".join(out) + "\n"


def without_state(text: str) -> str:
    """A task document with every box empty and every evidence value removed, for comparison."""
    text = re.sub(r"(?m)^- \[x\]", "- [ ]", text)
    return re.sub(r"(?m)^    evidence = .*$", "    evidence =", text)
