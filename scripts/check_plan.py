"""Check the task documents of all repositories of the project as one plan.

    python3 scripts/check_plan.py --repo cas-dsl=. --repo lean-categories=../lean-categories \\
        --repo lean-cas-dsl-leaf-contracts=../lean-cas-dsl-leaf-contracts \\
        --repo lean-cas-dsl-leaves=../lean-cas-dsl-leaves [--repo ai=../ai] [--catalogue DIR]

The program reads every `specs/<feature>/tasks.md` and prints totals per version, then one line
per finding. It exits 1 when there is a finding. It changes no file.

The allocator of the workflow in dzackgarza/ai decides which task may start, and it refuses a plan
that breaks its own rules, for example a checked task after an unfinished one. Those rules have one
source, the program `flow` built from `spec-kit/workflows/formal`. This program runs it on all given
task lists as one plan and reports its refusal as a finding. `flow` fetches the published task lists
of the repositories that prerequisites name.
"""
from __future__ import annotations

import argparse
import collections
import fnmatch
import json
import math
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from graphlib import TopologicalSorter
from pathlib import Path

OWNER = "dzackgarza"
START = "<!-- itree-task-document:v1:start -->\n"
END = "<!-- itree-task-document:v1:end -->"
TASK_ID = r"T[0-9]+[a-z]?"
TITLE = re.compile(rf"# Tasks for \[(?P<name>[^\n]+)\]\(https://github\.com/{OWNER}/(?P<repo>[^/\s]+)/issues/(?P<issue>\d+)\)")
RENDERED_TITLE = re.compile(
    rf"# (?:Tasks for )?(?P<name>.+) \[{OWNER}/(?P<repo>[^/\s#]+)#(?P<issue>\d+)\]"
    rf"\(https://github\.com/{OWNER}/(?P=repo)/issues/(?P=issue)\)"
)
FIRST = re.compile(rf"^- \[(?P<state>[ x])\] (?P<visible>{TASK_ID}) id = (?P<raw>[^\r\n]+)\n$")
MEMBER = re.compile(r"^    (?P<name>[a-z]+) = (?P<raw>[^\r\n]+)\n$")
MEMBERS = ("order", "prerequisites", "requirements", "evidence", "goals", "description", "acceptance")
QUALIFIED = re.compile(rf"([^/\s]+)/([^/\s#]+)#([1-9][0-9]*):({TASK_ID})")
UNIT = re.compile(r"### Unit (\S+): (.+)")
MILESTONE = re.compile(r"## Milestone (\S+): (.+)")
BUDGET = re.compile(r"Budget: (\d+(?:\.\d+)?)h")
TOKEN_FIELD = "Token budget"
MILESTONE_NUMBER = re.compile(r"v(\d+)\.(\d+)([a-z]?)")
FIELDS = ("Deliverable", "Inspect", "Acceptance")
FLOW = Path("spec-kit/workflows/formal/.lake/build/bin/flow")
EVIDENCE_KINDS = ("issue_comment", "commit", "pull_request", "documented_test")
UNIT_HOURS = 4
MILESTONE_HOURS = 48
PLAN_FEATURES = {"ai": {"050"}, "ai-review-ci": {"005"}}
PLACEHOLDER_ISSUE = 90000
PLANNING_VERBS = {"decide", "plan", "specify", "investigate", "design", "explore", "research"}
ORIGINAL_TASKS = {f"T{n:03d}" for n in range(1, 194)} - {"T152"}
ROLES = ("formalization", "test", "contract", "leaf")
PLAN = "specs/001-categorical-research-language/plan"
EXEMPTIONS = f"{PLAN}/test-exemptions.tsv"
REGISTER = "docs/owner-requirements.md"
FIRST_FEATURE = "001-categorical-research-language"
PIN_FILES = {"lakefile.lean", "lakefile.toml", "lake-manifest.json", "leaves.pin", "contract.pin"}
UNPINNED = {"lean-categories"}
STRUCTURAL = re.compile(
    r"(?:it is |w is )?(?:the )?(?:identity|identities|identical|projections?|forget|relabel|reindex|nothing|none|no comput)[^;.]*\.?$"
    r"|(?:total|all|immediate|direct|trivial|definitional)\.?$|as [\w-]+\.[\w-]+\.?$|not computable", re.I)


@dataclass
class Task:
    id: str
    repo: str
    feature: str
    done: bool = False
    prerequisites: list[str] = field(default_factory=list)
    requirements: list[str] = field(default_factory=list)
    evidence: object = None
    description: str = ""
    acceptance: str = ""
    unit: str = ""
    milestone: str = ""
    budget: float = 0.0
    paths: list[str] = field(default_factory=list)
    token_budget: int | None = None

    @property
    def key(self) -> tuple[str, str, str]:
        return self.repo, self.feature, self.id

    @property
    def planned(self) -> float:
        """The planned hours. A finished correction has none: a contribution review added it after the plan was made,
        and its commit reports its hours as used hours. An open correction is still work to plan."""
        return 0.0 if self.done and re.search(r"\bRole: correction\b", self.description) else self.budget


