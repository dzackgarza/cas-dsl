#!/usr/bin/env python3
"""State of every row of the Sage inventory: an item of the catalogue, excluded with a reason, or open.

    sage_parity.py report                 numbers by state, and the open rows of each area
    sage_parity.py open [--area NAME]     the open rows with their place in the Sage source
    sage_parity.py check                  the consistency of decisions.tsv, the inventory and the catalogue
    sage_parity.py sample SIZE --area A   a fixed random sample of decided rows for a second reading;
                                          with --blind without the decisions
    sage_parity.py compare [--area A]     the second readings in readings.tsv against the decisions
    sage_parity.py state ROW ...          the state of single rows and the rule that gives it
    sage_parity.py --self-test            the seven rules on a small inventory

The rules are in data/sage-functionality/README.md, section "Parity with the catalogue".
Only the standard library is used, and no Sage is started.
"""
from __future__ import annotations

import argparse
import collections
import dataclasses
import gzip
import hashlib
import json
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sage-functionality"
CATALOGUE = ROOT / ".lake" / "packages" / "lean_categories" / "specs" / "012-category-interfaces"
COLUMNS = ["ROW", "VERDICT", "TARGET", "NOTE"]
VERDICTS = ("item", "follows", "excluded", "new")
REASONS = ("test", "binding", "infrastructure", "presentation", "data")
TEST_MODULE = re.compile(r"(_test|\.tests|\.test)$")
ITEM_KEYS = ("kind", "statement", "as-functor", "why", "origin", "compute", "engines", "formal", "needs", "test", "from")
FIELD = re.compile(r"(" + "|".join(ITEM_KEYS) + r"):(.*)$")


@dataclasses.dataclass(frozen=True)
class State:
    """`kind` is item, excluded or open; `value` has the items or the reason; `rule` is the number of the rule."""

    kind: str
    value: tuple[str, ...]
    rule: int


@dataclasses.dataclass(frozen=True)
class Decision:
    row: str
    verdict: str
    target: str
    note: str
    line: int


class Catalogue:
    """The items, the items that name each source row, and the excluded source rows with their reasons."""

    def __init__(self, directory: Path):
        files = sorted((directory / "items").glob("*.md"))
        if not files:
            raise SystemExit(f"no catalogue in {directory}: give its directory with --catalogue")
        self.items: set[str] = set()
        self.categories = {path.stem for path in files}
        self.named_by: dict[str, list[str]] = collections.defaultdict(list)
        for path in files:
            self._read_items(path)
        self.excluded: dict[str, str] = {}
        for path in sorted((directory / "coverage").glob("*.tsv")):
            for line in path.read_text(encoding="utf-8").splitlines():
                fields = line.split("\t")
                if len(fields) >= 3 and fields[1] == "excluded":
                    self.excluded[fields[0]] = fields[2]

    def _read_items(self, path: Path) -> None:
        item, key, text = "", "", ""
        for line in [*path.read_text(encoding="utf-8").splitlines(), "### "]:
            field = FIELD.match(line)
            if line.startswith("#") or field:
                if key == "from":
                    for source in re.split(r"[ ,]+", text.split(";")[0]):
                        if source.strip("."):
                            self.named_by[source.strip(".")].append(item)
                key, text = (field.group(1), field.group(2)) if field else ("", "")
                if line.startswith("### "):
                    item = line[4:].strip()
                    if item:
                        self.items.add(item)
            elif key:
                text += " " + line.strip()

    def state(self, sources: list[str], rule: int) -> State:
        """The items that name one of the sources; without an item, the exclusion when all of them are excluded."""
        items = tuple(dict.fromkeys(item for source in sources for item in self.named_by.get(source, [])))
        if items:
            return State("item", items, rule)
        if sources and all(source in self.excluded for source in sources):
            return State("excluded", (self.excluded[sources[0]],), rule)
        return State("open", (), rule)


