"""Write the task documents of the project from the category catalogue and from task records.

    python3 scripts/plan_versions.py generate [--repos DIR] [--out DIR] [--catalogue DIR] [--force]
    python3 scripts/plan_versions.py render --repo-root DIR [--issues FILE] [--out DIR] [--feature NAME]
    python3 scripts/plan_versions.py check [--repos DIR] [--catalogue DIR]

Each active plan.json supplies the work, its acceptance and the examples to inspect.
outcomes.tsv fixes the programme order and deliveries.tsv fixes the membership of each
catalogue outcome. Generate into a fresh directory. The checker independently rebuilds
all views, the milestone index and the backend test bindings, including Git evidence.

Bootstrap uses one named outcome per catalogue scope. Divide an oversized outcome
by mathematical capability in the inputs before generating its tasks. A numbered
record supplies the work for a feature that has no structured plan yet.

DIR of `--repos` and `--out` holds the repository trees `cas-dsl`, `lean-categories`,
`lean-cas-dsl-leaf-contracts`, `lean-cas-dsl-leaves` (and `ai`, `ai-review-ci`) side by side.

Inputs in `specs/001-categorical-research-language/plan/` of cas-dsl:
  allocation-rules.tsv  item pattern -> scope or delivering milestone of version 1; first match wins
  scopes.tsv            the scopes in program order, with title and category order
  categories.tsv        category file -> registry id and Lean module name
  issues.tsv            feature document -> owning issue (0 while unknown)
  surface-names.tsv     item -> its name in the language, where contracts/dsl.md fixes one (optional)
  value-forms.tsv       item -> the value that its input or output needs on the wire (optional); a derived item
                        with a row gets a contract task for this form
Output there: milestones.tsv, every milestone of versions 2 to 5 in program order.
"""
from __future__ import annotations

import argparse
import collections
import heapq
import math
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_plan
from plan_records import (
    Index, Issues, Key, Planned, Record, RecordError, Section, in_order, number_key, parse_records,
    planned_task, recorded_state, render_document, without_state,
)

CAS, FORMAL, CONTRACT, LEAVES = "cas-dsl", "lean-categories", "lean-cas-dsl-leaf-contracts", "lean-cas-dsl-leaves"
REPOSITORIES = (CAS, FORMAL, CONTRACT, LEAVES, "ai", "ai-review-ci")
FIRST_FEATURE = {CAS: 2, FORMAL: 15, CONTRACT: 6, LEAVES: 94}
VERSIONS = (2, 3, 4, 5)
PLAN = check_plan.PLAN
CATALOGUE_URL = "https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items"

HOUR = 40
QUARTER = HOUR // 4
FORMAL_WEIGHT = {"universal": 40, "functor": 30, "constructor": 30, "method": 30, "comparison": 30, "cell": 30,
                 "map": 20, "decision": 20, "theorem": 20}
FORMAL_LIMIT, TEST_LIMIT, CONTRACT_LIMIT, LEAF_LIMIT = 120, 96, 80, 120
CATEGORY_ROW, TEST_WEIGHT, CONTRACT_WEIGHT, LEAF_WEIGHT = 40, 16, 10, 30
PART_LIMIT = check_plan.MILESTONE_HOURS * HOUR
INTEGRATION = RELEASE = 1 * HOUR
PIN = QUARTER

ROUTE_REPORT: Key = (FORMAL, "013-obligations-and-routes", "T007")
FALLBACK_FORMAL, FALLBACK_LEAVES = "lean-categories 014 v1.19", "lean-cas-dsl-leaves 092 v1.19"
LAST_TASK_OF_VERSION_1: Key = (CAS, "001-categorical-research-language", "T353")

ENGINES = (
    ("Sage", "sage", r"Sage"),
    ("GAP", "gap", r"GAP|CAP|QPA"),
    ("PARI", "pari", r"PARI"),
    ("Singular", "singular", r"Singular"),
    ("Oscar", "oscar", r"Oscar|Hecke|Nemo|AbstractAlgebra"),
    ("Macaulay2", "macaulay2", r"Macaulay2"),
    ("SymPy", "sympy", r"SymPy"),
)
NOT_INSTALLED = r"Magma|Maple|Mathematica"

LABEL = re.compile(
    r"(?:(?P<repo>lean-categories|lean-cas-dsl-leaf-contracts|lean-cas-dsl-leaves|cas-dsl) (?P<feature>\d{3}[\w-]* )?)?"
    r"\{(?P<scope>V\d-[A-Z0-9-]+)(?:\.(?P<part>[A-Z]?\d+)(?P<suffix>[a-z]?))?\}"
)


def version_feature(repo: str, version: int) -> str:
    return f"{FIRST_FEATURE[repo] + version - 2:03d}-version-{version}"