@dataclass
class Document:
    repo: str
    feature: str
    issue: int = 0
    name: str = ""
    wrapped: bool = False
    tasks: list[Task] = field(default_factory=list)
    milestones: dict[str, dict] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)


def _no_duplicate_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON key")
    return result


def _read_json(raw: str):
    return json.loads(raw, object_pairs_hook=_no_duplicate_keys)


def _strings(value) -> bool:
    return isinstance(value, list) and all(isinstance(entry, str) and entry for entry in value)


def _parse_task(lines: list[str], position: int, repo: str, feature: str) -> Task:
    """One eight-line item of an itree v1 task document; raises ValueError with the reason."""
    first = FIRST.fullmatch(lines[0])
    if not first or len(lines) != 8:
        raise ValueError(f"item {position}: expected one complete eight-line task item")
    identifier = _read_json(first["raw"])
    if not isinstance(identifier, str) or not re.fullmatch(TASK_ID, identifier):
        raise ValueError(f"item {position}: the id is not a T… JSON string")
    if identifier != first["visible"]:
        raise ValueError(f"{identifier}: visible id {first['visible']} differs")
    values = {}
    for line, name in zip(lines[1:], MEMBERS):
        member = MEMBER.fullmatch(line)
        if not member or member["name"] != name:
            raise ValueError(f"{identifier}: expected the member `{name}`")
        try:
            values[name] = _read_json(member["raw"])
        except ValueError as error:
            raise ValueError(f"{identifier}: {name}: {error}") from error
    if values["order"] != position or isinstance(values["order"], bool):
        raise ValueError(f"{identifier}: order {values['order']} is not its position {position}")
    if not isinstance(values["prerequisites"], list):
        raise ValueError(f"{identifier}: prerequisites is not an array")
    for reference in values["prerequisites"]:
        if not isinstance(reference, str) or not (
            re.fullmatch(TASK_ID, reference) or QUALIFIED.fullmatch(reference)
        ):
            raise ValueError(f"{identifier}: malformed prerequisite {reference!r}")
    if values["requirements"] and not _strings(values["requirements"]):
        raise ValueError(f"{identifier}: requirements is not an array of nonempty strings")
    evidence = values["evidence"]
    pending = isinstance(evidence, dict) and list(evidence) == ["pending"] and isinstance(evidence["pending"], str) and evidence["pending"]
    resolved = isinstance(evidence, dict) and list(evidence) == ["resolved"] and isinstance(evidence["resolved"], list) and evidence["resolved"]
    if not pending and not resolved:
        raise ValueError(f"{identifier}: evidence holds neither pending text nor resolved references")
    if resolved and any(not isinstance(entry, dict) or entry.get("kind") not in EVIDENCE_KINDS for entry in resolved):
        raise ValueError(f"{identifier}: unknown evidence kind")
    goals = values["goals"]
    if not isinstance(goals, list) or any(not isinstance(goal, dict) or set(goal) != {"id", "rationale"} for goal in goals):
        raise ValueError(f"{identifier}: a goal needs exactly id and rationale")
    if not isinstance(values["description"], str) or not isinstance(values["acceptance"], str):
        raise ValueError(f"{identifier}: description and acceptance must be strings")
    return Task(
        identifier, repo, feature, first["state"] == "x", values["prerequisites"], values["requirements"],
        evidence, values["description"], values["acceptance"],
    )


def read_token_budget(value: str) -> int:
    if not re.fullmatch(r"[1-9][0-9]*", value):
        raise ValueError(f"{TOKEN_FIELD} must be a positive integer")
    return int(value)


