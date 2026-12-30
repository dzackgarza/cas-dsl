"""Tests of plan_versions.py and plan_records.py on a small catalogue and small record files."""
from __future__ import annotations

import re
from pathlib import Path

import pytest

import check_plan
import plan_records
import plan_versions as pv

SETS = """# 001-sets: Sets
group: sets
objects: sets
morphisms: maps
forgets-to: none
parallel-routes: none

### 001.map: a map
kind: constructor
statement: every function X → Y is a map
origin: native
compute: a table of values
engines: GAP: MappingByFunction; Sage: SetMorphism
formal: Mathlib:x
needs:
test: the map {0,1} → {0} is constant; not: it is injective

### 001.compose: composition
kind: functor
statement: g ∘ f
origin: native
compute: not computable in general
engines: none
formal: Mathlib:x
needs: 001.map
test: id ∘ f = f; not: f ∘ f = f
"""

GROUPS = """# groups: Groups
group: groups
objects: groups
morphisms: homomorphisms
forgets-to: 001-sets
parallel-routes: none

### groups.group: a group
kind: universal
statement: a set with an associative multiplication, a unit and inverses
origin: native
compute: a multiplication table
engines: none
formal: Mathlib:Group
needs: 001.map
test: ℤ/2 has 2 elements; not: ℤ/2 has 3 elements

### groups.square: the square of an element
kind: map
statement: x ↦ x²
origin: derived groups.group 001.compose
compute: through the multiplication
engines: none
formal: none
needs: groups.group
test: the square of 1 in ℤ/2 is 0; not: it is 1
"""

ACTIONS = """# actions: Group actions
group: groups

### actions.action: an action
kind: constructor
statement: a homomorphism G → Aut(X)
origin: native
compute: a table
engines: Magma: GSet; Oscar.jl: gset
formal: Mathlib:MulAction
needs: groups.group
test: ℤ/2 acts on {0,1} by the swap; not: the action is trivial
"""

RULES = """pattern\tscope
001.map\tv1.4
001.*\tV2-SETS
actions.*\tV2-SETS
*\tV2-GRP
"""

SCOPES = """order\tscope\tversion\tkind\tarea\ttitle\tcategories
1\tV2-M00\t2\trecords\t\tRecorded conventions\t
2\tV2-SETS\t2\tcatalogue\tSets\tSets\t001
3\tV2-GRP\t2\tcatalogue\tAlgebra\tGroups\tgroups
4\tV3-SYM\t3\trecords\t\tSymbolic recovery\t
"""

CATEGORIES = "category\tcatalogue id\tmodule\n001-sets\tcat.sets\tSets\n"

FIELDS = "Deliverable: a table that can be opened\nInspect: open the table\nAcceptance: just test-push\n"


def record(identifier: str, title: str, role: str = "integration", budget: str = "2h", needs: str = "none", more: str = "") -> str:
    return (f"## {identifier}: {title}\nRole: {role}\nAgent: weaker\nBudget: {budget}\nPrerequisites: {needs}\n"
            f"Paths: docs/{{a,b}}.md, README.md\nRequirements: none\n{more}\n### Write\nText.\n### Accept\n`just test-commit` exits 0.\n\n")