def quarter(units: int) -> int:
    """Rounded up to a quarter of an hour."""
    return -(-units // QUARTER) * QUARTER




@dataclass
class Scope:
    label: str
    version: int
    order: int
    kind: str
    area: str
    title: str
    categories: list[str]


@dataclass
class Inputs:
    items: dict[str, dict[str, str]]
    names: dict[str, str]
    needs: dict[str, list[str]]
    rules: list[tuple[str, str]]
    scopes: dict[str, Scope]
    categories: dict[str, tuple[str, str]]
    issues: Issues
    messages: list[str] = field(default_factory=list)
    surface: dict[str, str] = field(default_factory=dict)
    forms: dict[str, str] = field(default_factory=dict)


def read_item_table(path: Path, items: dict[str, dict[str, str]]) -> dict[str, str]:
    """An optional table with one text for each item."""
    table = {row[0]: row[1] for row in read_tsv(path)} if path.is_file() else {}
    if unknown := sorted(set(table) - set(items)):
        raise SystemExit(f"{path.name}: no such item: {' '.join(unknown)}")
    return table


def read_tsv(path: Path) -> list[list[str]]:
    return [line.split("\t") for line in path.read_text(encoding="utf-8").splitlines()[1:] if line.strip()]


def read_inputs(plan: Path, catalogue: Path) -> Inputs:
    items = check_plan.read_catalogue(catalogue)
    if not items:
        raise SystemExit(f"no catalogue items in {catalogue}")
    names = {}
    for path in sorted(catalogue.glob("*.md")):
        first = path.read_text(encoding="utf-8").split("\n", 1)[0]
        names[path.stem] = first.split(":", 1)[1].strip() if ":" in first else path.stem
    needs = check_plan.catalogue_needs(items)
    if cycle := check_plan.find_cycle(needs):
        raise RecordError("catalogue cycle: " + " -> ".join(cycle))
    scopes = {}
    for order, label, version, kind, area, title, listed in (
        [*row, ""][:7] for row in read_tsv(plan / "scopes.tsv")
    ):
        scopes[label] = Scope(label, int(version), int(order), kind, area, title, listed.split())
    rules = check_plan.allocation_rules(plan / "allocation-rules.tsv")
    for _, target in rules:
        if target not in scopes and not re.fullmatch(r"v1\.\d+", target):
            raise SystemExit(f"allocation-rules.tsv: unknown scope {target}")
    categories = {row[0]: (row[1], row[2]) for row in read_tsv(plan / "categories.tsv")}
    return Inputs(items, names, needs, rules, scopes, categories, Issues.read(plan / "issues.tsv"), [],
                  read_item_table(plan / "surface-names.tsv", items), read_item_table(plan / "value-forms.tsv", items))


def category_id(inputs: Inputs, category: str) -> str:
    bare = re.sub(r"^\d{3}-", "", category)
    return inputs.categories.get(category, ("cat." + bare.replace("-", "_"), ""))[0]


def module_name(inputs: Inputs, category: str) -> str:
    bare = re.sub(r"^\d{3}-", "", category)
    return inputs.categories.get(category, ("", ""))[1] or "".join(word.capitalize() for word in bare.split("-"))




def home_scope(inputs: Inputs, identifier: str) -> str:
    if target := check_plan.catalogue_scope(identifier, inputs.items[identifier]["category"], inputs.rules):
        return target
    raise SystemExit(f"allocation-rules.tsv: no rule matches {identifier}")


def allocate(inputs: Inputs) -> tuple[dict[str, str], dict[str, str]]:
    """Item -> scope by the rules, and after moving each item to the latest scope that it needs."""
    home = {identifier: home_scope(inputs, identifier) for identifier in inputs.items}
    order = {label: scope.order for label, scope in inputs.scopes.items()}
    final = dict(home)
    users = collections.defaultdict(list)
    for identifier, named in inputs.needs.items():
        for provider in named:
            users[provider].append(identifier)
    waiting = [identifier for identifier in inputs.items if home[identifier] in order]
    while waiting:
        provider = waiting.pop()
        for user in users[provider]:
            if final[user] in order and order[final[user]] < order[final[provider]]:
                final[user] = final[provider]
                waiting.append(user)
    return home, final


def category_order(inputs: Inputs, scope: Scope, present: set[str]) -> list[str]:
    listed = []
    for token in scope.categories:
        listed += [name for name in sorted(present) if name == token or (token.isdigit() and name.startswith(token + "-"))]
    return listed + sorted(present - set(listed))


def components(nodes: list[str], edges: dict[str, set[str]]) -> list[list[str]]:
    """Strongly connected components (Tarjan), each in the order of `nodes`."""
    number: dict[str, int] = {}
    low: dict[str, int] = {}
    stack: list[str] = []
    result = []

    def visit(node: str) -> None:
        number[node] = low[node] = len(number)
        stack.append(node)
        for other in sorted(edges[node], key=nodes.index):
            if other not in number:
                visit(other)
                low[node] = min(low[node], low[other])
            elif other in stack:
                low[node] = min(low[node], number[other])
        if low[node] == number[node]:
            cut = stack.index(node)
            result.append(sorted(stack[cut:], key=nodes.index))
            del stack[cut:]

    for node in nodes:
        if node not in number:
            visit(node)
    return result


def order_items(inputs: Inputs, scope: Scope, identifiers: list[str]) -> list[tuple[str, list[str]]]:
    """Runs (category, items) in which every need points backwards; a category is cut only on a mutual need."""
    inside = set(identifiers)
    remaining: dict[str, list[str]] = collections.defaultdict(list)
    for identifier in identifiers:
        remaining[inputs.items[identifier]["category"]].append(identifier)
    categories = category_order(inputs, scope, set(remaining))
    rank = {name: index for index, name in enumerate(categories)}
    needs = {name: {inputs.items[p]["category"] for i in remaining[name] for p in inputs.needs[i] if p in inside} - {name}
             for name in categories}
    done: set[str] = set()

    def ready(category: str) -> list[str]:
        """The items of the category that can come next without another category, in file order."""
        taken: list[str] = []
        have, rest = set(done), list(remaining[category])
        while True:
            step = next((i for i in rest if all(p in have or p not in inside for p in inputs.needs[i])), None)
            if step is None:
                return taken
            rest.remove(step)
            taken.append(step)
            have.add(step)

    groups = components(categories, needs)
    owner = {name: index for index, group in enumerate(groups) for name in group}
    providers = [{owner[p] for name in group for p in needs[name]} - {index} for index, group in enumerate(groups)]
    waiting = {index: set(found) for index, found in enumerate(providers)}
    queue = [(rank[group[0]], index) for index, group in enumerate(groups) if not waiting[index]]
    heapq.heapify(queue)
    runs: list[tuple[str, list[str]]] = []
    while queue:
        _, index = heapq.heappop(queue)
        group = groups[index]
        while any(remaining[name] for name in group):
            found = {name: ready(name) for name in group if remaining[name]}
            best = min(found, key=lambda name: (len(found[name]) < len(remaining[name]),
                                                -len(found[name]) / len(remaining[name]), rank[name]))
            if not found[best]:
                raise SystemExit(f"{scope.label}: the needs of {', '.join(group)} form a cycle of items")
            runs.append((best, found[best]))
            done.update(found[best])
            remaining[best] = [i for i in remaining[best] if i not in done]
        for other, pending in waiting.items():
            if index in pending:
                pending.remove(index)
                if not pending:
                    heapq.heappush(queue, (rank[groups[other][0]], other))
    return runs




def pack(entries: list[tuple[str, int]], limit: int, first: int = 0) -> list[tuple[list[str], int]]:
    """Consecutive items up to the limit; `first` is added to the first task. Hours are rounded up."""
    tasks: list[tuple[list[str], int]] = []
    current: list[str] = []
    total = first
    for identifier, weight in entries:
        if current and total + weight > limit:
            tasks.append((current, quarter(total)))
            current, total = [], 0
        current.append(identifier)
        total += weight
    if current:
        tasks.append((current, quarter(total)))
    return tasks


def formal_weight(item: dict[str, str]) -> int:
    weight = FORMAL_WEIGHT[item["kind"]]
    return weight if check_plan.is_native(item) else weight // 2


@dataclass
class Closing:
    """An existing task that closes a version of a category, placed after the generated tasks."""

    record: Record
    version: int
    home: str = ""
    run: int = -1

    @property
    def units(self) -> int:
        return round(self.record.budget * HOUR)


@dataclass
class Part:
    """One milestone of a catalogue scope."""

    scope: Scope
    index: int
    formal: list[tuple[str, list[str], int]] = field(default_factory=list)
    closings: list[Closing] = field(default_factory=list)
    reserved: int = 0
    release: bool = False
    number: str = ""
    title: str = ""

    def by_category(self) -> dict[str, list[str]]:
        result: dict[str, list[str]] = {}
        for category, identifiers, _ in self.formal:
            result.setdefault(category, []).extend(identifiers)
        return result

    def items(self) -> list[str]:
        return [identifier for _, identifiers, _ in self.formal for identifier in identifiers]


def registry_row(item: dict[str, str]) -> str:
    """The row of the registry that an item becomes: derivation, obligation, theorem, cell, functor or abstract."""
    if not check_plan.is_native(item):
        return "derivation"
    if not check_plan.is_structural(item):
        return "obligation"
    if item["kind"] in ("theorem", "cell"):
        return item["kind"]
    return "functor" if check_plan.is_computable(item) else "abstract"


def packed_roles(inputs: Inputs, identifiers: list[str]) -> dict[str, list[tuple[list[str], int]]]:
    """Test, contract and leaf tasks for items of one category."""
    ports = [i for i in identifiers if "contract" in check_plan.roles_of(inputs.items[i]) or i in inputs.forms]
    computable = [i for i in identifiers if "leaf" in check_plan.roles_of(inputs.items[i])]
    return {
        "test": pack([(i, TEST_WEIGHT) for i in identifiers], TEST_LIMIT),
        "contract": pack([(i, CONTRACT_WEIGHT) for i in ports], CONTRACT_LIMIT),
        "leaf": pack([(i, LEAF_WEIGHT) for i in computable], LEAF_LIMIT),
    }


def part_units(inputs: Inputs, part: Part) -> int:
    total = part.reserved + sum(units for _, _, units in part.formal) + sum(c.units for c in part.closings)
    roles = [packed_roles(inputs, identifiers) for identifiers in part.by_category().values()]
    total += sum(units for packed in roles for tasks in packed.values() for _, units in tasks)
    if part.formal:
        total += PIN + INTEGRATION + PIN * sum(any(packed[role] for packed in roles) for role in ("contract", "leaf"))
    return total + RELEASE * part.release


def cut_into_parts(
    inputs: Inputs, scope: Scope, runs: list[tuple[str, list[str]]], closings: dict[int, list[Closing]],
    seen: set[str], reserved: dict[int, int], last: bool,
) -> list[Part]:
    """Keep the authored outcome intact. Packing only chooses the units inside it."""
    part = Part(scope, 1, reserved=reserved.get(1, 0), release=last)
    for position, (category, identifiers) in enumerate(runs):
        first = 0 if category in seen else CATEGORY_ROW
        seen.add(category)
        weights = [(i, formal_weight(inputs.items[i])) for i in identifiers]
        part.formal.extend((category, names, units) for names, units in pack(weights, FORMAL_LIMIT, first))
        part.closings.extend(closings.get(position, ()))
    if part_units(inputs, part) >= PART_LIMIT or set(reserved) - {1}:
        raise RecordError(f"{scope.label}: define separate outcomes for the independent results before allocating tasks")
    return [part] if part.formal or part.closings or part.reserved else []


@dataclass
class RecordFile:
    repo: str
    feature: str
    path: Path
    text: str
    milestones: list
    loose: list[Record]

    @property
    def in_version_directory(self) -> bool:
        return bool(re.fullmatch(r"\d{3}-version-[2-5]", self.feature))


def label_headings(text: str, heading: str, committed: dict[str, str]) -> str:
    """Milestone headings that an earlier run numbered, with their labels again."""
    return re.sub(rf"(?m)^{heading} Milestone (v[2-5]\.\d+)([a-z]?): ",
                  lambda m: f"{heading} Milestone {{{committed[m[1]]}{m[2]}}}: " if m[1] in committed else m[0], text)


def read_record_files(repos: Path, committed: dict[str, str]) -> list[RecordFile]:
    """All record files. `committed` maps a final number of an earlier run to its label."""
    found = []
    for repo in REPOSITORIES:
        for path in sorted((repos / repo).glob("specs/*/records/*.md")):
            text = label_headings(path.read_text(encoding="utf-8"), "#", committed)
            milestones, loose = parse_records(text, path.name)
            found.append(RecordFile(repo, path.parent.parent.name, path, text, milestones, loose))
    return found


def read_labelled_documents(repos: Path, committed: dict[str, str]) -> list[RecordFile]:
    """`tasks.md` files written by hand, that is without records, whose milestone headings carry labels."""
    found = []
    for repo in REPOSITORIES:
        for path in sorted((repos / repo).glob("specs/*/tasks.md")):
            if any(path.parent.glob("records/*.md")) or re.fullmatch(r"\d{3}-version-[2-5]", path.parent.name):
                continue
            text = label_headings(path.read_text(encoding="utf-8"), "##", committed)
            if re.search(r"(?m)^## Milestone \{V\d-", text):
                found.append(RecordFile(repo, path.parent.name, path, text, [], []))
    return found


def label_of(text: str) -> tuple[str, str, str]:
    """(scope, part, suffix). Part `3` is the third part of the scope; `F3` is a milestone of its own before part 1."""
    match = LABEL.fullmatch(text)
    if not match or not match["part"]:
        raise RecordError(f"{text}: a milestone heading needs the form {{SCOPE.k}} or {{SCOPE.Fk}}")
    return match["scope"], match["part"], match["suffix"] or ""


def part_key(part: str) -> tuple[bool, int]:
    return part.isdigit(), int(part.lstrip("ABCDEFGHIJKLMNOPQRSTUVWXYZ"))


def document_milestones(text: str) -> list[tuple[str, str, float, list[str]]]:
    """(label or number, title, hours, tasks) of the milestones of a hand-written task document."""
    result: list[tuple[str, str, float, list[str]]] = []
    for line in text.splitlines():
        if heading := check_plan.MILESTONE.fullmatch(line):
            result.append((heading[1], heading[2], 0.0, []))
        elif result and (budget := check_plan.BUDGET.fullmatch(line)):
            label, title, total, tasks = result[-1]
            result[-1] = (label, title, total + float(budget[1]), tasks)
        elif result and (box := re.match(rf"- \[[ xX]\] \**({check_plan.TASK_ID})\b", line)):
            result[-1][3].append(box[1])
    return result




def engine_choice(item: dict[str, str]) -> tuple[str, str, str]:
    """(system, backend file prefix, function names) by the preference order; own algorithm without one."""
    entries: list[tuple[str, str]] = []
    for entry in re.split(r";(?![^()]*\))", item.get("engines", "none")):
        entry = re.sub(r"\s*\((?:https?:|see)[^()]*\)", "", entry).strip()
        system, colon, names = entry.partition(":")
        if colon and re.match(r"[A-Za-z]", system) and len(system) < 60:
            entries.append((system.strip(), names.strip()))
        elif entries and entry:
            entries[-1] = (entries[-1][0], f"{entries[-1][1]}, {entry}")
    for name, prefix, pattern in ENGINES:
        for system, functions in entries:
            if re.match(rf"(?:{pattern})\b", system):
                return system, prefix, functions
    for system, functions in entries:
        if not re.match(NOT_INSTALLED, system):
            word = re.match(r"[A-Za-z0-9]+", system.replace(".jl", ""))
            return system, word[0].lower(), functions
    return "", "python", ""


def clean(text: str) -> str:
    """Item text inside a task description: no sentence end and no code mark that a reader could misread."""
    return re.sub(r"\s+", " ", text.replace("`", "").replace(". ", ", ")).strip(" .,;")


def shortened(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0].rstrip(",;") + " …"


def short_name(name: str) -> str:
    """The name of a category up to its first remark: no parentheses, nothing after a comma, colon or semicolon."""
    result, depth = "", 0
    for character in name:
        depth += (character in "([{") - (character in ")]}")
        if depth == 0 and character in ",:;":
            break
        result += character
    result = re.sub(r"\s+\([^()]*(?:\([^()]*\)[^()]*)*\)", "", result).strip(" .")
    return result[:1].upper() + result[1:]


def category_link(inputs: Inputs, category: str) -> str:
    return f"[{category}]({CATALOGUE_URL}/{category}.md)"


def count(number: int, word: str) -> str:
    return f"{number} {word}{'' if number == 1 else 's'}"


def joined(entries: list[str], limit: int = 0) -> str:
    if limit and len(entries) > limit:
        return ", ".join(entries[:limit]) + f" and {len(entries) - limit} more"
    return ", ".join(entries[:-1]) + (" and " if len(entries) > 1 else "") + entries[-1]


class Writer:
    """Builds the sections of the version documents from the parts and the placed records."""

    def __init__(self, inputs: Inputs, parts: list[Part], final: dict[str, str]):
        self.inputs, self.parts = inputs, parts
        self.counter: collections.Counter = collections.Counter()
        self.sections: dict[tuple[str, int], list[Section]] = collections.defaultdict(list)
        self.index = Index(inputs.issues)
        self.owner: dict[tuple[str, str], Key] = {}
        self.last_formal: dict[str, Key] = {}
        self.formal_rank: dict[Key, int] = {}
        self.formal_total = collections.Counter(category for part in parts for category, _, _ in part.formal)
        self.formal_count: collections.Counter = collections.Counter()
        self.test_total = collections.Counter(
            category for part in parts for category, identifiers in part.by_category().items()
            for _ in packed_roles(inputs, identifiers)["test"])
        self.test_count: collections.Counter = collections.Counter()
        self.delivered_by_version_1: dict[str, Key] = {}
        self.latest = {FORMAL: FALLBACK_FORMAL, LEAVES: FALLBACK_LEAVES}
        self.sealed_inputs: dict[int, list[str]] = collections.defaultdict(list)
        self.previous_end: dict[int, list[Key]] = {}
        self.release_of: dict[int, Key] = {1: LAST_TASK_OF_VERSION_1}
        self.category_home: dict[str, str] = {}
        self.elsewhere: dict[int, list[Key]] = {}

    def key(self, repo: str, version: int, identifier: str) -> Key:
        return repo, version_feature(repo, version), identifier

    def new_id(self, repo: str, version: int) -> str:
        self.counter[repo, version] += 1
        return f"T{version}{self.counter[repo, version]:04d}"

    def add_section(self, repo: str, version: int, section: Section) -> None:
        self.sections[repo, version].append(section)
        self.index.add(repo, version_feature(repo, version), section.number, [task.id for task in section.tasks])
        if repo in self.latest:
            self.latest[repo] = f"{repo} {version_feature(repo, version)[:3]} {section.number}"

    @staticmethod
    def sinks(tasks: list[tuple[Key, list[Key]]]) -> list[Key]:
        """The tasks that no other task of the list needs."""
        used = {provider for _, providers in tasks for provider in providers}
        return [key for key, _ in tasks if key not in used]


    def formal_needs(self, category: str, identifiers: list[str]) -> list[Key]:
        """The previous formal task of the category and, of each other category, the latest needed task."""
        latest: dict[tuple, Key] = {}
        for identifier in identifiers:
            for provider in self.inputs.needs[identifier]:
                key = self.owner.get(("formalization", provider)) or self.delivered_by_version_1.get(provider)
                if key is None or self.inputs.items[provider]["category"] == category and key in self.formal_rank:
                    continue
                if key not in self.formal_rank:
                    latest[key] = key
                    continue
                chain = ("chain", self.inputs.items[provider]["category"])
                if chain not in latest or self.formal_rank[latest[chain]] < self.formal_rank[key]:
                    latest[chain] = key
        previous = [self.last_formal[category]] if category in self.last_formal else []
        found = previous + sorted(latest.values(), key=lambda key: (key in self.formal_rank, self.formal_rank.get(key, 0), key))
        return found or [ROUTE_REPORT]

    def module(self, category: str, part: int, area: str) -> str:
        name = f"LeanCategories.Catalogue.Semantics.{area}.{module_name(self.inputs, category)}"
        return name if self.formal_total[category] == 1 else f"{name}.Part{part}"

    def example_file(self, category: str, part: int) -> str:
        """The file that prints values of the items of one formal task."""
        name = f"tests/Examples/{module_name(self.inputs, category)}"
        return f"{name}.lean" if self.formal_total[category] == 1 else f"{name}/Part{part}.lean"

    def area(self, category: str) -> str:
        scope = self.inputs.scopes.get(self.category_home[category])
        return scope.area if scope else "Sets"

    def formal_section(self, part: Part) -> Section:
        version = part.scope.version
        tasks = []
        for category, identifiers, units in part.formal:
            first = category not in self.last_formal
            self.formal_count[category] += 1
            number, total = self.formal_count[category], self.formal_total[category]
            identifier = self.new_id(FORMAL, version)
            key = self.key(FORMAL, version, identifier)
            module = self.module(category, number, self.area(category))
            example = self.example_file(category, number)
            registry = category_id(self.inputs, category)
            native = [i for i in identifiers if check_plan.is_native(self.inputs.items[i])]
            derived = len(identifiers) - len(native)
            text = [f"Read the entries of these items in the category file {category_link(self.inputs, category)}."]
            if first:
                text.append(
                    f"Register the category row `{registry}` if the registry has none, and the forgetful functors that "
                    "belong to these items; the header lines `objects`, `morphisms` and `forgets-to` state them.")
            rows = collections.Counter(registry_row(self.inputs.items[i]) for i in identifiers)
            if native:
                text.append(
                    "For each native item write the Lean declaration as the functor or natural transformation of its "
                    "`as-functor` line, on the full category of its `statement` line with exactly the stated hypotheses, and prove "
                    "its laws.")
            if rows["obligation"]:
                proved = any(self.inputs.items[i]["kind"] == "theorem" and registry_row(self.inputs.items[i]) == "obligation"
                             for i in identifiers)
                text.append(
                    f"An item whose bracket ends in \"obligation\" gets one obligation row with at least one law that relates two inputs "
                    "and with one example statement. For every hypothesis that a computation can fail to cover register the region: an "
                    "object property that is closed under isomorphism, a named class of maps between its objects (all maps, isomorphisms, "
                    "or another registered class), and the facts that place each constructor of the source in it."
                    + (" The obligation of a theorem is the data of its `compute` line, such as the two sides of an equation or a "
                       "witness, and the theorem is a law of this row." if proved else ""))
            if rows["theorem"]:
                text.append(
                    "An item whose bracket ends in \"proof\" is a proved Lean theorem and gets no obligation row; its docstring begins "
                    "with the item id, and the `laws` of the rows that it speaks about name it.")
            if rows["cell"]:
                text.append(
                    "An item whose bracket ends in \"2-cell\" is a row of the kind `cell` with its proof of naturality; it asks no leaf "
                    "for a value.")
            if rows["functor"]:
                text.append(
                    "An item whose bracket ends in \"structural\" copies its input or forgets a part of it: a functor gets a functor row "
                    "with `structural := true`, another item the row of its kind. The kernel applies it, and it has no obligation row.")
            if rows["abstract"]:
                text.append(
                    "An item whose bracket ends in \"not computable\" gets the row of its kind with its proved laws and no obligation row, "
                    "because no method gives its value on all inputs; a statement about it is settled by its laws.")
            if derived:
                text.append(
                    "For each item marked derived register the derivation row that composes the items of its `origin` line; "
                    "define no second primitive.")
            text.append(
                "The name of a row in the language is the one that stands after the item in the list above; without one it is the name "
                "that [contracts/dsl.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/"
                "contracts/dsl.md) of cas-dsl gives to the operation; without that it is `x.item_name(…)` for a method, decision or "
                "map of an object x and `ItemName(…)` for every other kind, from the second half of the item id. The arguments stand in "
                "the order of the `statement` line. If the name already belongs to a row with another meaning on the same objects, the "
                f"word `{module_name(self.inputs, category)}` is put before it.")
            text.append(
                "Reuse the declarations that the `formal` lines name. Answer every pair of parallel functors that the route "
                f"report prints for `{registry}` as the header line `parallel-routes` states. Import the module in "
                f"`LeanCategories/Catalogue/Semantics.lean`. Write `{example}`, which imports the module: for each item one `#eval` "
                "that prints the item id and the value of its `test` line, and one `example` with a proof where Lean cannot "
                "evaluate the value; the sentence after `not:` is refuted by an `example` as well. A `test` line without a verb names an "
                "object with the property of the item. Working rules: "
                "[docs/roles/formalization.md](../../docs/roles/formalization.md).")
            entries = []
            for i in identifiers:
                item = self.inputs.items[i]
                row = {"derivation": "derived", "theorem": "proof", "cell": "2-cell", "functor": "structural", "abstract": "not computable"}.get(
                    registry_row(item), "obligation")
                name = f"; name `{self.inputs.surface[i]}`" if i in self.inputs.surface else ""
                entries.append(f"`{i}` ({item['kind']}, {row}{name})")
            tasks.append(Planned(
                identifier, f"Formalize {self.named(category)}" + (f", part {number} of {total}" if total > 1 else ""),
                "formalization", units / HOUR,
                [module.replace(".", "/") + ".lean", example, "LeanCategories/Catalogue/Semantics.lean"],
                f"`just test-file {module.replace('.', '/')}.lean` exits 0; `lake env lean {example}` exits 0 and names every item of "
                f"this task; `lake exe cas-catalogue-routes --category {registry}` ends "
                "`result: 0 unanswered, 0 coherence equations open`; `python3 scripts/check_statement.py` ends `0 findings`; "
                "`just test-commit` exits 0.",
                " ".join(text), self.formal_needs(category, identifiers),
                ["FR-001"] * bool(native) + ["FR-002"] * bool(derived) + ["FR-003"] * first + ["FR-004", "FR-005"], entries))
            for i in identifiers:
                self.owner["formalization", i] = key
            self.last_formal[category] = key
            self.formal_rank[key] = len(self.formal_rank)
        rows = collections.Counter(registry_row(self.inputs.items[i]) for i in part.items())
        categories = list(part.by_category())
        identifier, fact = self.sample(part.items())
        shown = next((path for task in tasks for path in task.paths[1:2] if any(f"`{identifier}`" in e for e in task.items)), tasks[0].paths[1])
        counted = joined([count(rows[row], word) for row, word in (
            ("obligation", "obligation row"), ("derivation", "derivation row"), ("functor", "structural functor"),
            ("abstract", "row without a method"), ("cell", "2-cell"), ("theorem", "theorem")) if rows[row]], 6)
        return Section(part.number, part.title, {
            "Deliverable": f"the registry rows and proofs of {self.listing(categories)}: {counted}, with every pair of "
                           "parallel functors answered",
            "Inspect": f"run `lake env lean {shown}`; it prints the values of the items"
                       + (f", among them `{identifier}`: {fact}" if fact else "")
                       + f"; run `lake exe cas-catalogue-routes --category {category_id(self.inputs, categories[0])}`, which lists the "
                       "ways to forget structure, says which of them agree, and ends `result: 0 unanswered, 0 coherence equations open`",
            "Acceptance": "just test-push",
        }, tasks)

    def named(self, category: str) -> str:
        return f"{short_name(self.inputs.names[category])} ({category})"

    def listing(self, categories: list[str]) -> str:
        return joined([f"`{category}`" for category in categories], 6)


    def cas_links(self, version: int) -> str:
        return f"Formal milestone: {self.latest[FORMAL]}; Leaves milestone: {self.latest[LEAVES]}."

    def pin_task(self, part: Part, formal: Section, links: str, before: list[Key]) -> Planned:
        version = part.scope.version
        graph = [(self.key(FORMAL, version, task.id), task.prerequisites) for task in formal.tasks]
        return Planned(
            self.new_id(CAS, version), f"Set the formal revision to milestone {part.number}", "integration", PIN / HOUR,
            ["lakefile.lean", "lake-manifest.json"],
            '`python3 scripts/check_frozen.py "$(cat frozen.tag)"` prints `frozen: no kernel change`; `just test-commit` exits 0.',
            f"Set the lean-categories revision in `lakefile.lean` to the one published by milestone {part.number} and write "
            "`lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change "
            f"no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). {links}",
            list(dict.fromkeys(self.sinks(graph) + before)), ["FR-102", "FR-105"])

    def test_tasks(self, part: Part, links: str, pin: Key | None) -> list[Planned]:
        version = part.scope.version
        tasks = []
        for category, identifiers in part.by_category().items():
            for names, units in packed_roles(self.inputs, identifiers)["test"]:
                self.test_count[category] += 1
                number, total = self.test_count[category], self.test_total[category]
                identifier = self.new_id(CAS, version)
                module = module_name(self.inputs, category)
                checked, second = f"tests/checked/{module}.lean", f"tests/checked/{module}.py"
                prefix = names[0].split(".")[0]
                needs = {self.owner["formalization", i] for i in names}
                tasks.append(Planned(
                    identifier, f"Seal the statements of {self.named(category)}" + (f", part {number} of {total}" if total > 1 else ""),
                    "test", units / HOUR,
                    [f"tests/fixed/{category}/**", f"tests/families/{prefix}.*", f"tests/generated/{prefix}.*/**", checked, second,
                     "tests/expected.tsv", "tests/sealed.sha256", "tests/SUITE"],
                    "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; "
                    f"`just test-file {checked}` exits 0; `python3 {second}` exits 0; `just test-commit` exits 0.",
                    f"Read the entries of these items in the category file {category_link(self.inputs, category)}. Every statement is "
                    "written from the sentences of these entries, not from a Lean declaration; a declaration that says something else "
                    "than its sentence is reported to lean-categories. For each item "
                    f"write one file `tests/fixed/{category}/<item name>.cas` with the fact of its `test:` line as a statement of the "
                    "language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb "
                    "names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` "
                    "prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its "
                    "arguments, and nothing else. Write the sentence after "
                    f"`not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/{category}/refused/` with the "
                    "expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written "
                    "down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` "
                    "([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of "
                    "its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with "
                    "`just suite-regenerate`. Prove "
                    f"each fixed value as an `example` in `{checked}`, whose comment quotes the statement. For each item that has a value give at "
                    f"least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in "
                    f"`{second}`, which uses the standard library only; the comment above the statement names it. Add one row per file to "
                    "`tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in "
                    "`tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: "
                    f"[docs/roles/test.md](../../docs/roles/test.md). {links}",
                    [max(needs, key=self.formal_rank.get)] + [pin] * bool(pin), ["FR-101", "SC-101"],
                    [f"`{i}`" + (f" (name `{self.inputs.surface[i]}`)" if i in self.inputs.surface else "") for i in names]))
                for i in names:
                    self.owner["test", i] = self.key(CAS, version, identifier)
        return tasks

    def closing_task(self, closing: Closing, links: str, extra: list[Key]) -> Planned:
        formal, leaves = re.fullmatch(r"Formal milestone: (.*); Leaves milestone: (.*)\.", links).groups()
        task = planned_task(closing.record, self.index, CAS, version_feature(CAS, closing.version), (formal, leaves))
        task.prerequisites = list(dict.fromkeys(task.prerequisites + extra))
        return task

    def sample(self, identifiers: list[str]) -> tuple[str, str]:
        """An item and its true fact: the shortest one that is long enough to say something."""
        facts = []
        for identifier in identifiers:
            fact = clean(self.inputs.items[identifier].get("test", "").split("not:")[0])
            if len(fact) >= 12:
                facts.append((not 20 <= len(fact) <= 110, len(fact) if len(fact) > 110 else 0, len(facts), identifier, fact))
        if not facts:
            return identifiers[0] if identifiers else "", ""
        _, _, _, identifier, fact = min(facts)
        return identifier, shortened(fact, 160)


    def write_part(self, part: Part, extra_records: dict[str, list[Planned]]) -> None:
        version = part.scope.version
        categories = list(part.by_category())
        names = self.listing(categories) if categories else ""
        graph: list[tuple[Key, list[Key]]] = []

        def note(repo: str, section: Section) -> None:
            graph.extend((self.key(repo, version, task.id), task.prerequisites) for task in section.tasks)

        formal = None
        if part.formal:
            formal = self.formal_section(part)
            formal.tasks += extra_records.get(FORMAL, [])
            self.add_section(FORMAL, version, formal)
            note(FORMAL, formal)
        packed = {category: packed_roles(self.inputs, identifiers) for category, identifiers in part.by_category().items()}
        if any(tasks["leaf"] for tasks in packed.values()):
            self.latest[LEAVES] = f"{LEAVES} {version_feature(LEAVES, version)[:3]} {part.number}"
        links = self.cas_links(version)

        late: list[Closing] = []
        early: list[Closing] = []
        for closing in part.closings:
            named = set(re.findall(check_plan.TASK_ID, closing.record.fields["Prerequisites"]))
            needs_late = named & {other.record.id for other in late}
            (early if closing.record.role == "test" and not needs_late else late).append(closing)

        before = self.previous_end.get(version) or [self.release_of[version - 1]]
        pinned = [self.pin_task(part, formal, links, before)] if formal else []
        tests = pinned + self.test_tasks(part, links, self.key(CAS, version, pinned[0].id) if pinned else None)
        feature = version_feature(CAS, version)
        for closing in early:
            own = [self.last_formal[c] for c in self.closing_categories(closing) if c in self.last_formal]
            tests.append(self.closing_task(closing, links, own))
        tests.extend(t for t in extra_records.get(CAS, []) if t.role == "test")
        self.index.add(CAS, feature, part.number, [t.id for t in tests])
        graph.extend((self.key(CAS, version, t.id), t.prerequisites) for t in tests)

        if any(tasks["contract"] for tasks in packed.values()) or extra_records.get(CONTRACT):
            section = self.contract_section(part, packed, formal)
            section.tasks += extra_records.get(CONTRACT, [])
            self.add_section(CONTRACT, version, section)
            note(CONTRACT, section)
        if any(tasks["leaf"] for tasks in packed.values()) or extra_records.get(LEAVES):
            section = self.leaf_section(part, packed)
            section.tasks += extra_records.get(LEAVES, [])
            self.add_section(LEAVES, version, section)
            note(LEAVES, section)
        self.integration_section(part, names, links, late, graph, extra_records, tests)

    def closing_categories(self, closing: Closing) -> list[str]:
        named = re.split(r"[,\s]+", closing.record.fields.get("Category", ""))
        return [category for category in self.inputs.names if category in named or
                any(token.isdigit() and category.startswith(token + "-") for token in named)]

    def second_pin(self, part: Part, repo: str, title: str, paths: list[str], done: str, text: str, needs: list[Key],
                   requirement: str) -> Planned:
        """The first task of a part in the contract or in the leaves: the integration role sets the revision that the part reads."""
        version = part.scope.version
        return Planned(
            self.new_id(repo, version), title, "integration", PIN / HOUR, paths, done,
            f"{text} Change nothing else; no other task of the milestone changes a revision. Working rules: "
            "[docs/roles/integration.md](https://github.com/dzackgarza/cas-dsl/blob/main/docs/roles/integration.md) of cas-dsl.",
            needs, [requirement])

    def contract_section(self, part: Part, packed: dict, formal: Section | None) -> Section:
        version = part.scope.version
        formal_graph = [(self.key(FORMAL, version, t.id), t.prerequisites) for t in formal.tasks] if formal else []
        tasks = []
        if formal:
            tasks.append(self.second_pin(
                part, CONTRACT, f"Set the formal revision to milestone {part.number}", ["lakefile.lean", "lake-manifest.json", "api/**"],
                "`just check-export` exits 0; `just test-commit` exits 0.",
                f"Set the lean-categories revision in `lakefile.lean` and `lake-manifest.json` to the one published by lean-categories "
                f"{version_feature(FORMAL, version)[:3]} {part.number}, run `just export-api`, and stage the files that it writes below `api/`.",
                self.sinks(formal_graph), "FR-001"))
        for category, roles in packed.items():
            total = len(roles["contract"])
            for number, (names, units) in enumerate(roles["contract"], start=1):
                identifier = self.new_id(CONTRACT, version)
                forms = [i for i in names if i in self.inputs.forms]
                pages = [i for i in names if "contract" in check_plan.roles_of(self.inputs.items[i])]
                text = [f"The exported rows state the mathematics; the entries are in the category file {category_link(self.inputs, category)}."]
                if forms:
                    text.append(
                        "The value that stands in the bracket after an item needs a form of its own. Define it in `CasContract/Value.lean` "
                        "with its encoder, decoder and round-trip check, describe it in `api/wire-examples.md` with one example, and write "
                        "`tests/scenarios/forms/<item id>/accepted.json` and `malformed.json`; the second one breaks the condition that the "
                        "bracket states. A map or a family is sent as a registered map or by its values on a finite index set, never as text "
                        "of a program.")
                if set(names) - set(pages):
                    text.append(
                        "An item marked derived is composed by the kernel. It gets its value form and no page below `api/obligations/`.")
                text.append(
                    "Add each other value form that the rows of these items need and that `CasContract/Value.lean` lacks, with its "
                    "encoder, decoder and round-trip check, then run `just export-api`.")
                if pages:
                    text.append(
                        "Write in `tests/scenarios/laws/<item id>/` one scenario for the example, one for each law and one for each "
                        "constructor of each region, with inputs and outputs on the wire. Read `api/obligations/<item id>.md` as a leaf "
                        "author who has no other source: it begins with the plain sentence of the catalogue, states the meaning of every "
                        "argument, of the result and of every region with its class of maps, and names the Lean declaration last. A "
                        "sentence that is missing or wrong is a defect of the row or of the exporter: the sentence of a row is corrected in "
                        "lean-categories, the exporter here.")
                text.append("Working rules: [docs/roles/contract.md](../../docs/roles/contract.md).")
                tasks.append(Planned(
                    identifier, f"Publish the {'obligations' if pages else 'value forms'} of {self.named(category)}"
                    + (f", part {number} of {total}" if total > 1 else ""),
                    "contract", units / HOUR,
                    ["api/**", "CasContract/**"] + ["tests/scenarios/laws/**"] * bool(pages) + ["tests/scenarios/forms/**"] * bool(forms),
                    "`just check-export` exits 0; "
                    + ("the reference leaf passes every scenario below `tests/scenarios/laws/` of these items; " if pages else "")
                    + ("`cas-peer run` accepts each `accepted.json` and prints `malformed` for each `malformed.json` below "
                       "`tests/scenarios/forms/` of these items; " if forms else "") + "`just test-commit` exits 0.",
                    " ".join(text),
                    [self.key(CONTRACT, version, tasks[-1].id)] if tasks else self.sinks(formal_graph),
                    ["FR-002", "FR-003"],
                    [f"`{i}`" + (f" ({'' if i in pages else 'derived; '}form: {self.inputs.forms[i]})" if i in forms else "") for i in names]))
                for i in names:
                    self.owner["contract", i] = self.key(CONTRACT, version, identifier)
        categories = [category for category, roles in packed.items() if roles["contract"]]
        listed = [i for roles in packed.values() for names, _ in roles["contract"] for i in names]
        ports = [i for i in listed if "contract" in check_plan.roles_of(self.inputs.items[i])]
        forms = [i for i in listed if i in self.inputs.forms]
        first, fact = self.sample(ports or listed)
        return Section(part.number, part.title, {
            "Deliverable": (f"the obligation pages and the wire scenarios of {count(len(ports), 'obligation')}" if ports else "")
                           + (" and " if ports and forms else "") + (count(len(forms), "new value form") if forms else "")
                           + f" of {self.listing(categories)}",
            "Inspect": (f"open `api/obligations/{first}.md`; it states the operation in plain mathematics, its laws and its regions; "
                        f"`tests/scenarios/laws/{first}/example.json` holds the request and the answer"
                        + (f" of the example: {fact}" if fact else "") if ports else
                        f"open `api/wire-examples.md` at the entry `{forms[0]}`, which describes the value: {self.inputs.forms[forms[0]]}"),
            "Acceptance": "just test-push",
        }, tasks)

    def leaf_section(self, part: Part, packed: dict) -> Section:
        version = part.scope.version
        tasks = []
        served = [i for roles in packed.values() for names, _ in roles["leaf"] for i in names]
        bindings = []
        if served:
            issue = self.inputs.issues.rows[CAS, version_feature(CAS, version)][0]
            published = list(dict.fromkeys(self.owner["contract", i] for i in served))
            tasks.append(self.second_pin(
                part, LEAVES, f"Set the contract revision to milestone {part.number}", ["contract.pin"],
                "`just setup` and `cas-peer audit leaves.json` exit 0; `just test-commit` exits 0.",
                f"Set `contract.pin` to the revision published by {CONTRACT} {version_feature(CONTRACT, version)[:3]} {part.number}. "
                "Earlier claims stay admitted and the new obligations are listed as open.",
                [published[-1], self.key(CAS, 2, "T361"), (LEAVES, "000-feedback-loop", "T611")], "FR-002"))
        for category, roles in packed.items():
            total = len(roles["leaf"])
            for number, (names, units) in enumerate(roles["leaf"], start=1):
                identifier = self.new_id(LEAVES, version)
                entries, files, own = [], [], False
                for i in names:
                    system, prefix, functions = engine_choice(self.inputs.items[i])
                    functions = re.sub("[{}]", "", functions)
                    if system:
                        entries.append(f"`{i}` ({system}: {shortened(clean(functions), 80)})" if clean(functions) else f"`{i}` ({system})")
                    else:
                        entries.append(f"`{i}` (own algorithm)")
                        own = True
                    files.append(f"backends/{prefix}_{re.sub(r'^[0-9]{3}-', '', category).replace('-', '_')}.py")
                files = list(dict.fromkeys(files))
                pin = tasks[0].id
                needs = [self.key(LEAVES, version, pin)]
                sealed = list(dict.fromkeys(self.owner["test", i][2] for i in names))
                bindings.append(f"{identifier} uses {', '.join(sealed)}")
                for test in sealed:
                    self.sealed_inputs[version].append(
                        f"{part.number}\t{pin}\t{identifier}\t{issue}\t{test}\t{part.number}")
                text = [
                    "Read `api/obligations/<item>.md` of the pinned contract for each item; the `compute:` line of its entry in the "
                    f"category file {category_link(self.inputs, category)} names the domain and the method.",
                    f"Answer the requests of each item in {joined([f'`{name}`' for name in files])}, with the engine function that "
                    "stands after the item in the list above. If this function does not give the value on the whole region of the "
                    "`compute:` line, serve the part that it covers, or use another system of the `engines:` line in "
                    f"`backends/<system>_{re.sub(r'^[0-9]{3}-', '', category).replace('-', '_')}.py`.",
                ]
                if own:
                    text.append("Own algorithm means: implement the method of the `compute:` line, because no installed system has it.")
                text.append(
                    "Declare in `leaves.json` one claim for each implemented obligation. Its region holds exactly the objects on which the "
                    "program is correct, and `arrows` names the class of maps on which it is correct: `none`, `isos`, `all` or another "
                    "published class. Put a region that is started and not finished under `inProgress` and leave every other region "
                    "undeclared; a claim on a part of an obligation completes this task. If `cas-peer audit leaves.json` lists a pair of "
                    "routes of a category without an answer, give the answer in `answers` as "
                    "`docs/claims.md` of the contract describes. Write the blocks of these items from the audit to "
                    f"`audits/{category}.txt`. Tests of the programs themselves stand in `tests/`. Working rules: "
                    "[docs/roles/leaf.md](../../docs/roles/leaf.md).")
                tasks.append(Planned(
                    identifier, f"Implement {self.named(category)}" + (f", part {number} of {total}" if total > 1 else ""),
                    "leaf", units / HOUR,
                    [f"backends/*_{re.sub(r'^[0-9]{3}-', '', category).replace('-', '_')}.py", "leaves.json", f"audits/{category}.txt", "tests/**"],
                    "`cas-peer audit leaves.json` exits 0 and its blocks of these items equal the committed "
                    f"`audits/{category}.txt`; `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws` "
                    "prints no line that begins with `failed`; `python3 scripts/check_leaf_rules.py` and `just test-commit` exit 0.",
                    " ".join(text), list(dict.fromkeys(needs)),
                    ["FR-001", "FR-002", "FR-003", "FR-004"], entries))
                for i in names:
                    self.owner["leaf", i] = self.key(LEAVES, version, identifier)
        if bindings:
            tasks[0].body += (
                " The integration workspace must pass the T611 seal check for this pin using sealed-inputs.tsv "
                f"before admitting backend work. Required test commits from dzackgarza/cas-dsl#{issue}: "
                + "; ".join(bindings) + ".")
            tasks[0].acceptance = (
                f"The T611 check must match every sealed-inputs.tsv row for {tasks[0].id} to the task list and "
                "immutable suite target. Record its receipt in task evidence. Missing or stale evidence must "
                "prevent this pin from landing. " + tasks[0].acceptance)
        categories = [category for category, roles in packed.items() if roles["leaf"]]
        first, fact = self.sample(served)
        return Section(part.number, part.title, {
            "Deliverable": f"programs with claims for {count(len(served), 'obligation')} of {self.listing(categories)}, and the audit "
                           "that shows which regions are covered and which are open",
            "Inspect": f"run `cas-peer run --manifest leaves.json .cache/contract/$(cat contract.pin)/tests/scenarios/laws/{first}`; it asks "
                       "the program for the example" + (f" ({fact})" if fact else "") + " and prints `ok` for each scenario of a claimed "
                       "region; the last line of `cas-peer audit leaves.json` counts the obligations that are complete, partial and open",
            "Acceptance": "just test-push",
        }, tasks)

    def integration_section(self, part: Part, names: str, links: str, late: list[Closing],
                            graph: list[tuple[Key, list[Key]]], extra_records: dict[str, list[Planned]],
                            tests: list[Planned]) -> None:
        version = part.scope.version
        tasks = []
        before = self.previous_end.get(version) or [self.release_of[version - 1]]
        if part.formal:
            identifier = self.new_id(CAS, version)
            tasks.append(Planned(
                identifier, f"Integrate {part.title}", "integration", INTEGRATION / HOUR,
                ["lakefile.lean", "lake-manifest.json", "leaves.pin", "tests/green.txt", f"releases/v{version}.cells", "README.md"],
                "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v" + f"{version}.cells` exits 0; "
                '`python3 scripts/check_frozen.py "$(cat frozen.tag)"` prints `frozen: no kernel change`.',
                "Verify the immutable suite tag set on the last independent test commit before backend work. "
                "Keep the expected answers fixed during integration. Publish the tag with the accepted capability and "
                "verify its row in ai-review-ci pins/suites.tsv before relying on the release. "
                "Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those "
                f"published by milestone {part.number}. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to "
                f"`releases/v{version}.cells` each pair of obligation and region that the audit reports as covered and that passes. "
                "The leaves are used as published programs; their source is not read. "
                f"Add or update in `README.md` the line of each category ({names}) with its audit counts and one statement that a "
                "reader can run. Change nothing in `CasElaborator/`. Working rules: "
                f"[docs/roles/integration.md](../../docs/roles/integration.md). {links}",
                self.sinks(graph), ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]))
            before = [self.key(CAS, version, identifier)]
        self.index.add(CAS, version_feature(CAS, version), part.number, [t.id for t in tasks] + [c.record.id for c in late])
        tasks += [self.closing_task(closing, links, before) for closing in late]
        tasks += [task for task in extra_records.get(CAS, []) if task.role != "test"]
        tasks = tests + tasks
        if not tasks:
            return
        sample = ": ".join(filter(None, self.sample(part.items()))).replace(": ", "`: ", 1)
        sample = f"`{sample}" if "`: " in sample else ""
        section = Section(part.number, part.title, {
            "Deliverable": f"{part.title}, computed through the language" + (f"; a statement that runs is {sample}" if sample else ""),
            "Inspect": "read the lines of these categories in `README.md`, each with a statement and its answer, and run one of "
                       "them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`",
            "Acceptance": "just accept",
        }, tasks)
        self.index.sections[CAS, version_feature(CAS, version)].pop(section.number, None)
        self.add_section(CAS, version, section)
        self.previous_end[version] = self.sinks([(self.key(CAS, version, t.id), t.prerequisites) for t in tasks])

    def release(self, version: int, number: str, title: str) -> None:
        """The last task of a version. It stands in the last cas-dsl section of the milestone `number`."""
        feature = version_feature(CAS, version)
        sections = self.sections[CAS, version]
        section = sections[-1] if sections and re.sub("[a-z]$", "", sections[-1].number) == number else None
        existing = [t for s in sections for t in s.tasks if re.match(rf"Release version {version}\b", t.title)]
        if existing:
            self.release_of[version] = (CAS, feature, existing[-1].id)
            return
        if section is None:
            if not sections:
                raise RecordError(f"version {version}: release needs a delivery in cas-dsl")
            section = sections[-1]
        graph = []
        for (repo, other), found in self.sections.items():
            if other == version:
                graph += [(self.key(repo, version, t.id), t.prerequisites) for s in found for t in s.tasks]
        last = [key for key in self.elsewhere.get(version, []) if key not in {p for _, providers in graph for p in providers}]
        identifier = self.new_id(CAS, version)
        section.tasks.append(Planned(
            identifier, f"Release version {version}", "integration", RELEASE / HOUR,
            [f"releases/v{version}.toml", f"releases/v{version}.cells", "README.md"],
            f"`just accept` ends `result: CONSISTENT`; `just audit --require releases/v{version}.cells` exits 0; "
            f"`git describe --exact-match` prints `v{version}.0` after the milestone is pushed.",
            f"Agent: frontier. Write `releases/v{version}.toml` with the revisions of the four repositories and the tag of the test "
            f"suite. Freeze `releases/v{version}.cells`: the pairs of obligation and region that the version promises. State in "
            "`README.md` what the version computes and what the audit lists as open. Create the tag "
            f"`v{version}.0` on the pushed commit. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). "
            f"{self.cas_links(version)}",
            (self.sinks(graph) or [self.release_of[version - 1]]) + last, ["FR-106", "SC-102", "SC-103", "SC-104"]))
        self.index.add(CAS, feature, section.number, [identifier])
        self.release_of[version] = (CAS, feature, identifier)