def parse_document(text: str, repo: str, feature: str) -> Document:
    """The itree v1 rules and the unit and milestone rules of the workflow, as one parser."""
    document = Document(repo, feature)
    if START not in text and END not in text:
        return document
    document.wrapped = True
    if text.count(START) != 1 or text.count(END) != 1 or text.index(END) < text.index(START):
        document.errors.append("expected exactly one v1 document wrapper")
        return document
    first_line = text.split("\n", 1)[0]
    title = TITLE.fullmatch(first_line) or RENDERED_TITLE.fullmatch(first_line)
    if title:
        document.issue, document.name = int(title["issue"]), title["name"]
        if title["repo"] != repo:
            document.errors.append(f"the title links to an issue of {title['repo']}")
    else:
        document.errors.append("the first line needs a title and a consistent issue link")

    lines = text[text.index(START) + len(START):text.index(END)].splitlines(keepends=True)
    milestone = unit = ""
    unit_tasks: dict[str, list[str]] = {}
    unit_members: dict[str, list[str]] = {}
    unit_paths: dict[str, list[str]] = {}
    unit_budget: dict[str, float] = {}
    token_budgets: dict[str, int] = {}
    unit_milestone: dict[str, str] = {}
    cursor = 0
    while cursor < len(lines):
        line = lines[cursor].rstrip("\n")
        if line.startswith("- ["):
            try:
                task = _parse_task(lines[cursor:cursor + 8], len(document.tasks), repo, feature)
            except ValueError as error:
                document.errors.append(str(error))
                return document
            if not unit:
                document.errors.append(f"{task.id} has no unit heading")
            unit_members.setdefault(unit, []).append(task.id)
            task.unit, task.milestone = unit, milestone
            document.tasks.append(task)
            cursor += 8
            continue
        if heading := MILESTONE.fullmatch(line):
            milestone, unit = heading[1], ""
            if milestone in document.milestones:
                document.errors.append(f"repeated milestone {milestone}")
            document.milestones[milestone] = {"title": heading[2], "fields": {}, "units": []}
        elif heading := UNIT.fullmatch(line):
            unit = heading[1]
            if unit in unit_tasks:
                document.errors.append(f"repeated unit {unit}")
            unit_tasks[unit] = [entry.strip() for entry in heading[2].split(",")]
            unit_milestone[unit] = milestone
            if milestone:
                document.milestones[milestone]["units"].append(unit)
        elif unit and line.startswith("Paths:") and unit not in unit_paths:
            unit_paths[unit] = [entry.strip() for entry in line[6:].split(",") if entry.strip()]
        elif unit and (budget := BUDGET.fullmatch(line)):
            unit_budget[unit] = float(budget[1])
        elif line.startswith(f"{TOKEN_FIELD}:"):
            if not unit or len(unit_tasks[unit]) != 1 or unit in unit_members:
                document.errors.append(f"{TOKEN_FIELD} must precede the single task of its unit")
            elif unit in token_budgets:
                document.errors.append(f"unit {unit} repeats {TOKEN_FIELD}")
            else:
                try:
                    token_budgets[unit] = read_token_budget(line.partition(":")[2].strip())
                except ValueError as error:
                    document.errors.append(f"unit {unit}: {error}")
        elif milestone and not unit and ":" in line:
            name, value = line.split(":", 1)
            if name in FIELDS and value.strip():
                document.milestones[milestone]["fields"][name] = value.strip()
        cursor += 1

    seen = collections.Counter(task.id for task in document.tasks)
    document.errors += [f"duplicate task id {name}" for name, count in seen.items() if count > 1]
    for name, members in unit_tasks.items():
        if unit_members.get(name, []) != members:
            document.errors.append(f"unit {name} names {members} and holds {unit_members.get(name, [])}")
        if not unit_paths.get(name):
            document.errors.append(f"unit {name} declares no Paths")
    if document.milestones:
        for name, home in unit_milestone.items():
            if not home:
                document.errors.append(f"unit {name} is in no milestone")
            elif not 0 < unit_budget.get(name, 0) <= UNIT_HOURS:
                document.errors.append(f"unit {name} needs a Budget of at most {UNIT_HOURS}h")
        for name, entry in document.milestones.items():
            missing = [key for key in FIELDS if key not in entry["fields"]]
            if missing:
                document.errors.append(f"milestone {name} does not declare {', '.join(missing)}")
            if not entry["units"]:
                document.errors.append(f"milestone {name} has no unit")
            hours = math.fsum(unit_budget.get(member, 0) for member in entry["units"])
            if hours >= MILESTONE_HOURS:
                document.errors.append(f"milestone {name} plans {hours:g}h, expected less than {MILESTONE_HOURS}h")
    for task in document.tasks:
        size = len(unit_tasks.get(task.unit, [1]))
        task.budget = unit_budget.get(task.unit, 0) / size
        task.token_budget = token_budgets.get(task.unit)
        task.paths = unit_paths.get(task.unit, [])
    return document


def find_cycle(edges: dict) -> list:
    """A cycle of the directed graph as a list of nodes, or an empty list."""
    state: dict = {}
    for root in edges:
        if root in state:
            continue
        state[root], path, stack = 1, [root], [iter(edges.get(root, ()))]
        while stack:
            for node in stack[-1]:
                if state.get(node) == 1:
                    return path[path.index(node):] + [node]
                if node not in state:
                    state[node] = 1
                    path.append(node)
                    stack.append(iter(edges.get(node, ())))
                    break
            else:
                state[path.pop()] = 2
                stack.pop()
    return []


def role_and_items(description: str) -> tuple[str, list[str]]:
    """The role and the catalogue items that a description states as `Role: x.` and `Items: `a`, `b`.`"""
    role = re.search(r"\bRole: ([a-z]+)", description)
    listed = re.search(r"\bItems: (.*?)(?:\. |\.?$)", description, re.S)
    return (role[1] if role else ""), re.findall(r"`([\w-]+\.[\w-]+)`", listed[1]) if listed else []


def read_catalogue(directory: Path) -> dict[str, dict[str, str]]:
    """Item id -> its fields, with the category slug under `category`; items in file order."""
    items: dict[str, dict[str, str]] = {}
    for path in sorted(directory.glob("*.md")):
        current = key = None
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("### "):
                identifier = line[4:].split(":", 1)[0].strip()
                current, key = {"category": path.stem}, None
                items[identifier] = current
            elif current is not None and line.strip() and not line.startswith("#"):
                member = re.match(r"(kind|statement|as-functor|why|origin|compute|engines|formal|needs|test|from): ?(.*)$", line)
                if member:
                    key = member[1]
                    current[key] = member[2].strip()
                elif key:
                    current[key] += " " + line.strip()
            else:
                key = None if line.startswith("#") else key
    return items