@pytest.fixture
def trees(tmp_path: Path) -> Path:
    """The repository trees of a small plan."""
    def write(path: str, text: str) -> None:
        target = tmp_path / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    items = "lean-categories/specs/012-category-interfaces/items/"
    write(items + "001-sets.md", SETS)
    write(items + "groups.md", GROUPS)
    write(items + "actions.md", ACTIONS)
    plan = f"cas-dsl/{pv.PLAN}/"
    write(plan + "allocation-rules.tsv", RULES)
    write(plan + "scopes.tsv", SCOPES)
    write(plan + "categories.tsv", CATEGORIES)
    rows = [("lean-cas-dsl-leaves", "000-feedback-loop", 10), ("cas-dsl", "001-categorical-research-language", 2), ("lean-categories", "013-obligations-and-routes", 13),
            ("lean-categories", "010-api", 264)]
    rows += [(repo, pv.version_feature(repo, version), 100 * version + n if version < 3 else 0)
             for n, repo in enumerate(pv.FIRST_FEATURE) for version in pv.VERSIONS]
    write(plan + "issues.tsv", "repository\tfeature\tissue\tname\n"
          + "".join(f"{repo}\t{feature}\t{issue}\tName of {feature}\n" for repo, feature, issue in rows))
    write("lean-cas-dsl-leaves/specs/000-feedback-loop/tasks.md",
          "# Tasks for [Native feedback](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/10)\n\n"
          + check_plan.START + "## Milestone v1.1: Verified inputs\n" + FIELDS
          + '\n### Unit 1: T611\nPaths: scripts/**\nBudget: 1h\n- [ ] T611 id = "T611"\n'
          + '    order = 0\n    prerequisites = []\n    requirements = []\n    evidence = {"pending":"receipt"}\n'
          + '    goals = []\n    description = "Verify held inputs."\n    acceptance = "Check receipt."\n\n'
          + check_plan.END + "\n")
    write("cas-dsl/specs/001-categorical-research-language/records/v1.19.md",
          f"# Milestone v1.19: Last\n{FIELDS}\n" + record("T353", "Release version 1", more=(
              "Formal milestone: lean-categories 013 v1.4\nLeaves milestone: lean-cas-dsl-leaves published at 1234567\n")))
    write("lean-categories/specs/010-api/records/v1.4.md",
          f"# Milestone v1.4: Maps\n{FIELDS}\n" + record("T011", "Publish maps", "formalization", more="Catalogue items: 001.map\n"))
    write("lean-categories/specs/013-obligations-and-routes/records/v1.4.md",
          f"# Milestone v1.4: Routes\n{FIELDS}\n" + record("T007", "Print the routes", "formalization"))
    write("cas-dsl/specs/002-version-2/records/V2-M00.md",
          f"# Milestone {{V2-M00.1}}: Conventions\n{FIELDS}\n" + record("T188", "Record one convention", needs="v1.19")
          + f"# Milestone {{V2-M00.2}}: Timings\n{FIELDS}\n" + record("T361", "Seal the grammar examples", "test", needs="T188")
          + record("T189", "Record timings before {V2-SETS}", needs="T361"))
    write("cas-dsl/specs/002-version-2/records/closing-tasks.md",
          record("T004", "Close version 1 of sets", more="Category: 001-sets\n")
          + record("T005", "Test version 1 of groups", "test", needs="T004", more="Category: groups\n"))
    write("cas-dsl/specs/003-version-3/records/V3-SYM.md",
          f"# Milestone {{V3-SYM.1}}: Roots\n{FIELDS}\n" + record("T077", "Recover the roots", needs="T004, lean-categories {V2-GRP}"))
    write("cas-dsl/specs/001-categorical-research-language/roadmap.md", "{V2-M00} to {V2-GRP}; {V2-M00}; {V3-SYM}\n")
    return tmp_path


def generate(trees: Path, *more: str) -> int:
    return pv.main(["generate", "--repos", str(trees), *more])


def document(trees: Path, repo: str, feature: str) -> check_plan.Document:
    path = trees / repo / "specs" / feature / "tasks.md"
    found = check_plan.parse_document(path.read_text(encoding="utf-8"), repo, feature)
    assert found.errors == []
    return found


def task(found: check_plan.Document, start: str) -> check_plan.Task:
    return next(entry for entry in found.tasks if entry.description.startswith(start))


def test_mutually_dependent_items_need_a_corrected_catalogue(trees, capsys):
    source = trees / "lean-categories/specs/012-category-interfaces/items/001-sets.md"
    source.write_text(SETS.replace("needs:\n", "needs: 001.compose\n"), encoding="utf-8")
    assert generate(trees) == 2
    assert "catalogue cycle: 001.map -> 001.compose -> 001.map" in capsys.readouterr().err
    assert not (trees / "cas-dsl" / pv.PLAN / "milestones.tsv").exists()


def test_items_move_behind_their_needs(trees):
    inputs = pv.read_inputs(trees / "cas-dsl" / pv.PLAN, trees / "lean-categories/specs/012-category-interfaces/items")
    home, final = pv.allocate(inputs)
    assert home["001.map"] == final["001.map"] == "v1.4"
    assert (home["actions.action"], final["actions.action"]) == ("V2-SETS", "V2-GRP")
    runs = pv.order_items(inputs, inputs.scopes["V2-GRP"], [i for i in inputs.items if final[i] == "V2-GRP"])
    assert runs == [("groups", ["groups.group", "groups.square"]), ("actions", ["actions.action"])]


def test_mutual_needs_cut_a_category(trees):
    items = {name: {"category": name.split(".")[0], "origin": "native"} for name in ("a.1", "a.2", "b.1", "b.2")}
    needs = {"a.1": [], "a.2": ["b.1"], "b.1": ["a.1"], "b.2": ["a.2"]}
    inputs = pv.Inputs(items, {}, needs, [], {}, {}, plan_records.Issues({}))
    scope = pv.Scope("V2-X", 2, 1, "catalogue", "Sets", "", [])
    order = [name for _, names in pv.order_items(inputs, scope, list(items)) for name in names]
    assert sorted(order) == sorted(items)
    assert all(order.index(provider) < order.index(user) for user, found in needs.items() for provider in found)