@dataclass
class Result:
    files: dict[tuple[str, str], str]
    milestones: list[list[str]]
    messages: list[str]


def place_closings(inputs: Inputs, files: list[RecordFile], home: dict[str, str],
                   runs: dict[str, list[tuple[str, list[str]]]], committed: dict[str, str]) -> dict[tuple[str, int], list[Closing]]:
    """Closing tasks by (scope, position of the run of items after which they stand)."""
    order = {label: scope.order for label, scope in inputs.scopes.items()}
    closings: dict[str, Closing] = {}
    for file in files:
        if file.repo == CAS and file.in_version_directory:
            for record in file.loose:
                closings[record.id] = Closing(record, int(file.feature[-1]))
    place = {item: (order[label], n, label) for label, found in runs.items() for n, (_, items) in enumerate(found) for item in items}
    position: dict[str, tuple[int, int, str]] = {}
    for identifier, closing in closings.items():
        fields = closing.record.fields
        version_scopes = [label for label in runs if inputs.scopes[label].version == closing.version]
        named = [token for token in re.split(r"[,\s]+", fields.get("Category", "")) if token]
        categories = [c for c in inputs.names if any(c == t or (t.isdigit() and c.startswith(t + "-")) for t in named)]
        if len(categories) < len(named) or not named and not fields.get("Scope"):
            raise RecordError(f"{identifier}: Category names no category file: {fields.get('Category', '')}")
        if fields.get("Scope"):
            wanted = fields["Scope"].strip("{} ")
            wanted = committed.get(wanted, wanted).split(".")[0]
            if wanted not in version_scopes:
                raise RecordError(f"{identifier}: Scope {wanted} has no generated tasks in version {closing.version}")
            candidates = [(order[wanted], n, wanted) for n, (c, _) in enumerate(runs[wanted]) if c in categories] or \
                         [(order[wanted], len(runs[wanted]) - 1, wanted)]
        else:
            homes = collections.Counter(home[i] for i, item in inputs.items.items()
                                        if item["category"] in categories and home[i] in version_scopes)
            preferred = max(homes, key=lambda label: (homes[label], order[label]), default="")
            found = [(order[label], n, label) for label in version_scopes for n, (c, _) in enumerate(runs[label]) if c in categories]
            candidates = [entry for entry in found if entry[2] == preferred] or found
            if not candidates:
                raise RecordError(f"{identifier}: no item of {', '.join(categories)} is generated in version {closing.version}")
        for item in re.split(r"[,\s]+", fields.get("Catalogue items", "")):
            if item not in place:
                continue
            if inputs.scopes[place[item][2]].version > closing.version:
                raise RecordError(f"{identifier}: item {item} belongs to {place[item][2]}, after version {closing.version}")
            if place[item][2] in version_scopes:
                candidates.append(place[item])
        position[identifier] = max(candidates)
    providers = {identifier: [name for name in re.findall(check_plan.TASK_ID, closing.record.fields["Prerequisites"])
                              if name in closings and closings[name].version == closing.version]
                 for identifier, closing in closings.items()}
    if cycle := check_plan.find_cycle(providers):
        raise RecordError("closing tasks need each other: " + " -> ".join(cycle))
    ordered: list[str] = []

    def visit(identifier: str) -> None:
        if identifier in ordered:
            return
        for provider in providers[identifier]:
            visit(provider)
            position[identifier] = max(position[identifier], position[provider])
        ordered.append(identifier)

    for identifier in closings:
        visit(identifier)
    placed: dict[tuple[str, int], list[Closing]] = collections.defaultdict(list)
    for identifier in ordered:
        _, run, label = position[identifier]
        placed[label, run].append(closings[identifier])
    return placed


