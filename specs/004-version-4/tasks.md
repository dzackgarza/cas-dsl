# Tasks for [Version 4: forms, lattices and research computations](https://github.com/dzackgarza/cas-dsl/issues/32)

The tasks below are the authority for the work of this feature. The first list was produced by `scripts/plan_versions.py` of cas-dsl from the category catalogue and from the records in [records/](records/). Boxes and evidence are changed by the workflow only; ids are never reused. The [roadmap](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/roadmap.md) lists the milestones of all versions, and [plan/milestones.tsv](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) has one row for each milestone with its title, its features and its task counts. The repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point.

<!-- itree-task-document:v1:start -->
## Milestone v4.3a: Sealed statements: Bilinear forms with variable value module (1 of 2)
Deliverable: the sealed statements of `031-bil-wform`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/031-bil-wform/`; each file states one fact, and the refused and false sentences stand beside it; `031.formed` says: formed(ℤ, ℤ, xy) has b(2,3) = 6
Acceptance: just test-push

### Unit 1: T40001
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40001 id = "T40001"
    order = 0
    prerequisites = ["dzackgarza/lean-categories#280:T40006", "dzackgarza/cas-dsl#31:T30588"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.3. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.3 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 2: T40002
Paths: tests/fixed/031-bil-wform/**, tests/families/031.*, tests/generated/031.*/**, tests/checked/BilWform.lean, tests/checked/BilWform.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40002 id = "T40002"
    order = 1
    prerequisites = ["dzackgarza/lean-categories#280:T40002", "T40001"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with variable value module (031-bil-wform), part 1 of 5. Role: test. Items: `031.formed`, `031.hom`, `031.isomorphism`, `031.value-only`, `031.value`, `031.zero-form`. Read the entries of these items in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/031-bil-wform/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/031-bil-wform/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilWform.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilWform.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilWform.lean` exits 0; `python3 tests/checked/BilWform.py` exits 0; `just test-commit` exits 0."