def test_packing_rounds_up_and_respects_the_limit():
    tasks = pv.pack([(str(n), 30) for n in range(5)], pv.FORMAL_LIMIT, pv.CATEGORY_ROW)
    assert tasks == [(["0", "1"], 100), (["2", "3", "4"], 90)]
    assert pv.pack([("a", 16)], pv.TEST_LIMIT) == [(["a"], 20)]


def test_generated_documents_form_one_valid_plan(trees):
    assert generate(trees) == 0
    for repo in ("cas-dsl", "lean-categories"):
        assert pv.main(["render", "--repo-root", str(trees / repo)]) == 0
    repos = {repo: trees / repo for repo in pv.FIRST_FEATURE}
    findings, _, _ = check_plan.check(repos, trees / "lean-categories/specs/012-category-interfaces/items")
    ignored = ("occurs 0 times", "issue number is unknown", "v1.19 does not exist", "catalogue 001-sets", "spec.md is missing")
    assert [line for line in findings if not any(text in line for text in ignored)] == []


def test_numbers_and_sections(trees):
    generate(trees)
    cas = document(trees, "cas-dsl", "002-version-2")
    assert list(cas.milestones) == ["v2.1", "v2.2", "v2.3", "v2.4"]
    assert list(document(trees, "lean-categories", "015-version-2").milestones) == ["v2.3", "v2.4"]
    assert list(document(trees, "lean-cas-dsl-leaves", "094-version-2").milestones) == ["v2.4"]
    assert list(document(trees, "cas-dsl", "003-version-3").milestones) == ["v3.1"]
    rows = (trees / "cas-dsl" / pv.PLAN / "milestones.tsv").read_text(encoding="utf-8").splitlines()
    assert [row.split("\t")[0] for row in rows[1:]] == ["v2.1", "v2.2", "v2.3", "v2.4", "v3.1"]


def test_prerequisites(trees):
    generate(trees)
    formal = document(trees, "lean-categories", "015-version-2")
    assert task(formal, "Formalize Sets").prerequisites == ["dzackgarza/lean-categories#264:T011"]
    actions = task(formal, "Formalize Group actions")
    assert actions.prerequisites == [task(formal, "Formalize Groups").id]
    cas = document(trees, "cas-dsl", "002-version-2")
    sealed = task(cas, "Seal the statements of Group actions")
    pin = task(cas, "Set the formal revision to milestone v2.4")
    assert sealed.prerequisites == [f"dzackgarza/lean-categories#201:{actions.id}", pin.id]
    leaves = document(trees, "lean-cas-dsl-leaves", "094-version-2")
    contract = document(trees, "lean-cas-dsl-leaf-contracts", "006-version-2")
    leaf = task(leaves, "Implement Group actions")
    published = task(contract, "Publish the obligations of Group actions")
    contract_pin = task(leaves, "Set the contract revision to milestone v2.4")
    assert contract_pin.prerequisites == [f"dzackgarza/lean-cas-dsl-leaf-contracts#202:{published.id}",
                                          "dzackgarza/cas-dsl#200:T361", "dzackgarza/lean-cas-dsl-leaves#10:T611"]
    assert leaf.prerequisites == [contract_pin.id]
    assert sealed.milestone == task(cas, "Integrate Group").milestone == "v2.4"
    assert "push it" not in task(cas, "Integrate Group").description
    table = trees / "lean-cas-dsl-leaves/specs/094-version-2/sealed-inputs.tsv"
    assert f"v2.4\t{contract_pin.id}\t{leaf.id}\t200\t{sealed.id}\tv2.4" in table.read_text().splitlines()
    release = cas.tasks[-1]
    assert release.description.startswith("Release version 2.")
    assert "T189" in task(cas, "Set the formal revision to milestone v2.3").prerequisites
    assert "T189" not in pin.prerequisites


def test_registry_rows(trees):
    def row(**changes: str) -> str:
        return pv.registry_row({"kind": "map", "origin": "native", "compute": "a table", "engines": "none", **changes})
    assert row() == "obligation"
    assert row(origin="derived a.b") == row(origin="derived a.b", kind="theorem") == "derivation"
    assert row(kind="theorem") == "theorem" and row(kind="cell") == "cell"
    assert row(kind="theorem", engines="GAP: Size") == "obligation"
    assert row(kind="functor", compute="forget the unit") == "functor"
    assert row(kind="functor", compute="not computable in general") == "abstract"
    generate(trees)
    formal = document(trees, "lean-categories", "015-version-2")
    assert "`001.compose` (functor, not computable)" in task(formal, "Formalize Sets").description
    assert "`groups.square` (map, derived)" in task(formal, "Formalize Groups").description