def read_decisions(path: Path) -> tuple[list[Decision], list[str]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    errors, decisions = [], []
    if not lines or lines[0].split("\t") != COLUMNS:
        errors.append(f"{path.name}:1: the header is not {' '.join(COLUMNS)}")
    for number, line in enumerate(lines[1:], 2):
        fields = line.split("\t")
        if len(fields) != len(COLUMNS):
            errors.append(f"{path.name}:{number}: {len(fields)} columns instead of {len(COLUMNS)}")
            continue
        decisions.append(Decision(*fields, line=number))
    return decisions, errors


def read_rows(path: Path) -> dict[str, dict]:
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        return {row["id"]: row for row in map(json.loads, stream)}


def area(row: str) -> str:
    parts = row.split(":")[0].split(".")
    return parts[1] if len(parts) > 1 else parts[0]


def is_dunder(name: str) -> bool:
    return len(name) > 4 and name.startswith("__") and name.endswith("__")


class Parity:
    def __init__(self, rows: dict[str, dict], decisions: list[Decision], catalogue: Catalogue):
        self.rows, self.catalogue = rows, catalogue
        self.decisions = {decision.row: decision for decision in decisions}
        self.states: dict[str, State] = {}

    def state(self, row: str) -> State:
        """The first of the seven rules that applies. A chain of rows that returns to its start stays open."""
        chain: list[str] = []
        step: State | str = row
        while isinstance(step, str):
            if step in self.states:
                step = self.states[step]
                break
            if step in chain:
                step = State("open", (), 2)
                break
            chain.append(step)
            step = self._step(step)
        for name in chain:
            self.states[name] = step
        return step

    def _step(self, row: str) -> State | str:
        """A state, or the row whose state this row has."""
        record = self.rows.get(row)
        if record is None:
            return State("open", (), 7)
        # 1. a decision
        if decision := self.decisions.get(row):
            if decision.verdict == "follows":
                return decision.target
            if decision.verdict == "item":
                return State("item", tuple(decision.target.split(",")), 1)
            if decision.verdict == "excluded":
                return State("excluded", (decision.target,), 1)
            return State("open", (), 1)
        kind = record["disposition"]
        # 2. a name that stands for another row
        if kind == "follows":
            return self._first_target(record["targets"])
        # 3. an exclusion of the inventory
        if kind == "exclusion":
            return State("excluded", (record["reason"],), 3)
        # 4. an operation, by its capability records
        if kind == "operation":
            records = [name for name in record["records"] if not name.startswith("reconnaissance.")]
            if not records:
                return State("excluded", (record["records"][0].rsplit(".", 1)[-1],), 4)
            return self.catalogue.state([f"cap:{name}" for name in records], 4)
        # 5. a category or an operation of a category
        module, _, name = row.partition(":")
        if kind in ("category", "category-operation"):
            prefix = "cat" if kind == "category" else "op"
            return self.catalogue.state([f"{prefix}:{module.removeprefix('sage.categories.')}:{name}"], 5)
        # 6. a private name
        parts = name.split(".")
        if is_dunder(parts[-1]):
            owner = f"{module}:{'.'.join(parts[:-1])}"
            if len(parts) > 1 and owner in self.rows:
                return owner
            return State("excluded", ("private",), 6)
        if any(part.startswith("_") and not is_dunder(part) for part in parts):
            return State("excluded", ("private",), 6)
        # 7. no rule applies
        return State("open", (), 7)

    def _first_target(self, targets: list[str]) -> str | State:
        for target in targets:
            if target in self.rows:
                return target
        return State("excluded", ("no-row",), 2)


def place(row: dict) -> str:
    """The path and the line of the first definition, which is the location of its documentation string."""
    for binding in row.get("bindings") or []:
        if binding.get("source_path"):
            return f"{binding['source_path']}:{binding.get('line') or 1}"
    paths = row.get("paths") or [row["module"].replace(".", "/")]
    return f"{paths[0]}:{row.get('source_line') or 1}"


def places(path: Path, wanted: set[str]) -> dict[str, str]:
    result = {}
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if row["id"] in wanted:
                result[row["id"]] = place(row)
    return result


def check(parity: Parity, decisions: list[Decision], errors: list[str]) -> list[str]:
    errors = list(errors)
    seen: dict[str, int] = {}
    for decision in decisions:
        where = f"decisions.tsv:{decision.line}: {decision.row}"
        if decision.row in seen:
            errors.append(f"{where}: second decision, the first is in line {seen[decision.row]}")
        seen.setdefault(decision.row, decision.line)
        record = parity.rows.get(decision.row)
        if record is None:
            errors.append(f"{where}: no such row in the inventory")
        elif record["disposition"] != "missing-input":
            errors.append(f"{where}: rule {rule_of(record)} already gives the state of this row")
        if decision.verdict not in VERDICTS:
            errors.append(f"{where}: unknown verdict {decision.verdict}")
        elif decision.verdict == "item":
            for item in decision.target.split(","):
                if item not in parity.catalogue.items:
                    errors.append(f"{where}: the catalogue has no item {item}")
        elif decision.verdict == "follows":
            if decision.target not in parity.rows:
                errors.append(f"{where}: follows {decision.target}, which is no row")
            elif returns_to_start(parity, decision.row):
                errors.append(f"{where}: the chain of follows returns to its start")
        elif decision.verdict == "excluded":
            if decision.target not in REASONS:
                errors.append(f"{where}: {decision.target} is none of the reasons {', '.join(REASONS)}")
        elif decision.target not in parity.catalogue.categories or not decision.note.strip():
            errors.append(f"{where}: new needs a category of the catalogue and a statement in the note")
    return errors


def rule_of(record: dict) -> int:
    return {"follows": 2, "exclusion": 3, "operation": 4}.get(record["disposition"], 5)


def returns_to_start(parity: Parity, start: str) -> bool:
    seen, row = set(), start
    while row not in seen:
        seen.add(row)
        step = parity._step(row)
        if not isinstance(step, str):
            return False
        row = step
    return True


def report(parity: Parity) -> list[str]:
    totals: collections.Counter[str] = collections.Counter()
    open_rows: collections.Counter[str] = collections.Counter()
    for row in parity.rows:
        kind = parity.state(row).kind
        totals[kind] += 1
        open_rows[area(row)] += kind == "open"
    lines = [f"{kind} {totals[kind]}" for kind in ("item", "excluded", "open")]
    return lines + [f"  open in {name} {open_rows[name]}" for name in sorted(open_rows)]


def sample(decisions: list[Decision], size: int, areas: list[str], without: list[str]) -> list[Decision]:
    """The decisions in the order of the SHA-256 of the row: a fixed choice that no reader influences."""
    chosen = [d for d in decisions if (not areas or area(d.row) in areas) and area(d.row) not in without]
    chosen.sort(key=lambda d: hashlib.sha256(d.row.encode()).hexdigest())
    return sorted(chosen[:size], key=lambda d: d.row)


def same_reading(one: State, other: State) -> bool:
    """Equal kinds, and equal reasons or a common item: two readers may name different items of one row."""
    if one.kind != other.kind:
        return False
    return bool(set(one.value) & set(other.value)) if one.kind == "item" else one.value == other.value


def compare(rows: dict[str, dict], decisions: list[Decision], readings: list[Decision],
            catalogue: Catalogue) -> list[str]:
    """One line for each reading whose state is not the state of the decision."""
    decided = Parity(rows, decisions, catalogue)
    known = decided.decisions
    lines = []
    for reading in readings:
        if reading.row not in known:
            lines.append(f"{reading.row}\tno decision")
            continue
        others = [decision for decision in decisions if decision.row != reading.row]
        read = Parity(rows, [], catalogue)
        read.decisions = {decision.row: decision for decision in others} | {reading.row: reading}
        if not same_reading(read.state(reading.row), decided.state(reading.row)):
            decision = known[reading.row]
            lines.append(f"{reading.row}\tdecision {decision.verdict} {decision.target}"
                         f"\treading {reading.verdict} {reading.target}")
    return lines


def self_test() -> str:
    with tempfile.TemporaryDirectory() as name:
        root = Path(name)
        (root / "items").mkdir()
        (root / "coverage").mkdir()
        (root / "items" / "groups-x.md").write_text(
            "# groups-x: groups\nobjects: x\n\n### groups-x.order\nkind: method\nfrom: cap:groups.order,\n"
            "  cat:groups:Groups; survey\n\n### groups-x.centre\nkind: method\nfrom: op:groups:Groups.centre; none\n",
            encoding="utf-8")
        (root / "coverage" / "x.tsv").write_text("cap:sets.carriers\texcluded\tclass machinery\n", encoding="utf-8")
        m = "sage.g:"
        rows = [
            {"id": m + "decided", "disposition": "missing-input"},
            {"id": m + "alias", "disposition": "follows", "resolves_to": "operation", "targets": [m + "order"]},
            {"id": m + "gone", "disposition": "exclusion", "reason": "absent-from-source"},
            {"id": m + "order", "disposition": "operation", "records": ["groups.order"]},
            {"id": m + "plot", "disposition": "operation", "records": ["reconnaissance.x.presentation"]},
            {"id": m + "carrier", "disposition": "operation", "records": ["sets.carriers"]},
            {"id": "sage.categories.groups:Groups", "disposition": "category"},
            {"id": "sage.categories.groups:Groups.centre", "disposition": "category-operation"},
            {"id": m + "C", "disposition": "missing-input"},
            {"id": m + "C.__init__", "disposition": "missing-input"},
            {"id": m + "C._helper", "disposition": "missing-input"},
            {"id": m + "C.f", "disposition": "missing-input"},
        ]
        with gzip.open(root / "classification.jsonl.gz", "wt", encoding="utf-8") as stream:
            stream.writelines(json.dumps(row) + "\n" for row in rows)
        (root / "decisions.tsv").write_text(
            "\t".join(COLUMNS) + f"\n{m}decided\titem\tgroups-x.order,groups-x.centre\t\n{m}C\tfollows\t{m}order\t\n",
            encoding="utf-8")
        catalogue = Catalogue(root)
        decisions, errors = read_decisions(root / "decisions.tsv")
        read = read_rows(root / "classification.jsonl.gz")
        parity = Parity(read, decisions, catalogue)
        order = State("item", ("groups-x.order",), 4)
        expected = {
            m + "decided": State("item", ("groups-x.order", "groups-x.centre"), 1),
            m + "alias": order,
            m + "gone": State("excluded", ("absent-from-source",), 3),
            m + "order": order,
            m + "plot": State("excluded", ("presentation",), 4),
            m + "carrier": State("excluded", ("class machinery",), 4),
            "sage.categories.groups:Groups": State("item", ("groups-x.order",), 5),
            "sage.categories.groups:Groups.centre": State("item", ("groups-x.centre",), 5),
            m + "C": order,
            m + "C.__init__": order,
            m + "C._helper": State("excluded", ("private",), 6),
            m + "C.f": State("open", (), 7),
        }
        for row, state in expected.items():
            if parity.state(row) != state:
                raise SystemExit(f"sage-parity self-test: {row} is {parity.state(row)}, not {state}")
        if found := check(parity, decisions, errors):
            raise SystemExit(f"sage-parity self-test: {found}")
        wrong = [Decision(m + "C.f", "follows", m + "C.f", "", 2), Decision(m + "order", "item", "groups-x.none", "", 3),
                 Decision(m + "C", "excluded", "boring", "", 4), Decision(m + "C", "new", "groups-x", "", 5),
                 Decision(m + "D", "item", "groups-x.order", "", 6)]
        found = check(Parity(read, wrong, catalogue), wrong, [])
        if len(found) != 7:
            raise SystemExit(f"sage-parity self-test: 7 errors expected, found {found}")
        read_alike = [Decision(m + "decided", "item", "groups-x.centre", "", 2), Decision(m + "C", "item", "groups-x.order", "", 3)]
        if found := compare(read, decisions, read_alike, catalogue):
            raise SystemExit(f"sage-parity self-test: {found}")
        read_otherwise = [Decision(m + "decided", "excluded", "data", "", 2), Decision(m + "C", "item", "groups-x.centre", "", 3)]
        if len(found := compare(read, decisions, read_otherwise, catalogue)) != 2:
            raise SystemExit(f"sage-parity self-test: 2 differences expected, found {found}")
    return "sage-parity self-test: 7 rules ok"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--catalogue", type=Path, default=CATALOGUE)
    parser.add_argument("--data", type=Path, default=DATA, help="directory with the inventory and its classification")
    parser.add_argument("--decisions", type=Path, help="default: decisions.tsv in the data directory")
    parser.add_argument("--readings", type=Path, help="default: readings.tsv in the data directory")
    parser.add_argument("--self-test", action="store_true")
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("report")
    commands.add_parser("check")
    commands.add_parser("open").add_argument("--area")
    sampling = commands.add_parser("sample")
    sampling.add_argument("size", type=int)
    sampling.add_argument("--area", action="append", default=[])
    sampling.add_argument("--except", action="append", default=[], dest="without", metavar="AREA")
    sampling.add_argument("--blind", action="store_true", help="the rows and their places only")
    commands.add_parser("compare").add_argument("--area", action="append", default=[])
    commands.add_parser("state").add_argument("rows", nargs="+")
    options = parser.parse_args()
    if options.self_test:
        print(self_test())
        return 0
    if not options.command:
        parser.error("a command or --self-test is required")
    decisions, errors = read_decisions(options.decisions or options.data / "decisions.tsv")
    parity = Parity(read_rows(options.data / "classification.jsonl.gz"), decisions, Catalogue(options.catalogue))
    inventory = options.data / "inventory.jsonl.gz"
    if options.command == "report":
        print("\n".join(report(parity)))
    elif options.command == "open":
        rows = [row for row in parity.rows if parity.state(row).kind == "open" and options.area in (None, area(row))]
        where = places(inventory, set(rows)) if rows else {}
        for row in sorted(rows):
            print(f"{row}\t{where.get(row, '-')}")
    elif options.command == "sample":
        chosen = sample(decisions, options.size, options.area, options.without)
        where = places(inventory, {decision.row for decision in chosen})
        for d in chosen:
            decision = () if options.blind else (d.verdict, d.target, d.note)
            print("\t".join((d.row, *decision, where.get(d.row, "-"))))
    elif options.command == "compare":
        readings, errors = read_decisions(options.readings or options.data / "readings.tsv")
        readings = [reading for reading in readings if not options.area or area(reading.row) in options.area]
        differences = compare(parity.rows, decisions, readings, parity.catalogue)
        for line in [*errors, *differences]:
            print(line)
        print(f"readings: {len(readings)} rows, {len(differences)} differences")
        return int(bool(errors or differences))
    elif options.command == "state":
        for row in options.rows:
            state = parity.state(row)
            print(f"{row}\t{state.kind}\t{','.join(state.value)}\trule {state.rule}")
    else:
        errors = check(parity, decisions, errors)
        for error in errors:
            print(error, file=sys.stderr)
        rows = list(parity.rows)
        print(f"sage parity: {len(rows)} rows, {sum(parity.state(row).kind == 'open' for row in rows)} open")
        return int(bool(errors))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