### Unit 3: T40003
Paths: tests/fixed/031-bil-wform/**, tests/families/031.*, tests/generated/031.*/**, tests/checked/BilWform.lean, tests/checked/BilWform.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40003 id = "T40003"
    order = 2
    prerequisites = ["dzackgarza/lean-categories#280:T40004", "T40001"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with variable value module (031-bil-wform), part 2 of 5. Role: test. Items: `031.free-form`, `031.carrier`, `031.pairing`, `031.left-adjoint-map`, `031.transpose`, `031.right-adjoint-map`. Read the entries of these items in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/031-bil-wform/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/031-bil-wform/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilWform.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilWform.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilWform.lean` exits 0; `python3 tests/checked/BilWform.py` exits 0; `just test-commit` exits 0."

### Unit 4: T40004
Paths: tests/fixed/031-bil-wform/**, tests/families/031.*, tests/generated/031.*/**, tests/checked/BilWform.lean, tests/checked/BilWform.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40004 id = "T40004"
    order = 3
    prerequisites = ["dzackgarza/lean-categories#280:T40005", "T40001"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with variable value module (031-bil-wform), part 3 of 5. Role: test. Items: `031.left-radical` (name `LeftRadical(B)`), `031.left-defect`, `031.defect-package`, `031.nondegenerate`, `031.perfect`, `031.change-value`. Read the entries of these items in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/031-bil-wform/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/031-bil-wform/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilWform.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilWform.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilWform.lean` exits 0; `python3 tests/checked/BilWform.py` exits 0; `just test-commit` exits 0."

### Unit 5: T40005
Paths: tests/fixed/031-bil-wform/**, tests/families/031.*, tests/generated/031.*/**, tests/checked/BilWform.lean, tests/checked/BilWform.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
- [ ] T40005 id = "T40005"
    order = 4
    prerequisites = ["dzackgarza/lean-categories#280:T40006", "T40001"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with variable value module (031-bil-wform), part 4 of 5. Role: test. Items: `031.base-change`, `031.base-change-carrier`, `031.radical-base-change`, `031.limit`. Read the entries of these items in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/031-bil-wform/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/031-bil-wform/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilWform.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilWform.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilWform.lean` exits 0; `python3 tests/checked/BilWform.py` exits 0; `just test-commit` exits 0."

## Milestone v4.3b: Bilinear forms with variable value module (1 of 2)
Deliverable: Bilinear forms with variable value module (1 of 2), computed through the language; a statement that runs is `031.formed`: formed(ℤ, ℤ, xy) has b(2,3) = 6
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 6: T40006
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40006 id = "T40006"
    order = 5
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40002", "dzackgarza/lean-cas-dsl-leaves#20:T40003", "dzackgarza/lean-cas-dsl-leaves#20:T40004", "dzackgarza/lean-cas-dsl-leaves#20:T40005"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Bilinear forms with variable value module (1 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.3a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.3. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`031-bil-wform`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.4a: Sealed statements: Bilinear forms with variable value module (2 of 2); Bilinear forms with fixed value module (1 of 2)
Deliverable: the sealed statements of `031-bil-wform` and `032-bilin-module`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/031-bil-wform/` and `tests/fixed/032-bilin-module/`; each file states one fact, and the refused and false sentences stand beside it; `031.colimit` says: The coproduct of (M,W,b), (M',W',b') has value W ⊕ W' ⊕ (M⊗M') ⊕ (M'⊗M)
Acceptance: just test-push

### Unit 7: T40007
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40007 id = "T40007"
    order = 6
    prerequisites = ["dzackgarza/lean-categories#280:T40008", "dzackgarza/lean-categories#280:T40013", "T40006"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.4. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.4 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.4; Leaves milestone: lean-cas-dsl-leaves 096 v4.4."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 8: T40008
Paths: tests/fixed/031-bil-wform/**, tests/families/031.*, tests/generated/031.*/**, tests/checked/BilWform.lean, tests/checked/BilWform.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T40008 id = "T40008"
    order = 7
    prerequisites = ["dzackgarza/lean-categories#280:T40008", "T40007"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with variable value module (031-bil-wform), part 5 of 5. Role: test. Items: `031.colimit`, `031.kernel`, `031.cokernel`, `031.tensor`, `031.scaling-endomorphism`. Read the entries of these items in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/031-bil-wform/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/031-bil-wform/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilWform.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilWform.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.4; Leaves milestone: lean-cas-dsl-leaves 096 v4.4."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilWform.lean` exits 0; `python3 tests/checked/BilWform.py` exits 0; `just test-commit` exits 0."

### Unit 9: T40009
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40009 id = "T40009"
    order = 8
    prerequisites = ["dzackgarza/lean-categories#280:T40011", "T40007"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with fixed value module (032-bilin-module), part 1 of 7. Role: test. Items: `032.form`, `032.hom`, `032.fixed-value`, `032.restriction`, `032.forget`, `032.forget-carrier`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.4; Leaves milestone: lean-cas-dsl-leaves 096 v4.4."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit 10: T40010
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40010 id = "T40010"
    order = 9
    prerequisites = ["dzackgarza/lean-categories#280:T40012", "T40007"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with fixed value module (032-bilin-module), part 2 of 7. Role: test. Items: `032.kernel-restriction`, `032.symmetric`, `032.alternating`, `032.reflexive`, `032.radicals`, `032.orthogonal-sum`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.4; Leaves milestone: lean-cas-dsl-leaves 096 v4.4."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit 11: T40011
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T40011 id = "T40011"
    order = 10
    prerequisites = ["dzackgarza/lean-categories#280:T40013", "T40007"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with fixed value module (032-bilin-module), part 3 of 7. Role: test. Items: `032.rational-diagonal`, `032.orthogonal-complement` (name `OrthogonalComplement(B, N)`), `032.perfect-splitting`, `032.change-value`, `032.degenerate-plane`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.4; Leaves milestone: lean-cas-dsl-leaves 096 v4.4."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit 12: T248
Paths: tests/expected.tsv
Budget: 1h
- [ ] T248 id = "T248"
    order = 11
    prerequisites = ["dzackgarza/cas-dsl#31:T30588", "dzackgarza/lean-categories#280:T40008"]
    requirements = ["FR-001", "FR-010", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Add the expected outcomes of the existing files of version 4. Role: test. Agent: weaker. Proves: the statements that existed before version 1 decide the acceptance of version 4. Full text: [records/seal-tasks.md](records/seal-tasks.md), section T248. Formal milestone: lean-categories 016 v3.94; Leaves milestone: lean-cas-dsl-leaves 095 v3.94."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `cut -f1 tests/expected.tsv | grep -c 'fixed-formed-quotients-v0\\|formed-cokernel-v1\\|affine-fibre-maps-v1\\|localization-maps-v3\\|fitting-ideal-transport-v2\\|isotropic-quotient-v2'` prints `6`.\n\n## Tests that need no separate task\n\n| Task | Subject | Where its work is done |\n| --- | --- | --- |\n| T249 | integral lattices, discriminant forms and subobjects of modules with a form | T248 adds the rows of the existing files; the generated tests of `034-integral-lattice`, `050-subobjects-bilin-module`, `lattice-genera` and `finite-quadratic-modules` contain a statement for every item |"

## Milestone v4.4b: Bilinear forms with variable value module (2 of 2); Bilinear forms with fixed value module (1 of 2)
Deliverable: Bilinear forms with variable value module (2 of 2); Bilinear forms with fixed value module (1 of 2), computed through the language; a statement that runs is `031.colimit`: The coproduct of (M,W,b), (M',W',b') has value W ⊕ W' ⊕ (M⊗M') ⊕ (M'⊗M)
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 13: T40012
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40012 id = "T40012"
    order = 12
    prerequisites = ["T248", "dzackgarza/lean-cas-dsl-leaves#20:T40007", "dzackgarza/lean-cas-dsl-leaves#20:T40008", "dzackgarza/lean-cas-dsl-leaves#20:T40009", "dzackgarza/lean-cas-dsl-leaves#20:T40010"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Bilinear forms with variable value module (2 of 2); Bilinear forms with fixed value module (1 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.4a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.4. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`031-bil-wform` and `032-bilin-module`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.4; Leaves milestone: lean-cas-dsl-leaves 096 v4.4."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.5a: Sealed statements: Bilinear forms with fixed value module (2 of 2)
Deliverable: the sealed statements of `032-bilin-module`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/032-bilin-module/`; each file states one fact, and the refused and false sentences stand beside it; `032.scaling` says: A1 scaled by −1 is [[−2]]
Acceptance: just test-push

### Unit 14: T40013
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40013 id = "T40013"
    order = 13
    prerequisites = ["dzackgarza/lean-categories#280:T40019", "T40012"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.5. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.5 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 15: T40014
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40014 id = "T40014"
    order = 14
    prerequisites = ["dzackgarza/lean-categories#280:T40015", "T40013"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with fixed value module (032-bilin-module), part 4 of 7. Role: test. Items: `032.scaling`, `032.base-change`, `032.change-value-base-change`, `032.pulled-back`, `032.quotient-descent`, `032.coequalizer`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit 16: T40015
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40015 id = "T40015"
    order = 15
    prerequisites = ["dzackgarza/lean-categories#280:T40017", "T40013"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with fixed value module (032-bilin-module), part 5 of 7. Role: test. Items: `032.connected-limits`, `032.filtered-colimit`, `032.isotropic-reduction`, `032.isometric`, `032.isometry-group`, `032.similitude`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit 17: T40016
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40016 id = "T40016"
    order = 16
    prerequisites = ["dzackgarza/lean-categories#280:T40018", "T40013"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with fixed value module (032-bilin-module), part 6 of 7. Role: test. Items: `032.adjoint-endomorphism`, `032.riesz-element`, `032.dual-form`, `032.hyperbolic`, `032.metabolic`, `032.tensor-product`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit 18: T40017
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
- [ ] T40017 id = "T40017"
    order = 17
    prerequisites = ["dzackgarza/lean-categories#280:T40019", "T40013"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Bilinear forms with fixed value module (032-bilin-module), part 7 of 7. Role: test. Items: `032.exterior-power-form`, `032.determinant-line`, `032.gram-point`, `032.orthogonal-family`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

## Milestone v4.5b: Bilinear forms with fixed value module (2 of 2)
Deliverable: Bilinear forms with fixed value module (2 of 2), computed through the language; a statement that runs is `032.scaling`: A1 scaled by −1 is [[−2]]
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 19: T40018
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40018 id = "T40018"
    order = 18
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40012", "dzackgarza/lean-cas-dsl-leaves#20:T40013", "dzackgarza/lean-cas-dsl-leaves#20:T40014", "dzackgarza/lean-cas-dsl-leaves#20:T40015"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Bilinear forms with fixed value module (2 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.5a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.5. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`032-bilin-module`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.6a: Sealed statements: Arrows of fixed-value bilinear forms; Sesquilinear and hermitian forms over rings with involution (1 of 2)
Deliverable: the sealed statements of `033-arrows-bilin-module` and `sesquilinear-forms`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/033-arrows-bilin-module/` and `tests/fixed/sesquilinear-forms/`; each file states one fact, and the refused and false sentences stand beside it; `033.arrow` says: Every f has the morphism (id_B,f): id_B → f
Acceptance: just test-push

### Unit 20: T40019
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40019 id = "T40019"
    order = 19
    prerequisites = ["dzackgarza/lean-categories#280:T40023", "dzackgarza/lean-categories#280:T40026", "T40018"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.6. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.6 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 21: T40020
Paths: tests/fixed/033-arrows-bilin-module/**, tests/families/033.*, tests/generated/033.*/**, tests/checked/ArrowsBilinModule.lean, tests/checked/ArrowsBilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40020 id = "T40020"
    order = 20
    prerequisites = ["dzackgarza/lean-categories#280:T40021", "T40019"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Arrows of fixed-value bilinear forms (033-arrows-bilin-module), part 1 of 3. Role: test. Items: `033.arrow`, `033.source`, `033.target`, `033.to-module-arrows`, `033.to-variable-value-arrows`, `033.carrier-comparison`. Read the entries of these items in the category file [033-arrows-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/033-arrows-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/033-arrows-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/033-arrows-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/ArrowsBilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/ArrowsBilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/ArrowsBilinModule.lean` exits 0; `python3 tests/checked/ArrowsBilinModule.py` exits 0; `just test-commit` exits 0."

### Unit 22: T40021
Paths: tests/fixed/033-arrows-bilin-module/**, tests/families/033.*, tests/generated/033.*/**, tests/checked/ArrowsBilinModule.lean, tests/checked/ArrowsBilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40021 id = "T40021"
    order = 21
    prerequisites = ["dzackgarza/lean-categories#280:T40023", "T40019"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Arrows of fixed-value bilinear forms (033-arrows-bilin-module), part 2 of 3. Role: test. Items: `033.lift-mono`, `033.kernel-lift`, `033.image-factorization`, `033.change-functors`, `033.lift-change-value`, `033.lift-composition`. Read the entries of these items in the category file [033-arrows-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/033-arrows-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/033-arrows-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/033-arrows-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/ArrowsBilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/ArrowsBilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/ArrowsBilinModule.lean` exits 0; `python3 tests/checked/ArrowsBilinModule.py` exits 0; `just test-commit` exits 0."

### Unit 23: T40022
Paths: tests/fixed/033-arrows-bilin-module/**, tests/families/033.*, tests/generated/033.*/**, tests/checked/ArrowsBilinModule.lean, tests/checked/ArrowsBilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40022 id = "T40022"
    order = 22
    prerequisites = ["dzackgarza/lean-categories#280:T40023", "T40019"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Arrows of fixed-value bilinear forms (033-arrows-bilin-module), part 3 of 3. Role: test. Items: `033.lift-transport`. Read the entries of these items in the category file [033-arrows-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/033-arrows-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/033-arrows-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/033-arrows-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/ArrowsBilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/ArrowsBilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/ArrowsBilinModule.lean` exits 0; `python3 tests/checked/ArrowsBilinModule.py` exits 0; `just test-commit` exits 0."

### Unit 24: T40023
Paths: tests/fixed/sesquilinear-forms/**, tests/families/sesquilinear-forms.*, tests/generated/sesquilinear-forms.*/**, tests/checked/SesquilinearForms.lean, tests/checked/SesquilinearForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40023 id = "T40023"
    order = 23
    prerequisites = ["dzackgarza/lean-categories#280:T40025", "T40019"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Sesquilinear and hermitian forms over rings with involution (sesquilinear-forms), part 1 of 3. Role: test. Items: `sesquilinear-forms.form`, `sesquilinear-forms.hermitian`, `sesquilinear-forms.forget`, `sesquilinear-forms.trace-form`, `sesquilinear-forms.trace-carrier`, `sesquilinear-forms.unitary-group`. Read the entries of these items in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/sesquilinear-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/sesquilinear-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SesquilinearForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SesquilinearForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SesquilinearForms.lean` exits 0; `python3 tests/checked/SesquilinearForms.py` exits 0; `just test-commit` exits 0."

### Unit 25: T40024
Paths: tests/fixed/sesquilinear-forms/**, tests/families/sesquilinear-forms.*, tests/generated/sesquilinear-forms.*/**, tests/checked/SesquilinearForms.lean, tests/checked/SesquilinearForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40024 id = "T40024"
    order = 24
    prerequisites = ["dzackgarza/lean-categories#280:T40026", "T40019"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Sesquilinear and hermitian forms over rings with involution (sesquilinear-forms), part 2 of 3. Role: test. Items: `sesquilinear-forms.adjoint-involution`. Read the entries of these items in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/sesquilinear-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/sesquilinear-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SesquilinearForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SesquilinearForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SesquilinearForms.lean` exits 0; `python3 tests/checked/SesquilinearForms.py` exits 0; `just test-commit` exits 0."

### Unit 26: T039
Paths: tests/fixed/031-bil-wform/**, tests/checked/BilWform.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T039 id = "T039"
    order = 25
    prerequisites = ["T248", "dzackgarza/cas-dsl#31:T091", "dzackgarza/cas-dsl#31:T118", "dzackgarza/lean-categories#280:T40008"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close bilinear forms with values in a module. Role: test. Items: `031.formed`, `031.hom`, `031.isomorphism`, `031.carrier`, `031.value`, `031.zero-form`, `031.pairing`, `031.transpose`, `031.left-radical`, `031.kernel`, `032.form`, `032.rational-diagonal`, `032.degenerate-plane`, `032.kernel-restriction`. Agent: weaker. Proves: a morphism consists of a map of modules and a map of value modules. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T039. Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/BilWform.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/031-bil-wform/.*acceptance-v0' tests/expected.tsv` prints `2`.\n- After the integration task of the milestone, `just run tests/fixed/031-bil-wform/acceptance-v0.cas` prints `pass tests/fixed/031-bil-wform/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit 27: T040
Paths: tests/fixed/032-bilin-module/**, tests/checked/BilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T040 id = "T040"
    order = 26
    prerequisites = ["T248", "T039", "dzackgarza/lean-categories#280:T40019"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-006", "FR-007", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close bilinear forms with fixed values. Role: test. Items: `032.form`, `032.hom`, `032.forget`, `032.fixed-value`, `032.restriction`, `032.symmetric`, `032.radicals`, `032.orthogonal-sum`, `032.orthogonal-complement`, `032.perfect-splitting`, `032.quotient-descent`, `032.coequalizer`, `032.adjoint-endomorphism`, `031.left-adjoint-map`, `031.right-adjoint-map`. Agent: weaker. Proves: a form descends to a quotient exactly by elements of both radicals. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T040. Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/BilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/032-bilin-module/.*acceptance-v0' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/032-bilin-module/acceptance-v0.cas` prints `pass tests/fixed/032-bilin-module/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit 28: T041
Paths: tests/fixed/033-arrows-bilin-module/**, tests/checked/ArrowsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T041 id = "T041"
    order = 27
    prerequisites = ["T248", "T040", "dzackgarza/lean-categories#280:T40023"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close arrows of forms. Role: test. Items: `033.arrow`, `033.source`, `033.target`, `033.to-module-arrows`, `033.kernel-lift`, `033.image-factorization`, `033.carrier-comparison`, `032.kernel-restriction`, `032.quotient-descent`. Agent: weaker. Proves: kernel, image and coimage of a map of forms over a field. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T041. Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/ArrowsBilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/033-arrows-bilin-module/.*acceptance-v0' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/033-arrows-bilin-module/acceptance-v0.cas` prints `pass tests/fixed/033-arrows-bilin-module/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

## Milestone v4.6b: Arrows of fixed-value bilinear forms; Sesquilinear and hermitian forms over rings with involution (1 of 2)
Deliverable: Arrows of fixed-value bilinear forms; Sesquilinear and hermitian forms over rings with involution (1 of 2), computed through the language; a statement that runs is `033.arrow`: Every f has the morphism (id_B,f): id_B → f
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 29: T40025
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40025 id = "T40025"
    order = 28
    prerequisites = ["T041", "dzackgarza/lean-cas-dsl-leaves#20:T40017", "dzackgarza/lean-cas-dsl-leaves#20:T40018", "dzackgarza/lean-cas-dsl-leaves#20:T40019"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Arrows of fixed-value bilinear forms; Sesquilinear and hermitian forms over rings with involution (1 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.6a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.6. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`033-arrows-bilin-module` and `sesquilinear-forms`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.7a: Sealed statements: Modules with alternating forms (1 of 2)
Deliverable: the sealed statements of `symplectic-modules`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/symplectic-modules/`; each file states one fact, and the refused and false sentences stand beside it; `symplectic-modules.symplectic-basis` says: [[0,2],[−2,0]]⊥[[0,3],[−3,0]] has type (1,6)
Acceptance: just test-push

### Unit 30: T40026
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40026 id = "T40026"
    order = 29
    prerequisites = ["dzackgarza/lean-categories#280:T40028", "T40025"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.7. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.7 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.7; Leaves milestone: lean-cas-dsl-leaves 096 v4.7."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 31: T40027
Paths: tests/fixed/symplectic-modules/**, tests/families/symplectic-modules.*, tests/generated/symplectic-modules.*/**, tests/checked/SymplecticModules.lean, tests/checked/SymplecticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40027 id = "T40027"
    order = 30
    prerequisites = ["dzackgarza/lean-categories#280:T40028", "T40026"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Modules with alternating forms (symplectic-modules), part 1 of 2. Role: test. Items: `symplectic-modules.form`, `symplectic-modules.to-bilinear`, `symplectic-modules.symplectic-basis`, `symplectic-modules.sp-group`, `symplectic-modules.pfaffian`, `symplectic-modules.symplectic-reduction`. Read the entries of these items in the category file [symplectic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/symplectic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/symplectic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/symplectic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SymplecticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SymplecticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.7; Leaves milestone: lean-cas-dsl-leaves 096 v4.7."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SymplecticModules.lean` exits 0; `python3 tests/checked/SymplecticModules.py` exits 0; `just test-commit` exits 0."

## Milestone v4.7b: Modules with alternating forms (1 of 2)
Deliverable: Modules with alternating forms (1 of 2), computed through the language; a statement that runs is `symplectic-modules.symplectic-basis`: [[0,2],[−2,0]]⊥[[0,3],[−3,0]] has type (1,6)
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 32: T40028
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40028 id = "T40028"
    order = 31
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40021"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Modules with alternating forms (1 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.7a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.7. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`symplectic-modules`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.7; Leaves milestone: lean-cas-dsl-leaves 096 v4.7."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.8a: Sealed statements: Quadratic modules with values in a module (1 of 2)
Deliverable: the sealed statements of `quadratic-modules`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/quadratic-modules/`; each file states one fact, and the refused and false sentences stand beside it; `quadratic-modules.quadratic-map` says: q(x,y) = xy on ℤ² has b_q(e_1,e_2) = 1
Acceptance: just test-push

### Unit 33: T40029
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40029 id = "T40029"
    order = 32
    prerequisites = ["dzackgarza/lean-categories#280:T40034", "T40028"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.8. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.8 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 34: T40030
Paths: tests/fixed/quadratic-modules/**, tests/families/quadratic-modules.*, tests/generated/quadratic-modules.*/**, tests/checked/QuadraticModules.lean, tests/checked/QuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40030 id = "T40030"
    order = 33
    prerequisites = ["dzackgarza/lean-categories#280:T40031", "T40029"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Quadratic modules with values in a module (quadratic-modules), part 1 of 5. Role: test. Items: `quadratic-modules.quadratic-map`, `quadratic-modules.forget`, `quadratic-modules.representing-module`, `quadratic-modules.polar`, `quadratic-modules.polar-carrier`, `quadratic-modules.diagonal`. Read the entries of these items in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticModules.lean` exits 0; `python3 tests/checked/QuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit 35: T40031
Paths: tests/fixed/quadratic-modules/**, tests/families/quadratic-modules.*, tests/generated/quadratic-modules.*/**, tests/checked/QuadraticModules.lean, tests/checked/QuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40031 id = "T40031"
    order = 34
    prerequisites = ["dzackgarza/lean-categories#280:T40032", "T40029"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Quadratic modules with values in a module (quadratic-modules), part 2 of 5. Role: test. Items: `quadratic-modules.polar-image`, `quadratic-modules.quadratic-refinement`, `quadratic-modules.unique-refinement`, `quadratic-modules.orthogonal-sum`, `quadratic-modules.base-change`, `quadratic-modules.change-value`. Read the entries of these items in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticModules.lean` exits 0; `python3 tests/checked/QuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit 36: T40032
Paths: tests/fixed/quadratic-modules/**, tests/families/quadratic-modules.*, tests/generated/quadratic-modules.*/**, tests/checked/QuadraticModules.lean, tests/checked/QuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40032 id = "T40032"
    order = 35
    prerequisites = ["dzackgarza/lean-categories#280:T40034", "T40029"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Quadratic modules with values in a module (quadratic-modules), part 3 of 5. Role: test. Items: `quadratic-modules.tensor`, `quadratic-modules.radical`, `quadratic-modules.regular`, `quadratic-modules.isotropic`, `quadratic-modules.hyperbolic`, `quadratic-modules.isometry-group`. Read the entries of these items in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticModules.lean` exits 0; `python3 tests/checked/QuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit 37: T40033
Paths: tests/fixed/quadratic-modules/**, tests/families/quadratic-modules.*, tests/generated/quadratic-modules.*/**, tests/checked/QuadraticModules.lean, tests/checked/QuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40033 id = "T40033"
    order = 36
    prerequisites = ["dzackgarza/lean-categories#280:T40034", "T40029"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Quadratic modules with values in a module (quadratic-modules), part 4 of 5. Role: test. Items: `quadratic-modules.clifford-algebra`. Read the entries of these items in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticModules.lean` exits 0; `python3 tests/checked/QuadraticModules.py` exits 0; `just test-commit` exits 0."

## Milestone v4.8b: Quadratic modules with values in a module (1 of 2)
Deliverable: Quadratic modules with values in a module (1 of 2), computed through the language; a statement that runs is `quadratic-modules.quadratic-map`: q(x,y) = xy on ℤ² has b_q(e_1,e_2) = 1
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 38: T40034
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40034 id = "T40034"
    order = 37
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40023", "dzackgarza/lean-cas-dsl-leaves#20:T40024", "dzackgarza/lean-cas-dsl-leaves#20:T40025", "dzackgarza/lean-cas-dsl-leaves#20:T40026", "dzackgarza/lean-cas-dsl-leaves#20:T40027"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Quadratic modules with values in a module (1 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.8a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.8. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`quadratic-modules`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.9a: Sealed statements: Nondegenerate quadratic spaces over fields (1 of 2); Quadratic modules with values in a module (2 of 2)
Deliverable: the sealed statements of `quadratic-spaces` and `quadratic-modules`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/quadratic-spaces/` and `tests/fixed/quadratic-modules/`; each file states one fact, and the refused and false sentences stand beside it; `quadratic-spaces.space` says: (ℚ²,diag(1,−1)) is a space
Acceptance: just test-push

### Unit 39: T40035
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40035 id = "T40035"
    order = 38
    prerequisites = ["dzackgarza/lean-categories#280:T40039", "dzackgarza/lean-categories#280:T40040", "T40034"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.9. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.9 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.9; Leaves milestone: lean-cas-dsl-leaves 096 v4.9."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 40: T40036
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40036 id = "T40036"
    order = 39
    prerequisites = ["dzackgarza/lean-categories#280:T40037", "T40035"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Nondegenerate quadratic spaces over fields (quadratic-spaces), part 1 of 6. Role: test. Items: `quadratic-spaces.space`, `quadratic-spaces.to-forms`, `quadratic-spaces.to-quadratic`, `quadratic-spaces.bilinear-quadratic`, `quadratic-spaces.diagonalize`, `quadratic-spaces.squareclass`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.9; Leaves milestone: lean-cas-dsl-leaves 096 v4.9."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

### Unit 41: T40037
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40037 id = "T40037"
    order = 40
    prerequisites = ["dzackgarza/lean-categories#280:T40038", "T40035"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Nondegenerate quadratic spaces over fields (quadratic-spaces), part 2 of 6. Role: test. Items: `quadratic-spaces.determinant`, `quadratic-spaces.hilbert-symbol`, `quadratic-spaces.hilbert-realization`, `quadratic-spaces.hasse-invariant`, `quadratic-spaces.clifford-invariant`, `quadratic-spaces.signature`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.9; Leaves milestone: lean-cas-dsl-leaves 096 v4.9."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

### Unit 42: T40038
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
- [ ] T40038 id = "T40038"
    order = 41
    prerequisites = ["dzackgarza/lean-categories#280:T40039", "T40035"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Nondegenerate quadratic spaces over fields (quadratic-spaces), part 3 of 6. Role: test. Items: `quadratic-spaces.definite`, `quadratic-spaces.arf-invariant`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.9; Leaves milestone: lean-cas-dsl-leaves 096 v4.9."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

### Unit 43: T40039
Paths: tests/fixed/quadratic-modules/**, tests/families/quadratic-modules.*, tests/generated/quadratic-modules.*/**, tests/checked/QuadraticModules.lean, tests/checked/QuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40039 id = "T40039"
    order = 42
    prerequisites = ["dzackgarza/lean-categories#280:T40040", "T40035"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Quadratic modules with values in a module (quadratic-modules), part 5 of 5. Role: test. Items: `quadratic-modules.pfister`. Read the entries of these items in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.9; Leaves milestone: lean-cas-dsl-leaves 096 v4.9."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticModules.lean` exits 0; `python3 tests/checked/QuadraticModules.py` exits 0; `just test-commit` exits 0."

## Milestone v4.9b: Nondegenerate quadratic spaces over fields (1 of 2); Quadratic modules with values in a module (2 of 2)
Deliverable: Nondegenerate quadratic spaces over fields (1 of 2); Quadratic modules with values in a module (2 of 2), computed through the language; a statement that runs is `quadratic-spaces.space`: (ℚ²,diag(1,−1)) is a space
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 44: T40040
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40040 id = "T40040"
    order = 43
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40029", "dzackgarza/lean-cas-dsl-leaves#20:T40030", "dzackgarza/lean-cas-dsl-leaves#20:T40031", "dzackgarza/lean-cas-dsl-leaves#20:T40032"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Nondegenerate quadratic spaces over fields (1 of 2); Quadratic modules with values in a module (2 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.9a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.9. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`quadratic-spaces` and `quadratic-modules`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.9; Leaves milestone: lean-cas-dsl-leaves 096 v4.9."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.10a: Sealed statements: Quadratic forms in chosen variables (1 of 2); Matrices over a ring R (6 of 6)
Deliverable: the sealed statements of `based-quadratic-modules` and `matrices-r`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/based-quadratic-modules/` and `tests/fixed/matrices-r/`; each file states one fact, and the refused and false sentences stand beside it; `based-quadratic-modules.coefficients` says: (1,1,1) in 2 variables is x²+xy+y²
Acceptance: just test-push

### Unit 45: T40041
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40041 id = "T40041"
    order = 44
    prerequisites = ["dzackgarza/lean-categories#280:T40044", "dzackgarza/lean-categories#280:T40046", "T40040"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.10. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.10 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.10; Leaves milestone: lean-cas-dsl-leaves 096 v4.10."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 46: T40042
Paths: tests/fixed/based-quadratic-modules/**, tests/families/based-quadratic-modules.*, tests/generated/based-quadratic-modules.*/**, tests/checked/BasedQuadraticModules.lean, tests/checked/BasedQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40042 id = "T40042"
    order = 45
    prerequisites = ["dzackgarza/lean-categories#280:T40042", "T40041"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Quadratic forms in chosen variables (based-quadratic-modules), part 1 of 3. Role: test. Items: `based-quadratic-modules.coefficients`, `based-quadratic-modules.forget-basis`, `based-quadratic-modules.to-polynomials`, `based-quadratic-modules.hessian`, `based-quadratic-modules.hessian-comparison`, `based-quadratic-modules.evaluate`. Read the entries of these items in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.10; Leaves milestone: lean-cas-dsl-leaves 096 v4.10."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedQuadraticModules.lean` exits 0; `python3 tests/checked/BasedQuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit 47: T40043
Paths: tests/fixed/based-quadratic-modules/**, tests/families/based-quadratic-modules.*, tests/generated/based-quadratic-modules.*/**, tests/checked/BasedQuadraticModules.lean, tests/checked/BasedQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40043 id = "T40043"
    order = 46
    prerequisites = ["dzackgarza/lean-categories#280:T40044", "T40041"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Quadratic forms in chosen variables (based-quadratic-modules), part 2 of 3. Role: test. Items: `based-quadratic-modules.substitute`, `based-quadratic-modules.content`, `based-quadratic-modules.discriminants`, `based-quadratic-modules.adjoint`, `based-quadratic-modules.represent-coprime`, `based-quadratic-modules.ternary-xi`. Read the entries of these items in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.10; Leaves milestone: lean-cas-dsl-leaves 096 v4.10."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedQuadraticModules.lean` exits 0; `python3 tests/checked/BasedQuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit 48: T40044
Paths: tests/fixed/matrices-r/**, tests/families/matrices-r.*, tests/generated/matrices-r.*/**, tests/checked/MatricesR.lean, tests/checked/MatricesR.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40044 id = "T40044"
    order = 47
    prerequisites = ["dzackgarza/lean-categories#280:T40046", "T40041"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Matrices over a ring R (matrices-r), part 18 of 20. Role: test. Items: `matrices-r.congruence-gram`, `matrices-r.symmetric-diagonalization`, `matrices-r.alternating-normal-form`, `matrices-r.pfaffian`, `matrices-r.positive-definite`, `matrices-r.cholesky`. Read the entries of these items in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/matrices-r/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/matrices-r/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/MatricesR.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/MatricesR.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.10; Leaves milestone: lean-cas-dsl-leaves 096 v4.10."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/MatricesR.lean` exits 0; `python3 tests/checked/MatricesR.py` exits 0; `just test-commit` exits 0."

### Unit 49: T40045
Paths: tests/fixed/matrices-r/**, tests/families/matrices-r.*, tests/generated/matrices-r.*/**, tests/checked/MatricesR.lean, tests/checked/MatricesR.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40045 id = "T40045"
    order = 48
    prerequisites = ["dzackgarza/lean-categories#280:T40046", "T40041"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Matrices over a ring R (matrices-r), part 19 of 20. Role: test. Items: `matrices-r.gram-schmidt`, `matrices-r.lll`, `matrices-r.qr`, `matrices-r.schur-decomposition`, `matrices-r.principal-square-root`, `matrices-r.polar-decomposition`. Read the entries of these items in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/matrices-r/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/matrices-r/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/MatricesR.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/MatricesR.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.10; Leaves milestone: lean-cas-dsl-leaves 096 v4.10."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/MatricesR.lean` exits 0; `python3 tests/checked/MatricesR.py` exits 0; `just test-commit` exits 0."

### Unit 50: T40046
Paths: tests/fixed/matrices-r/**, tests/families/matrices-r.*, tests/generated/matrices-r.*/**, tests/checked/MatricesR.lean, tests/checked/MatricesR.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40046 id = "T40046"
    order = 49
    prerequisites = ["dzackgarza/lean-categories#280:T40046", "T40041"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Matrices over a ring R (matrices-r), part 20 of 20. Role: test. Items: `matrices-r.hadamard-bound`. Read the entries of these items in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/matrices-r/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/matrices-r/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/MatricesR.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/MatricesR.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.10; Leaves milestone: lean-cas-dsl-leaves 096 v4.10."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/MatricesR.lean` exits 0; `python3 tests/checked/MatricesR.py` exits 0; `just test-commit` exits 0."

## Milestone v4.10b: Quadratic forms in chosen variables (1 of 2); Matrices over a ring R (6 of 6)
Deliverable: Quadratic forms in chosen variables (1 of 2); Matrices over a ring R (6 of 6), computed through the language; a statement that runs is `based-quadratic-modules.coefficients`: (1,1,1) in 2 variables is x²+xy+y²
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 51: T40047
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40047 id = "T40047"
    order = 50
    prerequisites = ["T40046", "dzackgarza/lean-cas-dsl-leaves#20:T40034", "dzackgarza/lean-cas-dsl-leaves#20:T40035", "dzackgarza/lean-cas-dsl-leaves#20:T40036"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Quadratic forms in chosen variables (1 of 2); Matrices over a ring R (6 of 6). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.10a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.10. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`based-quadratic-modules` and `matrices-r`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.10; Leaves milestone: lean-cas-dsl-leaves 096 v4.10."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.11a: Sealed statements: Sums of squares (1 of 2)
Deliverable: the sealed statements of `sums-of-squares`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/sums-of-squares/`; each file states one fact, and the refused and false sentences stand beside it; `sums-of-squares.decision` says: 7 is not a sum of three squares
Acceptance: just test-push

### Unit 52: T40048
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40048 id = "T40048"
    order = 51
    prerequisites = ["dzackgarza/lean-categories#280:T40047", "T40047"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.11. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.11 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.11; Leaves milestone: lean-cas-dsl-leaves 096 v4.11."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 53: T40049
Paths: tests/fixed/sums-of-squares/**, tests/families/sums-of-squares.*, tests/generated/sums-of-squares.*/**, tests/checked/SumsOfSquares.lean, tests/checked/SumsOfSquares.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
- [ ] T40049 id = "T40049"
    order = 52
    prerequisites = ["dzackgarza/lean-categories#280:T40047", "T40048"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Sums of squares (sums-of-squares), part 1 of 2. Role: test. Items: `sums-of-squares.decision`, `sums-of-squares.solution`. Read the entries of these items in the category file [sums-of-squares](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sums-of-squares.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/sums-of-squares/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/sums-of-squares/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SumsOfSquares.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SumsOfSquares.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.11; Leaves milestone: lean-cas-dsl-leaves 096 v4.11."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SumsOfSquares.lean` exits 0; `python3 tests/checked/SumsOfSquares.py` exits 0; `just test-commit` exits 0."

## Milestone v4.11b: Sums of squares (1 of 2)
Deliverable: Sums of squares (1 of 2), computed through the language; a statement that runs is `sums-of-squares.decision`: 7 is not a sum of three squares
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 54: T40050
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40050 id = "T40050"
    order = 53
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40038"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Sums of squares (1 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.11a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.11. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`sums-of-squares`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.11; Leaves milestone: lean-cas-dsl-leaves 096 v4.11."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.31a: Sealed statements: Subobjects of fixed-value bilinear forms; Convex polyhedra over ordered fields (1 of 2)
Deliverable: the sealed statements of `050-subobjects-bilin-module` and `convex-polyhedra`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/050-subobjects-bilin-module/` and `tests/fixed/convex-polyhedra/`; each file states one fact, and the refused and false sentences stand beside it; `050.subobject` says: ⟨4⟩ → ⟨1⟩, x ↦ 2x is a subobject
Acceptance: just test-push

### Unit 55: T40051
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40051 id = "T40051"
    order = 54
    prerequisites = ["dzackgarza/lean-categories#280:T40050", "dzackgarza/lean-categories#280:T40051", "T40050"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.31. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.31 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.31; Leaves milestone: lean-cas-dsl-leaves 096 v4.31."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 56: T40052
Paths: tests/fixed/050-subobjects-bilin-module/**, tests/families/050.*, tests/generated/050.*/**, tests/checked/SubobjectsBilinModule.lean, tests/checked/SubobjectsBilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40052 id = "T40052"
    order = 55
    prerequisites = ["dzackgarza/lean-categories#280:T40049", "T40051"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Subobjects of fixed-value bilinear forms (050-subobjects-bilin-module), part 1 of 2. Role: test. Items: `050.subobject`, `050.inclusion`, `050.domain`, `050.domain-comparison`, `050.to-module-subobjects`, `050.meet-join`. Read the entries of these items in the category file [050-subobjects-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/050-subobjects-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/050-subobjects-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/050-subobjects-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SubobjectsBilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SubobjectsBilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.31; Leaves milestone: lean-cas-dsl-leaves 096 v4.31."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SubobjectsBilinModule.lean` exits 0; `python3 tests/checked/SubobjectsBilinModule.py` exits 0; `just test-commit` exits 0."

### Unit 57: T40053
Paths: tests/fixed/050-subobjects-bilin-module/**, tests/families/050.*, tests/generated/050.*/**, tests/checked/SubobjectsBilinModule.lean, tests/checked/SubobjectsBilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T40053 id = "T40053"
    order = 56
    prerequisites = ["dzackgarza/lean-categories#280:T40050", "T40051"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Subobjects of fixed-value bilinear forms (050-subobjects-bilin-module), part 2 of 2. Role: test. Items: `050.inverse-image`, `050.orthogonal-lift`, `050.change-lifts`, `050.saturation`, `050.isotropic`. Read the entries of these items in the category file [050-subobjects-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/050-subobjects-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/050-subobjects-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/050-subobjects-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SubobjectsBilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SubobjectsBilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.31; Leaves milestone: lean-cas-dsl-leaves 096 v4.31."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SubobjectsBilinModule.lean` exits 0; `python3 tests/checked/SubobjectsBilinModule.py` exits 0; `just test-commit` exits 0."

### Unit 58: T40054
Paths: tests/fixed/convex-polyhedra/**, tests/families/convex-polyhedra.*, tests/generated/convex-polyhedra.*/**, tests/checked/ConvexPolyhedra.lean, tests/checked/ConvexPolyhedra.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40054 id = "T40054"
    order = 57
    prerequisites = ["dzackgarza/lean-categories#280:T40051", "T40051"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Convex polyhedra over ordered fields (convex-polyhedra), part 1 of 3. Role: test. Items: `convex-polyhedra.from-inequalities`. Read the entries of these items in the category file [convex-polyhedra](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/convex-polyhedra.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/convex-polyhedra/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/convex-polyhedra/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/ConvexPolyhedra.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/ConvexPolyhedra.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.31; Leaves milestone: lean-cas-dsl-leaves 096 v4.31."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/ConvexPolyhedra.lean` exits 0; `python3 tests/checked/ConvexPolyhedra.py` exits 0; `just test-commit` exits 0."

### Unit 59: T066
Paths: tests/fixed/050-subobjects-bilin-module/**, tests/checked/SubobjectsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
- [ ] T066 id = "T066"
    order = 58
    prerequisites = ["T248", "T041", "dzackgarza/lean-categories#280:T40050"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close subobjects of modules with a form. Role: test. Items: `050.subobject`, `050.domain`, `050.inclusion`, `050.domain-comparison`, `050.to-module-subobjects`, `050.meet-join`, `050.orthogonal-lift`, `050.isotropic`, `033.lift-mono`. Agent: weaker. Proves: every submodule has exactly one form that makes its inclusion isometric. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T066. Formal milestone: lean-categories 017 v4.31; Leaves milestone: lean-cas-dsl-leaves 096 v4.31."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/SubobjectsBilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/050-subobjects-bilin-module/.*acceptance-v0' tests/expected.tsv` prints `2`.\n- After the integration task of the milestone, `just run tests/fixed/050-subobjects-bilin-module/acceptance-v0.cas` prints `pass tests/fixed/050-subobjects-bilin-module/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

## Milestone v4.31b: Subobjects of fixed-value bilinear forms; Convex polyhedra over ordered fields (1 of 2)
Deliverable: Subobjects of fixed-value bilinear forms; Convex polyhedra over ordered fields (1 of 2), computed through the language; a statement that runs is `050.subobject`: ⟨4⟩ → ⟨1⟩, x ↦ 2x is a subobject
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 60: T40055
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40055 id = "T40055"
    order = 59
    prerequisites = ["T066", "dzackgarza/lean-cas-dsl-leaves#20:T40040", "dzackgarza/lean-cas-dsl-leaves#20:T40041", "dzackgarza/lean-cas-dsl-leaves#20:T40042"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Subobjects of fixed-value bilinear forms; Convex polyhedra over ordered fields (1 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.31a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.31. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`050-subobjects-bilin-module` and `convex-polyhedra`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.31; Leaves milestone: lean-cas-dsl-leaves 096 v4.31."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.32a: Sealed statements: Lattices in a quadratic space (1 of 2)
Deliverable: the sealed statements of `rational-lattices`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/rational-lattices/`; each file states one fact, and the refused and false sentences stand beside it; `rational-lattices.ambient` says: L and 2L have the same ambient
Acceptance: just test-push

### Unit 61: T40056
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40056 id = "T40056"
    order = 60
    prerequisites = ["dzackgarza/lean-categories#280:T40057", "T40055"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.32. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.32 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.32; Leaves milestone: lean-cas-dsl-leaves 096 v4.32."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 62: T40057
Paths: tests/fixed/rational-lattices/**, tests/families/rational-lattices.*, tests/generated/rational-lattices.*/**, tests/checked/RationalLattices.lean, tests/checked/RationalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40057 id = "T40057"
    order = 61
    prerequisites = ["dzackgarza/lean-categories#280:T40054", "T40056"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices in a quadratic space (rational-lattices), part 1 of 4. Role: test. Items: `rational-lattices.lattice`, `rational-lattices.ambient`, `rational-lattices.to-modules`, `rational-lattices.equal`, `rational-lattices.dual`, `rational-lattices.sum`. Read the entries of these items in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/rational-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/rational-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/RationalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/RationalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.32; Leaves milestone: lean-cas-dsl-leaves 096 v4.32."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/RationalLattices.lean` exits 0; `python3 tests/checked/RationalLattices.py` exits 0; `just test-commit` exits 0."

### Unit 63: T40058
Paths: tests/fixed/rational-lattices/**, tests/families/rational-lattices.*, tests/generated/rational-lattices.*/**, tests/checked/RationalLattices.lean, tests/checked/RationalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40058 id = "T40058"
    order = 62
    prerequisites = ["dzackgarza/lean-categories#280:T40055", "T40056"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices in a quadratic space (rational-lattices), part 2 of 4. Role: test. Items: `rational-lattices.relative-discriminant`, `rational-lattices.scale`, `rational-lattices.i-modular`, `rational-lattices.integral`, `rational-lattices.scale-space`, `rational-lattices.index`. Read the entries of these items in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/rational-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/rational-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/RationalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/RationalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.32; Leaves milestone: lean-cas-dsl-leaves 096 v4.32."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/RationalLattices.lean` exits 0; `python3 tests/checked/RationalLattices.py` exits 0; `just test-commit` exits 0."

### Unit 64: T40059
Paths: tests/fixed/rational-lattices/**, tests/families/rational-lattices.*, tests/generated/rational-lattices.*/**, tests/checked/RationalLattices.lean, tests/checked/RationalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40059 id = "T40059"
    order = 63
    prerequisites = ["dzackgarza/lean-categories#280:T40057", "T40056"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices in a quadratic space (rational-lattices), part 3 of 4. Role: test. Items: `rational-lattices.determinant-class`, `rational-lattices.localize`, `rational-lattices.dual-localization`, `rational-lattices.local-modification`, `rational-lattices.neighbours`, `rational-lattices.maximal`. Read the entries of these items in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/rational-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/rational-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/RationalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/RationalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.32; Leaves milestone: lean-cas-dsl-leaves 096 v4.32."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/RationalLattices.lean` exits 0; `python3 tests/checked/RationalLattices.py` exits 0; `just test-commit` exits 0."

## Milestone v4.32b: Lattices in a quadratic space (1 of 2)
Deliverable: Lattices in a quadratic space (1 of 2), computed through the language; a statement that runs is `rational-lattices.ambient`: L and 2L have the same ambient
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 65: T40060
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40060 id = "T40060"
    order = 64
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40044", "dzackgarza/lean-cas-dsl-leaves#20:T40045", "dzackgarza/lean-cas-dsl-leaves#20:T40046", "dzackgarza/lean-cas-dsl-leaves#20:T40047"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Lattices in a quadratic space (1 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.32a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.32. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`rational-lattices`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.32; Leaves milestone: lean-cas-dsl-leaves 096 v4.32."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.33a: Sealed statements: Torsion bilinear and quadratic modules (1 of 3)
Deliverable: the sealed statements of `finite-quadratic-modules`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/finite-quadratic-modules/`; each file states one fact, and the refused and false sentences stand beside it; `finite-quadratic-modules.quadratic` says: (ℤ/2, x²/2 mod 2) has b(1,1) = ½
Acceptance: just test-push

### Unit 66: T40061
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40061 id = "T40061"
    order = 65
    prerequisites = ["dzackgarza/lean-categories#280:T40061", "T40060"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.33. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.33 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.33; Leaves milestone: lean-cas-dsl-leaves 096 v4.33."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 67: T40062
Paths: tests/fixed/finite-quadratic-modules/**, tests/families/finite-quadratic-modules.*, tests/generated/finite-quadratic-modules.*/**, tests/checked/FiniteQuadraticModules.lean, tests/checked/FiniteQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40062 id = "T40062"
    order = 66
    prerequisites = ["dzackgarza/lean-categories#280:T40060", "T40061"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Torsion bilinear and quadratic modules (finite-quadratic-modules), part 1 of 4. Role: test. Items: `finite-quadratic-modules.bilinear`, `finite-quadratic-modules.quadratic`, `finite-quadratic-modules.bilinear-of-quadratic`, `finite-quadratic-modules.to-modules`, `finite-quadratic-modules.primary`, `finite-quadratic-modules.length`. Read the entries of these items in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/finite-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/finite-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/FiniteQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/FiniteQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.33; Leaves milestone: lean-cas-dsl-leaves 096 v4.33."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/FiniteQuadraticModules.lean` exits 0; `python3 tests/checked/FiniteQuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit 68: T40063
Paths: tests/fixed/finite-quadratic-modules/**, tests/families/finite-quadratic-modules.*, tests/generated/finite-quadratic-modules.*/**, tests/checked/FiniteQuadraticModules.lean, tests/checked/FiniteQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40063 id = "T40063"
    order = 67
    prerequisites = ["dzackgarza/lean-categories#280:T40061", "T40061"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Torsion bilinear and quadratic modules (finite-quadratic-modules), part 2 of 4. Role: test. Items: `finite-quadratic-modules.orthogonal-submodule`, `finite-quadratic-modules.isotropic-submodules`, `finite-quadratic-modules.orthogonal-group`, `finite-quadratic-modules.sum-and-twist`, `finite-quadratic-modules.gauss-sum`, `finite-quadratic-modules.weil-representation`. Read the entries of these items in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/finite-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/finite-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/FiniteQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/FiniteQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.33; Leaves milestone: lean-cas-dsl-leaves 096 v4.33."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/FiniteQuadraticModules.lean` exits 0; `python3 tests/checked/FiniteQuadraticModules.py` exits 0; `just test-commit` exits 0."

## Milestone v4.33b: Torsion bilinear and quadratic modules (1 of 3)
Deliverable: Torsion bilinear and quadratic modules (1 of 3), computed through the language; a statement that runs is `finite-quadratic-modules.quadratic`: (ℤ/2, x²/2 mod 2) has b(1,1) = ½
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 69: T40064
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40064 id = "T40064"
    order = 68
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40049", "dzackgarza/lean-cas-dsl-leaves#20:T40050", "dzackgarza/lean-cas-dsl-leaves#20:T40051"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Torsion bilinear and quadratic modules (1 of 3). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.33a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.33. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`finite-quadratic-modules`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.33; Leaves milestone: lean-cas-dsl-leaves 096 v4.33."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.34a: Sealed statements: Integral lattices over a domain (1 of 4)
Deliverable: the sealed statements of `034-integral-lattice`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/034-integral-lattice/`; each file states one fact, and the refused and false sentences stand beside it; `034.lattice` says: (ℤ, 2xy) is a lattice
Acceptance: just test-push

### Unit 70: T40065
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40065 id = "T40065"
    order = 69
    prerequisites = ["dzackgarza/lean-categories#280:T40066", "T40064"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.34. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.34 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.34; Leaves milestone: lean-cas-dsl-leaves 096 v4.34."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 71: T40066
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40066 id = "T40066"
    order = 70
    prerequisites = ["dzackgarza/lean-categories#280:T40063", "T40065"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 1 of 12. Role: test. Items: `034.lattice`, `034.forget-form`, `034.injective`, `034.rank`, `034.underlying-cardinality`, `034.rational-space`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.34; Leaves milestone: lean-cas-dsl-leaves 096 v4.34."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit 72: T40067
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40067 id = "T40067"
    order = 71
    prerequisites = ["dzackgarza/lean-categories#280:T40064", "T40065"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 2 of 12. Role: test. Items: `034.to-rational-lattices`, `034.rational-space-comparison`, `034.norm`, `034.even`, `034.to-even-quadratic`, `034.even-sublattice`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.34; Leaves milestone: lean-cas-dsl-leaves 096 v4.34."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit 73: T40068
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40068 id = "T40068"
    order = 72
    prerequisites = ["dzackgarza/lean-categories#280:T40066", "T40065"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 3 of 12. Role: test. Items: `034.metric-dual`, `034.dual-comparison`, `034.discriminant-group`, `034.discriminant-bilinear-form`, `034.discriminant-quadratic-form`, `034.discriminant-form-arrows`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.34; Leaves milestone: lean-cas-dsl-leaves 096 v4.34."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit 74: T40069
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
- [ ] T40069 id = "T40069"
    order = 73
    prerequisites = ["dzackgarza/lean-categories#280:T40066", "T40065"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 4 of 12. Role: test. Items: `034.determinant`, `034.unimodular`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.34; Leaves milestone: lean-cas-dsl-leaves 096 v4.34."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

## Milestone v4.34b: Integral lattices over a domain (1 of 4)
Deliverable: Integral lattices over a domain (1 of 4), computed through the language; a statement that runs is `034.lattice`: (ℤ, 2xy) is a lattice
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 75: T40070
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40070 id = "T40070"
    order = 74
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40053", "dzackgarza/lean-cas-dsl-leaves#20:T40054", "dzackgarza/lean-cas-dsl-leaves#20:T40055", "dzackgarza/lean-cas-dsl-leaves#20:T40056"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Integral lattices over a domain (1 of 4). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.34a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.34. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`034-integral-lattice`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.34; Leaves milestone: lean-cas-dsl-leaves 096 v4.34."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.35a: Sealed statements: Integral lattices over a domain (2 of 4)
Deliverable: the sealed statements of `034-integral-lattice`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/034-integral-lattice/`; each file states one fact, and the refused and false sentences stand beside it; `034.characteristic-vector` says: For ⟨1⟩^{⊥8}, w = (1,…,1), N(w) = 8 ≡ 8
Acceptance: just test-push

### Unit 76: T40071
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40071 id = "T40071"
    order = 75
    prerequisites = ["dzackgarza/lean-categories#280:T40071", "T40070"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.35. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.35 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.35; Leaves milestone: lean-cas-dsl-leaves 096 v4.35."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 77: T40072
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40072 id = "T40072"
    order = 76
    prerequisites = ["dzackgarza/lean-categories#280:T40068", "T40071"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 5 of 12. Role: test. Items: `034.characteristic-vector`, `034.elementary`, `034.level`, `034.orthogonal-sum`, `034.rank-one`, `034.hyperbolic-plane`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.35; Leaves milestone: lean-cas-dsl-leaves 096 v4.35."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit 78: T40073
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40073 id = "T40073"
    order = 77
    prerequisites = ["dzackgarza/lean-categories#280:T40069", "T40071"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 6 of 12. Role: test. Items: `034.odd-unimodular`, `034.primitive`, `034.orthogonal-complement` (name `OrthogonalComplement(B, N)`), `034.overlattice`, `034.primitive-glue`, `034.even-overlattice`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.35; Leaves milestone: lean-cas-dsl-leaves 096 v4.35."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit 79: T40074
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40074 id = "T40074"
    order = 78
    prerequisites = ["dzackgarza/lean-categories#280:T40071", "T40071"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 7 of 12. Role: test. Items: `034.glue`, `034.maximal-overlattice`, `034.divisibility`, `034.reflection`, `034.roots`, `034.orthogonal-group`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.35; Leaves milestone: lean-cas-dsl-leaves 096 v4.35."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit 80: T40075
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
- [ ] T40075 id = "T40075"
    order = 79
    prerequisites = ["dzackgarza/lean-categories#280:T40071", "T40071"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 8 of 12. Role: test. Items: `034.scaling`, `034.root-lattice`, `034.root-a-dual`, `034.even-unimodular`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.35; Leaves milestone: lean-cas-dsl-leaves 096 v4.35."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

## Milestone v4.35b: Integral lattices over a domain (2 of 4)
Deliverable: Integral lattices over a domain (2 of 4), computed through the language; a statement that runs is `034.characteristic-vector`: For ⟨1⟩^{⊥8}, w = (1,…,1), N(w) = 8 ≡ 8
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 81: T40076
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40076 id = "T40076"
    order = 80
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40058", "dzackgarza/lean-cas-dsl-leaves#20:T40059", "dzackgarza/lean-cas-dsl-leaves#20:T40060", "dzackgarza/lean-cas-dsl-leaves#20:T40061"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Integral lattices over a domain (2 of 4). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.35a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.35. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`034-integral-lattice`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.35; Leaves milestone: lean-cas-dsl-leaves 096 v4.35."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.36a: Sealed statements: Integral lattices over a domain (3 of 4); Lattices in a quadratic space (2 of 2); Nondegenerate quadratic spaces over fields (2 of 2)
Deliverable: the sealed statements of `034-integral-lattice`, `rational-lattices` and `quadratic-spaces`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/034-integral-lattice/`, `tests/fixed/rational-lattices/` and `tests/fixed/quadratic-spaces/`; each file states one fact, and the refused and false sentences stand beside it; `034.discriminant-representation` says: s_v ∈ Õ(L) for N(v) = ±2
Acceptance: just test-push

### Unit 82: T40077
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40077 id = "T40077"
    order = 81
    prerequisites = ["dzackgarza/lean-categories#280:T40073", "dzackgarza/lean-categories#280:T40074", "dzackgarza/lean-categories#280:T40077", "T40076"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.36. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.36 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 83: T40078
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40078 id = "T40078"
    order = 82
    prerequisites = ["dzackgarza/lean-categories#280:T40072", "T40077"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 9 of 12. Role: test. Items: `034.discriminant-representation`, `034.extend-isometry`, `034.signature`, `034.eichler-transvection`, `034.eichler-criterion`, `034.isotropic-reduction`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit 84: T40079
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
- [ ] T40079 id = "T40079"
    order = 83
    prerequisites = ["dzackgarza/lean-categories#280:T40073", "T40077"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 10 of 12. Role: test. Items: `034.base-change`, `034.tensor`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit 85: T40080
Paths: tests/fixed/rational-lattices/**, tests/families/rational-lattices.*, tests/generated/rational-lattices.*/**, tests/checked/RationalLattices.lean, tests/checked/RationalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40080 id = "T40080"
    order = 84
    prerequisites = ["dzackgarza/lean-categories#280:T40074", "T40077"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices in a quadratic space (rational-lattices), part 4 of 4. Role: test. Items: `rational-lattices.real-space-lattice`. Read the entries of these items in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/rational-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/rational-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/RationalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/RationalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/RationalLattices.lean` exits 0; `python3 tests/checked/RationalLattices.py` exits 0; `just test-commit` exits 0."

### Unit 86: T40081
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40081 id = "T40081"
    order = 85
    prerequisites = ["dzackgarza/lean-categories#280:T40076", "T40077"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Nondegenerate quadratic spaces over fields (quadratic-spaces), part 4 of 6. Role: test. Items: `quadratic-spaces.reflections`, `quadratic-spaces.witt-cancellation`, `quadratic-spaces.local-classification`, `quadratic-spaces.hasse-minkowski`, `quadratic-spaces.isotropic`, `quadratic-spaces.witt-decomposition`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

### Unit 87: T40082
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40082 id = "T40082"
    order = 86
    prerequisites = ["dzackgarza/lean-categories#280:T40077", "T40077"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Nondegenerate quadratic spaces over fields (quadratic-spaces), part 5 of 6. Role: test. Items: `quadratic-spaces.witt-ring`, `quadratic-spaces.parametrize-quadric`, `quadratic-spaces.from-invariants`, `quadratic-spaces.represents`, `quadratic-spaces.spinor-norm`, `quadratic-spaces.finite-field-count`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

### Unit 88: T40083
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40083 id = "T40083"
    order = 87
    prerequisites = ["dzackgarza/lean-categories#280:T40077", "T40077"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Nondegenerate quadratic spaces over fields (quadratic-spaces), part 6 of 6. Role: test. Items: `quadratic-spaces.quaternion`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

## Milestone v4.36b: Integral lattices over a domain (3 of 4); Lattices in a quadratic space (2 of 2); Nondegenerate quadratic spaces over fields (2 of 2)
Deliverable: Integral lattices over a domain (3 of 4); Lattices in a quadratic space (2 of 2); Nondegenerate quadratic spaces over fields (2 of 2), computed through the language; a statement that runs is `034.discriminant-representation`: s_v ∈ Õ(L) for N(v) = ±2
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 89: T40084
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40084 id = "T40084"
    order = 88
    prerequisites = ["T40079", "dzackgarza/lean-cas-dsl-leaves#20:T40063", "dzackgarza/lean-cas-dsl-leaves#20:T40064", "dzackgarza/lean-cas-dsl-leaves#20:T40065", "dzackgarza/lean-cas-dsl-leaves#20:T40066", "dzackgarza/lean-cas-dsl-leaves#20:T40067"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Integral lattices over a domain (3 of 4); Lattices in a quadratic space (2 of 2); Nondegenerate quadratic spaces over fields (2 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.36a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.36. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`034-integral-lattice`, `rational-lattices` and `quadratic-spaces`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.37a: Sealed statements: Lattices over complete discrete valuation rings and their adelic products; Torsion bilinear and quadratic modules (2 of 3)
Deliverable: the sealed statements of `local-lattices` and `finite-quadratic-modules`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/local-lattices/` and `tests/fixed/finite-quadratic-modules/`; each file states one fact, and the refused and false sentences stand beside it; `local-lattices.completion` says: A2⊗ℤ_5 is unimodular
Acceptance: just test-push

### Unit 90: T40085
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40085 id = "T40085"
    order = 89
    prerequisites = ["dzackgarza/lean-categories#280:T40081", "dzackgarza/lean-categories#280:T40083", "T40084"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.37. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.37 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.37; Leaves milestone: lean-cas-dsl-leaves 096 v4.37."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 91: T40086
Paths: tests/fixed/local-lattices/**, tests/families/local-lattices.*, tests/generated/local-lattices.*/**, tests/checked/LocalLattices.lean, tests/checked/LocalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40086 id = "T40086"
    order = 90
    prerequisites = ["dzackgarza/lean-categories#280:T40079", "T40085"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices over complete discrete valuation rings and their adelic products (local-lattices), part 1 of 3. Role: test. Items: `local-lattices.completion`, `local-lattices.to-rational`, `local-lattices.places`, `local-lattices.finite-adeles`, `local-lattices.ring-adeles`, `local-lattices.unimodular-odd`. Read the entries of these items in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/local-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/local-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LocalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LocalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.37; Leaves milestone: lean-cas-dsl-leaves 096 v4.37."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LocalLattices.lean` exits 0; `python3 tests/checked/LocalLattices.py` exits 0; `just test-commit` exits 0."

### Unit 92: T40087
Paths: tests/fixed/local-lattices/**, tests/families/local-lattices.*, tests/generated/local-lattices.*/**, tests/checked/LocalLattices.lean, tests/checked/LocalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40087 id = "T40087"
    order = 91
    prerequisites = ["dzackgarza/lean-categories#280:T40081", "T40085"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices over complete discrete valuation rings and their adelic products (local-lattices), part 2 of 3. Role: test. Items: `local-lattices.jordan`, `local-lattices.dyadic-normal-form`, `local-lattices.isometric`, `local-lattices.represents`, `local-lattices.congruence-count`, `local-lattices.density`. Read the entries of these items in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/local-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/local-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LocalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LocalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.37; Leaves milestone: lean-cas-dsl-leaves 096 v4.37."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LocalLattices.lean` exits 0; `python3 tests/checked/LocalLattices.py` exits 0; `just test-commit` exits 0."

### Unit 93: T40088
Paths: tests/fixed/local-lattices/**, tests/families/local-lattices.*, tests/generated/local-lattices.*/**, tests/checked/LocalLattices.lean, tests/checked/LocalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
- [ ] T40088 id = "T40088"
    order = 92
    prerequisites = ["dzackgarza/lean-categories#280:T40081", "T40085"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices over complete discrete valuation rings and their adelic products (local-lattices), part 3 of 3. Role: test. Items: `local-lattices.mass-factor`, `local-lattices.spinor-norm-group`. Read the entries of these items in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/local-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/local-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LocalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LocalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.37; Leaves milestone: lean-cas-dsl-leaves 096 v4.37."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LocalLattices.lean` exits 0; `python3 tests/checked/LocalLattices.py` exits 0; `just test-commit` exits 0."

### Unit 94: T40089
Paths: tests/fixed/finite-quadratic-modules/**, tests/families/finite-quadratic-modules.*, tests/generated/finite-quadratic-modules.*/**, tests/checked/FiniteQuadraticModules.lean, tests/checked/FiniteQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40089 id = "T40089"
    order = 93
    prerequisites = ["dzackgarza/lean-categories#280:T40083", "T40085"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Torsion bilinear and quadratic modules (finite-quadratic-modules), part 3 of 4. Role: test. Items: `finite-quadratic-modules.disc-comparison`, `finite-quadratic-modules.normal-form`, `finite-quadratic-modules.isometric`, `finite-quadratic-modules.milgram`, `finite-quadratic-modules.parity-delta`, `finite-quadratic-modules.witt-class`. Read the entries of these items in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/finite-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/finite-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/FiniteQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/FiniteQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.37; Leaves milestone: lean-cas-dsl-leaves 096 v4.37."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/FiniteQuadraticModules.lean` exits 0; `python3 tests/checked/FiniteQuadraticModules.py` exits 0; `just test-commit` exits 0."

## Milestone v4.37b: Lattices over complete discrete valuation rings and their adelic products; Torsion bilinear and quadratic modules (2 of 3)
Deliverable: Lattices over complete discrete valuation rings and their adelic products; Torsion bilinear and quadratic modules (2 of 3), computed through the language; a statement that runs is `local-lattices.completion`: A2⊗ℤ_5 is unimodular
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 95: T40090
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40090 id = "T40090"
    order = 94
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40069", "dzackgarza/lean-cas-dsl-leaves#20:T40070", "dzackgarza/lean-cas-dsl-leaves#20:T40071", "dzackgarza/lean-cas-dsl-leaves#20:T40072", "dzackgarza/lean-cas-dsl-leaves#20:T40073"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Lattices over complete discrete valuation rings and their adelic products; Torsion bilinear and quadratic modules (2 of 3). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.37a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.37. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`local-lattices` and `finite-quadratic-modules`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.37; Leaves milestone: lean-cas-dsl-leaves 096 v4.37."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.38a: Sealed statements: Genera and spinor genera of lattices (1 of 2); Torsion bilinear and quadratic modules (3 of 3)
Deliverable: the sealed statements of `lattice-genera` and `finite-quadratic-modules`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/lattice-genera/` and `tests/fixed/finite-quadratic-modules/`; each file states one fact, and the refused and false sentences stand beside it; `lattice-genera.same-genus` says: E8² and D16⁺ are in one genus
Acceptance: just test-push

### Unit 96: T40091
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40091 id = "T40091"
    order = 95
    prerequisites = ["dzackgarza/lean-categories#280:T40087", "dzackgarza/lean-categories#280:T40088", "T40090"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.38. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.38 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.38; Leaves milestone: lean-cas-dsl-leaves 096 v4.38."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 97: T40092
Paths: tests/fixed/lattice-genera/**, tests/families/lattice-genera.*, tests/generated/lattice-genera.*/**, tests/checked/LatticeGenera.lean, tests/checked/LatticeGenera.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40092 id = "T40092"
    order = 96
    prerequisites = ["dzackgarza/lean-categories#280:T40085", "T40091"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Genera and spinor genera of lattices (lattice-genera), part 1 of 4. Role: test. Items: `lattice-genera.same-genus`, `lattice-genera.symbols`, `lattice-genera.exists`, `lattice-genera.nikulin-exists`, `lattice-genera.nikulin-genus`, `lattice-genera.discriminant-form`. Read the entries of these items in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lattice-genera/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lattice-genera/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LatticeGenera.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LatticeGenera.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.38; Leaves milestone: lean-cas-dsl-leaves 096 v4.38."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LatticeGenera.lean` exits 0; `python3 tests/checked/LatticeGenera.py` exits 0; `just test-commit` exits 0."

### Unit 98: T40093
Paths: tests/fixed/lattice-genera/**, tests/families/lattice-genera.*, tests/generated/lattice-genera.*/**, tests/checked/LatticeGenera.lean, tests/checked/LatticeGenera.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40093 id = "T40093"
    order = 97
    prerequisites = ["dzackgarza/lean-categories#280:T40086", "T40091"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Genera and spinor genera of lattices (lattice-genera), part 2 of 4. Role: test. Items: `lattice-genera.discriminant-comparison`, `lattice-genera.adelic-description`, `lattice-genera.mass`, `lattice-genera.spinor-genus`, `lattice-genera.strong-approximation`, `lattice-genera.nikulin-unique`. Read the entries of these items in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lattice-genera/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lattice-genera/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LatticeGenera.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LatticeGenera.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.38; Leaves milestone: lean-cas-dsl-leaves 096 v4.38."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LatticeGenera.lean` exits 0; `python3 tests/checked/LatticeGenera.py` exits 0; `just test-commit` exits 0."

### Unit 99: T40094
Paths: tests/fixed/lattice-genera/**, tests/families/lattice-genera.*, tests/generated/lattice-genera.*/**, tests/checked/LatticeGenera.lean, tests/checked/LatticeGenera.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T40094 id = "T40094"
    order = 98
    prerequisites = ["dzackgarza/lean-categories#280:T40087", "T40091"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Genera and spinor genera of lattices (lattice-genera), part 3 of 4. Role: test. Items: `lattice-genera.split-hyperbolic`, `lattice-genera.infinite-orthogonal`, `lattice-genera.sum-of-genera`, `lattice-genera.representative`, `lattice-genera.embeds-in-genus`. Read the entries of these items in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lattice-genera/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lattice-genera/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LatticeGenera.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LatticeGenera.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.38; Leaves milestone: lean-cas-dsl-leaves 096 v4.38."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LatticeGenera.lean` exits 0; `python3 tests/checked/LatticeGenera.py` exits 0; `just test-commit` exits 0."

### Unit 100: T40095
Paths: tests/fixed/finite-quadratic-modules/**, tests/families/finite-quadratic-modules.*, tests/generated/finite-quadratic-modules.*/**, tests/checked/FiniteQuadraticModules.lean, tests/checked/FiniteQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40095 id = "T40095"
    order = 99
    prerequisites = ["dzackgarza/lean-categories#280:T40088", "T40091"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Torsion bilinear and quadratic modules (finite-quadratic-modules), part 4 of 4. Role: test. Items: `finite-quadratic-modules.realize`. Read the entries of these items in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/finite-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/finite-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/FiniteQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/FiniteQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.38; Leaves milestone: lean-cas-dsl-leaves 096 v4.38."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/FiniteQuadraticModules.lean` exits 0; `python3 tests/checked/FiniteQuadraticModules.py` exits 0; `just test-commit` exits 0."

## Milestone v4.38b: Genera and spinor genera of lattices (1 of 2); Torsion bilinear and quadratic modules (3 of 3)
Deliverable: Genera and spinor genera of lattices (1 of 2); Torsion bilinear and quadratic modules (3 of 3), computed through the language; a statement that runs is `lattice-genera.same-genus`: E8² and D16⁺ are in one genus
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 101: T40096
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40096 id = "T40096"
    order = 100
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40075", "dzackgarza/lean-cas-dsl-leaves#20:T40076", "dzackgarza/lean-cas-dsl-leaves#20:T40077", "dzackgarza/lean-cas-dsl-leaves#20:T40078", "dzackgarza/lean-cas-dsl-leaves#20:T40079"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Genera and spinor genera of lattices (1 of 2); Torsion bilinear and quadratic modules (3 of 3). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.38a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.38. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`lattice-genera` and `finite-quadratic-modules`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.38; Leaves milestone: lean-cas-dsl-leaves 096 v4.38."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.39a: Sealed statements: Integral lattices with a chosen ordered basis (1 of 2)
Deliverable: the sealed statements of `based-lattices`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/based-lattices/`; each file states one fact, and the refused and false sentences stand beside it; `based-lattices.gram` says: [[2,1],[1,2]] gives A2
Acceptance: just test-push

### Unit 102: T40097
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40097 id = "T40097"
    order = 101
    prerequisites = ["dzackgarza/lean-categories#280:T40093", "T40096"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.39. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.39 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.39; Leaves milestone: lean-cas-dsl-leaves 096 v4.39."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 103: T40098
Paths: tests/fixed/based-lattices/**, tests/families/based-lattices.*, tests/generated/based-lattices.*/**, tests/checked/BasedLattices.lean, tests/checked/BasedLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40098 id = "T40098"
    order = 102
    prerequisites = ["dzackgarza/lean-categories#280:T40090", "T40097"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices with a chosen ordered basis (based-lattices), part 1 of 4. Role: test. Items: `based-lattices.gram`, `based-lattices.forget-basis`, `based-lattices.to-based-module`, `based-lattices.carrier-comparison`, `based-lattices.to-gram-matrix`, `based-lattices.change-basis`. Read the entries of these items in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.39; Leaves milestone: lean-cas-dsl-leaves 096 v4.39."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedLattices.lean` exits 0; `python3 tests/checked/BasedLattices.py` exits 0; `just test-commit` exits 0."

### Unit 104: T40099
Paths: tests/fixed/based-lattices/**, tests/families/based-lattices.*, tests/generated/based-lattices.*/**, tests/checked/BasedLattices.lean, tests/checked/BasedLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40099 id = "T40099"
    order = 103
    prerequisites = ["dzackgarza/lean-categories#280:T40092", "T40097"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices with a chosen ordered basis (based-lattices), part 2 of 4. Role: test. Items: `based-lattices.dual-basis`, `based-lattices.elementary-divisors`, `based-lattices.gram-schmidt`, `based-lattices.cholesky`, `based-lattices.is-lll-reduced`, `based-lattices.lll`. Read the entries of these items in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.39; Leaves milestone: lean-cas-dsl-leaves 096 v4.39."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedLattices.lean` exits 0; `python3 tests/checked/BasedLattices.py` exits 0; `just test-commit` exits 0."

### Unit 105: T40100
Paths: tests/fixed/based-lattices/**, tests/families/based-lattices.*, tests/generated/based-lattices.*/**, tests/checked/BasedLattices.lean, tests/checked/BasedLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
- [ ] T40100 id = "T40100"
    order = 104
    prerequisites = ["dzackgarza/lean-categories#280:T40093", "T40097"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices with a chosen ordered basis (based-lattices), part 3 of 4. Role: test. Items: `based-lattices.indefinite-lll`, `based-lattices.size-reduced`, `based-lattices.nearest-plane`, `based-lattices.local-gram-swap`. Read the entries of these items in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.39; Leaves milestone: lean-cas-dsl-leaves 096 v4.39."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedLattices.lean` exits 0; `python3 tests/checked/BasedLattices.py` exits 0; `just test-commit` exits 0."

## Milestone v4.39b: Integral lattices with a chosen ordered basis (1 of 2)
Deliverable: Integral lattices with a chosen ordered basis (1 of 2), computed through the language; a statement that runs is `based-lattices.gram`: [[2,1],[1,2]] gives A2
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 106: T40101
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40101 id = "T40101"
    order = 105
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40081", "dzackgarza/lean-cas-dsl-leaves#20:T40082", "dzackgarza/lean-cas-dsl-leaves#20:T40083"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Integral lattices with a chosen ordered basis (1 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.39a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.39. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`based-lattices`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.39; Leaves milestone: lean-cas-dsl-leaves 096 v4.39."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.40a: Sealed statements: Positive definite lattices (1 of 2)
Deliverable: the sealed statements of `definite-lattices`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/definite-lattices/`; each file states one fact, and the refused and false sentences stand beside it; `definite-lattices.to-euclidean` says: A2 ↦ the hexagonal lattice with minimal length √2
Acceptance: just test-push

### Unit 107: T40102
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40102 id = "T40102"
    order = 106
    prerequisites = ["dzackgarza/lean-categories#280:T40098", "T40101"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.40. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.40 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.40; Leaves milestone: lean-cas-dsl-leaves 096 v4.40."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 108: T40103
Paths: tests/fixed/definite-lattices/**, tests/families/definite-lattices.*, tests/generated/definite-lattices.*/**, tests/checked/DefiniteLattices.lean, tests/checked/DefiniteLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40103 id = "T40103"
    order = 107
    prerequisites = ["dzackgarza/lean-categories#280:T40095", "T40102"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Positive definite lattices (definite-lattices), part 1 of 5. Role: test. Items: `definite-lattices.to-rational`, `definite-lattices.to-euclidean`, `definite-lattices.short-vectors`, `definite-lattices.minimum`, `definite-lattices.successive-minima`, `definite-lattices.hermite`. Read the entries of these items in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/definite-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/definite-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/DefiniteLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/DefiniteLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.40; Leaves milestone: lean-cas-dsl-leaves 096 v4.40."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/DefiniteLattices.lean` exits 0; `python3 tests/checked/DefiniteLattices.py` exits 0; `just test-commit` exits 0."

### Unit 109: T40104
Paths: tests/fixed/definite-lattices/**, tests/families/definite-lattices.*, tests/generated/definite-lattices.*/**, tests/checked/DefiniteLattices.lean, tests/checked/DefiniteLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40104 id = "T40104"
    order = 108
    prerequisites = ["dzackgarza/lean-categories#280:T40097", "T40102"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Positive definite lattices (definite-lattices), part 2 of 5. Role: test. Items: `definite-lattices.close-vectors`, `definite-lattices.voronoi-cell`, `definite-lattices.covering-radius`, `definite-lattices.theta-series`, `definite-lattices.theta-modular`, `definite-lattices.theta-harmonic`. Read the entries of these items in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/definite-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/definite-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/DefiniteLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/DefiniteLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.40; Leaves milestone: lean-cas-dsl-leaves 096 v4.40."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/DefiniteLattices.lean` exits 0; `python3 tests/checked/DefiniteLattices.py` exits 0; `just test-commit` exits 0."

### Unit 110: T40105
Paths: tests/fixed/definite-lattices/**, tests/families/definite-lattices.*, tests/generated/definite-lattices.*/**, tests/checked/DefiniteLattices.lean, tests/checked/DefiniteLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40105 id = "T40105"
    order = 109
    prerequisites = ["dzackgarza/lean-categories#280:T40098", "T40102"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Positive definite lattices (definite-lattices), part 3 of 5. Role: test. Items: `definite-lattices.theta-degree-g`, `definite-lattices.automorphism-group`, `definite-lattices.isometry`, `definite-lattices.root-type`, `definite-lattices.perfect-form`, `definite-lattices.sublattices`. Read the entries of these items in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/definite-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/definite-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/DefiniteLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/DefiniteLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.40; Leaves milestone: lean-cas-dsl-leaves 096 v4.40."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/DefiniteLattices.lean` exits 0; `python3 tests/checked/DefiniteLattices.py` exits 0; `just test-commit` exits 0."

### Unit 111: T40106
Paths: tests/fixed/definite-lattices/**, tests/families/definite-lattices.*, tests/generated/definite-lattices.*/**, tests/checked/DefiniteLattices.lean, tests/checked/DefiniteLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40106 id = "T40106"
    order = 110
    prerequisites = ["dzackgarza/lean-categories#280:T40098", "T40102"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Positive definite lattices (definite-lattices), part 4 of 5. Role: test. Items: `definite-lattices.niemeier`. Read the entries of these items in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/definite-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/definite-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/DefiniteLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/DefiniteLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.40; Leaves milestone: lean-cas-dsl-leaves 096 v4.40."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/DefiniteLattices.lean` exits 0; `python3 tests/checked/DefiniteLattices.py` exits 0; `just test-commit` exits 0."

## Milestone v4.40b: Positive definite lattices (1 of 2)
Deliverable: Positive definite lattices (1 of 2), computed through the language; a statement that runs is `definite-lattices.to-euclidean`: A2 ↦ the hexagonal lattice with minimal length √2
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 112: T40107
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40107 id = "T40107"
    order = 111
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40085", "dzackgarza/lean-cas-dsl-leaves#20:T40086", "dzackgarza/lean-cas-dsl-leaves#20:T40087", "dzackgarza/lean-cas-dsl-leaves#20:T40088"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Positive definite lattices (1 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.40a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.40. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`definite-lattices`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.40; Leaves milestone: lean-cas-dsl-leaves 096 v4.40."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.41a: Sealed statements: Integral lattices over a domain (4 of 4); Integral lattices with a chosen ordered basis (2 of 2); Genera and spinor genera of lattices (2 of 2); and 2 more categories
Deliverable: the sealed statements of `034-integral-lattice`, `based-lattices`, `lattice-genera`, `definite-lattices` and `based-quadratic-modules`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/034-integral-lattice/`, `tests/fixed/based-lattices/`, `tests/fixed/lattice-genera/`, `tests/fixed/definite-lattices/` and 1 more; each file states one fact, and the refused and false sentences stand beside it; `034.orthogonal-decomposition` says: A1⊥A1⊥A2 has 3 components
Acceptance: just test-push

### Unit 113: T40108
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40108 id = "T40108"
    order = 112
    prerequisites = ["dzackgarza/lean-categories#280:T40102", "dzackgarza/lean-categories#280:T40103", "dzackgarza/lean-categories#280:T40104", "dzackgarza/lean-categories#280:T40105", "T40107"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.41. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.41 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 114: T40109
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40109 id = "T40109"
    order = 113
    prerequisites = ["dzackgarza/lean-categories#280:T40100", "T40108"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 11 of 12. Role: test. Items: `034.orthogonal-decomposition`, `034.primitive-embedding-exists`, `034.discriminant-surjective`, `034.o-plus`, `034.isometric`, `034.represents`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit 115: T40110
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40110 id = "T40110"
    order = 114
    prerequisites = ["dzackgarza/lean-categories#280:T40100", "T40108"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices over a domain (034-integral-lattice), part 12 of 12. Role: test. Items: `034.homogeneous-space`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit 116: T40111
Paths: tests/fixed/based-lattices/**, tests/families/based-lattices.*, tests/generated/based-lattices.*/**, tests/checked/BasedLattices.lean, tests/checked/BasedLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
- [ ] T40111 id = "T40111"
    order = 115
    prerequisites = ["dzackgarza/lean-categories#280:T40102", "T40108"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral lattices with a chosen ordered basis (based-lattices), part 4 of 4. Role: test. Items: `based-lattices.congruent`, `based-lattices.hkz`, `based-lattices.minkowski`, `based-lattices.short-basis`. Read the entries of these items in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedLattices.lean` exits 0; `python3 tests/checked/BasedLattices.py` exits 0; `just test-commit` exits 0."

### Unit 117: T40112
Paths: tests/fixed/lattice-genera/**, tests/families/lattice-genera.*, tests/generated/lattice-genera.*/**, tests/checked/LatticeGenera.lean, tests/checked/LatticeGenera.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
- [ ] T40112 id = "T40112"
    order = 116
    prerequisites = ["dzackgarza/lean-categories#280:T40103", "T40108"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Genera and spinor genera of lattices (lattice-genera), part 4 of 4. Role: test. Items: `lattice-genera.finite-classes`, `lattice-genera.representatives`, `lattice-genera.neighbour-graph`, `lattice-genera.siegel-weil`. Read the entries of these items in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lattice-genera/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lattice-genera/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LatticeGenera.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LatticeGenera.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LatticeGenera.lean` exits 0; `python3 tests/checked/LatticeGenera.py` exits 0; `just test-commit` exits 0."

### Unit 118: T40113
Paths: tests/fixed/definite-lattices/**, tests/families/definite-lattices.*, tests/generated/definite-lattices.*/**, tests/checked/DefiniteLattices.lean, tests/checked/DefiniteLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40113 id = "T40113"
    order = 117
    prerequisites = ["dzackgarza/lean-categories#280:T40104", "T40108"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Positive definite lattices (definite-lattices), part 5 of 5. Role: test. Items: `definite-lattices.ade-classification`. Read the entries of these items in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/definite-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/definite-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/DefiniteLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/DefiniteLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/DefiniteLattices.lean` exits 0; `python3 tests/checked/DefiniteLattices.py` exits 0; `just test-commit` exits 0."

### Unit 119: T40114
Paths: tests/fixed/based-quadratic-modules/**, tests/families/based-quadratic-modules.*, tests/generated/based-quadratic-modules.*/**, tests/checked/BasedQuadraticModules.lean, tests/checked/BasedQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
- [ ] T40114 id = "T40114"
    order = 118
    prerequisites = ["dzackgarza/lean-categories#280:T40105", "T40108"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Quadratic forms in chosen variables (based-quadratic-modules), part 3 of 3. Role: test. Items: `based-quadratic-modules.level`, `based-quadratic-modules.equivalent`, `based-quadratic-modules.reduce-ternary`, `based-quadratic-modules.complementary-subform`. Read the entries of these items in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedQuadraticModules.lean` exits 0; `python3 tests/checked/BasedQuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit 120: T042
Paths: tests/fixed/034-integral-lattice/**, tests/checked/IntegralLattice.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T042 id = "T042"
    order = 119
    prerequisites = ["T248", "T041", "dzackgarza/lean-categories#280:T40100"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close integral lattices. Role: test. Items: `034.lattice`, `034.forget-form`, `034.rank`, `034.underlying-cardinality`, `034.norm`, `034.even`, `034.determinant`, `034.unimodular`, `034.root-lattice`, `034.even-unimodular`, `034.scaling`, `034.orthogonal-sum`. Agent: weaker. Proves: rank, determinant and parity of the root lattices. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T042. Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/IntegralLattice.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/034-integral-lattice/.*acceptance-v0' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/034-integral-lattice/acceptance-v0.cas` prints `pass tests/fixed/034-integral-lattice/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

## Milestone v4.41b: Integral lattices over a domain (4 of 4); Integral lattices with a chosen ordered basis (2 of 2); Genera and spinor genera of lattices (2 of 2); and 2 more categories
Deliverable: Integral lattices over a domain (4 of 4); Integral lattices with a chosen ordered basis (2 of 2); Genera and spinor genera of lattices (2 of 2); and 2 more categories, computed through the language; a statement that runs is `034.orthogonal-decomposition`: A1⊥A1⊥A2 has 3 components
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 121: T40115
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40115 id = "T40115"
    order = 120
    prerequisites = ["T042", "dzackgarza/lean-cas-dsl-leaves#20:T40090", "dzackgarza/lean-cas-dsl-leaves#20:T40091", "dzackgarza/lean-cas-dsl-leaves#20:T40092", "dzackgarza/lean-cas-dsl-leaves#20:T40093", "dzackgarza/lean-cas-dsl-leaves#20:T40094", "dzackgarza/lean-cas-dsl-leaves#20:T40095"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Integral lattices over a domain (4 of 4); Integral lattices with a chosen ordered basis (2 of 2); Genera and spinor genera of lattices (2 of 2); and 2 more categories. Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.41a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.41. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`034-integral-lattice`, `based-lattices`, `lattice-genera`, `definite-lattices` and `based-quadratic-modules`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.42a: Sealed statements: Integral binary quadratic forms; Continued fractions (2 of 2); Real and complex numbers given by approximation procedures (2 of 2)
Deliverable: the sealed statements of `binary-quadratic-forms`, `continued-fractions` and `effective-reals`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/binary-quadratic-forms/`, `tests/fixed/continued-fractions/` and `tests/fixed/effective-reals/`; each file states one fact, and the refused and false sentences stand beside it; `binary-quadratic-forms.fundamental-discriminant` says: −4, 5, 8, −23 are fundamental
Acceptance: just test-push

### Unit 122: T40116
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40116 id = "T40116"
    order = 121
    prerequisites = ["dzackgarza/lean-categories#280:T40109", "dzackgarza/lean-categories#280:T40110", "dzackgarza/lean-categories#280:T40111", "T40115"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.42. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.42 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.42; Leaves milestone: lean-cas-dsl-leaves 096 v4.42."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 123: T40117
Paths: tests/fixed/binary-quadratic-forms/**, tests/families/binary-quadratic-forms.*, tests/generated/binary-quadratic-forms.*/**, tests/checked/BinaryQuadraticForms.lean, tests/checked/BinaryQuadraticForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40117 id = "T40117"
    order = 122
    prerequisites = ["dzackgarza/lean-categories#280:T40107", "T40116"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral binary quadratic forms (binary-quadratic-forms), part 1 of 3. Role: test. Items: `binary-quadratic-forms.form`, `binary-quadratic-forms.to-quadratic`, `binary-quadratic-forms.fundamental-discriminant`, `binary-quadratic-forms.reduced`, `binary-quadratic-forms.reduce`, `binary-quadratic-forms.equivalent`. Read the entries of these items in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/binary-quadratic-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/binary-quadratic-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BinaryQuadraticForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BinaryQuadraticForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.42; Leaves milestone: lean-cas-dsl-leaves 096 v4.42."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BinaryQuadraticForms.lean` exits 0; `python3 tests/checked/BinaryQuadraticForms.py` exits 0; `just test-commit` exits 0."

### Unit 124: T40118
Paths: tests/fixed/binary-quadratic-forms/**, tests/families/binary-quadratic-forms.*, tests/generated/binary-quadratic-forms.*/**, tests/checked/BinaryQuadraticForms.lean, tests/checked/BinaryQuadraticForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40118 id = "T40118"
    order = 123
    prerequisites = ["dzackgarza/lean-categories#280:T40109", "T40116"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral binary quadratic forms (binary-quadratic-forms), part 2 of 3. Role: test. Items: `binary-quadratic-forms.automorphs`, `binary-quadratic-forms.to-ideals`, `binary-quadratic-forms.composition`, `binary-quadratic-forms.class-number`, `binary-quadratic-forms.genera`, `binary-quadratic-forms.solve`. Read the entries of these items in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/binary-quadratic-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/binary-quadratic-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BinaryQuadraticForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BinaryQuadraticForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.42; Leaves milestone: lean-cas-dsl-leaves 096 v4.42."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BinaryQuadraticForms.lean` exits 0; `python3 tests/checked/BinaryQuadraticForms.py` exits 0; `just test-commit` exits 0."

### Unit 125: T40119
Paths: tests/fixed/binary-quadratic-forms/**, tests/families/binary-quadratic-forms.*, tests/generated/binary-quadratic-forms.*/**, tests/checked/BinaryQuadraticForms.lean, tests/checked/BinaryQuadraticForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40119 id = "T40119"
    order = 124
    prerequisites = ["dzackgarza/lean-categories#280:T40109", "T40116"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Integral binary quadratic forms (binary-quadratic-forms), part 3 of 3. Role: test. Items: `binary-quadratic-forms.cm-point`. Read the entries of these items in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/binary-quadratic-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/binary-quadratic-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BinaryQuadraticForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BinaryQuadraticForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.42; Leaves milestone: lean-cas-dsl-leaves 096 v4.42."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BinaryQuadraticForms.lean` exits 0; `python3 tests/checked/BinaryQuadraticForms.py` exits 0; `just test-commit` exits 0."

### Unit 126: T40120
Paths: tests/fixed/continued-fractions/**, tests/families/continued-fractions.*, tests/generated/continued-fractions.*/**, tests/checked/ContinuedFractions.lean, tests/checked/ContinuedFractions.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40120 id = "T40120"
    order = 125
    prerequisites = ["dzackgarza/lean-categories#280:T40110", "T40116"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Continued fractions (continued-fractions), part 2 of 2. Role: test. Items: `continued-fractions.pell`. Read the entries of these items in the category file [continued-fractions](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/continued-fractions.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/continued-fractions/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/continued-fractions/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/ContinuedFractions.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/ContinuedFractions.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.42; Leaves milestone: lean-cas-dsl-leaves 096 v4.42."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/ContinuedFractions.lean` exits 0; `python3 tests/checked/ContinuedFractions.py` exits 0; `just test-commit` exits 0."

### Unit 127: T40121
Paths: tests/fixed/effective-reals/**, tests/families/effective-reals.*, tests/generated/effective-reals.*/**, tests/checked/EffectiveReals.lean, tests/checked/EffectiveReals.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40121 id = "T40121"
    order = 126
    prerequisites = ["dzackgarza/lean-categories#280:T40111", "T40116"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Real and complex numbers given by approximation procedures (effective-reals), part 3 of 3. Role: test. Items: `effective-reals.integer-relation`. Read the entries of these items in the category file [effective-reals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/effective-reals.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/effective-reals/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/effective-reals/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/EffectiveReals.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/EffectiveReals.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.42; Leaves milestone: lean-cas-dsl-leaves 096 v4.42."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/EffectiveReals.lean` exits 0; `python3 tests/checked/EffectiveReals.py` exits 0; `just test-commit` exits 0."

## Milestone v4.42b: Integral binary quadratic forms; Continued fractions (2 of 2); Real and complex numbers given by approximation procedures (2 of 2)
Deliverable: Integral binary quadratic forms; Continued fractions (2 of 2); Real and complex numbers given by approximation procedures (2 of 2), computed through the language; a statement that runs is `binary-quadratic-forms.fundamental-discriminant`: −4, 5, 8, −23 are fundamental
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 128: T40122
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40122 id = "T40122"
    order = 127
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40097", "dzackgarza/lean-cas-dsl-leaves#20:T40098", "dzackgarza/lean-cas-dsl-leaves#20:T40099", "dzackgarza/lean-cas-dsl-leaves#20:T40100", "dzackgarza/lean-cas-dsl-leaves#20:T40101"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Integral binary quadratic forms; Continued fractions (2 of 2); Real and complex numbers given by approximation procedures (2 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.42a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.42. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`binary-quadratic-forms`, `continued-fractions` and `effective-reals`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.42; Leaves milestone: lean-cas-dsl-leaves 096 v4.42."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.43a: Sealed statements: Lattices with a group action
Deliverable: the sealed statements of `equivariant-lattices`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/equivariant-lattices/`; each file states one fact, and the refused and false sentences stand beside it; `equivariant-lattices.action` says: (U, swap) with G = C_2
Acceptance: just test-push

### Unit 129: T40123
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40123 id = "T40123"
    order = 128
    prerequisites = ["dzackgarza/lean-categories#280:T40115", "T40122"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.43. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.43 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.43; Leaves milestone: lean-cas-dsl-leaves 096 v4.43."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 130: T40124
Paths: tests/fixed/equivariant-lattices/**, tests/families/equivariant-lattices.*, tests/generated/equivariant-lattices.*/**, tests/checked/EquivariantLattices.lean, tests/checked/EquivariantLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40124 id = "T40124"
    order = 129
    prerequisites = ["dzackgarza/lean-categories#280:T40113", "T40123"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices with a group action (equivariant-lattices), part 1 of 2. Role: test. Items: `equivariant-lattices.action`, `equivariant-lattices.forget-action`, `equivariant-lattices.forget-form`, `equivariant-lattices.module-comparison`, `equivariant-lattices.invariant`, `equivariant-lattices.discriminant-action`. Read the entries of these items in the category file [equivariant-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/equivariant-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/equivariant-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/equivariant-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/EquivariantLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/EquivariantLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.43; Leaves milestone: lean-cas-dsl-leaves 096 v4.43."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/EquivariantLattices.lean` exits 0; `python3 tests/checked/EquivariantLattices.py` exits 0; `just test-commit` exits 0."

### Unit 131: T40125
Paths: tests/fixed/equivariant-lattices/**, tests/families/equivariant-lattices.*, tests/generated/equivariant-lattices.*/**, tests/checked/EquivariantLattices.lean, tests/checked/EquivariantLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40125 id = "T40125"
    order = 130
    prerequisites = ["dzackgarza/lean-categories#280:T40115", "T40123"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices with a group action (equivariant-lattices), part 2 of 2. Role: test. Items: `equivariant-lattices.centralizer`, `equivariant-lattices.involutions`, `equivariant-lattices.isotypic`, `equivariant-lattices.invariant-forms`, `equivariant-lattices.hermitian-transfer`, `equivariant-lattices.classify-finite-order`. Read the entries of these items in the category file [equivariant-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/equivariant-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/equivariant-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/equivariant-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/EquivariantLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/EquivariantLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.43; Leaves milestone: lean-cas-dsl-leaves 096 v4.43."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/EquivariantLattices.lean` exits 0; `python3 tests/checked/EquivariantLattices.py` exits 0; `just test-commit` exits 0."

## Milestone v4.43b: Lattices with a group action
Deliverable: Lattices with a group action, computed through the language; a statement that runs is `equivariant-lattices.action`: (U, swap) with G = C_2
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 132: T40126
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40126 id = "T40126"
    order = 131
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40103", "dzackgarza/lean-cas-dsl-leaves#20:T40104"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Lattices with a group action. Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.43a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.43. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`equivariant-lattices`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.43; Leaves milestone: lean-cas-dsl-leaves 096 v4.43."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.44a: Sealed statements: Hyperbolic spaces (1 of 2); Rational polyhedral cones in lattices (2 of 3)
Deliverable: the sealed statements of `hyperbolic-spaces` and `rational-cones`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/hyperbolic-spaces/` and `tests/fixed/rational-cones/`; each file states one fact, and the refused and false sentences stand beside it; `hyperbolic-spaces.hyperboloid` says: n = 1: x = (sinh s,cosh s), d = |s−s'|
Acceptance: just test-push

### Unit 133: T40127
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40127 id = "T40127"
    order = 132
    prerequisites = ["dzackgarza/lean-categories#280:T40119", "dzackgarza/lean-categories#280:T40120", "T40126"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.44. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.44 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.44; Leaves milestone: lean-cas-dsl-leaves 096 v4.44."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 134: T40128
Paths: tests/fixed/hyperbolic-spaces/**, tests/families/hyperbolic-spaces.*, tests/generated/hyperbolic-spaces.*/**, tests/checked/HyperbolicSpaces.lean, tests/checked/HyperbolicSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40128 id = "T40128"
    order = 133
    prerequisites = ["dzackgarza/lean-categories#280:T40117", "T40127"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Hyperbolic spaces (hyperbolic-spaces), part 1 of 4. Role: test. Items: `hyperbolic-spaces.hyperboloid`, `hyperbolic-spaces.models`, `hyperbolic-spaces.distance`, `hyperbolic-spaces.boundary`, `hyperbolic-spaces.geodesic`, `hyperbolic-spaces.geodesic-pairs`. Read the entries of these items in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/hyperbolic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/hyperbolic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/HyperbolicSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/HyperbolicSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.44; Leaves milestone: lean-cas-dsl-leaves 096 v4.44."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/HyperbolicSpaces.lean` exits 0; `python3 tests/checked/HyperbolicSpaces.py` exits 0; `just test-commit` exits 0."

### Unit 135: T40129
Paths: tests/fixed/hyperbolic-spaces/**, tests/families/hyperbolic-spaces.*, tests/generated/hyperbolic-spaces.*/**, tests/checked/HyperbolicSpaces.lean, tests/checked/HyperbolicSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40129 id = "T40129"
    order = 134
    prerequisites = ["dzackgarza/lean-categories#280:T40119", "T40127"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Hyperbolic spaces (hyperbolic-spaces), part 2 of 4. Role: test. Items: `hyperbolic-spaces.isometry-group`, `hyperbolic-spaces.classification`, `hyperbolic-spaces.translation-length`, `hyperbolic-spaces.isometry-from-data`, `hyperbolic-spaces.reflection`, `hyperbolic-spaces.horospheres`. Read the entries of these items in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/hyperbolic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/hyperbolic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/HyperbolicSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/HyperbolicSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.44; Leaves milestone: lean-cas-dsl-leaves 096 v4.44."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/HyperbolicSpaces.lean` exits 0; `python3 tests/checked/HyperbolicSpaces.py` exits 0; `just test-commit` exits 0."

### Unit 136: T40130
Paths: tests/fixed/hyperbolic-spaces/**, tests/families/hyperbolic-spaces.*, tests/generated/hyperbolic-spaces.*/**, tests/checked/HyperbolicSpaces.lean, tests/checked/HyperbolicSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
- [ ] T40130 id = "T40130"
    order = 135
    prerequisites = ["dzackgarza/lean-categories#280:T40119", "T40127"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Hyperbolic spaces (hyperbolic-spaces), part 3 of 4. Role: test. Items: `hyperbolic-spaces.polyhedra`, `hyperbolic-spaces.discrete-group`. Read the entries of these items in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/hyperbolic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/hyperbolic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/HyperbolicSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/HyperbolicSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.44; Leaves milestone: lean-cas-dsl-leaves 096 v4.44."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/HyperbolicSpaces.lean` exits 0; `python3 tests/checked/HyperbolicSpaces.py` exits 0; `just test-commit` exits 0."

### Unit 137: T40131
Paths: tests/fixed/rational-cones/**, tests/families/rational-cones.*, tests/generated/rational-cones.*/**, tests/checked/RationalCones.lean, tests/checked/RationalCones.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
- [ ] T40131 id = "T40131"
    order = 136
    prerequisites = ["dzackgarza/lean-categories#280:T40120", "T40127"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Rational polyhedral cones in lattices (rational-cones), part 2 of 3. Role: test. Items: `rational-cones.face-lattice`, `rational-cones.extreme-rays`. Read the entries of these items in the category file [rational-cones](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-cones.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/rational-cones/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/rational-cones/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/RationalCones.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/RationalCones.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.44; Leaves milestone: lean-cas-dsl-leaves 096 v4.44."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/RationalCones.lean` exits 0; `python3 tests/checked/RationalCones.py` exits 0; `just test-commit` exits 0."

## Milestone v4.44b: Hyperbolic spaces (1 of 2); Rational polyhedral cones in lattices (2 of 3)
Deliverable: Hyperbolic spaces (1 of 2); Rational polyhedral cones in lattices (2 of 3), computed through the language; a statement that runs is `hyperbolic-spaces.hyperboloid`: n = 1: x = (sinh s,cosh s), d = |s−s'|
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 138: T40132
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40132 id = "T40132"
    order = 137
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40106", "dzackgarza/lean-cas-dsl-leaves#20:T40107", "dzackgarza/lean-cas-dsl-leaves#20:T40108", "dzackgarza/lean-cas-dsl-leaves#20:T40109", "dzackgarza/lean-cas-dsl-leaves#20:T40110"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Hyperbolic spaces (1 of 2); Rational polyhedral cones in lattices (2 of 3). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.44a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.44. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`hyperbolic-spaces` and `rational-cones`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.44; Leaves milestone: lean-cas-dsl-leaves 096 v4.44."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.45a: Sealed statements: Lattices of signature and reflective geometry (1 of 2); Sesquilinear and hermitian forms over rings with involution (2 of 2)
Deliverable: the sealed statements of `lorentzian-lattices` and `sesquilinear-forms`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/lorentzian-lattices/` and `tests/fixed/sesquilinear-forms/`; each file states one fact, and the refused and false sentences stand beside it; `lorentzian-lattices.light-cone` says: In U: x y > 0 has components x,y>0 and x,y<0
Acceptance: just test-push

### Unit 139: T40133
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40133 id = "T40133"
    order = 138
    prerequisites = ["dzackgarza/lean-categories#280:T40125", "dzackgarza/lean-categories#280:T40126", "T40132"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.45. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.45 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 140: T40134
Paths: tests/fixed/lorentzian-lattices/**, tests/families/lorentzian-lattices.*, tests/generated/lorentzian-lattices.*/**, tests/checked/LorentzianLattices.lean, tests/checked/LorentzianLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40134 id = "T40134"
    order = 139
    prerequisites = ["dzackgarza/lean-categories#280:T40122", "T40133"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices of signature and reflective geometry (lorentzian-lattices), part 1 of 4. Role: test. Items: `lorentzian-lattices.light-cone`, `lorentzian-lattices.forget-cone`, `lorentzian-lattices.o-plus`, `lorentzian-lattices.hyperbolic-space`, `lorentzian-lattices.walls`, `lorentzian-lattices.weyl-group`. Read the entries of these items in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lorentzian-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lorentzian-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LorentzianLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LorentzianLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LorentzianLattices.lean` exits 0; `python3 tests/checked/LorentzianLattices.py` exits 0; `just test-commit` exits 0."

### Unit 141: T40135
Paths: tests/fixed/lorentzian-lattices/**, tests/families/lorentzian-lattices.*, tests/generated/lorentzian-lattices.*/**, tests/checked/LorentzianLattices.lean, tests/checked/LorentzianLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
- [ ] T40135 id = "T40135"
    order = 140
    prerequisites = ["dzackgarza/lean-categories#280:T40123", "T40133"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices of signature and reflective geometry (lorentzian-lattices), part 2 of 4. Role: test. Items: `lorentzian-lattices.chamber`, `lorentzian-lattices.coxeter-diagram`, `lorentzian-lattices.finite-volume`, `lorentzian-lattices.vinberg`, `lorentzian-lattices.subdiagrams`, `lorentzian-lattices.reflective`. Read the entries of these items in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lorentzian-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lorentzian-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LorentzianLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LorentzianLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LorentzianLattices.lean` exits 0; `python3 tests/checked/LorentzianLattices.py` exits 0; `just test-commit` exits 0."

### Unit 142: T40136
Paths: tests/fixed/lorentzian-lattices/**, tests/families/lorentzian-lattices.*, tests/generated/lorentzian-lattices.*/**, tests/checked/LorentzianLattices.lean, tests/checked/LorentzianLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T40136 id = "T40136"
    order = 141
    prerequisites = ["dzackgarza/lean-categories#280:T40125", "T40133"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Lattices of signature and reflective geometry (lorentzian-lattices), part 3 of 4. Role: test. Items: `lorentzian-lattices.cusps`, `lorentzian-lattices.weyl-vector`, `lorentzian-lattices.folding`, `lorentzian-lattices.gram-example`, `lorentzian-lattices.isotropic-exists`. Read the entries of these items in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lorentzian-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lorentzian-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LorentzianLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LorentzianLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LorentzianLattices.lean` exits 0; `python3 tests/checked/LorentzianLattices.py` exits 0; `just test-commit` exits 0."

### Unit 143: T40137
Paths: tests/fixed/sesquilinear-forms/**, tests/families/sesquilinear-forms.*, tests/generated/sesquilinear-forms.*/**, tests/checked/SesquilinearForms.lean, tests/checked/SesquilinearForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
- [ ] T40137 id = "T40137"
    order = 142
    prerequisites = ["dzackgarza/lean-categories#280:T40126", "T40133"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Sesquilinear and hermitian forms over rings with involution (sesquilinear-forms), part 3 of 3. Role: test. Items: `sesquilinear-forms.hermitian-lattice`, `sesquilinear-forms.hermitian-genus`. Read the entries of these items in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/sesquilinear-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/sesquilinear-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SesquilinearForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SesquilinearForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SesquilinearForms.lean` exits 0; `python3 tests/checked/SesquilinearForms.py` exits 0; `just test-commit` exits 0."

## Milestone v4.45b: Lattices of signature and reflective geometry (1 of 2); Sesquilinear and hermitian forms over rings with involution (2 of 2)
Deliverable: Lattices of signature and reflective geometry (1 of 2); Sesquilinear and hermitian forms over rings with involution (2 of 2), computed through the language; a statement that runs is `lorentzian-lattices.light-cone`: In U: x y > 0 has components x,y>0 and x,y<0
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 144: T40138
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40138 id = "T40138"
    order = 143
    prerequisites = ["dzackgarza/lean-cas-dsl-leaves#20:T40112", "dzackgarza/lean-cas-dsl-leaves#20:T40113", "dzackgarza/lean-cas-dsl-leaves#20:T40114", "dzackgarza/lean-cas-dsl-leaves#20:T40115", "dzackgarza/lean-cas-dsl-leaves#20:T40116"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Lattices of signature and reflective geometry (1 of 2); Sesquilinear and hermitian forms over rings with involution (2 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.45a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.45. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`lorentzian-lattices` and `sesquilinear-forms`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.46a: Sealed statements: Modules with alternating forms (2 of 2)
Deliverable: the sealed statements of `symplectic-modules`, with a Lean proof of every fixed value
Inspect: open `tests/fixed/symplectic-modules/`; each file states one fact, and the refused and false sentences stand beside it; `symplectic-modules.lagrangian` says: In ℤ², every primitive line is Lagrangian
Acceptance: just test-push

### Unit 145: T40139
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
- [ ] T40139 id = "T40139"
    order = 144
    prerequisites = ["dzackgarza/lean-categories#280:T40127", "T40138"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.46. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.46 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit 146: T40140
Paths: tests/fixed/symplectic-modules/**, tests/families/symplectic-modules.*, tests/generated/symplectic-modules.*/**, tests/checked/SymplecticModules.lean, tests/checked/SymplecticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
- [ ] T40140 id = "T40140"
    order = 145
    prerequisites = ["dzackgarza/lean-categories#280:T40127", "T40139"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements of Modules with alternating forms (symplectic-modules), part 2 of 2. Role: test. Items: `symplectic-modules.lagrangian`. Read the entries of these items in the category file [symplectic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/symplectic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/symplectic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/symplectic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SymplecticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SymplecticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SymplecticModules.lean` exits 0; `python3 tests/checked/SymplecticModules.py` exits 0; `just test-commit` exits 0."

### Unit 147: T074
Paths: tests/fixed/031-bil-wform/**, tests/checked/BilWform.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T074 id = "T074"
    order = 146
    prerequisites = ["T248", "T042", "dzackgarza/cas-dsl#30:T089", "dzackgarza/lean-categories#280:T40008"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-006", "FR-007", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close cokernels of maps of forms. Role: test. Items: `031.cokernel`, `031.colimit`, `031.hom`, `031.change-value`, `031.pairing`, `034.discriminant-form-arrows`, `034.metric-dual`, `034.discriminant-bilinear-form`, `034.root-a-dual`. Agent: weaker. Proves: the cokernel divides the values by all pairings with the relations. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T074. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/BilWform.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/031-bil-wform/.*acceptance-v1' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/031-bil-wform/acceptance-v1.cas` prints `pass tests/fixed/031-bil-wform/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit 148: T072
Paths: tests/fixed/033-arrows-bilin-module/**, tests/checked/ArrowsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T072 id = "T072"
    order = 147
    prerequisites = ["T248", "T041", "T066", "dzackgarza/lean-categories#280:T40023"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close lifts of maps of forms. Role: test. Items: `033.lift-mono`, `033.lift-change-value`, `033.lift-composition`, `033.lift-transport`, `033.change-functors`, `033.to-module-arrows`, `033.kernel-lift`, `032.degenerate-plane`. Agent: weaker. Proves: maps into a restricted form are maps whose image lies in the submodule. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T072. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/ArrowsBilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/033-arrows-bilin-module/.*acceptance-v1' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/033-arrows-bilin-module/acceptance-v1.cas` prints `pass tests/fixed/033-arrows-bilin-module/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit 149: T075
Paths: tests/fixed/032-bilin-module/**, tests/checked/BilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
- [ ] T075 id = "T075"
    order = 148
    prerequisites = ["T248", "T040", "T072", "dzackgarza/lean-categories#280:T40019"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close change of the value module. Role: test. Items: `032.change-value`, `032.degenerate-plane`, `032.pulled-back`, `032.restriction`, `033.lift-change-value`, `033.lift-composition`, `033.lift-transport`. Agent: weaker. Proves: a second form on the same module survives the restriction to a kernel. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T075. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/BilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/032-bilin-module/.*acceptance-v1' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/032-bilin-module/acceptance-v1.cas` prints `pass tests/fixed/032-bilin-module/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit 150: T084
Paths: tests/fixed/034-integral-lattice/**, tests/checked/IntegralLattice.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3h
- [ ] T084 id = "T084"
    order = 149
    prerequisites = ["T248", "T042", "T074", "dzackgarza/lean-categories#280:T40100"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close dual lattices and discriminant groups. Role: test. Items: `034.metric-dual`, `034.dual-comparison`, `034.discriminant-group`, `034.discriminant-bilinear-form`, `034.discriminant-quadratic-form`, `034.discriminant-form-arrows`, `034.root-lattice`, `034.root-a-dual`, `034.determinant`, `034.unimodular`, `034.hyperbolic-plane`, `034.discriminant-representation`. Agent: weaker. Proves: the dual lattice, its quotient and the form on the quotient. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T084. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/IntegralLattice.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/034-integral-lattice/.*acceptance-v1' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/034-integral-lattice/acceptance-v1.cas` prints `pass tests/fixed/034-integral-lattice/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit 151: T092
Paths: tests/fixed/050-subobjects-bilin-module/**, tests/checked/SubobjectsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
- [ ] T092 id = "T092"
    order = 150
    prerequisites = ["T248", "T066", "T075", "T084", "dzackgarza/lean-categories#280:T40050"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close chains of subobjects with forms. Role: test. Items: `050.subobject`, `050.inclusion`, `050.domain-comparison`, `050.change-lifts`, `050.to-module-subobjects`, `050.inverse-image`, `050.saturation`, `050.meet-join`, `034.primitive`, `034.overlattice`. Agent: weaker. Proves: successive restrictions of a form equal the restriction to the composite. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T092. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/SubobjectsBilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/050-subobjects-bilin-module/.*acceptance-v1' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/050-subobjects-bilin-module/acceptance-v1.cas` prints `pass tests/fixed/050-subobjects-bilin-module/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

## Milestone v4.46b: Modules with alternating forms (2 of 2)
Deliverable: Modules with alternating forms (2 of 2), computed through the language; a statement that runs is `symplectic-modules.lagrangian`: In ℤ², every primitive line is Lagrangian
Inspect: read the lines of these categories in `README.md`, each with a statement and its answer, and run one of them; `just accept` counts the statements that hold, the gaps and the claims and ends `result: CONSISTENT`
Acceptance: just accept

### Unit 152: T40141
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
- [ ] T40141 id = "T40141"
    order = 151
    prerequisites = ["T092", "dzackgarza/lean-cas-dsl-leaves#20:T40118"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate Modules with alternating forms (2 of 2). Role: integration. Create the tag `suite-<content of tests/SUITE>` on the last commit of milestone v4.46a, push it, and continue when `pins/suites.tsv` of ai-review-ci has a row for it. Set the contract revision in `lakefile.lean` and `lake-manifest.json` and the leaves revision in `leaves.pin` to those published by milestone v4.46. Append to `tests/green.txt` every row of the suite that passes now and was not green. Append to `releases/v4.cells` each pair of obligation and region that the audit reports as covered and that passes. The leaves are used as published programs; their source is not read. Add or update in `README.md` the line of each category (`symplectic-modules`) with its audit counts and one statement that a reader can run. Change nothing in `CasElaborator/`. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.47: Groups, discriminants, algebras and affine families from research
Deliverable: The research questions on group actions, isotropic subgroups, presented algebras and affine families are answered, and all 287 questions of the original acceptance corpus hold.
Inspect: `just run tests/research/groups/isotropic-subgroups.cas tests/research/algebras/families.cas`; open both files next to the output.
Acceptance: just test-milestone v4.47

### Unit 153: T250
Paths: tests/research/groups/**, tests/checked/ResearchGroups.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
- [ ] T250 id = "T250"
    order = 152
    prerequisites = ["T40141"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the research questions on groups, actions and discriminants. Role: test. Agent: weaker. Proves: the values of the group questions are fixed before a program answers them. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T250. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `grep -c '^test ' tests/research/groups/*.cas` prints four numbers whose sum is at least `37`.\n- `just test-file tests/checked/ResearchGroups.lean` exits with status 0.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit 154: T379
Paths: tests/research/algebras/**, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3h
- [ ] T379 id = "T379"
    order = 153
    prerequisites = ["T40141"]
    requirements = ["FR-001", "FR-003", "FR-006", "FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the research questions on algebras and affine schemes. Role: test. Agent: weaker. Proves: nilpotent elements, both factors of a pushout and the base of a family are kept. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T379. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `grep -c '^test ' tests/research/algebras/*.cas` prints three numbers whose sum is at least `22`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit 155: T380
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells, README.md
Budget: 3h
- [ ] T380 id = "T380"
    order = 154
    prerequisites = ["T250"]
    requirements = ["FR-001", "FR-002", "SC-003", "SC-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Run the acceptance questions on lattices and bilinear forms. Role: integration. Agent: weaker. Proves: every question of the original acceptance corpus is answered. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T380. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/acceptance/lattices.cas tests/acceptance/extensions/rx08-ordinary-kernel.cas tests/acceptance/extensions/rx-lift-prescribed-stages.cas tests/acceptance/extensions/rx-lift-source-comparison.cas` prints four `pass` lines.\n- `grep -c '^tests/acceptance/' tests/green.txt` prints a number not smaller than `32`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 156: T106
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
- [ ] T106 id = "T106"
    order = 155
    prerequisites = ["T380"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on groups given by generators. Role: integration. Agent: weaker. Proves: subgroups given by generators have their orders, orbits, stabilizers and cosets. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T106. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/groups/generated-subgroups.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 157: T107
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
- [ ] T107 id = "T107"
    order = 156
    prerequisites = ["T106"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on the action of isometries on the discriminant. Role: integration. Agent: weaker. Proves: the homomorphism from the isometries to the discriminant form is computed as a map. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T107. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/groups/lattice-isometries.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 158: T108
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
- [ ] T108 id = "T108"
    order = 157
    prerequisites = ["T107"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on isotropic subgroups and on finite images. Role: integration. Agent: weaker. Proves: orbits of an infinite group are computed through a finite image only under the two hypotheses. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T108. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/groups/infinite-groups-through-finite-images.cas tests/research/groups/isotropic-subgroups.cas` prints two `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 159: T112
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3h
- [ ] T112 id = "T112"
    order = 158
    prerequisites = ["T379"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-006", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on presented algebras and their differentials. Role: integration. Agent: weaker. Proves: the pushout of two algebras keeps nilpotent elements and both factors. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T112. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/category-versions/affine-fibre-maps-v1.cas tests/research/algebras/presented.cas tests/research/algebras/differentials.cas` prints three `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 160: T113
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
- [ ] T113 id = "T113"
    order = 159
    prerequisites = ["T112"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-006", "FR-007", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on affine families as schemes. Role: integration. Agent: weaker. Proves: the pullback of affine schemes is computed from the maps of rings with its two projections. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T113. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/algebras/families.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 161: T114
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2h
- [ ] T114 id = "T114"
    order = 160
    prerequisites = ["T113"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-006", "FR-007", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on schemes over a base. Role: integration. Agent: weaker. Proves: a map over a base is accepted only when its triangle commutes. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T114. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/algebras/families.cas` prints one `pass` line.\n- `just run tests/spike/negative/noncommuting-affine-triangle.cas tests/research/algebras/refused/negation-over-the-identity-family.cas` prints two lines that begin with `refused invalid`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 162: T381
Paths: scripts/milestones/**
Budget: 1h
- [ ] T381 id = "T381"
    order = 161
    prerequisites = ["T108", "T114"]
    requirements = ["FR-008", "SC-002", "SC-003"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone of groups, algebras and affine schemes. Role: integration. Agent: weaker. Proves: the milestone is checked again by one command. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T381. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just test-milestone v4.47` ends with `milestone v4.47 holds`.\n- `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.48: The exact computations behind the corrected geometry
Deliverable: Eight files with the corrected statements on points, curves, surfaces, families and covers hold with exact arithmetic.
Inspect: `just run tests/research/geometry/picard-lattices.cas tests/research/geometry/sextic-and-pairs.cas`; compare the files with the entries of research.md that they name.
Acceptance: just test-milestone v4.48

### Unit 163: T382
Paths: tests/research/geometry/points.cas, tests/research/geometry/picard-lattices.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
- [ ] T382 id = "T382"
    order = 162
    prerequisites = ["T381"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the questions on point configurations and Picard lattices. Role: test. Agent: weaker. Proves: the exact conditions on points and the intersection numbers are fixed. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T382. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `grep -c '^test ' tests/research/geometry/points.cas tests/research/geometry/picard-lattices.cas` prints two numbers, at least `11` and `16`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit 164: T383
Paths: tests/research/geometry/curves.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3h
- [ ] T383 id = "T383"
    order = 163
    prerequisites = ["T382"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the questions on plane curves and their singular points. Role: test. Agent: weaker. Proves: the ideals, normalizations and lengths of the singular points are fixed. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T383. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `grep -c '^test ' tests/research/geometry/curves.cas` prints a number not smaller than `22`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit 165: T384
Paths: tests/research/geometry/families.cas, tests/research/geometry/automorphisms.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3h
- [ ] T384 id = "T384"
    order = 164
    prerequisites = ["T383"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the questions on families and on automorphisms. Role: test. Agent: weaker. Proves: the exact computations behind the families and their automorphisms are fixed. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T384. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `grep -c '^test ' tests/research/geometry/families.cas tests/research/geometry/automorphisms.cas` prints two numbers, at least `11` and `14`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit 166: T385
Paths: tests/research/geometry/fans-and-polytopes.cas, tests/research/geometry/covers.cas, tests/research/geometry/sextic-and-pairs.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
- [ ] T385 id = "T385"
    order = 165
    prerequisites = ["T384"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the questions on fans, covers, the sextic and pairs. Role: test. Agent: weaker. Proves: the certificates of the remaining corrected statements are fixed. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T385. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `grep -c '^test ' tests/research/geometry/fans-and-polytopes.cas tests/research/geometry/covers.cas tests/research/geometry/sextic-and-pairs.cas` prints three numbers, at least `8`, `9` and `13`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit 167: T386
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
- [ ] T386 id = "T386"
    order = 166
    prerequisites = ["T385"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on points, lattices and plane curves. Role: integration. Agent: weaker. Proves: the exact geometry of points, lattices and curves is computed in the language. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T386. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/geometry/points.cas tests/research/geometry/picard-lattices.cas tests/research/geometry/curves.cas` prints three `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 168: T387
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
- [ ] T387 id = "T387"
    order = 167
    prerequisites = ["T386"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on families, automorphisms, covers and pairs. Role: integration. Agent: weaker. Proves: the exact geometry of families and covers is computed in the language. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T387. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/geometry/families.cas tests/research/geometry/automorphisms.cas tests/research/geometry/fans-and-polytopes.cas tests/research/geometry/covers.cas tests/research/geometry/sextic-and-pairs.cas` prints five `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 169: T388
Paths: scripts/milestones/**
Budget: 1h
- [ ] T388 id = "T388"
    order = 168
    prerequisites = ["T387"]
    requirements = ["FR-008", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone of the exact geometry. Role: integration. Agent: weaker. Proves: the milestone is checked again by one command. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T388. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just test-milestone v4.48` ends with `milestone v4.48 holds`."

## Milestone v4.49: Overlattices, isotropic quotients and discriminant actions as maps
Deliverable: The discriminant group of an overlattice, both quotients by an isotropic submodule and the action of the isometries are computed with their maps.
Inspect: `just run tests/research/lattices/discriminant-of-an-overlattice.cas tests/category-versions/isotropic-quotient-v2.cas`; compare the first file with the entry of research.md that it names.
Acceptance: just test-milestone v4.49

### Unit 170: T251
Paths: tests/research/lattices/**, tests/checked/ResearchLattices.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
- [ ] T251 id = "T251"
    order = 169
    prerequisites = ["T388"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the research questions on overlattices and isotropic submodules. Role: test. Agent: weaker. Proves: the maps between a lattice, its overlattice and the discriminant groups are fixed. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T251. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `grep -c '^test ' tests/research/lattices/*.cas` prints five numbers whose sum is at least `37`.\n- `just test-file tests/checked/ResearchLattices.lean` exits with status 0.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit 171: T115
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
- [ ] T115 id = "T115"
    order = 170
    prerequisites = ["T251"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007", "FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on overlattices with their discriminant maps. Role: integration. Agent: weaker. Proves: the discriminant group of an overlattice is the quotient of an orthogonal subgroup by the glued subgroup. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T115. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/lattices/overlattices.cas tests/research/lattices/discriminant-of-an-overlattice.cas tests/research/lattices/hyperbolic-plane-quotients.cas tests/research/lattices/rank-five-isometry.cas` prints four `pass` lines.\n- `just run tests/research/lattices/refused/isometry-that-moves-the-subgroup.cas tests/research/lattices/refused/form-on-a-quotient-that-is-not-orthogonal.cas tests/spike/negative/nonprimitive-isotropic-reduction.cas` prints three lines that begin with `refused invalid`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 172: T126
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2h
- [ ] T126 id = "T126"
    order = 171
    prerequisites = ["T115"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on submodules of a module with a form. Role: integration. Agent: weaker. Proves: the orthogonal submodule and the factors of a map through it are computed. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T126. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/lattices/two-quotients.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 173: T122
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
- [ ] T122 id = "T122"
    order = 172
    prerequisites = ["T126"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on the literal quotient by an isotropic submodule. Role: integration. Agent: weaker. Proves: the quotient keeps the torsion that a submodule without saturation produces. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T122. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/category-versions/isotropic-quotient-v2.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 174: T123
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
- [ ] T123 id = "T123"
    order = 173
    prerequisites = ["T122"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on the maps between modules with a form. Role: integration. Agent: weaker. Proves: the projection, the inclusion and both factors preserve the form and the value module. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T123. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/category-versions/isotropic-quotient-v2.cas tests/research/lattices/two-quotients.cas` prints two `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 175: T124
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2h
- [ ] T124 id = "T124"
    order = 174
    prerequisites = ["T123"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on kernels and images of discriminant actions. Role: integration. Agent: weaker. Proves: the kernel, the image and an inverse image of the discriminant action are subgroups with inclusions. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T124. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/groups/lattice-isometries.cas tests/research/lattices/discriminant-of-an-overlattice.cas` prints two `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 176: T389
Paths: scripts/milestones/**
Budget: 1h
- [ ] T389 id = "T389"
    order = 175
    prerequisites = ["T124"]
    requirements = ["FR-008", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone of overlattices and isotropic submodules. Role: integration. Agent: weaker. Proves: the milestone is checked again by one command. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T389. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just test-milestone v4.49` ends with `milestone v4.49 holds`."

## Milestone v4.50: Indefinite lattices and the two lists of 2-elementary lattices
Deliverable: Orbits of isotropic vectors of indefinite lattices are answered, and the 75 invariant lattices and 128 definite lattices are checked entry by entry.
Inspect: `just run tests/research/lattices/indefinite/boundary-points.cas`; open `tests/research/lattices/two-elementary/definite-lattices.cas` next to Table 2 of arXiv:2208.10383.
Acceptance: just test-milestone v4.50

### Unit 177: T390
Paths: tests/research/lattices/indefinite/**, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
- [ ] T390 id = "T390"
    order = 176
    prerequisites = ["T389"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the questions on indefinite lattices, involutions and boundary points. Role: test. Agent: weaker. Proves: the orbits, reductions and gluings of indefinite lattices are fixed. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T390. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `grep -c '^test ' tests/research/lattices/indefinite/*.cas` prints four numbers whose sum is at least `30`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit 178: T391
Paths: tests/research/lattices/two-elementary/**, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
- [ ] T391 id = "T391"
    order = 177
    prerequisites = ["T390"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the 75 invariant lattices and the 128 definite lattices. Role: test. Agent: weaker. Proves: two finite classifications are available as lists with a lattice for each entry. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T391. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `grep -c '^test ' tests/research/lattices/two-elementary/*.cas` prints numbers that are at least `154`, `99` and `7`, in the order of the names definite, invariant, two.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit 179: T392
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
- [ ] T392 id = "T392"
    order = 178
    prerequisites = ["T391"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007", "FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on isotropic orbits, involutions and boundary points. Role: integration. Agent: weaker. Proves: orbits of an infinite group are answered by a theorem with checked hypotheses. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T392. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/lattices/indefinite/basis-changes.cas tests/research/lattices/indefinite/involutions.cas tests/research/lattices/indefinite/isotropic-orbits.cas tests/research/lattices/indefinite/boundary-points.cas` prints four `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 180: T393
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
- [ ] T393 id = "T393"
    order = 179
    prerequisites = ["T392", "dzackgarza/lean-categories#7:T049"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007", "FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on the two lists of lattices. Role: integration. Agent: weaker. Proves: the two lists are checked entry by entry. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T393. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/lattices/two-elementary/invariant-lattices.cas tests/research/lattices/two-elementary/definite-lattices.cas tests/research/lattices/two-elementary/two-lattices-in-one-genus.cas` prints three `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 181: T394
Paths: scripts/milestones/**
Budget: 1h
- [ ] T394 id = "T394"
    order = 180
    prerequisites = ["T393"]
    requirements = ["FR-008", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone of indefinite lattices and the two lists. Role: integration. Agent: weaker. Proves: the milestone is checked again by one command. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T394. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just test-milestone v4.50` ends with `milestone v4.50 holds`."

## Milestone v4.51: Modules, resolutions and localizations over polynomial rings
Deliverable: Kernels, resolutions, Tor, Ext, Fitting ideals and localizations over polynomial rings and their quotients are computed with their maps.
Inspect: `just run tests/research/modules/resolutions.cas tests/research/modules/fitting-ideals.cas`; open both files next to the output.
Acceptance: just test-milestone v4.51

### Unit 182: T395
Paths: tests/research/modules/**, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
- [ ] T395 id = "T395"
    order = 181
    prerequisites = ["T394"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the research questions on modules over polynomial rings. Role: test. Agent: weaker. Proves: relations, resolutions, Fitting ideals and localizations over a ring without normal form are fixed. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T395. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `grep -c '^test ' tests/research/modules/*.cas` prints four numbers whose sum is at least `32`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit 183: T116
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
- [ ] T116 id = "T116"
    order = 182
    prerequisites = ["T395"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on localizations with zero divisors. Role: integration. Agent: weaker. Proves: a localization returns its map, also when it kills nonzero elements. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T116. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/category-versions/localization-maps-v3.cas tests/research/modules/localizations.cas` prints two `pass` lines.\n- `just run tests/spike/negative/nonunit-prime-localization-factor.cas` prints a line that begins with `refused invalid`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 184: T119
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
- [ ] T119 id = "T119"
    order = 183
    prerequisites = ["T116"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on maps and relations over polynomial rings. Role: integration. Agent: weaker. Proves: kernel, image and cokernel of a map between modules over a polynomial ring are computed with their maps. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T119. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/modules/presentations.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 185: T120
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2h
- [ ] T120 id = "T120"
    order = 184
    prerequisites = ["T119"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on submodules over polynomial rings. Role: integration. Agent: weaker. Proves: membership, intersection and saturation of submodules are decided. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T120. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/modules/presentations.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 186: T125
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2h
- [ ] T125 id = "T125"
    order = 185
    prerequisites = ["T120"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on quotients and homology over polynomial rings. Role: integration. Agent: weaker. Proves: a map descends to a quotient exactly when it kills the relations. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T125. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/modules/presentations.cas tests/research/modules/resolutions.cas` prints two `pass` lines.\n- `just run tests/research/modules/refused/map-that-does-not-descend.cas` prints a line that begins with `refused invalid`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 187: T117
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3h
- [ ] T117 id = "T117"
    order = 186
    prerequisites = ["T125"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on resolutions, Tor and Ext. Role: integration. Agent: weaker. Proves: the derived functors are computed from a free resolution and do not depend on it. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T117. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/research/modules/resolutions.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 188: T121
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
- [ ] T121 id = "T121"
    order = 187
    prerequisites = ["T117"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on Fitting ideals and the two rank loci. Role: integration. Agent: weaker. Proves: Fitting ideals commute with every change of rings, and constant fibre dimension is not freeness. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T121. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just run tests/category-versions/fitting-ideal-transport-v2.cas tests/research/modules/fitting-ideals.cas` prints two `pass` lines.\n- `just run tests/spike/negative/nonfree-local-trivialization.cas` prints a line that begins with `refused invalid`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 189: T396
Paths: scripts/milestones/**
Budget: 1h
- [ ] T396 id = "T396"
    order = 188
    prerequisites = ["T121"]
    requirements = ["FR-008", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone of modules over polynomial rings. Role: integration. Agent: weaker. Proves: the milestone is checked again by one command. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T396. Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "- `just test-milestone v4.51` ends with `milestone v4.51 holds`.\n- `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

### Unit 190: T40142
Paths: releases/v4.toml, releases/v4.cells, README.md
Budget: 1h
- [ ] T40142 id = "T40142"
    order = 189
    prerequisites = ["T396", "dzackgarza/lean-categories#248:T062", "dzackgarza/lean-categories#7:T504", "dzackgarza/lean-categories#7:T009", "dzackgarza/lean-categories#7:T012", "dzackgarza/lean-categories#7:T065", "dzackgarza/lean-categories#7:T074", "dzackgarza/lean-categories#7:T083", "dzackgarza/lean-categories#7:T092", "dzackgarza/lean-categories#7:T101", "dzackgarza/lean-categories#7:T022", "dzackgarza/lean-categories#7:T515", "dzackgarza/lean-categories#7:T026", "dzackgarza/lean-categories#7:T029", "dzackgarza/lean-categories#7:T525", "dzackgarza/lean-categories#7:T039", "dzackgarza/lean-categories#7:T059", "dzackgarza/lean-categories#7:T534", "dzackgarza/lean-categories#7:T537", "dzackgarza/lean-categories#7:T543"]
    requirements = ["FR-106", "SC-102", "SC-103", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Release version 4. Role: integration. Agent: frontier. Write `releases/v4.toml` with the revisions of the four repositories and the tag of the test suite. Freeze `releases/v4.cells`: the pairs of obligation and region that the version promises. State in `README.md` what the version computes and what the audit lists as open. Create the tag `v4.0` on the pushed commit. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.46; Leaves milestone: lean-cas-dsl-leaves 096 v4.46."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `git describe --exact-match` prints `v4.0` after the milestone is pushed."

<!-- itree-task-document:v1:end -->