def part_titles(inputs: Inputs, parts: list[Part]) -> None:
    """A title from the names of the categories; a category in several parts gets its place."""
    spread: dict[str, list[Part]] = collections.defaultdict(list)
    for part in parts:
        for category in part.by_category():
            spread[category].append(part)
    for part in parts:
        names = []
        for category in part.by_category():
            name = short_name(inputs.names[category])
            places = spread[category]
            names.append(name + (f" ({places.index(part) + 1} of {len(places)})" if len(places) > 1 else ""))
        largest = sorted(range(len(names)), key=lambda n: -len(list(part.by_category().values())[n]))[:3]
        kept = [names[n] for n in sorted(largest)]
        rest = len(names) - len(kept)
        part.title = "; ".join(kept) + (f"; and {count(rest, 'more category').replace('categorys', 'categories')}" if rest else "") \
            if names else part.scope.title


def version_1_owners(files: list[RecordFile], inputs: Inputs, index: Index) -> dict[str, Key]:
    """Item -> the formal task of version 1 that delivers it: by the records, else by the milestone of its rule."""
    owners: dict[str, Key] = {}
    for file in files:
        if file.repo != FORMAL:
            continue
        for milestone in file.milestones:
            if not milestone.label.startswith("v1."):
                continue
            for record in milestone.tasks:
                for item in re.findall(r"[\w-]+\.[\w-]+", record.fields.get("Catalogue items", "")):
                    owners[item] = (FORMAL, file.feature, record.id)
    last: dict[int, Key] = {}
    for (repo, feature), numbers in index.sections.items():
        if repo == FORMAL:
            for number, tasks in numbers.items():
                if number.startswith("v1."):
                    place = number_key(number)[1]
                    last[place] = max(last.get(place, ("", "", "")), (FORMAL, feature, tasks[-1]))
    for identifier in inputs.items:
        target = home_scope(inputs, identifier)
        if identifier not in owners and target.startswith("v1."):
            earlier = [place for place in last if place <= int(target[3:])]
            if earlier:
                owners[identifier] = last[max(earlier)]
    return owners