def is_native(item: dict[str, str]) -> bool:
    return item.get("origin", "").startswith("native")


def catalogue_needs(items: dict[str, dict[str, str]]) -> dict[str, list[str]]:
    """Derived constructions also depend on the items named by their definition."""
    needs = {}
    for identifier, item in items.items():
        text = item.get("needs", "")
        if not is_native(item):
            text += " " + item.get("origin", "")
        named = [word.strip(".,;()`") for word in text.replace(",", " ").split()]
        needs[identifier] = [word for word in dict.fromkeys(named) if word in items]
    return needs


def allocation_rules(path: Path) -> list[tuple[str, str]]:
    rules = []
    for i, row in enumerate(path.read_text(encoding="utf-8").splitlines()[1:], start=2):
        if row.strip():
            fields = row.split("\t")
            if len(fields) != 2 or not all(fields):
                raise SystemExit(f"{path.name}:{i}: expected an item pattern and a scope")
            rules.append((fields[0], fields[1]))
    return rules


def catalogue_scope(identifier: str, category: str, rules: list[tuple[str, str]]) -> str:
    """The first matching item rule also applies to the slug of an unnumbered category."""
    numbered = re.match(r"\d{3}-", category)
    for pattern, target in rules:
        if pattern.startswith("group:"):
            continue
        if fnmatch.fnmatchcase(identifier, pattern) or (not numbered and fnmatch.fnmatchcase(category + ".x", pattern)):
            return target
    return ""


def catalogue_dependencies(items: dict[str, dict[str, str]], tasks: dict[tuple, Task], work: dict,
                           rules: list[tuple[str, str]]) -> list[str]:
    """One formalization of the general result must obtain all of its inputs together.

    Earlier special cases can use narrower hypotheses. A provider may be part of
    the same task, an earlier version or a transitive prerequisite.
    """
    needs = catalogue_needs(items)
    if cycle := find_cycle(needs):
        return ["catalogue cycle: " + " -> ".join(cycle)]
    bit = {name: 1 << i for i, name in enumerate(items)}
    proofs = collections.defaultdict(list)
    prior = set()
    available = {}
    for key in TopologicalSorter(work).static_order():
        mask = 0
        for provider in work.get(key, ()):
            mask |= available[provider]
        if key in tasks:
            task = tasks[key]
            role, listed = role_and_items(task.description)
            if role == "formalization":
                for name in listed:
                    mask |= bit.get(name, 0)
                    if task.milestone.startswith("v1."):
                        prior.add(name)
                    if name in items and "-version-" in task.feature:
                        proofs[name].append(key)
        available[key] = mask
    findings = []
    for name, keys in proofs.items():
        if name in prior and catalogue_scope(name, items[name]["category"], rules).startswith("v1."):
            continue
        required = sum(bit[d] for d in needs[name])
        if all(available[key] & required != required for key in keys):
            missing = [d for d in needs[name] if any(not available[key] & bit[d] for key in keys)]
            findings.append(f"catalogue {name}: no formalization reaches the required {', '.join(missing)}")
    return findings


def is_computable(item: dict[str, str]) -> bool:
    return not item.get("compute", "").lower().startswith("not computable")


def is_structural(item: dict[str, str]) -> bool:
    """A native item without an algorithm: a theorem, an equation between routes, or a functor that copies its input.

    The route list of the contract names these functors, and the kernel applies them; no backend is asked."""
    if not re.match(r"none\b", item.get("engines", "none").strip() or "none", re.I):
        return False
    return item.get("kind") in ("theorem", "cell") or bool(STRUCTURAL.match(item.get("compute", "").strip()))


def roles_of(item: dict[str, str]) -> list[str]:
    """The roles that must deliver a catalogue item."""
    roles = ["formalization", "test"]
    if is_native(item) and not is_structural(item):
        roles.append("contract")
        if is_computable(item):
            roles.append("leaf")
    return roles


def read_exemptions(path: Path) -> dict[str, dict[str, str]]:
    """Rule -> task (`repository feature-number id`) -> reason. A row without a reason is an error."""
    result: dict[str, dict[str, str]] = {"test": {}, "pin": {}}
    if not path.is_file():
        return result
    for line in path.read_text(encoding="utf-8").splitlines()[1:]:
        if not line.strip() or line.startswith("#"):
            continue
        task, rule, reason = [*line.split("\t"), "", ""][:3]
        if rule not in result or not reason.strip():
            raise SystemExit(f"{path.name}: the row of {task} needs the rule `test` or `pin` and a reason")
        result[rule][task] = reason
    return result


def reaches(needs: dict, goal) -> set:
    """The nodes from which a node with the property `goal` is reached along `needs`."""
    users: dict = collections.defaultdict(list)
    for node, providers in needs.items():
        for provider in providers:
            users[provider].append(node)
    found = {node for node in needs if goal(node)}
    waiting = list(found)
    while waiting:
        for user in users[waiting.pop()]:
            if user not in found:
                found.add(user)
                waiting.append(user)
    return found