def test_names_and_value_forms(trees):
    plan = trees / "cas-dsl" / pv.PLAN
    (plan / "surface-names.tsv").write_text("item\tname\ngroups.square\tx.square()\n", encoding="utf-8")
    (plan / "value-forms.tsv").write_text("item\tform\ngroups.square\ta pair\n", encoding="utf-8")
    generate(trees)
    assert "`groups.square` (map, derived; name `x.square()`)" in task(
        document(trees, "lean-categories", "015-version-2"), "Formalize Groups").description
    assert "`groups.square` (name `x.square()`)" in task(
        document(trees, "cas-dsl", "002-version-2"), "Seal the statements of Groups").description
    published = task(document(trees, "lean-cas-dsl-leaf-contracts", "006-version-2"), "Publish the obligations of Groups")
    assert "`groups.square` (derived; form: a pair)" in published.description and "tests/scenarios/forms/**" in published.paths
    assert "tests/scenarios/laws/**" in published.paths
    (plan / "value-forms.tsv").write_text("item\tform\ngroups.cube\ta pair\n", encoding="utf-8")
    with pytest.raises(SystemExit, match="value-forms.tsv: no such item: groups.cube"):
        generate(trees, "--force")


def test_closing_tasks_keep_their_id_and_stand_in_their_category(trees):
    generate(trees)
    cas = document(trees, "cas-dsl", "002-version-2")
    placed = {entry.id: entry.milestone for entry in cas.tasks}
    assert (placed["T004"], placed["T005"]) == ("v2.3", "v2.4")
    closing = next(entry for entry in cas.tasks if entry.id == "T004")
    assert closing.prerequisites == [task(cas, "Integrate Sets").id]
    assert "Formal milestone: lean-categories 015 v2.3; Leaves milestone: lean-cas-dsl-leaves 092 v1.19." in closing.description


def test_engine_choice():
    assert pv.engine_choice({"engines": "GAP: Size; Sage: cardinality (https://x.y/z); PARI: znlog"})[:2] == ("Sage", "sage")
    assert pv.engine_choice({"engines": "Magma: GSet; Oscar.jl: gset"}) == ("Oscar.jl", "oscar", "gset")
    assert pv.engine_choice({"engines": "Magma: GSet"}) == ("", "python", "")
    assert pv.engine_choice({"engines": "none"}) == ("", "python", "")


@pytest.mark.parametrize("name, expected", [
    ("(R,S)-bimodules over rings R, S (chosen)", "(R,S)-bimodules over rings R"),
    ("jordan algebras: special (and exceptional)", "Jordan algebras"),
    ("skew (Ore) polynomial rings A[x;σ,δ] and modules", "Skew polynomial rings A[x;σ,δ] and modules"),
])
def test_short_names(name, expected):
    assert pv.short_name(name) == expected


def test_an_oversized_outcome_requires_a_human_cut(trees):
    inputs = pv.read_inputs(trees / "cas-dsl" / pv.PLAN, trees / "lean-categories/specs/012-category-interfaces/items")
    names = [f"big.i{n}" for n in range(60)]
    inputs.items.update({name: {**inputs.items["groups.group"], "category": "big"} for name in names})
    with pytest.raises(plan_records.RecordError, match=r"V2-GRP.*outcome"):
        pv.cut_into_parts(inputs, inputs.scopes["V2-GRP"], [("groups", ["groups.group"]), ("big", names)], {}, set(), {2: 400}, True)


def test_reserved_work_counts_towards_the_strict_limit(trees):
    inputs = pv.read_inputs(trees / "cas-dsl" / pv.PLAN, trees / "lean-categories/specs/012-category-interfaces/items")
    with pytest.raises(plan_records.RecordError, match="V2-GRP"):
        pv.cut_into_parts(inputs, inputs.scopes["V2-GRP"], [], {}, set(), {1: 47 * pv.HOUR}, True)


def test_labels_are_replaced_everywhere(trees):
    generate(trees)
    records = (trees / "cas-dsl/specs/003-version-3/records/V3-SYM.md").read_text(encoding="utf-8")
    assert records.startswith("# Milestone v3.1: Roots") and "lean-categories v2.4" in records
    assert "before v2.3" in (trees / "cas-dsl/specs/002-version-2/records/V2-M00.md").read_text(encoding="utf-8")
    assert (trees / "cas-dsl/specs/001-categorical-research-language/roadmap.md").read_text(encoding="utf-8") == "v2.1 to v2.4; v2.1–v2.2; v3.1\n"
    for path in trees.rglob("*.md"):
        assert not re.search(r"\{V\d-", path.read_text(encoding="utf-8")), path