def render_plan(root: Path, feature: str) -> str:
    """Use the native renderer and recover unchanged completions even without tasks.md."""
    src = root.parent / "ai/spec-kit/structured/src"
    if src.is_dir() and str(src) not in sys.path:
        sys.path.insert(0, str(src))
    try:
        from speckit_structured.checkout import completion_states
        from speckit_structured.plan import load_plan
        from speckit_structured.render import render_tasks_markdown
    except ImportError as error:
        raise RecordError("provide the ai checkout with the structured plan renderer beside the repositories") from error
    path = root / "specs" / feature / "plan.json"
    try:
        plan = load_plan(path)
        if plan.feature != feature:
            raise RecordError(f"{path} belongs to {plan.feature}")
        states = completion_states(root, plan) if (root / ".git").exists() else {}
        return render_tasks_markdown(plan, states)
    except (ValueError, OSError) as error:
        raise RecordError(f"{path}: {error}") from error


def approved_document(document: check_plan.Document, text: str, rows: list[list[str]]) -> str:
    """A task split can change the ordered task list while preserving the approved result."""
    label = f"{document.repo}/{document.feature}"
    outcomes = collections.defaultdict(list)
    for task in document.tasks:
        outcomes[task.milestone].append(task)
    titles = re.findall(r"^## Milestone (\S+): (.+)$", text, re.M)
    if titles != [(number, title) for number, title, _, _ in rows] or list(outcomes) != [r[0] for r in rows]:
        raise RecordError(f"{label}: missing, repeated or changed outcome")
    for number, title, identifiers, expected in rows:
        work = outcomes[number]
        if not title.strip() or [t.id for t in work] != identifiers.split(","):
            raise RecordError(f"{label} {number}: missing, moved or repeated task")
        items = set()
        for task in work:
            _, listed = check_plan.role_and_items(task.description)
            if len(listed) != len(set(listed)):
                raise RecordError(f"{label} {task.id}: duplicate catalogue item")
            items.update(listed)
        if (",".join(sorted(items)) or "-") != expected:
            raise RecordError(f"{label} {number}: catalogue membership differs")
    return text