def order_findings(tasks: dict[tuple, "Task"], needs: dict, exemptions: dict[str, dict[str, str]]) -> list[str]:
    """Statements are sealed before the code that must satisfy them, and only the integration role changes pins."""
    findings = []
    role = {key: role_and_items(task.description)[0] for key, task in tasks.items()}
    name = {key: f"{key[0]} {key[1][:3]} {key[2]}" for key in tasks}
    after_test = reaches(needs, lambda key: role.get(key) == "test")
    used: set[tuple[str, str]] = set()
    for key, task in tasks.items():
        if not MILESTONE_NUMBER.fullmatch(task.milestone):
            continue
        if role[key] in ("leaf", "core") and key not in after_test:
            used.add(("test", name[key]))
            if name[key] not in exemptions["test"]:
                findings.append(f"{name[key]}: role {role[key]}, and no test task comes before it")
        if PIN_FILES & set(task.paths) and role[key] not in ("integration", "") and key[0] not in UNPINNED:
            used.add(("pin", name[key]))
            if name[key] not in exemptions["pin"]:
                findings.append(f"{name[key]}: role {role[key]}, and it changes {' '.join(sorted(PIN_FILES & set(task.paths)))}")
    for rule, rows in exemptions.items():
        findings += [f"test-exemptions.tsv: {task} needs no exemption of the rule `{rule}`" for task in rows if (rule, task) not in used]
    return findings


def requirement_ids(text: str) -> set[str]:
    return set(re.findall(r"(?<![\w-])(?:[A-Z]{1,4}-?\d+[a-z]?)(?![\w-])", text))


def load(repos: dict[str, Path], outputs: dict[tuple[str, str], str] | None = None) -> list[Document]:
    outputs = outputs or {}
    documents = []
    for repo, root in repos.items():
        paths = {str(p.relative_to(root)) for p in root.glob("specs/*/tasks.md")}
        paths.update(path for owner, path in outputs if owner == repo and path.endswith("/tasks.md"))
        for path in sorted(paths):
            text = outputs.get((repo, path))
            if text is None:
                text = (root / path).read_text(encoding="utf-8")
            documents.append(parse_document(text, repo, Path(path).parent.name))
    return documents


def sealed_pairs(pin: Task, issue: int) -> list[tuple[str, str]]:
    marker = f"Required test commits from {OWNER}/cas-dsl#{issue}: "
    _, _, declarations = pin.description.partition(marker)
    return re.findall(rf"({TASK_ID}) uses ({TASK_ID}(?:, {TASK_ID})*)", declarations)


def sealed_input_findings(root: Path, leaves: Document, cas: dict[int, Document],
                          held: dict | None = None, table: str | None = None) -> list[str]:
    """Check declared held inputs separately from published prerequisites."""
    path = root / "specs" / leaves.feature / "sealed-inputs.tsv"
    guard = f"{OWNER}/lean-cas-dsl-leaves#10:T611"
    pins = [t for t in leaves.tasks if guard in t.prerequisites
            or "Required test commits from " in t.description]
    if table is None:
        if not pins and not path.exists():
            return []
        if not path.is_file():
            return [f"{path}: missing held inputs"]
        table = path.read_text(encoding="utf-8")
    lines = table.splitlines()
    if lines[:1] != ["delivery\tpin\tbackend\tcas_issue\tsealed_task\tcas_delivery"]:
        return [f"{path}: wrong held input columns"]
    expected = set()
    backends = {t.id: t for t in leaves.tasks}
    binding = {t.id: t.prerequisites for t in leaves.tasks}
    sources = {(i, t.id): t for i, doc in cas.items() for t in doc.tasks}
    for pin in pins:
        issue = re.search(rf"Required test commits from {OWNER}/cas-dsl#([0-9]+): ", pin.description)
        if not issue:
            return [f"{path}: {pin.id} has no sealed input declaration"]
        pairs = sealed_pairs(pin, int(issue[1]))
        if not pairs:
            return [f"{path}: {pin.id} has no backend bindings"]
        downstream = reaches(binding, lambda identifier, target=pin.id: identifier == target)
        for backend, tests in pairs:
            task = backends.get(backend)
            if not task or task.milestone != pin.milestone or backend not in downstream:
                return [f"{path}: {backend} must wait for {pin.id} in {pin.milestone}"]
            for test in tests.split(", "):
                edge = (pin.milestone, pin.id, backend, issue[1], test)
                if edge in expected:
                    return [f"{path}: repeated declaration {edge}"]
                expected.add(edge)
                source = sources.get((int(issue[1]), test))
                if source and held is not None:
                    held.setdefault(pin.key, set()).add(source.key)
    for line in lines[1:]:
        fields = line.split("\t")
        if len(fields) != 6 or tuple(fields[:5]) not in expected:
            return [f"{path}: unexpected or repeated binding {line!r}"]
        expected.remove(tuple(fields[:5]))
        _, _, _, issue_id, test, delivery = fields
        if cas:
            source = sources.get((int(issue_id), test))
            if not source or source.milestone != delivery or "Role: test." not in source.description:
                return [f"{path}: expected sealed test {test} in cas-dsl#{issue_id} {delivery}"]
    return [f"{path}: missing binding {min(expected)}"] if expected else []