def test_check_is_quiet_after_generate_and_finds_a_change(trees, capsys):
    generate(trees)
    assert pv.main(["check", "--repos", str(trees)]) == 0
    path = trees / "lean-categories/specs/015-version-2/tasks.md"
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("- [ ] T20001", "- [x] T20001").replace("Output of the acceptance", "The output of the", 1), encoding="utf-8")
    assert pv.main(["check", "--repos", str(trees)]) == 0
    path.write_text(text.replace("Budget: 1.75h", "Budget: 1.5h", 1), encoding="utf-8")
    capsys.readouterr()
    assert pv.main(["check", "--repos", str(trees)]) == 1
    assert "task T20001 differs" in capsys.readouterr().out


def test_roadmap_spans_agree_with_the_milestones():
    milestones = "number\tscope\nv2.1\tA\nv2.2\tB\nv3.1\tC\n"
    row = "| 2 | ordinary categories | v2.1 to v2.{} |\n| 1 | core | v1.1 to v1.19 |\n"
    assert pv.roadmap_differences(row.format(2), milestones) == []
    assert pv.roadmap_differences(row.format(1), milestones) == ["roadmap.md: version 2 is v2.1 to v2.2, not v2.1 to v2.1"]


def test_generate_is_deterministic_and_refuses_a_document_in_use(trees):
    generate(trees)
    path = trees / "lean-categories/specs/015-version-2/tasks.md"
    first = path.read_text(encoding="utf-8")
    assert generate(trees) == 0 and path.read_text(encoding="utf-8") == first
    path.write_text(first.replace("- [ ] T20001", "- [x] T20001"), encoding="utf-8")
    assert generate(trees) == 2
    assert "- [x] T20001" in path.read_text(encoding="utf-8")


def test_render_keeps_boxes_and_evidence(trees):
    root = trees / "lean-categories"
    pv.main(["render", "--repo-root", str(root)])
    path = root / "specs/010-api/tasks.md"
    text = path.read_text(encoding="utf-8").replace("- [ ] T011", "- [x] T011")
    text = re.sub(r"(?m)^    evidence = .*$", '    evidence = {"resolved": [{"kind": "commit", "sha": "abc"}]}', text)
    path.write_text(text, encoding="utf-8")
    pv.main(["render", "--repo-root", str(root)])
    assert path.read_text(encoding="utf-8") == text


def test_token_budget_round_trip(trees):
    root = trees / "lean-categories"
    source = root / "specs/010-api/records/v1.4.md"
    ledger = root / "specs/010-api/tasks.md"
    render = ["render", "--repo-root", str(root)]
    assert pv.main(render) == 0
    original = ledger.read_text(encoding="utf-8")
    assert "Token budget:" not in original
    record_text = source.read_text(encoding="utf-8")
    source.write_text(record_text.replace("Budget: 2h", "Budget: 2h\nToken budget: 173"), encoding="utf-8")
    assert pv.main(render) == 0
    text = ledger.read_text(encoding="utf-8")
    assert text == original.replace("Budget: 2h", "Budget: 2h\nToken budget: 173")
    (entry,) = document(trees, root.name, "010-api").tasks
    assert entry.token_budget == 173 and entry.budget == 2
    for replacement in ("Budget: 2h\nToken budget: 174", "Budget: 2h"):
        source.write_text(record_text.replace("Budget: 2h", replacement), encoding="utf-8")
        assert pv.main(render) == 2
        assert ledger.read_text(encoding="utf-8") == text


def test_render_protects_a_limit_in_a_separate_output_directory(trees, capsys):
    root = trees / "lean-categories"
    source = root / "specs/010-api/records/v1.4.md"
    output = trees / "preview"
    ledger = output / "specs/010-api/tasks.md"
    render = ["render", "--repo-root", str(root), "--out", str(output)]
    original = source.read_text(encoding="utf-8")
    for limit in (173, 173, 121):
        source.write_text(original.replace("Budget: 2h", f"Budget: 2h\nToken budget: {limit}"), encoding="utf-8")
        assert pv.main(render) == 0
        assert f"Token budget: {limit}\n- [ ] T011 " in ledger.read_text(encoding="utf-8")
    protected = ledger.read_bytes()
    source.write_text(original, encoding="utf-8")
    assert pv.main(render) == 2
    assert "cannot remove or increase the token budget of T011 (121)" in capsys.readouterr().err
    assert ledger.read_bytes() == protected
    assert not (root / "specs/010-api/tasks.md").exists()


def test_forced_generation_cannot_erase_a_ledger_cap(trees):
    assert generate(trees) == 0
    path = trees / "lean-categories/specs/015-version-2/tasks.md"
    text = path.read_text(encoding="utf-8").replace("- [ ] T20001", "Token budget: 173\n- [ ] T20001")
    assert "Token budget: 173" in text
    path.write_text(text, encoding="utf-8")
    assert generate(trees, "--force") == 2
    assert path.read_text(encoding="utf-8") == text