def outcome_rows(outcomes: list[list[str]], documents: list[check_plan.Document],
                 catalogue: dict[str, dict[str, str]]) -> list[list[str]]:
    """Recompute each outcome from the work actually assigned to every contributor."""
    cells = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    contributions = collections.defaultdict(list)
    items = collections.defaultdict(set)
    titles = collections.defaultdict(set)
    providers = {}
    prerequisites = collections.defaultdict(set)
    for doc in documents:
        issue = f"{check_plan.OWNER}/{doc.repo}#{doc.issue}"
        previous = None
        for task in doc.tasks:
            stage = check_plan.MILESTONE_NUMBER.fullmatch(task.milestone)
            if not stage or int(stage[1]) not in VERSIONS or not check_plan.in_plan(task):
                continue
            number = f"v{stage[1]}.{stage[2]}"
            if previous and previous != number:
                prerequisites[number].add(previous)
            previous = number
            providers[f"{issue}:{task.id}"] = number
            for ref in task.prerequisites:
                prerequisites[number].add(ref if ":" in ref else f"{issue}:{ref}")
            if task.milestone in doc.milestones:
                titles[number].add(doc.milestones[task.milestone]["title"])
            cells[number][doc.repo][doc.feature[:3], task.milestone] += 1
            contributions[number].append(task.planned)
            items[number].update(check_plan.role_and_items(task.description)[1])
    rows = [["number", "scope", "part", "title", "hours", *REPOSITORIES, "categories", "items"]]
    slots = set()
    for row in outcomes:
        if len(row) != 4 or not all(field.strip() for field in row):
            raise RecordError(f"outcomes.tsv: incomplete outcome {row}")
        number, scope, part, title = row
        if number not in cells or (scope, part) in slots or not scope.startswith(number[:2].upper() + "-"):
            raise RecordError(f"outcomes.tsv: unused or duplicate outcome {number} at {scope}.{part}")
        if titles[number] and title not in titles[number]:
            raise RecordError(f"outcomes.tsv: title of {number} differs from the contributing plans")
        for ref in sorted(prerequisites[number]):
            provider = providers.get(ref, ref)
            if provider != number and provider in cells:
                raise RecordError(f"outcomes.tsv: {provider} must precede {number}")
        slots.add((scope, part))
        hours = math.fsum(contributions[number])
        if not 0 < hours < check_plan.MILESTONE_HOURS:
            raise RecordError(f"{number}: check the outcome budget of {hours:g}h")
        entries = cells.pop(number)
        owners = ["; ".join(f"{feature} {name} ({count})" for (feature, name), count in entries[repo].items()) or "-"
                  for repo in REPOSITORIES]
        categories = sorted({catalogue[item]["category"] for item in items[number]})
        rows.append([*row, f"{hours:g}", *owners, " ".join(categories) or "-", str(len(items[number]))])
    if cells:
        raise RecordError(f"outcomes.tsv: missing outcomes for {', '.join(cells)}")
    return rows


def sealed_table(leaves: check_plan.Document, cas: check_plan.Document) -> str:
    """Every native computation must have the complete independent tests for its items."""
    tests = {t.id: t for t in cas.tasks if check_plan.role_and_items(t.description)[0] == "test"}
    work = {t.id: (t.milestone, set(items)) for t in leaves.tasks for role, items in [check_plan.role_and_items(t.description)]
            if role == "leaf"}
    bindings = ["delivery\tpin\tbackend\tcas_issue\tsealed_task\tcas_delivery"]
    for pin in leaves.tasks:
        for backend, names in check_plan.sealed_pairs(pin, cas.issue):
            if backend not in work or "dzackgarza/lean-cas-dsl-leaves#10:T611" not in pin.prerequisites:
                raise RecordError(f"{leaves.feature} {pin.id}: invalid sealed input for {backend}")
            delivery, remaining = work.pop(backend)
            if delivery != pin.milestone:
                raise RecordError(f"{leaves.feature} {backend}: pin belongs to another delivery")
            for name in names.split(", "):
                test = tests.get(name)
                if test and test.milestone != delivery:
                    raise RecordError(f"{leaves.feature} {backend}: test {name} belongs to another delivery")
                covered = remaining.intersection(check_plan.role_and_items(test.description)[1]) if test else set()
                if not covered:
                    raise RecordError(f"{leaves.feature} {backend}: missing or unrelated test {name}")
                remaining.difference_update(covered)
                bindings.append(f"{pin.milestone}\t{pin.id}\t{backend}\t{cas.issue}\t{name}\t{test.milestone}")
            if remaining:
                raise RecordError(f"{leaves.feature} {backend}: unsealed items {sorted(remaining)}")
    if work:
        raise RecordError(f"{leaves.feature}: missing sealed inputs for {', '.join(work)}")
    return "\n".join(bindings) + "\n"


def approved_build(repos: Path, catalogue: Path, plan: Path) -> Result:
    """Prepare and verify all views before opening any output for writing."""
    items = check_plan.read_catalogue(catalogue)
    if not items:
        raise RecordError(f"missing catalogue in {catalogue}")
    if not (plan / "outcomes.tsv").is_file():
        raise RecordError("missing outcomes.tsv for approved plans")
    rows = collections.defaultdict(list)
    for row in read_tsv(plan / "deliveries.tsv"):
        if len(row) != 6:
            raise RecordError("deliveries.tsv needs six columns per outcome")
        rows[tuple(row[:2])].append(row[2:])
    files = {}
    versions = {(r, version_feature(r, v)) for r in FIRST_FEATURE for v in VERSIONS}
    if set(rows) != versions:
        raise RecordError(f"deliveries.tsv: missing or unknown plans {sorted(versions ^ set(rows))}")
    issues = Issues.read(plan / "issues.tsv")
    by_feature = {}
    for key, (issue, _) in issues.rows.items():
        repo, feature = key
        if repo not in REPOSITORIES or issue >= check_plan.PLACEHOLDER_ISSUE:
            continue
        directory = repos / repo / "specs" / feature
        if not (directory / "plan.json").is_file() and key not in versions:
            if not (directory / "tasks.md").is_file():
                raise RecordError(f"{key}: missing companion plan")
            continue
        text = render_plan(repos / repo, feature)
        doc = check_plan.parse_document(text, repo, feature)
        if doc.issue != issue or doc.errors:
            raise RecordError(f"{repo}/{feature}: expected issue {issue}, got {doc.issue}. {' '.join(doc.errors)}")
        if key in versions:
            text = approved_document(doc, text, rows.pop(key))
        files[repo, f"specs/{feature}/tasks.md"] = text
        by_feature[key] = doc
    if rows:
        raise RecordError(f"unregistered catalogue plan {next(iter(rows))}")
    for version in VERSIONS:
        feature = version_feature(LEAVES, version)
        cas = by_feature[CAS, version_feature(CAS, version)]
        files[LEAVES, f"specs/{feature}/sealed-inputs.tsv"] = sealed_table(by_feature[LEAVES, feature], cas)
    roots = {r: repos / r for r in REPOSITORIES}
    findings, documents, _ = check_plan.check(roots, catalogue, files, plan)
    if findings:
        raise RecordError("\n".join(findings))
    milestones = outcome_rows(read_tsv(plan / "outcomes.tsv"), documents, items)
    files[CAS, f"{PLAN}/milestones.tsv"] = "".join("\t".join(row) + "\n" for row in milestones)
    return Result(files, milestones, ["Rendered approved catalogue deliveries."])