def check(repos: dict[str, Path], catalogue: Path | None, outputs: dict[tuple[str, str], str] | None = None,
          plan: Path | None = None
          ) -> tuple[list[str], list[Document], list[str]]:
    findings: list[str] = []
    notes: list[str] = []
    documents = load(repos, outputs)
    legacy = [document for document in documents if not document.wrapped]
    documents = [document for document in documents if document.wrapped]
    if legacy:
        notes.append(f"{len(legacy)} task lists are not itree v1 documents and are not checked")
    for document in documents:
        where = f"{document.repo} {document.feature}"
        findings += [f"{where}: {error}" for error in document.errors]
        if document.issue >= PLACEHOLDER_ISSUE or document.wrapped and not document.issue and not document.errors:
            findings.append(f"{where}: its issue number is unknown (plan/issues.tsv has 0)")
        if not document.milestones and document.tasks:
            notes.append(f"{where} declares no milestones")

    by_issue: dict[tuple[str, int], Document] = {}
    for document in documents:
        if not document.issue:
            continue
        if other := by_issue.get((document.repo, document.issue)):
            findings.append(f"{document.repo} {document.feature} and {other.feature} link to the same issue {document.issue}")
        by_issue[document.repo, document.issue] = document

    held: dict[tuple, set] = {}
    cas = {doc.issue: doc for doc in documents if doc.repo == "cas-dsl"}
    for doc in documents:
        if doc.repo == "lean-cas-dsl-leaves":
            table = (outputs or {}).get((doc.repo, f"specs/{doc.feature}/sealed-inputs.tsv"))
            findings.extend(sealed_input_findings(repos[doc.repo], doc, cas, held, table))

    for doc in documents:
        if doc.repo != "lean-cas-dsl-leaf-contracts":
            continue
        for task in doc.tasks:
            inputs = re.search(r"verifies the held commits for ([^.]+)\.", task.description)
            if inputs:
                for name in inputs[1].split(" and "):
                    entry = re.fullmatch(r"([\w-]+) (\d{3}) (T\d+)", name)
                    if entry and entry[1] not in repos:
                        notes.append(f"{doc.feature} {task.id}: held commit {name} outside the supplied repositories")
                        continue
                    matches = [t for d in documents if entry and d.repo == entry[1] and d.feature.startswith(entry[2] + "-")
                               for t in d.tasks if t.id == entry[3]]
                    if len(matches) != 1:
                        findings.append(f"{doc.feature} {task.id}: expected one held commit {name}")
                    else:
                        held.setdefault(task.key, set()).add(matches[0].key)
            guard = re.search(r"verifies CAS (\d+) (T\d+) on the held suite-[\d.]+ tag for (v\d+\.\d+[a-z]?)", task.description)
            if guard and cas:
                matches = [t for d in cas.values() if d.feature.startswith(guard[1] + "-")
                           for t in d.tasks if t.id == guard[2] and t.milestone == guard[3]
                           and role_and_items(t.description)[0] == "test"]
                if len(matches) != 1:
                    findings.append(f"{doc.feature} {task.id}: expected independent test {guard[2]} in {guard[3]}")
                else:
                    held.setdefault(task.key, set()).add(matches[0].key)
    tasks = {task.key: task for document in documents for task in document.tasks}
    position = {task.key: index for document in documents for index, task in enumerate(document.tasks)}
    needs: dict[tuple, list[tuple]] = {}
    unknown_repositories: collections.Counter = collections.Counter()
    for task in tasks.values():
        where = f"{task.repo} {task.feature[:3]} {task.id}"
        needs[task.key] = []
        for reference in task.prerequisites:
            qualified = QUALIFIED.fullmatch(reference)
            if qualified:
                owner, repo, issue, identifier = qualified.groups()
                if owner != OWNER or repo not in repos:
                    unknown_repositories[f"{owner}/{repo}"] += 1
                    continue
                home = by_issue.get((repo, int(issue)))
                if home is None:
                    findings.append(f"{where}: no task document of {repo} belongs to issue {issue} ({reference})")
                    continue
                key = (repo, home.feature, identifier)
            else:
                key = (task.repo, task.feature, reference)
            if key not in tasks:
                findings.append(f"{where}: prerequisite {key[0]} {key[1][:3]} {key[2]} does not exist")
                continue
            if key[:2] == task.key[:2] and position[key] >= position[task.key]:
                findings.append(f"{where}: prerequisite {key[2]} does not come earlier in the document")
            needs[task.key].append(key)
    for name, count in unknown_repositories.items():
        notes.append(f"{count} prerequisites in {name}, which was not given with --repo")
    work = {key: providers + sorted(held.get(key, ())) for key, providers in needs.items()}
    task_cycle = find_cycle(work)
    if task_cycle:
        findings.append("task cycle: " + " -> ".join(f"{r} {f[:3]} {t}" for r, f, t in task_cycle))

    stages: dict[tuple, dict] = {}
    for document in documents:
        names = list(document.milestones)
        for name in names:
            stages[document.repo, document.feature, name] = {}
        for earlier, later in zip(names, names[1:]):
            stages[document.repo, document.feature, later][document.repo, document.feature, earlier] = None
    for key, providers in needs.items():
        stage = (*key[:2], tasks[key].milestone)
        for provider in providers:
            other = (*provider[:2], tasks[provider].milestone)
            if stage != other and stage in stages and other in stages:
                stages[stage][other] = None
    if cycle := find_cycle(stages):
        findings.append("milestone cycle: " + " -> ".join(f"{r} {f[:3]} {m}" for r, f, m in cycle))

    program_hours = collections.defaultdict(list)
    for task in tasks.values():
        if not in_plan(task):
            continue
        if number := MILESTONE_NUMBER.fullmatch(task.milestone):
            program_hours[int(number[1]), int(number[2])].append(task.planned)
    for (version, number), contributions in sorted(program_hours.items()):
        hours = math.fsum(contributions)
        if hours >= MILESTONE_HOURS:
            findings.append(f"milestone v{version}.{number} plans {hours:g}h over all repositories, expected less than {MILESTONE_HOURS}h")

    sections = {(repo, feature[:3], name) for repo, feature, name in stages}
    for task in tasks.values():
        if task.repo != "cas-dsl" or not MILESTONE_NUMBER.fullmatch(task.milestone):
            continue
        for label, repo in (("Formal milestone", "lean-categories"), ("Leaves milestone", "lean-cas-dsl-leaves")):
            named = re.findall(rf"\b{label}: ([^;]*?)(?:;|\. |\.?$)", task.description)
            if len(named) != 1:
                findings.append(f"cas-dsl {task.id}: names {len(named)} of `{label}`, not one")
                continue
            if re.match(rf"{repo} published at [0-9a-f]{{7,}}", named[0]):
                continue
            match = re.fullmatch(rf"{repo} (\d{{3}})\S* (v\d+\.\d+[a-z]?)", named[0].strip())
            if not match:
                findings.append(f"cas-dsl {task.id}: {label} is not one milestone: {named[0]}")
            elif repo in repos and (repo, match[1], match[2]) not in sections:
                findings.append(f"cas-dsl {task.id}: {label} {named[0]} does not exist")

    counts = collections.Counter(task.id for task in tasks.values() if task.repo == "cas-dsl")
    if "cas-dsl" in repos:
        for identifier in sorted(ORIGINAL_TASKS):
            if counts[identifier] != 1:
                findings.append(f"cas-dsl {identifier}: occurs {counts[identifier]} times, not once")

    exemptions = read_exemptions(repos["cas-dsl"] / EXEMPTIONS if "cas-dsl" in repos else Path("none"))
    # The use of an exemption can be judged only when the repository of its task was given.
    exemptions = {rule: {task: reason for task, reason in rows.items() if task.split()[0] in repos}
                  for rule, rows in exemptions.items()}
    findings += order_findings(tasks, work, exemptions)

    def defined_in(repo: str, relative: str) -> set[str]:
        path = repos[repo] / relative if repo in repos else Path("none")
        return requirement_ids(path.read_text(encoding="utf-8")) if path.is_file() else set()

    register = defined_in("cas-dsl", REGISTER)
    for document in documents:
        if document.repo not in repos or not document.milestones:
            continue
        if not (repos[document.repo] / "specs" / document.feature / "spec.md").is_file():
            findings.append(f"{document.repo} {document.feature}: spec.md is missing, and with it the requirements that the tasks cite")
            continue
        known = defined_in(document.repo, f"specs/{document.feature}/spec.md") | register
        if document.repo == "cas-dsl":
            known |= defined_in("cas-dsl", f"specs/{FIRST_FEATURE}/spec.md")
        citing: dict[str, list[str]] = collections.defaultdict(list)
        for task in document.tasks:
            for name in task.requirements:
                if name not in known:
                    citing[name].append(task.id)
        for name, users in sorted(citing.items()):
            findings.append(f"{document.repo} {document.feature}: requirement {name} of {' '.join(users[:5])} is not defined in spec.md")
    for task in tasks.values():
        verb = re.match(r"[\W_]*(\w+)", task.description)
        if (verb and verb[1].lower() == "decide" and "Role: formalization." in task.description
                and re.search(r"\bDecidable(?:Eq|Pred|Rel)?\b", task.description)):
            continue
        if verb and verb[1].lower() in PLANNING_VERBS and MILESTONE_NUMBER.fullmatch(task.milestone):
            findings.append(f"{task.repo} {task.feature[:3]} {task.id}: the title begins with a planning verb ({verb[1]})")

    if catalogue and catalogue.is_dir():
        delivered: dict[str, set[str]] = collections.defaultdict(set)
        items = read_catalogue(catalogue)
        if not task_cycle:
            if plan is None and "cas-dsl" in repos:
                plan = repos["cas-dsl"] / PLAN
            rules = []
            if plan and (path := plan / "allocation-rules.tsv").is_file():
                rules = allocation_rules(path)
            findings += catalogue_dependencies(items, tasks, work, rules)
        for task in tasks.values():
            role, listed = role_and_items(task.description)
            for item in listed:
                delivered[item].add(role)
                if item not in items:
                    findings.append(f"{task.repo} {task.feature[:3]} {task.id}: unknown catalogue item {item}")
        missing: dict[tuple[str, str], list[str]] = collections.defaultdict(list)
        for identifier, item in items.items():
            for role in roles_of(item):
                if role not in delivered[identifier]:
                    missing[item["category"], role].append(identifier)
        for (category, role), names in sorted(missing.items()):
            findings.append(f"catalogue {category}: no {role} task delivers {' '.join(names)}")
    else:
        notes.append("no catalogue directory; the delivery of catalogue items is not checked")
    return findings, documents, notes