def test_extra_formal_milestones_stand_before_the_parts_of_a_scope(trees):
    path = trees / "lean-categories/specs/010-api/records/extra.md"
    path.write_text(f"# Milestone {{V2-GRP.F1}}: Quotients\n{FIELDS}\n" + record("T020", "Publish quotients", "formalization"), encoding="utf-8")
    generate(trees)
    assert path.read_text(encoding="utf-8").startswith("# Milestone v2.4: Quotients")
    assert "v2.5" in document(trees, "cas-dsl", "002-version-2").milestones


def test_a_record_can_wait_for_the_tasks_of_its_catalogue_items(trees):
    path = trees / "lean-categories/specs/010-api/records/later.md"
    text = (f"# Milestone {{V3-SYM.F1}}: Comparison\n{FIELDS}\n"
            + record("T030", "Compare two items", needs="catalogue items", more="Catalogue items: 001.map, ITEM\n"))
    path.write_text(text.replace("ITEM", "groups.group"), encoding="utf-8")
    generate(trees)
    pv.main(["render", "--repo-root", str(trees / "lean-categories")])
    provider = next(entry for entry in document(trees, "lean-categories", "015-version-2").tasks if "`groups.group`" in entry.description)
    found = next(entry for entry in document(trees, "lean-categories", "010-api").tasks if entry.id == "T030")
    assert found.prerequisites[0] == "T011" and found.prerequisites[1].endswith(f":{provider.id}") and len(found.prerequisites) == 2
    path.write_text(path.read_text(encoding="utf-8").replace("groups.group", "001.unknown"), encoding="utf-8")
    with pytest.raises(plan_records.RecordError, match="no task formalizes 001.unknown"):
        pv.render_repository(trees / "lean-categories", trees / "cas-dsl" / pv.PLAN / "issues.tsv")


def test_a_milestone_can_stand_before_another():
    def section(number, **fields):
        return plan_records.Section(number, "", fields)
    placed = plan_records.in_order([section("v1.2b"), section("v1.2a", Before="v1.1b"), section("v1.1b"), section("v1.1a")])
    assert [entry.number for entry in placed] == ["v1.1a", "v1.2a", "v1.1b", "v1.2b"]
    with pytest.raises(plan_records.RecordError, match="v1.2a stands before v1.3"):
        plan_records.in_order([section("v1.1a"), section("v1.2a", Before="v1.3")])
    (milestone,), _ = plan_records.parse_records(f"# Milestone v1.2a: M\n{FIELDS}Before: v1.1a\n\n" + record("T001", "Do it"), "x.md")
    assert milestone.fields["Before"] == "v1.1a"


def test_missing_milestone_is_an_error_unless_partial(trees, capsys):
    (trees / "cas-dsl/specs/001-categorical-research-language/records/v1.19.md").unlink()
    assert generate(trees) == 2
    assert "v1.19: no such milestone" in capsys.readouterr().err
    assert generate(trees, "--partial") == 0


@pytest.mark.parametrize("change, message", [
    (("Role: integration", "Role: painter"), "unknown role"),
    (("Budget: 2h", "Budget: 5h"), "has the budget"),
    (("Budget: 2h", "Budget: 2h\nToken budget: 0"), "Token budget"),
    (("Budget: 2h", "Budget: 2h\nToken budget: 1.5"), "Token budget"),
    (("Budget: 2h", "Budget: 2h\nToken budget: 3\nToken budget: 4"), "Token budget"),
    (("### Accept", "### Done"), "no `### Accept` text"),
    (("Inspect: open the table\n", ""), "lacks Inspect"),
])
def test_malformed_records(change, message):
    text = f"# Milestone v1.2: M\n{FIELDS}\n" + record("T001", "Do it")
    with pytest.raises(plan_records.RecordError, match=re.escape(message)):
        plan_records.parse_records(text.replace(*change), "x.md")


def test_record_fields():
    text = f"# Milestone v1.2: M\n{FIELDS}\n" + record("T001", "Do it") + "```\n# Milestone in a fence\n## T002: no task\n```\n"
    (milestone,), loose = plan_records.parse_records(text, "x.md")
    assert loose == [] and [entry.id for entry in milestone.tasks] == ["T001"]
    index = plan_records.Index(plan_records.Issues({("cas-dsl", "001-x"): (2, "x")}))
    planned = plan_records.planned_task(milestone.tasks[0], index, "cas-dsl", "001-x")
    assert planned.paths == ["docs/a.md", "docs/b.md", "README.md"]
    assert plan_records.split_list("a (b, c), `d`") == ["a (b, c)", "d"] and plan_records.split_list("none, infrastructure") == []