def build(repos: Path, catalogue: Path, plan: Path, partial: bool = False) -> Result:
    inputs = read_inputs(plan, catalogue)
    messages = inputs.messages
    committed = {}
    if (plan / "milestones.tsv").exists():
        committed = {row[0]: f"{row[1]}.{row[2]}" for row in read_tsv(plan / "milestones.tsv")}
    files = read_record_files(repos, committed)
    documents = read_labelled_documents(repos, committed)
    home, final = allocate(inputs)
    moved = [i for i in inputs.items if home[i] != final[i]]
    crossing = [i for i in moved if inputs.scopes[home[i]].version != inputs.scopes[final[i]].version]
    messages.append(f"{len(inputs.items)} items; {len(moved)} moved to a later scope by their needs, {len(crossing)} of them to a later version")

    runs: dict[str, list[tuple[str, list[str]]]] = {}
    for label, scope in inputs.scopes.items():
        if scope.kind == "catalogue":
            inside = [i for i in inputs.items if final[i] == label]
            if inside:
                runs[label] = order_items(inputs, scope, inside)
    placed = place_closings(inputs, files, home, runs, committed)
    reserved: dict[str, dict[str, int]] = collections.defaultdict(lambda: collections.defaultdict(int))
    headings: dict[str, dict[str, str]] = collections.defaultdict(dict)
    for file in files:
        for milestone in file.milestones:
            if milestone.label.startswith("{"):
                scope, part, _ = label_of(milestone.label)
                reserved[scope][part] += round(sum(task.budget for task in milestone.tasks) * HOUR)
                if file.repo == CAS or part not in headings[scope]:
                    headings[scope][part] = milestone.title
    for file in documents:
        for label, title, total, _ in document_milestones(file.text):
            if label.startswith("{"):
                scope, part, _ = label_of(label)
                reserved[scope][part] += round(total * HOUR)
                headings[scope].setdefault(part, title)
    for label in sorted(set(reserved) - set(inputs.scopes)):
        if not partial:
            raise RecordError(f"{{{label}}}: add a row for this scope to plan/scopes.tsv")
        version = int(label[1])
        place = max(scope.order for scope in inputs.scopes.values() if scope.version == version)
        inputs.scopes[label] = Scope(label, version, place, "records", "", label, [])
        messages.append(f"scope {label} has no row in plan/scopes.tsv; it is placed at the end of version {version}")

    all_parts: list[Part] = []
    numbers: dict[tuple[str, str], str] = {}
    seen: set[str] = set()
    last_scope = {}
    for label, scope in sorted(inputs.scopes.items(), key=lambda entry: entry[1].order):
        if label in runs or label in reserved:
            last_scope[scope.version] = label
    position: collections.Counter = collections.Counter()
    program: list[tuple[str, Scope, str, Part | None]] = []
    for label, scope in sorted(inputs.scopes.items(), key=lambda entry: entry[1].order):
        if label in runs:
            closings = {run: found for (name, run), found in placed.items() if name == label}
            hours_of = {int(k): units for k, units in reserved[label].items() if k.isdigit()}
            parts = cut_into_parts(inputs, scope, runs[label], closings, seen, hours_of, last_scope[scope.version] == label)
            all_parts += parts
            entries = [(k, None) for k in sorted(reserved[label], key=part_key) if not k.isdigit()]
            entries += [(str(part.index), part) for part in parts]
        else:
            entries = [(k, None) for k in sorted(reserved.get(label, {}), key=part_key)]
            if not entries and scope.label != "V5-FAM-REST":
                messages.append(f"scope {label} has no records yet")
        for k, part in entries:
            position[scope.version] += 1
            number = f"v{scope.version}.{position[scope.version]}"
            numbers[label, k] = number
            if part:
                part.number = number
            program.append((number, scope, k, part))
    part_titles(inputs, all_parts)

    writer = Writer(inputs, all_parts, final)
    writer.index.partial = partial
    writer.category_home = category_homes(inputs, home)
    present: dict[str, dict[str, set[str]]] = collections.defaultdict(lambda: collections.defaultdict(set))
    for number, _, _, part in program:
        if part:
            found = [packed_roles(inputs, names) for names in part.by_category().values()]
            for repo, exists in ((FORMAL, bool(part.formal)), (CONTRACT, any(r["contract"] for r in found)),
                                 (LEAVES, any(r["leaf"] for r in found))):
                if exists:
                    present[repo][version_feature(repo, part.scope.version)].add(number)
            present[CAS][version_feature(CAS, part.scope.version)].add(number)
    for file in files:
        for milestone in file.milestones:
            if milestone.label.startswith("{"):
                scope, part, suffix = label_of(milestone.label)
                merged = file.in_version_directory and scope in runs
                present[file.repo][file.feature].add(numbers[scope, part] + ("" if merged else suffix))
            else:
                present[file.repo][file.feature].add(milestone.label)
    for file in documents:
        for label, *_ in document_milestones(file.text):
            if label.startswith("{"):
                scope, part, suffix = label_of(label)
                present[file.repo][file.feature].add(numbers[scope, part] + suffix)

    def number_text(text: str, home_repository: str) -> str:
        """Labels as numbers. `{SCOPE}` without a repository means its last milestone in the repository of the text."""
        def replace(match: re.Match) -> str:
            scope = match["scope"]
            known = [k for (label, k) in numbers if label == scope]
            if not known:
                note = f"{{{scope}}} has no milestone; the label is kept"
                if note not in messages:
                    messages.append(note)
                return match[0]
            here = {re.sub("[a-z]$", "", n) for found in present[match["repo"] or home_repository].values() for n in found}
            own = [k for k in known if numbers[scope, k] in here]
            part = match["part"] or max(own or known, key=part_key)
            if (scope, part) not in numbers:
                note = f"{match[0]}: the milestones of the scope are {' '.join(sorted(known, key=part_key))}"
                if not partial:
                    raise RecordError(note)
                messages.append(note)
                return match[0]
            number = numbers[scope, part] + (match["suffix"] or "")
            if match["repo"]:
                prefix = (match["feature"] or "").strip()
                sections = [n for feature, found in present[match["repo"]].items() if feature.startswith(prefix) for n in found]
                same = [n for n in sections if n == number or re.sub("[a-z]$", "", n) == number]
                limit = number_key(number)
                earlier = [n for n in sections if number_key(n)[:2] <= limit[:2] and number_key(n)[0] == limit[0]]
                number = max(same or earlier or [number], key=number_key)
                return f"{match['repo']} {match['feature'] or ''}{number}"
            return number
        return LABEL.sub(replace, text)

    output: dict[tuple[str, str], str] = {}
    renumbered: list[RecordFile] = []
    for file in files:
        text = number_text(file.text, file.repo)
        milestones, loose = parse_records(text, file.path.name)
        renumbered.append(RecordFile(file.repo, file.feature, file.path, text, milestones, loose))
        if text != file.path.read_text(encoding="utf-8"):
            output[file.repo, file.path.relative_to(repos / file.repo).as_posix()] = text
    for file in documents:
        quoted = re.sub(r"`\{V\d-[A-Z0-9-]+\}`", lambda match: name_ranges(match[0], numbers), file.text)
        text = inputs.issues.titled(number_text(quoted, file.repo), file.repo, file.feature)
        output[file.repo, f"specs/{file.feature}/tasks.md"] = text
        for number, _, _, tasks in document_milestones(text):
            writer.index.add(file.repo, file.feature, number, tasks)
            if number_key(number)[0] >= 2 and tasks:
                writer.elsewhere.setdefault(number_key(number)[0], []).append((file.repo, file.feature, tasks[-1]))

    record_paths = {file.path for file in files + documents}
    for repo in REPOSITORIES:
        for path in markdown_files(repos / repo):
            if path not in record_paths and re.search(r"\{V[2-5]-", text := path.read_text(encoding="utf-8")):
                output[repo, path.relative_to(repos / repo).as_posix()] = number_text(name_ranges(text, numbers), repo)

    index_other_documents(writer.index, repos, renumbered, documents)
    writer.delivered_by_version_1 = version_1_owners(renumbered, inputs, writer.index)
    if not writer.delivered_by_version_1:
        messages.append("no formal records of version 1 found; needs that version 1 delivers have no prerequisite")
    writer.release_of[1] = last_task_of_version_1(writer.index)
    by_number: dict[str, list[tuple[RecordFile, object]]] = collections.defaultdict(list)
    for file in renumbered:
        for milestone in file.milestones:
            if file.in_version_directory:
                by_number[re.sub("[a-z]$", "", milestone.label)].append((file, milestone))
    for number, _, _, part in program:
        for file, milestone in by_number.get(number, []):
            writer.index.add(file.repo, file.feature, number if part else milestone.label, [t.id for t in milestone.tasks])

    for (label, run), found in placed.items():
        for closing in found:
            writer.index.sections.setdefault((CAS, version_feature(CAS, closing.version)), {}).setdefault("closing", []).append(closing.record.id)

    table = []
    for position_, (number, scope, k, part) in enumerate(program):
        final_of_version = position_ + 1 == len(program) or program[position_ + 1][1].version != scope.version
        if part:
            for closing in part.closings:
                closing.record = next(r for f in renumbered if f.repo == CAS for r in f.loose if r.id == closing.record.id)
            extra: dict[str, list[Planned]] = collections.defaultdict(list)
            for file, milestone in by_number.get(number, []):
                for record in milestone.tasks:
                    links = (writer.latest[FORMAL], writer.latest[LEAVES]) if file.repo == CAS else None
                    extra[file.repo].append(planned_task(record, writer.index, file.repo, file.feature, links))
            writer.write_part(part, extra)
            title = part.title
        else:
            title = headings[scope.label].get(k, scope.title)
            for file, milestone in by_number.get(number, []):
                if file.repo in writer.latest:
                    writer.latest[file.repo] = f"{file.repo} {file.feature[:3]} {milestone.label}"
            for file, milestone in by_number.get(number, []):
                links = (writer.latest[FORMAL], writer.latest[LEAVES]) if file.repo == CAS else None
                section = Section(milestone.label, milestone.title, milestone.fields,
                                  [planned_task(r, writer.index, file.repo, file.feature, links) for r in milestone.tasks])
                writer.sections[file.repo, scope.version].append(section)
                if file.repo == CAS:
                    done = [(writer.key(CAS, scope.version, task.id), task.prerequisites) for task in section.tasks]
                    used = {provider for _, providers in done for provider in providers}
                    before = [key for key in writer.previous_end.get(scope.version, []) if key not in used]
                    writer.previous_end[scope.version] = before + writer.sinks(done)
        if final_of_version:
            writer.release(scope.version, number, title)
        table.append((number, scope, k, title, part))

    for (repo, version), sections in sorted(writer.sections.items()):
        feature = version_feature(repo, version)
        output[repo, f"specs/{feature}/tasks.md"] = render_document(
            repo, feature, sections, inputs.issues,
            "The first list was produced by `scripts/plan_versions.py` of cas-dsl from the category catalogue"
            + (" and from the records in [records/](records/)." if any(f.repo == repo and f.feature == feature for f in files) else "."))
    for version, bindings in writer.sealed_inputs.items():
        feature = version_feature(LEAVES, version)
        output[LEAVES, f"specs/{feature}/sealed-inputs.tsv"] = (
            "delivery\tpin\tbackend\tcas_issue\tsealed_task\tcas_delivery\n" + "\n".join(bindings) + "\n")
    rows = milestone_rows(writer, table, renumbered, documents, output)
    output[CAS, f"{PLAN}/milestones.tsv"] = "\n".join("\t".join(row) for row in rows) + "\n"
    return Result(output, rows, messages + sorted(set(writer.index.dropped)))


def markdown_files(root: Path) -> list[Path]:
    """The Markdown files of a checkout; links and the directories of tools and dependencies are left out."""
    foreign = {".git", ".lake", ".leaves", ".venv", "node_modules"}
    return [path for path in sorted(root.rglob("*.md"))
            if path.is_file() and not path.is_symlink() and not foreign & set(path.relative_to(root).parts)]


def name_ranges(text: str, numbers: dict[tuple[str, str], str]) -> str:
    """In running text `{SCOPE}` stands for all its milestones, and `{A} to {B}` for the span from A through B."""
    span: dict[str, list[str]] = collections.defaultdict(list)
    for (label, _), number in sorted(numbers.items(), key=lambda entry: number_key(entry[1])):
        span[label].append(number)

    def both(match: re.Match) -> str:
        return f"{span[match[1]][0]}{match[2]}{span[match[3]][-1]}" if span.get(match[1]) and span.get(match[3]) else match[0]

    def one(match: re.Match) -> str:
        found = span.get(match[1])
        return match[0] if not found else found[0] if len(found) == 1 else f"{found[0]}–{found[-1]}"

    text = re.sub(r"\{(V\d-[A-Z0-9-]+)\}(`?\s+to\s+`?)\{(V\d-[A-Z0-9-]+)\}", both, text)
    return re.sub(r"(?<!cas-dsl )(?<!lean-categories )(?<!leaves )(?<!contracts )\{(V\d-[A-Z0-9-]+)\}", one, text)


def roadmap_differences(roadmap: str, milestones: str) -> list[str]:
    """Rows `| V | … | vV.a to vV.b |` of the roadmap whose span is not the span of version V in milestones.tsv."""
    span: dict[str, list[str]] = collections.defaultdict(list)
    for line in milestones.splitlines()[1:]:
        number = line.split("\t")[0]
        span[number[1:].split(".")[0]].append(number)
    found = []
    for match in re.finditer(r"(?m)^\| (\d+) \|.*\| (v\d+\.\d+) to (v\d+\.\d+) \|$", roadmap):
        numbers = span.get(match[1])
        if numbers and (match[2], match[3]) != (numbers[0], numbers[-1]):
            found.append(f"roadmap.md: version {match[1]} is {numbers[0]} to {numbers[-1]}, not {match[2]} to {match[3]}")
    return found


def category_homes(inputs: Inputs, home: dict[str, str]) -> dict[str, str]:
    """Category -> the scope that the rules give to most of its items (version 1 only if nothing else)."""
    counts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for identifier, item in inputs.items.items():
        counts[item["category"]][home[identifier]] += 1 if home[identifier] in inputs.scopes else 0
    return {category: max(sorted(found), key=lambda label: found[label]) for category, found in counts.items()}


def index_other_documents(index: Index, repos: Path, files: list[RecordFile], labelled: list[RecordFile]) -> None:
    """Tasks of records outside the version directories and of finished task documents."""
    for file in files:
        if not file.in_version_directory:
            for milestone in file.milestones:
                index.add(file.repo, file.feature, milestone.label, [task.id for task in milestone.tasks])
    known = {(file.repo, file.feature) for file in labelled}
    for repo in REPOSITORIES:
        for path in sorted((repos / repo).glob("specs/*/tasks.md")):
            feature = path.parent.name
            if (repo, feature) in known or re.fullmatch(r"\d{3}-version-[2-5]", feature):
                continue
            document = check_plan.parse_document(path.read_text(encoding="utf-8"), repo, feature)
            have = {task for tasks in index.sections.get((repo, feature), {}).values() for task in tasks}
            for task in document.tasks:
                if task.id not in have:
                    index.add(repo, feature, task.milestone, [task.id])


def last_task_of_version_1(index: Index) -> Key:
    repo, feature, _ = LAST_TASK_OF_VERSION_1
    numbers = [n for n in index.sections.get((repo, feature), {}) if n.startswith("v1.")]
    if not numbers:
        return LAST_TASK_OF_VERSION_1
    return repo, feature, index.sections[repo, feature][max(numbers, key=number_key)][-1]


def milestone_rows(writer: Writer, table: list, files: list[RecordFile], documents: list[RecordFile], output: dict) -> list[list[str]]:
    """plan/milestones.tsv: number, scope, part, title, hours, sections and task counts per repository, categories, items."""
    found: dict[str, dict[str, list[tuple[str, str, int, float]]]] = collections.defaultdict(lambda: collections.defaultdict(list))

    def add(repo: str, feature: str, number: str, tasks: int, total: float) -> None:
        found[re.sub("[a-z]$", "", number)][repo].append((feature[:3], number, tasks, total))

    for (repo, version), sections in writer.sections.items():
        for section in sections:
            add(repo, version_feature(repo, version), section.number, len(section.tasks), section.hours)
    for file in files:
        if not file.in_version_directory:
            for milestone in file.milestones:
                add(file.repo, file.feature, milestone.label, len(milestone.tasks), sum(task.budget for task in milestone.tasks))
    for file in documents:
        for number, _, total, tasks in document_milestones(output[file.repo, f"specs/{file.feature}/tasks.md"]):
            add(file.repo, file.feature, number, len(tasks), total)
    rows = [["number", "scope", "part", "title", "hours", *REPOSITORIES, "categories", "items"]]
    for number, scope, k, title, part in table:
        cells = found[number]
        total = sum(entry[3] for entries in cells.values() for entry in entries)
        per_repository = ["; ".join(f"{feature} {name} ({tasks})" for feature, name, tasks, _ in cells.get(repo, [])) or "-"
                          for repo in REPOSITORIES]
        rows.append([number, scope.label, k, title, f"{total:g}", *per_repository,
                     " ".join(part.by_category()) if part and part.formal else "-", str(len(part.items()) if part else 0)])
    return rows