def workflow_refusal(repos: dict[str, Path], flow: Path) -> str | None:
    """The refusal of the workflow's own check of all task lists as one plan, or None when it accepts them."""
    if not flow.is_file():
        return f"it did not run: {flow} is not built; run `lake build flow` in spec-kit/workflows/formal of ai"

    def run(arguments: list[str], request: dict, directory: Path) -> tuple[dict, str]:
        done = subprocess.run([flow.resolve(), *arguments], input=json.dumps(request) + "\n", cwd=directory,
                              capture_output=True, text=True, check=False)
        return ({}, " ".join(done.stderr.split()) or "no message") if done.returncode else (json.loads(done.stdout), "")

    with tempfile.TemporaryDirectory() as scratch:
        directory = Path(scratch)
        documents = {}
        for repo, root in repos.items():
            if not re.fullmatch(r"[\w.-]+", repo) or repo in (".", ".."):
                return f"invalid repository name {repo!r}"
            (directory / repo).symlink_to(root.resolve(), target_is_directory=True)
            with tempfile.TemporaryDirectory() as reading:
                git = subprocess.run(["git", "rev-parse", "--absolute-git-dir"], cwd=root,
                                     capture_output=True, text=True, check=False)
                if git.returncode:
                    return f"{repo}: {git.stderr.strip()}"
                (Path(reading) / ".git").symlink_to(git.stdout.strip(), target_is_directory=True)
                specs = Path(reading) / "specs"
                specs.mkdir()
                for path in root.glob("specs/*/tasks.md"):
                    source = path.read_text(encoding="utf-8")
                    if "<!-- itree-task-document:" in source:
                        (specs / path.parent.name).symlink_to(path.parent.resolve(), target_is_directory=True)
                found, refusal = run(["stage", "read", "task-documents"], {"revision": "worktree"}, Path(reading))
            if refusal:
                return f"{repo}: {refusal}"
            documents.update((f"{repo}/{path}", document) for path, document in found.items())
        request = {"target": None, "documents": documents, "output": f"{scratch}/plan.dot", "repository": f"{OWNER}/{next(iter(repos))}"}
        return run(["tasks"], request, directory)[1] or None