def test_a_record_of_a_correction_is_read():
    text = f"# Milestone v1.2: M\n{FIELDS}\n" + record("T001", "Do it", role="correction")
    (milestone,), _ = plan_records.parse_records(text, "x.md")
    assert milestone.tasks[0].role == "correction"


def test_focused_preparation_is_a_line_of_the_unit():
    text = f"# Milestone v1.2: M\n{FIELDS}\n" + record("T001", "Do it", more="Focused preparation: just _prepare-test\n") + record("T002", "Do more")
    (milestone,), _ = plan_records.parse_records(text, "x.md")
    issues = plan_records.Issues({("cas-dsl", "001-x"): (2, "x")})
    index = plan_records.Index(issues)
    tasks = [plan_records.planned_task(entry, index, "cas-dsl", "001-x") for entry in milestone.tasks]
    section = plan_records.Section("v1.2", "M", milestone.fields, tasks)
    document = plan_records.render_document("cas-dsl", "001-x", [section], issues, "")
    assert document.count("Focused preparation:") == 1
    assert "Paths: docs/a.md, docs/b.md, README.md\nFocused preparation: just _prepare-test\nBudget: 2h\n" in document

def test_fresh_outputs_preserve_source_and_held_inputs(trees, tmp_path):
    outputs = []
    for name in ("first", "second"):
        out = tmp_path / name
        assert generate(trees, "--out", str(out), "--generated-only") == 0
        outputs.append({p.relative_to(out): p.read_bytes() for p in out.rglob("*") if p.is_file()})
    assert outputs[0] == outputs[1]
    assert any(path.name == "sealed-inputs.tsv" for path in outputs[0])
    assert not (trees / "cas-dsl/specs/002-version-2/tasks.md").exists()


def test_approved_outcome_survives_test_split_and_rejects_drift():
    doc = check_plan.Document("cas-dsl", "002-version-2")
    text = "## Milestone v2.5: Compute a sum\n"
    for index in (1, 2):
        task = check_plan.Task(f"T00{index}", doc.repo, doc.feature, milestone="v2.5",
                               description=f"Role: test. Items: `001.add{index}`.")
        doc.tasks.append(task)
        text += f"### Unit {index}: {task.id}\n- [x] {task.id} id = \"{task.id}\"\n"
    row = ["v2.5", "Compute a sum", "T001,T002", "001.add1,001.add2"]
    assert pv.approved_document(doc, text, [row]) == text
    for rows in ([], [row, row], [[*row[:2], "T001", row[3]]], [[*row[:3], "001.add1,001.add1"]]):
        with pytest.raises(plan_records.RecordError):
            pv.approved_document(doc, text, rows)


def test_regeneration_rebuilds_the_index_from_live_work():
    doc = check_plan.Document("cas-dsl", "002-version-2")
    for name, hours in [("T001", 2), ("T002", 3)]:
        doc.tasks.append(check_plan.Task(name, doc.repo, doc.feature, milestone="v2.5a", budget=hours,
                                        description="Role: test. Items: `001.map`."))
    outcomes = [["v2.5", "V2-SETS", "1", "Compose functions"]]
    table = pv.outcome_rows(outcomes, [doc], {"001.map": {"category": "001-sets"}})
    assert table[1][4:6] == ["5", "002 v2.5a (2)"]
    assert table[1][-2:] == ["001-sets", "1"]
    for bad in [[], outcomes * 2, outcomes + [["v2.6", "V2-SETS", "2", "Unused"]]]:
        with pytest.raises(plan_records.RecordError):
            pv.outcome_rows(bad, [doc], {"001.map": {"category": "001-sets"}})


def test_regeneration_checks_the_budget_of_the_whole_outcome():
    plans = [check_plan.Document("cas-dsl", "002-version-2"), check_plan.Document("lean-categories", "015-version-2")]
    for doc in plans:
        doc.tasks.extend(check_plan.Task(f"T{n:03d}", doc.repo, doc.feature, milestone="v2.5", budget=4) for n in range(6))
    outcomes = [["v2.5", "V2-SETS", "1", "Compose functions"]]
    with pytest.raises(plan_records.RecordError, match="budget of 48h"):
        pv.outcome_rows(outcomes, plans, {})
    plans[1].tasks[-1].budget = 3.5
    assert pv.outcome_rows(outcomes, plans, {})[1][4] == "47.5"