def formalizing_tasks(files: list[RecordFile], documents: list[check_plan.Document]) -> dict[str, Key]:
    """Item -> the task that formalizes it: in the generated documents, else the first one of version 1 that lists it."""
    found: dict[str, Key] = {}
    early = sorted(((number_key(milestone.label), file.feature, milestone) for file in files if file.repo == FORMAL
                    for milestone in file.milestones if milestone.label.startswith("v1.")), key=lambda entry: entry[:2])
    for _, feature, milestone in early:
        for record in milestone.tasks:
            if record.role == "formalization":
                for item in re.findall(r"[\w-]+\.[\w-]+", record.fields.get("Catalogue items", "")):
                    found.setdefault(item, (FORMAL, feature, record.id))
    for document in documents:
        for task in document.tasks:
            listed = re.search(r"\bItems: (.*?)\.(?: |$)(?=[A-Z]|$)", task.description)
            for item in re.findall(r"`([\w-]+\.[\w-]+)`", listed[1] if listed else ""):
                found[item] = task.key
    return found


def render_repository(root: Path, issues_file: Path, only: str = "", partial: bool = False) -> dict[str, str]:
    """`specs/<feature>/tasks.md` for every feature of the repository that has numbered records."""
    issues = Issues.read(issues_file)
    repo = root.resolve().name
    siblings = root.resolve().parent
    files = read_record_files(siblings, {})
    index = Index(issues, partial=partial)
    for file in files:
        for milestone in file.milestones:
            index.add(file.repo, file.feature, milestone.label, [task.id for task in milestone.tasks])
        if file.loose and not file.in_version_directory:
            raise RecordError(f"{file.repo} {file.feature} {file.path.name}: {file.loose[0].id} stands before the first milestone")
    index_other_documents(index, siblings, [], [])
    generated = []
    for name in REPOSITORIES:
        for path in sorted((siblings / name).glob("specs/[0-9][0-9][0-9]-version-[2-5]/tasks.md")):
            document = check_plan.parse_document(path.read_text(encoding="utf-8"), name, path.parent.name)
            for task in document.tasks:
                index.add(name, path.parent.name, task.milestone, [task.id])
            if name == FORMAL:
                generated.append(document)
    index.items = formalizing_tasks(files, generated)
    written = {}
    for feature in sorted({file.feature for file in files if file.repo == repo and not file.in_version_directory}):
        if only and not feature.startswith(only):
            continue
        sections = [
            Section(milestone.label, milestone.title, milestone.fields,
                    [planned_task(record, index, repo, feature) for record in milestone.tasks])
            for file in files if (file.repo, file.feature) == (repo, feature) for milestone in file.milestones
        ]
        for line in index.dropped:
            print(line, file=sys.stderr)
        index.dropped.clear()
        written[feature] = render_document(
            repo, feature, in_order(sections), issues, "The first list was rendered from the records in [records/](records/), which hold the full text of each task.")
    return written




def protect_token_budgets(path: Path, text: str, repo: str) -> None:
    if path.name != "tasks.md" or not path.is_file():
        return
    previous = path.read_text(encoding="utf-8")
    if f"{check_plan.TOKEN_FIELD}:" not in previous:
        return

    def limits(content: str) -> dict[str, int]:
        document = check_plan.parse_document(content, repo, path.parent.name)
        if not document.wrapped or document.errors:
            raise RecordError(f"{path}: cannot compare token budgets in an invalid task document")
        return {task.id: task.token_budget for task in document.tasks if task.token_budget is not None}

    proposed = limits(text)
    for name, limit in limits(previous).items():
        if name not in proposed or proposed[name] > limit:
            raise RecordError(f"{path}: cannot remove or increase the token budget of {name} ({limit})")


def write_file(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def statistics(result: Result) -> list[str]:
    lines = []
    documents = [check_plan.parse_document(text, repo, Path(path).parent.name)
                 for (repo, path), text in result.files.items() if path.endswith("/tasks.md")]
    lines += check_plan.totals(documents)
    sizes = [float(row[4]) for row in result.milestones[1:]]
    if sizes:
        lines.append(f"{len(sizes)} milestones; hours per milestone from {min(sizes):g} to {max(sizes):g}, sum {sum(sizes):g}")
    return lines


def compare(label: str, expected: str, actual: str) -> list[str]:
    """Differences of structure between a regenerated and a committed document."""
    expected, actual = without_state(expected), without_state(actual)
    if expected == actual:
        return []
    split = re.compile(r"(?m)^(?=## Milestone |### Unit )")

    def blocks(text: str) -> dict[str, str]:
        found = {}
        for block in split.split(text):
            head = block.split("\n", 1)[0]
            found[re.sub(r"### Unit \d+: ", "task ", head).replace("## ", "")] = re.sub(r"(?m)^(### Unit \d+:|    order =).*$", "", block)
        return found

    old, new = blocks(expected), blocks(actual)
    lines = [f"{label}: {name} is not in the committed document" for name in old if name not in new]
    lines += [f"{label}: {name} is only in the committed document" for name in new if name not in old]
    lines += [f"{label}: {name} differs" for name in old if name in new and old[name] != new[name]]
    return lines or [f"{label}: the order of the tasks differs"]


def main(arguments: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    here = Path(__file__).resolve().parent.parent
    for name in ("generate", "check"):
        command = commands.add_parser(name)
        command.add_argument("--repos", type=Path, default=here.parent, help="directory that holds the repository trees")
        command.add_argument("--catalogue", type=Path, help="default: specs/012-category-interfaces of lean-categories")
        command.add_argument("--plan", type=Path, help=f"default: {PLAN} of cas-dsl")
    commands.choices["generate"].add_argument("--out", type=Path, help="where the trees are written; default: --repos")
    commands.choices["generate"].add_argument("--force", action="store_true", help="write over a document that has a checked box")
    commands.choices["generate"].add_argument("--generated-only", action="store_true",
                                              help="write only the version documents and milestones.tsv; leave the labels in all other files")
    command = commands.add_parser("render")
    command.add_argument("--repo-root", type=Path, required=True)
    command.add_argument("--issues", type=Path, help="default: plan/issues.tsv of the cas-dsl tree next to the repository")
    command.add_argument("--out", type=Path, help="root of the tree that is written; default: the repository")
    command.add_argument("--feature", default="", help="only features whose directory starts with this text")
    for command in commands.choices.values():
        command.add_argument("--partial", action="store_true",
                             help="leave out references to milestones whose records are not written yet, and list them")
    options = parser.parse_args(arguments)
    try:
        if options.command == "render":
            return run_render(options)
        return run_build(options)
    except RecordError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


def run_render(options: argparse.Namespace) -> int:
    root = options.repo_root.resolve()
    issues = options.issues or root.parent / CAS / PLAN / "issues.tsv"
    structured = sorted(p for p in root.glob("specs/*/plan.json") if p.parent.name.startswith(options.feature))
    if structured:
        rendered = {p.parent.name: render_plan(root, p.parent.name) for p in structured}
    else:
        rendered = render_repository(root, issues, options.feature, options.partial)
    prepared = {}
    for feature, text in rendered.items():
        path = f"specs/{feature}/tasks.md"
        target = (options.out or root) / path
        protect_token_budgets(target, text, root.name)
        existing = (root / path).read_text(encoding="utf-8") if (root / path).exists() else ""
        state = recorded_state(existing)
        document = check_plan.parse_document(text, root.name, feature)
        kept = {task.id for task in document.tasks}
        if not structured:
            text = restore_state(text, {name: entry for name, entry in state.items() if name in kept})
        else:
            proposed = {task.id: (task.done, task.evidence) for task in document.tasks}
            for prior in {root / path, target}:
                if not prior.is_file():
                    continue
                old = state if prior == root / path else recorded_state(prior.read_text(encoding="utf-8"))
                for name, (done, evidence) in old.items():
                    if name not in kept:
                        raise RecordError(f"{prior}: {name} is absent from the structured plan")
                    if (done or isinstance(evidence, dict) and evidence.get("resolved")) and proposed[name] != (done, evidence):
                        raise RecordError(f"{prior}: reconcile the evidence of {name} before rendering")
        prepared[target] = text, document, kept, state
    for target, (text, document, kept, state) in prepared.items():
        path = f"specs/{document.feature}/tasks.md"
        write_file(target, text)
        print(f"{path}: {len(document.milestones)} milestones, {len(kept)} tasks, {sum(t.budget for t in document.tasks):g} hours")
        if dropped := [name for name in state if name not in kept]:
            print(f"  not in the records: {' '.join(dropped)}")
    return 0


def restore_state(text: str, state: dict[str, tuple[bool, object]]) -> str:
    """Boxes and evidence of an earlier document, put back into a newly rendered one."""
    import json

    for name, (done, evidence) in state.items():
        head = f'- [ ] {name} id = "{name}"\n'
        start = text.index(head)
        stop = text.index("    goals = ", start)
        block = re.sub(r"(?m)^    evidence = .*$", lambda _: "    evidence = " + json.dumps(evidence, ensure_ascii=False), text[start:stop])
        if done:
            block = block.replace("- [ ]", "- [x]", 1)
        text = text[:start] + block + text[stop:]
    return text


def run_build(options: argparse.Namespace) -> int:
    repos = options.repos.resolve()
    plan = options.plan or repos / CAS / PLAN
    catalogue = options.catalogue or repos / FORMAL / "specs/012-category-interfaces"
    if (catalogue / "items").is_dir():
        catalogue = catalogue / "items"
    approved = (plan / "deliveries.tsv").is_file()
    if not approved and ((plan / "outcomes.tsv").exists() or any(
            (repos / r / "specs" / version_feature(r, v) / "plan.json").exists() for r in FIRST_FEATURE for v in VERSIONS)):
        raise RecordError("missing deliveries.tsv for structured catalogue plans")
    result = approved_build(repos, catalogue, plan) if approved else build(repos, catalogue, plan, options.partial)
    if options.command == "check":
        differences = []
        for (repo, path), text in result.files.items():
            target = repos / repo / path
            if approved and not target.is_file():
                differences.append(f"{repo}/{path}: missing")
            elif approved and target.read_text(encoding="utf-8") != text:
                differences.append(f"{repo}/{path}: differs from the approved plan or its Git evidence")
            elif path.endswith("/tasks.md") and target.exists():
                differences += compare(f"{repo}/{path}", text, target.read_text(encoding="utf-8"))
            elif path.endswith(".tsv") and target.exists() and target.read_text(encoding="utf-8") != text:
                differences.append(f"{repo}/{path}: differs")
            if path.endswith("milestones.tsv") and (roadmap := (target.parent.parent / "roadmap.md")).exists():
                differences += roadmap_differences(roadmap.read_text(encoding="utf-8"), text)
        if not approved:
            for repo in REPOSITORIES:
                if (repos / repo / "specs").is_dir():
                    for feature, text in render_repository(repos / repo, plan / "issues.tsv", partial=options.partial).items():
                        target = repos / repo / f"specs/{feature}/tasks.md"
                        if target.exists():
                            differences += compare(f"{repo}/specs/{feature}/tasks.md", text, target.read_text(encoding="utf-8"))
        for line in differences:
            print(line)
        print(f"{len(differences)} differences")
        return 1 if differences else 0
    out = (options.out or repos).resolve()
    outputs = {key: value for key, value in result.files.items()
               if not options.generated_only or re.search(r"-version-[2-5]/(tasks\.md|sealed-inputs\.tsv)$|/milestones\.tsv$", key[1])}
    for (repo, path), text in sorted(outputs.items()):
        target = out / repo / path
        if approved and target.exists():
            raise RecordError(f"{target}: render approved plans into a fresh output directory")
        protect_token_budgets(target, text, repo)
        if re.search(r"-version-[2-5]/tasks\.md$", path) and target.exists() and not options.force:
            if any(done for done, _ in recorded_state(target.read_text(encoding="utf-8")).values()):
                raise RecordError(f"{repo}/{path} has checked boxes; it is the authority now (use --force to replace it)")
    for (repo, path), text in outputs.items():
        write_file(out / repo / path, text)
    for line in result.messages + statistics(result):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