def in_plan(task: Task) -> bool:
    """Whether the milestone of the task is a milestone of this plan."""
    return task.repo not in PLAN_FEATURES or task.feature[:3] in PLAN_FEATURES[task.repo]


def totals(documents: list[Document]) -> list[str]:
    """One line per version and repository: program milestones, sections, tasks, hours."""
    table: dict[tuple[int, str], dict] = {}
    for document in documents:
        for task in document.tasks:
            number = MILESTONE_NUMBER.fullmatch(task.milestone)
            if not number or not in_plan(task):
                continue
            for repo in (document.repo, "all repositories"):
                row = table.setdefault((int(number[1]), repo), {"milestones": set(), "tasks": 0, "hours": 0.0})
                row["milestones"].add(number[2])
                row["tasks"] += 1
                row["hours"] += task.planned
    return [
        f"version {version}  {repo:<27} milestones {len(row['milestones']):>4}  tasks {row['tasks']:>5}  hours {row['hours']:>9g}"
        for (version, repo), row in sorted(table.items(), key=lambda entry: (entry[0][0], entry[0][1] != "all repositories", entry[0][1]))
    ]


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--repo", action="append", required=True, metavar="NAME=DIR")
    parser.add_argument("--catalogue", type=Path, help="directory of the category files; default: in lean-categories")
    parser.add_argument("--flow", type=Path, help="the program of the workflow; default: the one built in the checkout of ai")
    options = parser.parse_args(arguments)
    repos = {name: Path(directory) for name, directory in (entry.split("=", 1) for entry in options.repo)}
    catalogue = options.catalogue
    if catalogue is None and "lean-categories" in repos:
        catalogue = repos["lean-categories"] / "specs/012-category-interfaces/items"
    if catalogue and (catalogue / "items").is_dir():
        catalogue = catalogue / "items"
    findings, documents, notes = check(repos, catalogue)
    flow = options.flow or ("ai" in repos and repos["ai"] / FLOW)
    if not flow:
        notes.append("the check of the workflow did not run, because neither ai nor its program was given")
    elif refusal := workflow_refusal(repos, flow):
        findings.append(f"check of the workflow: {refusal}")
    for line in totals(documents):
        print(line)
    for note in notes:
        print(f"note: {note}")
    for finding in findings:
        print(f"finding: {finding}")
    print(f"{len(documents)} documents, {sum(len(d.tasks) for d in documents)} tasks, {len(findings)} findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