def test_approved_check_catches_stale_evidence_and_missing_outputs(trees, monkeypatch, capsys):
    plan = trees / pv.CAS / pv.PLAN
    (plan / "deliveries.tsv").write_text("approved\n")
    view = "specs/002-version-2/tasks.md"
    expected = '- [ ] T001 id = "T001"\n'
    monkeypatch.setattr(pv, "approved_build", lambda *_: pv.Result({(pv.CAS, view): expected}, [], []))
    args = ["check", "--repos", str(trees)]
    assert pv.main(args) == 1
    assert "missing" in capsys.readouterr().out
    (trees / pv.CAS / view).write_text(expected.replace("[ ]", "[x]"))
    assert pv.main(args) == 1
    (trees / pv.CAS / view).write_text(expected)
    assert pv.main(args) == 0


def test_lost_delivery_map_cannot_trigger_bootstrap(trees, capsys):
    plan = trees / pv.CAS / pv.PLAN
    (plan / "outcomes.tsv").write_text("number\tscope\tpart\ttitle\n")
    assert generate(trees) == 2
    assert "deliveries.tsv" in capsys.readouterr().err
    assert not (plan / "milestones.tsv").exists()


def test_index_keeps_the_named_results_in_dependency_order():
    sets = check_plan.Document(pv.FORMAL, "015-version-2", issue=278)
    sets.milestones["v2.30"] = {"title": "Prove composition preserves identities"}
    sets.tasks.append(check_plan.Task("T001", sets.repo, sets.feature, milestone="v2.30", budget=2))
    maps = check_plan.Document(pv.CAS, "002-version-2", issue=30)
    maps.milestones["v2.4"] = {"title": "Evaluate a composite"}
    maps.tasks.append(check_plan.Task("T002", maps.repo, maps.feature, milestone="v2.4", budget=3,
                                      prerequisites=["dzackgarza/lean-categories#278:T001"]))
    rows = [["v2.30", "V2-SETS", "1", "Prove composition preserves identities"],
            ["v2.4", "V2-SETS", "2", "Evaluate a composite"]]
    assert [r[:4] for r in pv.outcome_rows(rows, [maps, sets], {})[1:]] == rows
    with pytest.raises(plan_records.RecordError, match="v2.30"):
        pv.outcome_rows(rows[::-1], [maps, sets], {})
    rows[1][3] = "Build the next batch"
    with pytest.raises(plan_records.RecordError, match="title"):
        pv.outcome_rows(rows, [maps, sets], {})


def test_held_tests_and_generated_backend_belong_to_the_same_result():
    cas = check_plan.Document(pv.CAS, "002-version-2", issue=30)
    leaves = check_plan.Document(pv.LEAVES, "094-version-2", issue=18)
    cas.tasks.append(check_plan.Task("T001", cas.repo, cas.feature, milestone="v2.1",
                                     description="Role: test. Items: `001.map`."))
    leaves.tasks.append(check_plan.Task("T002", leaves.repo, leaves.feature, milestone="v2.1",
                                        description="Required test commits from dzackgarza/cas-dsl#30: T003 uses T001.",
                                        prerequisites=["dzackgarza/lean-cas-dsl-leaves#10:T611"]))
    leaves.tasks.append(check_plan.Task("T003", leaves.repo, leaves.feature, milestone="v2.1",
                                        description="Role: leaf. Items: `001.map`.",
                                        prerequisites=["T002"]))
    assert pv.sealed_table(leaves, cas).endswith("v2.1\tT002\tT003\t30\tT001\tv2.1\n")
    for task in cas.tasks + leaves.tasks:
        task.milestone = "v2.2"
        with pytest.raises(plan_records.RecordError, match="delivery"):
            pv.sealed_table(leaves, cas)
        task.milestone = "v2.1"


@pytest.mark.parametrize("erase", ["task", "completion", "evidence"])
def test_render_checks_every_view_before_writing(trees, monkeypatch, erase):
    root = trees / pv.FORMAL
    assert pv.main(["render", "--repo-root", str(root)]) == 0
    first, second = [root / "specs" / name for name in ("010-api", "013-obligations-and-routes")]
    for directory in (first, second):
        (directory / "plan.json").write_text("{}")
    initial = (first / "tasks.md").read_text()
    path = second / "tasks.md"
    accepted = path.read_text().replace("- [ ] T007", "- [x] T007")
    accepted = re.sub(r"(?m)^    evidence = .*$", '    evidence = {"resolved": [{"kind": "commit", "sha": "abc"}]}', accepted)
    path.write_text(accepted)
    bad = {"task": accepted.replace("T007", "T008"), "completion": accepted.replace("[x]", "[ ]"),
           "evidence": accepted.replace('"abc"', '"def"')}
    monkeypatch.setattr(pv, "render_plan", lambda _, f: initial + "\n" if f == first.name else bad[erase])
    assert pv.main(["render", "--repo-root", str(root)]) == 2
    assert (first / "tasks.md").read_text() == initial
    assert path.read_text() == accepted
