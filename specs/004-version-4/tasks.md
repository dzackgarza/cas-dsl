# Tasks for Version 4: forms, lattices and research computations [dzackgarza/cas-dsl#32](https://github.com/dzackgarza/cas-dsl/issues/32)
<!-- GENERATED FROM plan.json — DO NOT EDIT -->

- **Feature:** `004-version-4`
- **Workflow:** `owner-sdd`

<!-- itree-task-document:v1:start -->
## Milestone v4.2: Evaluate a pairing with its specified value module and compute both adjoint maps
Deliverable: A reader can evaluate a pairing with its specified value module and compute both adjoint maps. The worked calculation includes `031.value` (Value(ℤ²,ℤ,dot) = ℤ).
Inspect: Run the worked example for `031.value` in `README.md` and compare the result with its independent derivation. Check `031.left-adjoint-map` (For matrix G on R^n acting by b(x,y) = xᵀGy, λ(x) is the functional xᵀG), `031.right-adjoint-map` (For G = [[0,1],[0,0]]: ρ(e2) = (x ↦ x1), ρ(e1) = 0), `031.formed` (formed(ℤ, ℤ, xy) has b(2,3) = 6). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U01: T40001
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40001 id = "T40001"
    order = 0
    prerequisites = ["dzackgarza/lean-categories#280:T40001", "dzackgarza/lean-categories#280:T40002", "dzackgarza/lean-categories#280:T40003", "dzackgarza/lean-categories#280:T40004", "dzackgarza/cas-dsl#31:T30590"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.2. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.2 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.2; Leaves milestone: lean-cas-dsl-leaves 096 v4.2."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U02: T40002
Paths: tests/fixed/031-bil-wform/**, tests/families/031.*, tests/generated/031.*/**, tests/checked/BilWform.lean, tests/checked/BilWform.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40002 id = "T40002"
    order = 1
    prerequisites = ["dzackgarza/lean-categories#280:T40001", "dzackgarza/lean-categories#280:T40002", "T40001"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that evaluate a pairing with its specified value module and compute both adjoint maps (`031.value`). Role: test. Items: `031.formed`, `031.hom`, `031.isomorphism`, `031.value-only`, `031.value`, `031.zero-form`. Read the entries of these items in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/031-bil-wform/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/031-bil-wform/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilWform.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilWform.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.2; Leaves milestone: lean-cas-dsl-leaves 096 v4.2."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilWform.lean` exits 0; `python3 tests/checked/BilWform.py` exits 0; `just test-commit` exits 0."

### Unit U03: T40003
Paths: tests/fixed/031-bil-wform/**, tests/families/031.*, tests/generated/031.*/**, tests/checked/BilWform.lean, tests/checked/BilWform.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40003 id = "T40003"
    order = 2
    prerequisites = ["dzackgarza/lean-categories#280:T40003", "dzackgarza/lean-categories#280:T40004", "T40001"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that evaluate a pairing with its specified value module and compute both adjoint maps (`031.left-adjoint-map`). Role: test. Items: `031.free-form`, `031.carrier`, `031.pairing`, `031.left-adjoint-map`, `031.transpose`, `031.right-adjoint-map`. Read the entries of these items in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/031-bil-wform/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/031-bil-wform/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilWform.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilWform.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.2; Leaves milestone: lean-cas-dsl-leaves 096 v4.2."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilWform.lean` exits 0; `python3 tests/checked/BilWform.py` exits 0; `just test-commit` exits 0."

### Unit U06: T40006
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40006 id = "T40006"
    order = 3
    prerequisites = ["T40002", "T40003", "dzackgarza/lean-cas-dsl-leaves#20:T40002", "dzackgarza/lean-cas-dsl-leaves#20:T40003", "dzackgarza/lean-cas-dsl-leaves#20:T40004"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `031.value`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.2. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `031-bil-wform` and the runnable examples `031.value`, `031.left-adjoint-map`, `031.right-adjoint-map`, `031.formed`, `031.hom`, `031.zero-form`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.2; Leaves milestone: lean-cas-dsl-leaves 096 v4.2."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.400: Recover the radical and test perfection of a pairing after base change
Deliverable: A reader can recover the radical and test perfection of a pairing after base change. The worked calculation includes `031.left-radical` (For [[0,1],[0,0]] on ℤ²: rad_L = ℤe2, rad_R = ℤe1).
Inspect: Run the worked example for `031.left-radical` in `README.md` and compare the result with its independent derivation. Check `031.perfect` ((ℤ,ℤ,xy) is perfect), `031.radical-base-change` (For ℤ → ℚ and diag(0,2): both radicals are one-dimensional). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U216: T49012
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49012 id = "T49012"
    order = 4
    prerequisites = ["dzackgarza/lean-categories#280:T49001", "dzackgarza/lean-categories#280:T40005", "dzackgarza/lean-categories#280:T40006", "T40006"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.400. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.400 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.400; Leaves milestone: lean-cas-dsl-leaves 096 v4.400."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U04: T40004
Paths: tests/fixed/031-bil-wform/**, tests/families/031.*, tests/generated/031.*/**, tests/checked/BilWform.lean, tests/checked/BilWform.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40004 id = "T40004"
    order = 5
    prerequisites = ["dzackgarza/lean-categories#280:T49001", "dzackgarza/lean-categories#280:T40005", "T49012"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the radical and test perfection of a pairing after base change (`031.left-radical`). Role: test. Items: `031.left-radical` (name `LeftRadical(B)`), `031.left-defect`, `031.defect-package`, `031.nondegenerate`, `031.perfect`, `031.change-value`. Read the entries of these items in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/031-bil-wform/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/031-bil-wform/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilWform.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilWform.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.400; Leaves milestone: lean-cas-dsl-leaves 096 v4.400."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilWform.lean` exits 0; `python3 tests/checked/BilWform.py` exits 0; `just test-commit` exits 0."

### Unit U05: T40005
Paths: tests/fixed/031-bil-wform/**, tests/families/031.*, tests/generated/031.*/**, tests/checked/BilWform.lean, tests/checked/BilWform.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
Agent: standard
- [ ] T40005 id = "T40005"
    order = 6
    prerequisites = ["dzackgarza/lean-categories#280:T40005", "dzackgarza/lean-categories#280:T40006", "T49012"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the radical and test perfection of a pairing after base change (`031.radical-base-change`). Role: test. Items: `031.base-change`, `031.base-change-carrier`, `031.radical-base-change`, `031.limit`. Read the entries of these items in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/031-bil-wform/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/031-bil-wform/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilWform.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilWform.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.400; Leaves milestone: lean-cas-dsl-leaves 096 v4.400."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilWform.lean` exits 0; `python3 tests/checked/BilWform.py` exits 0; `just test-commit` exits 0."

### Unit U217: T49013
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49013 id = "T49013"
    order = 7
    prerequisites = ["T40004", "T40005", "dzackgarza/lean-cas-dsl-leaves#20:T49001", "dzackgarza/lean-cas-dsl-leaves#20:T40005", "T40006"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `031.left-radical`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.400. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `031-bil-wform` and the runnable examples `031.left-radical`, `031.perfect`, `031.radical-base-change`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.400; Leaves milestone: lean-cas-dsl-leaves 096 v4.400."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.3: Construct kernels and cokernels of bilinear maps with variable and fixed values
Deliverable: A reader can construct kernels and cokernels of bilinear maps with variable and fixed values. The worked calculation includes `031.cokernel` (For (2·,4·): (ℤ,ℤ,xy) → (ℤ,ℤ,xy), N = 4ℤ+2ℤ = 2ℤ and the cokernel is (ℤ/2,ℤ/2,xy)).
Inspect: Run the worked example for `031.cokernel` in `README.md` and compare the result with its independent derivation. Check `032.fixed-value` (FV(ℤ,xy) = (ℤ,ℤ,xy)), `032.kernel-restriction` (For the sum map ℤ³ → ℤ and the dot form the result is the root lattice A2 with matrix [[2,−1],[−1,2]]), `031.colimit` (The coproduct of (M,W,b), (M',W',b') has value W ⊕ W' ⊕ (M⊗M') ⊕ (M'⊗M)). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U07: T40007
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40007 id = "T40007"
    order = 8
    prerequisites = ["dzackgarza/lean-categories#280:T40007", "dzackgarza/lean-categories#280:T40008", "dzackgarza/lean-categories#280:T40009", "dzackgarza/lean-categories#280:T40010", "dzackgarza/lean-categories#280:T40011", "T49013"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.3. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.3 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U08: T40008
Paths: tests/fixed/031-bil-wform/**, tests/families/031.*, tests/generated/031.*/**, tests/checked/BilWform.lean, tests/checked/BilWform.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: standard
- [ ] T40008 id = "T40008"
    order = 9
    prerequisites = ["dzackgarza/lean-categories#280:T40007", "dzackgarza/lean-categories#280:T40008", "T40007"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct kernels and cokernels of bilinear maps with variable and fixed values (`031.cokernel`). Role: test. Items: `031.colimit`, `031.kernel`, `031.cokernel`, `031.tensor`, `031.scaling-endomorphism`. Read the entries of these items in the category file [031-bil-wform](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/031-bil-wform.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/031-bil-wform/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/031-bil-wform/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilWform.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilWform.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilWform.lean` exits 0; `python3 tests/checked/BilWform.py` exits 0; `just test-commit` exits 0."

### Unit U09: T40009
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40009 id = "T40009"
    order = 10
    prerequisites = ["dzackgarza/lean-categories#280:T40009", "dzackgarza/lean-categories#280:T40010", "dzackgarza/lean-categories#280:T40011", "T40007"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct kernels and cokernels of bilinear maps with variable and fixed values (`032.fixed-value`). Role: test. Items: `032.form`, `032.hom`, `032.fixed-value`, `032.restriction`, `032.forget`, `032.forget-carrier`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U10: T40010
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40010 id = "T40010"
    order = 11
    prerequisites = ["dzackgarza/lean-categories#280:T40011", "T40007"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct kernels and cokernels of bilinear maps with variable and fixed values (`032.kernel-restriction`). Role: test. Items: `032.kernel-restriction`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U12: T248
Paths: tests/expected.tsv
Budget: 1h
Agent: weaker
- [ ] T248 id = "T248"
    order = 12
    prerequisites = ["dzackgarza/cas-dsl#31:T30590", "dzackgarza/lean-categories#280:T40008", "T40007"]
    requirements = ["FR-001", "FR-010", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Add the expected outcomes of the existing files of version 4. Role: test. Agent: weaker. Proves: the statements that existed before version 1 decide the acceptance of version 4. Full text: [records/seal-tasks.md](records/seal-tasks.md), section T248. Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `cut -f1 tests/expected.tsv | grep -c 'fixed-formed-quotients-v0\\|formed-cokernel-v1\\|affine-fibre-maps-v1\\|localization-maps-v3\\|fitting-ideal-transport-v2\\|isotropic-quotient-v2'` prints `6`.\n\n## Tests that need no separate task\n\n| Task | Subject | Where its work is done |\n| --- | --- | --- |\n| T249 | integral lattices, discriminant forms and subobjects of modules with a form | T248 adds the rows of the existing files; the generated tests of `034-integral-lattice`, `050-subobjects-bilin-module`, `lattice-genera` and `finite-quadratic-modules` contain a statement for every item |"

### Unit U13: T40012
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40012 id = "T40012"
    order = 13
    prerequisites = ["T40008", "T40009", "T40010", "T248", "dzackgarza/lean-cas-dsl-leaves#20:T40007", "dzackgarza/lean-cas-dsl-leaves#20:T40008", "T49013"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `031.cokernel`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.3. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `031-bil-wform`, `032-bilin-module` and the runnable examples `031.cokernel`, `032.fixed-value`, `032.kernel-restriction`, `031.colimit`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.3; Leaves milestone: lean-cas-dsl-leaves 096 v4.3."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.401: Recover an orthogonal complement and test whether it splits off a perfect form
Deliverable: A reader can recover an orthogonal complement and test whether it splits off a perfect form. The worked calculation includes `032.radicals` (rad of diag(1,0) on ℤ² is ℤe_2).
Inspect: Run the worked example for `032.radicals` in `README.md` and compare the result with its independent derivation. Check `032.orthogonal-complement` (In (ℤ²,dot), (ℤ(1,1))^⊥ = ℤ(1,−1)), `032.perfect-splitting` (In ⟨1⟩ ⊥ ⟨2⟩, S = ℤe_1 splits), `032.symmetric` ([[1,2],[2,5]] is symmetric). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U218: T49014
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49014 id = "T49014"
    order = 14
    prerequisites = ["dzackgarza/lean-categories#280:T49002", "dzackgarza/lean-categories#280:T40012", "dzackgarza/lean-categories#280:T40013", "T40012"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.401. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.401 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.401; Leaves milestone: lean-cas-dsl-leaves 096 v4.401."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U205: T49001
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.25h
Agent: standard
- [ ] T49001 id = "T49001"
    order = 15
    prerequisites = ["dzackgarza/lean-categories#280:T49002", "dzackgarza/lean-categories#280:T40012", "T49014"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover an orthogonal complement and test whether it splits off a perfect form (`032.radicals`). Role: test. Items: `032.symmetric`, `032.alternating`, `032.reflexive`, `032.radicals`, `032.orthogonal-sum`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.401; Leaves milestone: lean-cas-dsl-leaves 096 v4.401."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U11: T40011
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: standard
- [ ] T40011 id = "T40011"
    order = 16
    prerequisites = ["dzackgarza/lean-categories#280:T40012", "dzackgarza/lean-categories#280:T40013", "T49014"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover an orthogonal complement and test whether it splits off a perfect form (`032.orthogonal-complement`). Role: test. Items: `032.rational-diagonal`, `032.orthogonal-complement` (name `OrthogonalComplement(B, N)`), `032.perfect-splitting`, `032.change-value`, `032.degenerate-plane`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.401; Leaves milestone: lean-cas-dsl-leaves 096 v4.401."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U219: T49015
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49015 id = "T49015"
    order = 17
    prerequisites = ["T49001", "T40011", "dzackgarza/lean-cas-dsl-leaves#20:T49002", "dzackgarza/lean-cas-dsl-leaves#20:T40009", "dzackgarza/lean-cas-dsl-leaves#20:T40010", "T40012"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `032.radicals`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.401. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `032-bilin-module` and the runnable examples `032.radicals`, `032.orthogonal-complement`, `032.perfect-splitting`, `032.symmetric`, `032.orthogonal-sum`, `032.change-value`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.401; Leaves milestone: lean-cas-dsl-leaves 096 v4.401."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.4: Descend a pulled-back form to a quotient and compute its isotropic reduction
Deliverable: A reader can descend a pulled-back form to a quotient and compute its isotropic reduction. The worked calculation includes `032.quotient-descent` (diag(1,0)/ℤe_2 ≅ ⟨1⟩).
Inspect: Run the worked example for `032.quotient-descent` in `README.md` and compare the result with its independent derivation. Check `032.isotropic-reduction` (In U ⊥ ⟨2⟩ with S = ℤe the reduction is ⟨2⟩), `032.scaling` (A1 scaled by −1 is [[−2]]). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U14: T40013
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40013 id = "T40013"
    order = 18
    prerequisites = ["dzackgarza/lean-categories#280:T40014", "dzackgarza/lean-categories#280:T40015", "dzackgarza/lean-categories#280:T40016", "T49015"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.4. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.4 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.4; Leaves milestone: lean-cas-dsl-leaves 096 v4.4."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U15: T40014
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40014 id = "T40014"
    order = 19
    prerequisites = ["dzackgarza/lean-categories#280:T40014", "dzackgarza/lean-categories#280:T40015", "T40013"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that descend a pulled-back form to a quotient and compute its isotropic reduction (`032.quotient-descent`). Role: test. Items: `032.scaling`, `032.base-change`, `032.change-value-base-change`, `032.pulled-back`, `032.quotient-descent`, `032.coequalizer`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.4; Leaves milestone: lean-cas-dsl-leaves 096 v4.4."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U16: T40015
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.25h
Agent: standard
- [ ] T40015 id = "T40015"
    order = 20
    prerequisites = ["dzackgarza/lean-categories#280:T40015", "dzackgarza/lean-categories#280:T40016", "T40013"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that descend a pulled-back form to a quotient and compute its isotropic reduction (`032.isotropic-reduction`). Role: test. Items: `032.connected-limits`, `032.filtered-colimit`, `032.isotropic-reduction`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.4; Leaves milestone: lean-cas-dsl-leaves 096 v4.4."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U19: T40018
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40018 id = "T40018"
    order = 21
    prerequisites = ["T40014", "T40015", "dzackgarza/lean-cas-dsl-leaves#20:T40012", "dzackgarza/lean-cas-dsl-leaves#20:T40013", "T49015"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `032.quotient-descent`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.4. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `032-bilin-module` and the runnable examples `032.quotient-descent`, `032.isotropic-reduction`, `032.scaling`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.4; Leaves milestone: lean-cas-dsl-leaves 096 v4.4."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.402: Compute isometries and adjoints using the dual and hyperbolic forms
Deliverable: A reader can compute isometries and adjoints using the dual and hyperbolic forms. The worked calculation includes `032.isometry-group` (O(⟨1,1⟩ over ℤ) is dihedral of order 8).
Inspect: Run the worked example for `032.isometry-group` in `README.md` and compare the result with its independent derivation. Check `032.adjoint-endomorphism` (For the dot form φ* is the transpose), `032.dual-form` (The dual of [[2,1],[1,2]] over ℚ has matrix ⅓[[2,−1],[−1,2]]). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U220: T49016
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49016 id = "T49016"
    order = 22
    prerequisites = ["dzackgarza/lean-categories#280:T49003", "dzackgarza/lean-categories#280:T40017", "dzackgarza/lean-categories#280:T40018", "T40018"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.402. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.402 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.402; Leaves milestone: lean-cas-dsl-leaves 096 v4.402."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U206: T49002
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.25h
Agent: standard
- [ ] T49002 id = "T49002"
    order = 23
    prerequisites = ["dzackgarza/lean-categories#280:T49003", "dzackgarza/lean-categories#280:T40017", "T49016"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compute isometries and adjoints using the dual and hyperbolic forms (`032.isometry-group`). Role: test. Items: `032.isometric`, `032.isometry-group`, `032.similitude`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.402; Leaves milestone: lean-cas-dsl-leaves 096 v4.402."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U17: T40016
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.25h
Agent: standard
- [ ] T40016 id = "T40016"
    order = 24
    prerequisites = ["dzackgarza/lean-categories#280:T40017", "dzackgarza/lean-categories#280:T40018", "T49016"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compute isometries and adjoints using the dual and hyperbolic forms (`032.adjoint-endomorphism`). Role: test. Items: `032.adjoint-endomorphism`, `032.riesz-element`, `032.dual-form`, `032.hyperbolic`, `032.metabolic`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.402; Leaves milestone: lean-cas-dsl-leaves 096 v4.402."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U221: T49017
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49017 id = "T49017"
    order = 25
    prerequisites = ["T49002", "T40016", "dzackgarza/lean-cas-dsl-leaves#20:T49003", "dzackgarza/lean-cas-dsl-leaves#20:T40014", "dzackgarza/lean-cas-dsl-leaves#20:T40015", "T40018"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `032.isometry-group`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.402. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `032-bilin-module` and the runnable examples `032.isometry-group`, `032.adjoint-endomorphism`, `032.dual-form`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.402; Leaves milestone: lean-cas-dsl-leaves 096 v4.402."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.403: Recover the determinant line of a form from an orthogonal family and its Gram data
Deliverable: A reader can recover the determinant line of a form from an orthogonal family and its Gram data. The worked calculation includes `032.exterior-power-form` (Λ²⟨a,b⟩ = ⟨ab⟩).
Inspect: Run the worked example for `032.exterior-power-form` in `README.md` and compare the result with its independent derivation. Check `032.determinant-line` (det([[2,1],[1,2]]) = ⟨3⟩), `032.gram-point` (For (1,0),(1,1) in ℤ² with dot, G = [[1,1],[1,2]]). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U222: T49018
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49018 id = "T49018"
    order = 26
    prerequisites = ["dzackgarza/lean-categories#280:T49004", "dzackgarza/lean-categories#280:T40019", "T49017"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.403. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.403 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.403; Leaves milestone: lean-cas-dsl-leaves 096 v4.403."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U207: T49003
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T49003 id = "T49003"
    order = 27
    prerequisites = ["dzackgarza/lean-categories#280:T49004", "T49018"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the determinant line of a form from an orthogonal family and its Gram data (`032.tensor-product`). Role: test. Items: `032.tensor-product`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.403; Leaves milestone: lean-cas-dsl-leaves 096 v4.403."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U18: T40017
Paths: tests/fixed/032-bilin-module/**, tests/families/032.*, tests/generated/032.*/**, tests/checked/BilinModule.lean, tests/checked/BilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
Agent: standard
- [ ] T40017 id = "T40017"
    order = 28
    prerequisites = ["dzackgarza/lean-categories#280:T49004", "dzackgarza/lean-categories#280:T40019", "T49018"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the determinant line of a form from an orthogonal family and its Gram data (`032.exterior-power-form`). Role: test. Items: `032.exterior-power-form`, `032.determinant-line`, `032.gram-point`, `032.orthogonal-family`. Read the entries of these items in the category file [032-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/032-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/032-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/032-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.403; Leaves milestone: lean-cas-dsl-leaves 096 v4.403."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BilinModule.lean` exits 0; `python3 tests/checked/BilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U223: T49019
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49019 id = "T49019"
    order = 29
    prerequisites = ["T49003", "T40017", "dzackgarza/lean-cas-dsl-leaves#20:T49004", "T49017"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `032.exterior-power-form`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.403. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `032-bilin-module` and the runnable examples `032.exterior-power-form`, `032.determinant-line`, `032.gram-point`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.403; Leaves milestone: lean-cas-dsl-leaves 096 v4.403."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.5: Lift a commuting square of bilinear maps and transport the lift under change of values
Deliverable: A reader can lift a commuting square of bilinear maps and transport the lift under change of values. The worked calculation includes `033.lift-mono` (For 2ℤ ≤ ℤ with form xy the lift is ⟨4⟩ on the generator 2).
Inspect: Run the worked example for `033.lift-mono` in `README.md` and compare the result with its independent derivation. Check `033.lift-change-value` (For α: ℤ → ℤ/2, B = ⟨1⟩, K = 2ℤ with zero form, B' = ⟨4⟩), `033.lift-transport` (For ℤ → ℚ and 2ℤ ≤ ⟨1⟩ the lift becomes ⟨4⟩ ≅ ⟨1⟩ over ℚ), `033.arrow` (Every f has the morphism (id_B,f): id_B → f). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U20: T40019
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40019 id = "T40019"
    order = 30
    prerequisites = ["dzackgarza/lean-categories#280:T40020", "dzackgarza/lean-categories#280:T40021", "dzackgarza/lean-categories#280:T40022", "dzackgarza/lean-categories#280:T40023", "T49019"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.5. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.5 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U21: T40020
Paths: tests/fixed/033-arrows-bilin-module/**, tests/families/033.*, tests/generated/033.*/**, tests/checked/ArrowsBilinModule.lean, tests/checked/ArrowsBilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40020 id = "T40020"
    order = 31
    prerequisites = ["dzackgarza/lean-categories#280:T40020", "dzackgarza/lean-categories#280:T40021", "T40019"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that lift a commuting square of bilinear maps and transport the lift under change of values (`033.arrow`). Role: test. Items: `033.arrow`, `033.source`, `033.target`, `033.to-module-arrows`, `033.to-variable-value-arrows`, `033.carrier-comparison`. Read the entries of these items in the category file [033-arrows-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/033-arrows-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/033-arrows-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/033-arrows-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/ArrowsBilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/ArrowsBilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/ArrowsBilinModule.lean` exits 0; `python3 tests/checked/ArrowsBilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U22: T40021
Paths: tests/fixed/033-arrows-bilin-module/**, tests/families/033.*, tests/generated/033.*/**, tests/checked/ArrowsBilinModule.lean, tests/checked/ArrowsBilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40021 id = "T40021"
    order = 32
    prerequisites = ["dzackgarza/lean-categories#280:T40021", "dzackgarza/lean-categories#280:T40022", "dzackgarza/lean-categories#280:T40023", "T40019"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that lift a commuting square of bilinear maps and transport the lift under change of values (`033.lift-mono`). Role: test. Items: `033.lift-mono`, `033.kernel-lift`, `033.image-factorization`, `033.change-functors`, `033.lift-change-value`, `033.lift-composition`. Read the entries of these items in the category file [033-arrows-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/033-arrows-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/033-arrows-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/033-arrows-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/ArrowsBilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/ArrowsBilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/ArrowsBilinModule.lean` exits 0; `python3 tests/checked/ArrowsBilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U23: T40022
Paths: tests/fixed/033-arrows-bilin-module/**, tests/families/033.*, tests/generated/033.*/**, tests/checked/ArrowsBilinModule.lean, tests/checked/ArrowsBilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40022 id = "T40022"
    order = 33
    prerequisites = ["dzackgarza/lean-categories#280:T40023", "T40019"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that lift a commuting square of bilinear maps and transport the lift under change of values (`033.lift-transport`). Role: test. Items: `033.lift-transport`. Read the entries of these items in the category file [033-arrows-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/033-arrows-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/033-arrows-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/033-arrows-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/ArrowsBilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/ArrowsBilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/ArrowsBilinModule.lean` exits 0; `python3 tests/checked/ArrowsBilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U26: T039
Paths: tests/fixed/031-bil-wform/**, tests/checked/BilWform.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: weaker
- [ ] T039 id = "T039"
    order = 34
    prerequisites = ["T248", "dzackgarza/cas-dsl#31:T091", "dzackgarza/cas-dsl#31:T118", "dzackgarza/lean-categories#280:T40008", "dzackgarza/lean-categories#280:T40001", "dzackgarza/lean-categories#280:T40003", "dzackgarza/lean-categories#280:T40002", "dzackgarza/lean-categories#280:T40004", "dzackgarza/lean-categories#280:T49001", "dzackgarza/lean-categories#280:T40007", "dzackgarza/lean-categories#280:T40009", "dzackgarza/lean-categories#280:T40012", "dzackgarza/lean-categories#280:T40013", "dzackgarza/lean-categories#280:T40011", "T40019"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close bilinear forms with values in a module. Role: test. Items: `031.formed`, `031.hom`, `031.isomorphism`, `031.carrier`, `031.value`, `031.zero-form`, `031.pairing`, `031.transpose`, `031.left-radical`, `031.kernel`, `032.form`, `032.rational-diagonal`, `032.degenerate-plane`, `032.kernel-restriction`. Agent: weaker. Proves: a morphism consists of a map of modules and a map of value modules. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T039. Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/BilWform.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/031-bil-wform/.*acceptance-v0' tests/expected.tsv` prints `2`.\n- After the integration task of the milestone, `just run tests/fixed/031-bil-wform/acceptance-v0.cas` prints `pass tests/fixed/031-bil-wform/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit U27: T040
Paths: tests/fixed/032-bilin-module/**, tests/checked/BilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: weaker
- [ ] T040 id = "T040"
    order = 35
    prerequisites = ["T248", "T039", "dzackgarza/lean-categories#280:T40019", "dzackgarza/lean-categories#280:T40009", "dzackgarza/lean-categories#280:T40010", "dzackgarza/lean-categories#280:T49002", "dzackgarza/lean-categories#280:T40012", "dzackgarza/lean-categories#280:T40013", "dzackgarza/lean-categories#280:T40015", "dzackgarza/lean-categories#280:T40017", "dzackgarza/lean-categories#280:T40003", "dzackgarza/lean-categories#280:T40004", "T40019"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-006", "FR-007", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close bilinear forms with fixed values. Role: test. Items: `032.form`, `032.hom`, `032.forget`, `032.fixed-value`, `032.restriction`, `032.symmetric`, `032.radicals`, `032.orthogonal-sum`, `032.orthogonal-complement`, `032.perfect-splitting`, `032.quotient-descent`, `032.coequalizer`, `032.adjoint-endomorphism`, `031.left-adjoint-map`, `031.right-adjoint-map`. Agent: weaker. Proves: a form descends to a quotient exactly by elements of both radicals. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T040. Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/BilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/032-bilin-module/.*acceptance-v0' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/032-bilin-module/acceptance-v0.cas` prints `pass tests/fixed/032-bilin-module/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit U28: T041
Paths: tests/fixed/033-arrows-bilin-module/**, tests/checked/ArrowsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: weaker
- [ ] T041 id = "T041"
    order = 36
    prerequisites = ["T248", "T040", "dzackgarza/lean-categories#280:T40023", "dzackgarza/lean-categories#280:T40020", "dzackgarza/lean-categories#280:T40021", "dzackgarza/lean-categories#280:T40022", "dzackgarza/lean-categories#280:T40011", "dzackgarza/lean-categories#280:T40015", "T40019"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close arrows of forms. Role: test. Items: `033.arrow`, `033.source`, `033.target`, `033.to-module-arrows`, `033.kernel-lift`, `033.image-factorization`, `033.carrier-comparison`, `032.kernel-restriction`, `032.quotient-descent`. Agent: weaker. Proves: kernel, image and coimage of a map of forms over a field. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T041. Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/ArrowsBilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/033-arrows-bilin-module/.*acceptance-v0' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/033-arrows-bilin-module/acceptance-v0.cas` prints `pass tests/fixed/033-arrows-bilin-module/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit U191: T48002
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1.0h
Agent: frontier
- [ ] T48002 id = "T48002"
    order = 37
    prerequisites = ["T40020", "T40021", "T40022", "T039", "T040", "T041", "dzackgarza/lean-cas-dsl-leaves#20:T40017", "T49019"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `033.lift-mono`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.5. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `033-arrows-bilin-module`, `031-bil-wform`, `032-bilin-module` and the runnable examples `033.lift-mono`, `033.lift-change-value`, `033.lift-transport`, `033.arrow`, `031.formed`, `032.form`, `033.to-module-arrows`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.5; Leaves milestone: lean-cas-dsl-leaves 096 v4.5."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.200: Recover the unitary group of a Hermitian form from its adjoint involution
Deliverable: A reader can recover the unitary group of a Hermitian form from its adjoint involution. The worked calculation includes `sesquilinear-forms.hermitian` ([[1,i],[−i,2]] is hermitian over ℤ[i]).
Inspect: Run the worked example for `sesquilinear-forms.hermitian` in `README.md` and compare the result with its independent derivation. Check `sesquilinear-forms.unitary-group` (U(ℤ[i],xȳ) = {±1,±i}), `sesquilinear-forms.adjoint-involution` (For the standard form on ℂ^n φ* = conjugate transpose), `sesquilinear-forms.trace-form` (ℤ[ω], h = xȳ, t = Tr: A2). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U192: T48001
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: weaker
- [ ] T48001 id = "T48001"
    order = 38
    prerequisites = ["dzackgarza/lean-categories#280:T40024", "dzackgarza/lean-categories#280:T40025", "dzackgarza/lean-categories#280:T40026", "T48002"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.200. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.200 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.200; Leaves milestone: lean-cas-dsl-leaves 096 v4.200."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U24: T40023
Paths: tests/fixed/sesquilinear-forms/**, tests/families/sesquilinear-forms.*, tests/generated/sesquilinear-forms.*/**, tests/checked/SesquilinearForms.lean, tests/checked/SesquilinearForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40023 id = "T40023"
    order = 39
    prerequisites = ["dzackgarza/lean-categories#280:T40024", "dzackgarza/lean-categories#280:T40025", "T48001"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the unitary group of a Hermitian form from its adjoint involution (`sesquilinear-forms.hermitian`). Role: test. Items: `sesquilinear-forms.form`, `sesquilinear-forms.hermitian`, `sesquilinear-forms.forget`, `sesquilinear-forms.trace-form`, `sesquilinear-forms.trace-carrier`, `sesquilinear-forms.unitary-group`. Read the entries of these items in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/sesquilinear-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/sesquilinear-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SesquilinearForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SesquilinearForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.200; Leaves milestone: lean-cas-dsl-leaves 096 v4.200."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SesquilinearForms.lean` exits 0; `python3 tests/checked/SesquilinearForms.py` exits 0; `just test-commit` exits 0."

### Unit U25: T40024
Paths: tests/fixed/sesquilinear-forms/**, tests/families/sesquilinear-forms.*, tests/generated/sesquilinear-forms.*/**, tests/checked/SesquilinearForms.lean, tests/checked/SesquilinearForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40024 id = "T40024"
    order = 40
    prerequisites = ["dzackgarza/lean-categories#280:T40026", "T48001"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the unitary group of a Hermitian form from its adjoint involution (`sesquilinear-forms.adjoint-involution`). Role: test. Items: `sesquilinear-forms.adjoint-involution`. Read the entries of these items in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/sesquilinear-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/sesquilinear-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SesquilinearForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SesquilinearForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.200; Leaves milestone: lean-cas-dsl-leaves 096 v4.200."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SesquilinearForms.lean` exits 0; `python3 tests/checked/SesquilinearForms.py` exits 0; `just test-commit` exits 0."

### Unit U29: T40025
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40025 id = "T40025"
    order = 41
    prerequisites = ["T40023", "T40024", "dzackgarza/lean-cas-dsl-leaves#20:T40018", "dzackgarza/lean-cas-dsl-leaves#20:T40019", "T48002"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `sesquilinear-forms.hermitian`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.200. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `sesquilinear-forms` and the runnable examples `sesquilinear-forms.hermitian`, `sesquilinear-forms.unitary-group`, `sesquilinear-forms.adjoint-involution`, `sesquilinear-forms.trace-form`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.200; Leaves milestone: lean-cas-dsl-leaves 096 v4.200."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.6: Construct a symplectic basis and recover the Pfaffian of an alternating form
Deliverable: A reader can construct a symplectic basis and recover the Pfaffian of an alternating form. The worked calculation includes `symplectic-modules.symplectic-basis` ([[0,2],[−2,0]]⊥[[0,3],[−3,0]] has type (1,6)).
Inspect: Run the worked example for `symplectic-modules.symplectic-basis` in `README.md` and compare the result with its independent derivation. Check `symplectic-modules.pfaffian` (pf[[0,a],[−a,0]] = a). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U30: T40026
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40026 id = "T40026"
    order = 42
    prerequisites = ["dzackgarza/lean-categories#280:T40027", "dzackgarza/lean-categories#280:T40028", "T40025"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.6. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.6 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U31: T40027
Paths: tests/fixed/symplectic-modules/**, tests/families/symplectic-modules.*, tests/generated/symplectic-modules.*/**, tests/checked/SymplecticModules.lean, tests/checked/SymplecticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.25h
Agent: standard
- [ ] T40027 id = "T40027"
    order = 43
    prerequisites = ["dzackgarza/lean-categories#280:T40027", "dzackgarza/lean-categories#280:T40028", "T40026"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct a symplectic basis and recover the Pfaffian of an alternating form. Role: test. Items: `symplectic-modules.form`, `symplectic-modules.to-bilinear`, `symplectic-modules.symplectic-basis`, `symplectic-modules.sp-group`, `symplectic-modules.pfaffian`. Read the entries of these items in the category file [symplectic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/symplectic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/symplectic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/symplectic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SymplecticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SymplecticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SymplecticModules.lean` exits 0; `python3 tests/checked/SymplecticModules.py` exits 0; `just test-commit` exits 0."

### Unit U32: T40028
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40028 id = "T40028"
    order = 44
    prerequisites = ["T40027", "dzackgarza/lean-cas-dsl-leaves#20:T40021", "T40025"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `symplectic-modules.symplectic-basis`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.6. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `symplectic-modules` and the runnable examples `symplectic-modules.symplectic-basis`, `symplectic-modules.pfaffian`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.6; Leaves milestone: lean-cas-dsl-leaves 096 v4.6."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.7: Polarize a quadratic map and determine when its refinement is unique
Deliverable: A reader can polarize a quadratic map and determine when its refinement is unique. The worked calculation includes `quadratic-modules.polar` (P(x²) = 2xy).
Inspect: Run the worked example for `quadratic-modules.polar` in `README.md` and compare the result with its independent derivation. Check `quadratic-modules.quadratic-refinement` (The hyperbolic plane over 𝔽_2 has 4 refinements: 3 of Arf invariant 0 and 1 of Arf invariant 1), `quadratic-modules.unique-refinement` (over ℤ the form with Gram matrix [[2,1],[1,2]] has the unique refinement x²+xy+y²), `quadratic-modules.quadratic-map` (q(x,y) = xy on ℤ² has b_q(e_1,e_2) = 1). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U33: T40029
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40029 id = "T40029"
    order = 45
    prerequisites = ["dzackgarza/lean-categories#280:T40029", "dzackgarza/lean-categories#280:T40030", "dzackgarza/lean-categories#280:T40031", "dzackgarza/lean-categories#280:T40032", "T40028"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.7. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.7 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.7; Leaves milestone: lean-cas-dsl-leaves 096 v4.7."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U34: T40030
Paths: tests/fixed/quadratic-modules/**, tests/families/quadratic-modules.*, tests/generated/quadratic-modules.*/**, tests/checked/QuadraticModules.lean, tests/checked/QuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40030 id = "T40030"
    order = 46
    prerequisites = ["dzackgarza/lean-categories#280:T40029", "dzackgarza/lean-categories#280:T40030", "dzackgarza/lean-categories#280:T40031", "T40029"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that polarize a quadratic map and determine when its refinement is unique (`quadratic-modules.polar`). Role: test. Items: `quadratic-modules.quadratic-map`, `quadratic-modules.forget`, `quadratic-modules.representing-module`, `quadratic-modules.polar`, `quadratic-modules.polar-carrier`, `quadratic-modules.diagonal`. Read the entries of these items in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.7; Leaves milestone: lean-cas-dsl-leaves 096 v4.7."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticModules.lean` exits 0; `python3 tests/checked/QuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U35: T40031
Paths: tests/fixed/quadratic-modules/**, tests/families/quadratic-modules.*, tests/generated/quadratic-modules.*/**, tests/checked/QuadraticModules.lean, tests/checked/QuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40031 id = "T40031"
    order = 47
    prerequisites = ["dzackgarza/lean-categories#280:T40031", "dzackgarza/lean-categories#280:T40032", "T40029"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that polarize a quadratic map and determine when its refinement is unique (`quadratic-modules.quadratic-refinement`). Role: test. Items: `quadratic-modules.polar-image`, `quadratic-modules.quadratic-refinement`, `quadratic-modules.unique-refinement`, `quadratic-modules.orthogonal-sum`, `quadratic-modules.base-change`, `quadratic-modules.change-value`. Read the entries of these items in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.7; Leaves milestone: lean-cas-dsl-leaves 096 v4.7."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticModules.lean` exits 0; `python3 tests/checked/QuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U38: T40034
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40034 id = "T40034"
    order = 48
    prerequisites = ["T40030", "T40031", "dzackgarza/lean-cas-dsl-leaves#20:T40023", "dzackgarza/lean-cas-dsl-leaves#20:T40024", "dzackgarza/lean-cas-dsl-leaves#20:T40025", "T40028"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `quadratic-modules.polar`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.7. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `quadratic-modules` and the runnable examples `quadratic-modules.polar`, `quadratic-modules.quadratic-refinement`, `quadratic-modules.unique-refinement`, `quadratic-modules.quadratic-map`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.7; Leaves milestone: lean-cas-dsl-leaves 096 v4.7."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.404: Recover the radical, hyperbolic planes and Clifford algebra of a quadratic module
Deliverable: A reader can recover the radical, hyperbolic planes and Clifford algebra of a quadratic module. The worked calculation includes `quadratic-modules.regular` (xy is regular over ℤ).
Inspect: Run the worked example for `quadratic-modules.regular` in `README.md` and compare the result with its independent derivation. Check `quadratic-modules.hyperbolic` (H(R) = xy), `quadratic-modules.clifford-algebra` (Cl(0) = Λ(M); Cl(−x² over ℝ) = ℂ). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U224: T49020
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49020 id = "T49020"
    order = 49
    prerequisites = ["dzackgarza/lean-categories#280:T49006", "dzackgarza/lean-categories#280:T40033", "dzackgarza/lean-categories#280:T40034", "T40034"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.404. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.404 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.404; Leaves milestone: lean-cas-dsl-leaves 096 v4.404."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U36: T40032
Paths: tests/fixed/quadratic-modules/**, tests/families/quadratic-modules.*, tests/generated/quadratic-modules.*/**, tests/checked/QuadraticModules.lean, tests/checked/QuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40032 id = "T40032"
    order = 50
    prerequisites = ["dzackgarza/lean-categories#280:T49006", "dzackgarza/lean-categories#280:T40033", "dzackgarza/lean-categories#280:T40034", "T49020"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the radical, hyperbolic planes and Clifford algebra of a quadratic module (`quadratic-modules.regular`). Role: test. Items: `quadratic-modules.tensor`, `quadratic-modules.radical`, `quadratic-modules.regular`, `quadratic-modules.isotropic`, `quadratic-modules.hyperbolic`, `quadratic-modules.isometry-group`. Read the entries of these items in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.404; Leaves milestone: lean-cas-dsl-leaves 096 v4.404."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticModules.lean` exits 0; `python3 tests/checked/QuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U37: T40033
Paths: tests/fixed/quadratic-modules/**, tests/families/quadratic-modules.*, tests/generated/quadratic-modules.*/**, tests/checked/QuadraticModules.lean, tests/checked/QuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40033 id = "T40033"
    order = 51
    prerequisites = ["dzackgarza/lean-categories#280:T40034", "T49020"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the radical, hyperbolic planes and Clifford algebra of a quadratic module (`quadratic-modules.clifford-algebra`). Role: test. Items: `quadratic-modules.clifford-algebra`. Read the entries of these items in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.404; Leaves milestone: lean-cas-dsl-leaves 096 v4.404."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticModules.lean` exits 0; `python3 tests/checked/QuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U225: T49021
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49021 id = "T49021"
    order = 52
    prerequisites = ["T40032", "T40033", "dzackgarza/lean-cas-dsl-leaves#20:T49005", "dzackgarza/lean-cas-dsl-leaves#20:T40026", "dzackgarza/lean-cas-dsl-leaves#20:T40027", "T40034"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `quadratic-modules.regular`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.404. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `quadratic-modules` and the runnable examples `quadratic-modules.regular`, `quadratic-modules.hyperbolic`, `quadratic-modules.clifford-algebra`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.404; Leaves milestone: lean-cas-dsl-leaves 096 v4.404."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.8: Compare quadratic spaces by diagonalization, local invariants and the Arf invariant
Deliverable: A reader can compare quadratic spaces by diagonalization, local invariants and the Arf invariant. The worked calculation includes `quadratic-spaces.diagonalize` ([[0,1],[1,0]] over ℚ ≅ ⟨2,−½⟩).
Inspect: Run the worked example for `quadratic-spaces.diagonalize` in `README.md` and compare the result with its independent derivation. Check `quadratic-spaces.hasse-invariant` (s_2(⟨−1,−1⟩) = −1), `quadratic-spaces.arf-invariant` (Arf(xy) = 0, Arf(x²+xy+y²) = 1 over 𝔽_2), `quadratic-spaces.space` ((ℚ²,diag(1,−1)) is a space). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U39: T40035
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40035 id = "T40035"
    order = 53
    prerequisites = ["dzackgarza/lean-categories#280:T40035", "dzackgarza/lean-categories#280:T40036", "dzackgarza/lean-categories#280:T40037", "dzackgarza/lean-categories#280:T40038", "dzackgarza/lean-categories#280:T40039", "dzackgarza/lean-categories#280:T40040", "T49021"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.8. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.8 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U40: T40036
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40036 id = "T40036"
    order = 54
    prerequisites = ["dzackgarza/lean-categories#280:T40035", "dzackgarza/lean-categories#280:T40036", "dzackgarza/lean-categories#280:T40037", "T40035"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compare quadratic spaces by diagonalization, local invariants and the Arf invariant (`quadratic-spaces.diagonalize`). Role: test. Items: `quadratic-spaces.space`, `quadratic-spaces.to-forms`, `quadratic-spaces.to-quadratic`, `quadratic-spaces.bilinear-quadratic`, `quadratic-spaces.diagonalize`, `quadratic-spaces.squareclass`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

### Unit U41: T40037
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40037 id = "T40037"
    order = 55
    prerequisites = ["dzackgarza/lean-categories#280:T40037", "dzackgarza/lean-categories#280:T40038", "T40035"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compare quadratic spaces by diagonalization, local invariants and the Arf invariant (`quadratic-spaces.hasse-invariant`). Role: test. Items: `quadratic-spaces.determinant`, `quadratic-spaces.hilbert-symbol`, `quadratic-spaces.hilbert-realization`, `quadratic-spaces.hasse-invariant`, `quadratic-spaces.clifford-invariant`, `quadratic-spaces.signature`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

### Unit U42: T40038
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
Agent: standard
- [ ] T40038 id = "T40038"
    order = 56
    prerequisites = ["dzackgarza/lean-categories#280:T40038", "dzackgarza/lean-categories#280:T40039", "T40035"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compare quadratic spaces by diagonalization, local invariants and the Arf invariant (`quadratic-spaces.arf-invariant`). Role: test. Items: `quadratic-spaces.definite`, `quadratic-spaces.arf-invariant`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

### Unit U43: T40039
Paths: tests/fixed/quadratic-modules/**, tests/families/quadratic-modules.*, tests/generated/quadratic-modules.*/**, tests/checked/QuadraticModules.lean, tests/checked/QuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40039 id = "T40039"
    order = 57
    prerequisites = ["dzackgarza/lean-categories#280:T40040", "T40035"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compare quadratic spaces by diagonalization, local invariants and the Arf invariant (`quadratic-modules.pfister`). Role: test. Items: `quadratic-modules.pfister`. Read the entries of these items in the category file [quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticModules.lean` exits 0; `python3 tests/checked/QuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U44: T40040
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40040 id = "T40040"
    order = 58
    prerequisites = ["T40036", "T40037", "T40038", "T40039", "dzackgarza/lean-cas-dsl-leaves#20:T40029", "dzackgarza/lean-cas-dsl-leaves#20:T40030", "dzackgarza/lean-cas-dsl-leaves#20:T40031", "dzackgarza/lean-cas-dsl-leaves#20:T40032", "T49021"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `quadratic-spaces.diagonalize`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.8. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `quadratic-spaces`, `quadratic-modules` and the runnable examples `quadratic-spaces.diagonalize`, `quadratic-spaces.hasse-invariant`, `quadratic-spaces.arf-invariant`, `quadratic-spaces.space`, `quadratic-modules.pfister`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.8; Leaves milestone: lean-cas-dsl-leaves 096 v4.8."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.9: Recover quadratic coefficients, the Hessian and discriminants after substitution
Deliverable: A reader can recover quadratic coefficients, the Hessian and discriminants after substitution. The worked calculation includes `based-quadratic-modules.hessian-comparison` (For xy both give [[0,1],[1,0]]).
Inspect: Run the worked example for `based-quadratic-modules.hessian-comparison` in `README.md` and compare the result with its independent derivation. Check `based-quadratic-modules.substitute` (x ↦ x+y in x² gives x²+2xy+y²), `based-quadratic-modules.discriminants` (disc(x²+xy+y²) = −3; disc(x²) = 1), `based-quadratic-modules.coefficients` ((1,1,1) in 2 variables is x²+xy+y²). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U45: T40041
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40041 id = "T40041"
    order = 59
    prerequisites = ["dzackgarza/lean-categories#280:T40041", "dzackgarza/lean-categories#280:T40042", "dzackgarza/lean-categories#280:T40043", "dzackgarza/lean-categories#280:T40044", "T40040"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.9. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.9 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.9; Leaves milestone: lean-cas-dsl-leaves 096 v4.9."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U46: T40042
Paths: tests/fixed/based-quadratic-modules/**, tests/families/based-quadratic-modules.*, tests/generated/based-quadratic-modules.*/**, tests/checked/BasedQuadraticModules.lean, tests/checked/BasedQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40042 id = "T40042"
    order = 60
    prerequisites = ["dzackgarza/lean-categories#280:T40041", "dzackgarza/lean-categories#280:T40042", "T40041"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover quadratic coefficients, the Hessian and discriminants after substitution (`based-quadratic-modules.hessian-comparison`). Role: test. Items: `based-quadratic-modules.coefficients`, `based-quadratic-modules.forget-basis`, `based-quadratic-modules.to-polynomials`, `based-quadratic-modules.hessian`, `based-quadratic-modules.hessian-comparison`, `based-quadratic-modules.evaluate`. Read the entries of these items in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.9; Leaves milestone: lean-cas-dsl-leaves 096 v4.9."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedQuadraticModules.lean` exits 0; `python3 tests/checked/BasedQuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U47: T40043
Paths: tests/fixed/based-quadratic-modules/**, tests/families/based-quadratic-modules.*, tests/generated/based-quadratic-modules.*/**, tests/checked/BasedQuadraticModules.lean, tests/checked/BasedQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40043 id = "T40043"
    order = 61
    prerequisites = ["dzackgarza/lean-categories#280:T40042", "dzackgarza/lean-categories#280:T40043", "dzackgarza/lean-categories#280:T40044", "T40041"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover quadratic coefficients, the Hessian and discriminants after substitution (`based-quadratic-modules.substitute`). Role: test. Items: `based-quadratic-modules.substitute`, `based-quadratic-modules.content`, `based-quadratic-modules.discriminants`, `based-quadratic-modules.adjoint`, `based-quadratic-modules.represent-coprime`, `based-quadratic-modules.ternary-xi`. Read the entries of these items in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.9; Leaves milestone: lean-cas-dsl-leaves 096 v4.9."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedQuadraticModules.lean` exits 0; `python3 tests/checked/BasedQuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U51: T40047
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40047 id = "T40047"
    order = 62
    prerequisites = ["T40042", "T40043", "dzackgarza/lean-cas-dsl-leaves#20:T40034", "dzackgarza/lean-cas-dsl-leaves#20:T40035", "T40040"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `based-quadratic-modules.hessian-comparison`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.9. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `based-quadratic-modules` and the runnable examples `based-quadratic-modules.hessian-comparison`, `based-quadratic-modules.substitute`, `based-quadratic-modules.discriminants`, `based-quadratic-modules.coefficients`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.9; Leaves milestone: lean-cas-dsl-leaves 096 v4.9."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.405: Transform symmetric and alternating Gram matrices by congruence and recover their invariants
Deliverable: A reader can transform symmetric and alternating Gram matrices by congruence and recover their invariants. The worked calculation includes `matrices-r.congruence-gram` (G = 1_2, B = [[1,1],[0,1]]: BᵀB = [[1,1],[1,2]]).
Inspect: Run the worked example for `matrices-r.congruence-gram` in `README.md` and compare the result with its independent derivation. Check `matrices-r.pfaffian` (Pf [[0,3],[−3,0]] = 3), `matrices-r.gram-schmidt` ((1,1),(1,0) ↦ (1,1),(1/2,−1/2), μ_21 = 1/2), `matrices-r.symmetric-diagonalization` ([[1,2],[2,1]] = LDLᵀ with L = [[1,0],[2,1]], D = diag(1,−3)). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U226: T49022
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49022 id = "T49022"
    order = 63
    prerequisites = ["dzackgarza/lean-categories#280:T40045", "dzackgarza/lean-categories#280:T40046", "T40047"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.405. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.405 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.405; Leaves milestone: lean-cas-dsl-leaves 096 v4.405."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U48: T40044
Paths: tests/fixed/matrices-r/**, tests/families/matrices-r.*, tests/generated/matrices-r.*/**, tests/checked/MatricesR.lean, tests/checked/MatricesR.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40044 id = "T40044"
    order = 64
    prerequisites = ["dzackgarza/lean-categories#280:T40045", "dzackgarza/lean-categories#280:T40046", "T49022"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that transform symmetric and alternating Gram matrices by congruence and recover their invariants (`matrices-r.congruence-gram`). Role: test. Items: `matrices-r.congruence-gram`, `matrices-r.symmetric-diagonalization`, `matrices-r.alternating-normal-form`, `matrices-r.pfaffian`, `matrices-r.positive-definite`, `matrices-r.cholesky`. Read the entries of these items in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/matrices-r/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/matrices-r/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/MatricesR.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/MatricesR.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.405; Leaves milestone: lean-cas-dsl-leaves 096 v4.405."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/MatricesR.lean` exits 0; `python3 tests/checked/MatricesR.py` exits 0; `just test-commit` exits 0."

### Unit U49: T40045
Paths: tests/fixed/matrices-r/**, tests/families/matrices-r.*, tests/generated/matrices-r.*/**, tests/checked/MatricesR.lean, tests/checked/MatricesR.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.0h
Agent: standard
- [ ] T40045 id = "T40045"
    order = 65
    prerequisites = ["dzackgarza/lean-categories#280:T40046", "T49022"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that transform symmetric and alternating Gram matrices by congruence and recover their invariants (`matrices-r.gram-schmidt`). Role: test. Items: `matrices-r.gram-schmidt`, `matrices-r.lll`. Read the entries of these items in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/matrices-r/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/matrices-r/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/MatricesR.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/MatricesR.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.405; Leaves milestone: lean-cas-dsl-leaves 096 v4.405."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/MatricesR.lean` exits 0; `python3 tests/checked/MatricesR.py` exits 0; `just test-commit` exits 0."

### Unit U227: T49023
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49023 id = "T49023"
    order = 66
    prerequisites = ["T40044", "T40045", "dzackgarza/lean-cas-dsl-leaves#20:T40036", "T40047"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `matrices-r.congruence-gram`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.405. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `matrices-r` and the runnable examples `matrices-r.congruence-gram`, `matrices-r.pfaffian`, `matrices-r.gram-schmidt`, `matrices-r.symmetric-diagonalization`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.405; Leaves milestone: lean-cas-dsl-leaves 096 v4.405."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.406: Recover orthogonal and positive factors by QR and polar decomposition
Deliverable: A reader can recover orthogonal and positive factors by QR and polar decomposition. The worked calculation includes `matrices-r.qr` ([[3],[4]] = (3/5,4/5)ᵀ·[5]).
Inspect: Run the worked example for `matrices-r.qr` in `README.md` and compare the result with its independent derivation. Check `matrices-r.principal-square-root` ([[4,0],[0,9]] ↦ diag(2,3)), `matrices-r.polar-decomposition` ([−2] = (−1)·2), `matrices-r.hadamard-bound` (|det [[1,2],[3,4]]| = 2 ≤ √5·5). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U228: T49024
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49024 id = "T49024"
    order = 67
    prerequisites = ["dzackgarza/lean-categories#280:T49007", "T49023"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.406. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.406 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.406; Leaves milestone: lean-cas-dsl-leaves 096 v4.405."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U209: T49005
Paths: tests/fixed/matrices-r/**, tests/families/matrices-r.*, tests/generated/matrices-r.*/**, tests/checked/MatricesR.lean, tests/checked/MatricesR.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
Agent: standard
- [ ] T49005 id = "T49005"
    order = 68
    prerequisites = ["dzackgarza/lean-categories#280:T49007", "T49024"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover orthogonal and positive factors by QR and polar decomposition (`matrices-r.qr`). Role: test. Items: `matrices-r.qr`, `matrices-r.schur-decomposition`, `matrices-r.principal-square-root`, `matrices-r.polar-decomposition`. Read the entries of these items in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/matrices-r/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/matrices-r/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/MatricesR.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/MatricesR.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.406; Leaves milestone: lean-cas-dsl-leaves 096 v4.405."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/MatricesR.lean` exits 0; `python3 tests/checked/MatricesR.py` exits 0; `just test-commit` exits 0."

### Unit U50: T40046
Paths: tests/fixed/matrices-r/**, tests/families/matrices-r.*, tests/generated/matrices-r.*/**, tests/checked/MatricesR.lean, tests/checked/MatricesR.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40046 id = "T40046"
    order = 69
    prerequisites = ["dzackgarza/lean-categories#280:T49007", "T49024"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover orthogonal and positive factors by QR and polar decomposition (`matrices-r.hadamard-bound`). Role: test. Items: `matrices-r.hadamard-bound`. Read the entries of these items in the category file [matrices-r](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/matrices-r.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/matrices-r/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/matrices-r/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/MatricesR.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/MatricesR.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.406; Leaves milestone: lean-cas-dsl-leaves 096 v4.405."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/MatricesR.lean` exits 0; `python3 tests/checked/MatricesR.py` exits 0; `just test-commit` exits 0."

### Unit U229: T49025
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49025 id = "T49025"
    order = 70
    prerequisites = ["T49005", "T40046", "T49023"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `matrices-r.qr`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Use the contract and backend revisions already pinned for v4.405. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `matrices-r` and the runnable examples `matrices-r.qr`, `matrices-r.principal-square-root`, `matrices-r.polar-decomposition`, `matrices-r.hadamard-bound`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.406; Leaves milestone: lean-cas-dsl-leaves 096 v4.405."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.10: Determine whether a sum of squares exists and exhibit a representation
Deliverable: A reader can determine whether a sum of squares exists and exhibit a representation. The worked calculation includes `sums-of-squares.decision` (7 is not a sum of three squares).
Inspect: Run the worked example for `sums-of-squares.decision` in `README.md` and compare the result with its independent derivation. Check `sums-of-squares.solution` (106 = 5² + 9²). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U52: T40048
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40048 id = "T40048"
    order = 71
    prerequisites = ["dzackgarza/lean-categories#280:T40047", "T49025"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.10. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.10 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.10; Leaves milestone: lean-cas-dsl-leaves 096 v4.10."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U53: T40049
Paths: tests/fixed/sums-of-squares/**, tests/families/sums-of-squares.*, tests/generated/sums-of-squares.*/**, tests/checked/SumsOfSquares.lean, tests/checked/SumsOfSquares.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
Agent: standard
- [ ] T40049 id = "T40049"
    order = 72
    prerequisites = ["dzackgarza/lean-categories#280:T40047", "T40048"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that determine whether a sum of squares exists and exhibit a representation. Role: test. Items: `sums-of-squares.decision`, `sums-of-squares.solution`. Read the entries of these items in the category file [sums-of-squares](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sums-of-squares.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/sums-of-squares/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/sums-of-squares/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SumsOfSquares.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SumsOfSquares.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.10; Leaves milestone: lean-cas-dsl-leaves 096 v4.10."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SumsOfSquares.lean` exits 0; `python3 tests/checked/SumsOfSquares.py` exits 0; `just test-commit` exits 0."

### Unit U54: T40050
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40050 id = "T40050"
    order = 73
    prerequisites = ["T40049", "dzackgarza/lean-cas-dsl-leaves#20:T40038", "T49025"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `sums-of-squares.decision`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.10. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `sums-of-squares` and the runnable examples `sums-of-squares.decision`, `sums-of-squares.solution`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.10; Leaves milestone: lean-cas-dsl-leaves 096 v4.10."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.30: Find the saturation of a subobject with a form and test isotropy
Deliverable: A reader can find the saturation of a subobject with a form and test isotropy. The worked calculation includes `050.orthogonal-lift` (In ⟨1,1⟩, (ℤ(1,1))^⊥ = ℤ(1,−1)).
Inspect: Run the worked example for `050.orthogonal-lift` in `README.md` and compare the result with its independent derivation. Check `050.saturation` (sat(ℤ(2,4)) = ℤ(1,2)), `050.isotropic` (ℤe in U is totally isotropic), `050.subobject` (⟨4⟩ → ⟨1⟩, x ↦ 2x is a subobject). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U55: T40051
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40051 id = "T40051"
    order = 74
    prerequisites = ["dzackgarza/lean-categories#280:T40048", "dzackgarza/lean-categories#280:T40049", "dzackgarza/lean-categories#280:T40050", "T40050"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.30. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.30 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.30; Leaves milestone: lean-cas-dsl-leaves 096 v4.30."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U56: T40052
Paths: tests/fixed/050-subobjects-bilin-module/**, tests/families/050.*, tests/generated/050.*/**, tests/checked/SubobjectsBilinModule.lean, tests/checked/SubobjectsBilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40052 id = "T40052"
    order = 75
    prerequisites = ["dzackgarza/lean-categories#280:T40048", "dzackgarza/lean-categories#280:T40049", "T40051"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that find the saturation of a subobject with a form and test isotropy (`050.subobject`). Role: test. Items: `050.subobject`, `050.inclusion`, `050.domain`, `050.domain-comparison`, `050.to-module-subobjects`, `050.meet-join`. Read the entries of these items in the category file [050-subobjects-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/050-subobjects-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/050-subobjects-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/050-subobjects-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SubobjectsBilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SubobjectsBilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.30; Leaves milestone: lean-cas-dsl-leaves 096 v4.30."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SubobjectsBilinModule.lean` exits 0; `python3 tests/checked/SubobjectsBilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U57: T40053
Paths: tests/fixed/050-subobjects-bilin-module/**, tests/families/050.*, tests/generated/050.*/**, tests/checked/SubobjectsBilinModule.lean, tests/checked/SubobjectsBilinModule.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: standard
- [ ] T40053 id = "T40053"
    order = 76
    prerequisites = ["dzackgarza/lean-categories#280:T40049", "dzackgarza/lean-categories#280:T40050", "T40051"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that find the saturation of a subobject with a form and test isotropy (`050.orthogonal-lift`). Role: test. Items: `050.inverse-image`, `050.orthogonal-lift`, `050.change-lifts`, `050.saturation`, `050.isotropic`. Read the entries of these items in the category file [050-subobjects-bilin-module](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/050-subobjects-bilin-module.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/050-subobjects-bilin-module/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/050-subobjects-bilin-module/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SubobjectsBilinModule.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SubobjectsBilinModule.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.30; Leaves milestone: lean-cas-dsl-leaves 096 v4.30."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SubobjectsBilinModule.lean` exits 0; `python3 tests/checked/SubobjectsBilinModule.py` exits 0; `just test-commit` exits 0."

### Unit U59: T066
Paths: tests/fixed/050-subobjects-bilin-module/**, tests/checked/SubobjectsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
Agent: weaker
- [ ] T066 id = "T066"
    order = 77
    prerequisites = ["T248", "T041", "dzackgarza/lean-categories#280:T40050", "dzackgarza/lean-categories#280:T40048", "dzackgarza/lean-categories#280:T40049", "dzackgarza/lean-categories#280:T40021", "T40051"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close subobjects of modules with a form. Role: test. Items: `050.subobject`, `050.domain`, `050.inclusion`, `050.domain-comparison`, `050.to-module-subobjects`, `050.meet-join`, `050.orthogonal-lift`, `050.isotropic`, `033.lift-mono`. Agent: weaker. Proves: every submodule has exactly one form that makes its inclusion isometric. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T066. Formal milestone: lean-categories 017 v4.30; Leaves milestone: lean-cas-dsl-leaves 096 v4.30."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/SubobjectsBilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/050-subobjects-bilin-module/.*acceptance-v0' tests/expected.tsv` prints `2`.\n- After the integration task of the milestone, `just run tests/fixed/050-subobjects-bilin-module/acceptance-v0.cas` prints `pass tests/fixed/050-subobjects-bilin-module/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit U193: T48004
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1.0h
Agent: frontier
- [ ] T48004 id = "T48004"
    order = 78
    prerequisites = ["T40052", "T40053", "T066", "dzackgarza/lean-cas-dsl-leaves#20:T40040", "dzackgarza/lean-cas-dsl-leaves#20:T40041", "T40050"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `050.orthogonal-lift`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.30. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `050-subobjects-bilin-module`, `033-arrows-bilin-module` and the runnable examples `050.orthogonal-lift`, `050.saturation`, `050.isotropic`, `050.subobject`, `050.inverse-image`, `033.lift-mono`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.30; Leaves milestone: lean-cas-dsl-leaves 096 v4.30."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.31: Compare the index and relative discriminant of two lattices in a rational space
Deliverable: A reader can compare the index and relative discriminant of two lattices in a rational space. The worked calculation includes `rational-lattices.dual` ((2ℤ)^# = ½ℤ in ⟨1⟩).
Inspect: Run the worked example for `rational-lattices.dual` in `README.md` and compare the result with its independent derivation. Check `rational-lattices.relative-discriminant` (A1 with I = 2ℤ has A^I = 0), `rational-lattices.index` ([ℤ²:D2] = 2ℤ), `rational-lattices.ambient` (L and 2L have the same ambient). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U61: T40056
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40056 id = "T40056"
    order = 79
    prerequisites = ["dzackgarza/lean-categories#280:T40052", "dzackgarza/lean-categories#280:T40053", "dzackgarza/lean-categories#280:T40054", "dzackgarza/lean-categories#280:T40055", "dzackgarza/lean-categories#280:T40056", "T48004"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.31. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.31 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.31; Leaves milestone: lean-cas-dsl-leaves 096 v4.31."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U62: T40057
Paths: tests/fixed/rational-lattices/**, tests/families/rational-lattices.*, tests/generated/rational-lattices.*/**, tests/checked/RationalLattices.lean, tests/checked/RationalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40057 id = "T40057"
    order = 80
    prerequisites = ["dzackgarza/lean-categories#280:T40052", "dzackgarza/lean-categories#280:T40053", "dzackgarza/lean-categories#280:T40054", "T40056"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compare the index and relative discriminant of two lattices in a rational space (`rational-lattices.dual`). Role: test. Items: `rational-lattices.lattice`, `rational-lattices.ambient`, `rational-lattices.to-modules`, `rational-lattices.equal`, `rational-lattices.dual`, `rational-lattices.sum`. Read the entries of these items in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/rational-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/rational-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/RationalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/RationalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.31; Leaves milestone: lean-cas-dsl-leaves 096 v4.31."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/RationalLattices.lean` exits 0; `python3 tests/checked/RationalLattices.py` exits 0; `just test-commit` exits 0."

### Unit U63: T40058
Paths: tests/fixed/rational-lattices/**, tests/families/rational-lattices.*, tests/generated/rational-lattices.*/**, tests/checked/RationalLattices.lean, tests/checked/RationalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40058 id = "T40058"
    order = 81
    prerequisites = ["dzackgarza/lean-categories#280:T40054", "dzackgarza/lean-categories#280:T40055", "T40056"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compare the index and relative discriminant of two lattices in a rational space (`rational-lattices.relative-discriminant`). Role: test. Items: `rational-lattices.relative-discriminant`, `rational-lattices.scale`, `rational-lattices.i-modular`, `rational-lattices.integral`, `rational-lattices.scale-space`, `rational-lattices.index`. Read the entries of these items in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/rational-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/rational-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/RationalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/RationalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.31; Leaves milestone: lean-cas-dsl-leaves 096 v4.31."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/RationalLattices.lean` exits 0; `python3 tests/checked/RationalLattices.py` exits 0; `just test-commit` exits 0."

### Unit U64: T40059
Paths: tests/fixed/rational-lattices/**, tests/families/rational-lattices.*, tests/generated/rational-lattices.*/**, tests/checked/RationalLattices.lean, tests/checked/RationalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40059 id = "T40059"
    order = 82
    prerequisites = ["dzackgarza/lean-categories#280:T40056", "T40056"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compare the index and relative discriminant of two lattices in a rational space (`rational-lattices.determinant-class`). Role: test. Items: `rational-lattices.determinant-class`. Read the entries of these items in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/rational-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/rational-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/RationalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/RationalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.31; Leaves milestone: lean-cas-dsl-leaves 096 v4.31."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/RationalLattices.lean` exits 0; `python3 tests/checked/RationalLattices.py` exits 0; `just test-commit` exits 0."

### Unit U65: T40060
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40060 id = "T40060"
    order = 83
    prerequisites = ["T40057", "T40058", "T40059", "dzackgarza/lean-cas-dsl-leaves#20:T40044", "dzackgarza/lean-cas-dsl-leaves#20:T40045", "dzackgarza/lean-cas-dsl-leaves#20:T40046", "T48004"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `rational-lattices.dual`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.31. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `rational-lattices` and the runnable examples `rational-lattices.dual`, `rational-lattices.relative-discriminant`, `rational-lattices.index`, `rational-lattices.ambient`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.31; Leaves milestone: lean-cas-dsl-leaves 096 v4.31."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.407: Recover a maximal lattice from local modifications and neighbours
Deliverable: A reader can recover a maximal lattice from local modifications and neighbours. The worked calculation includes `rational-lattices.dual-localization` (At p = 3, A1^#⊗ℤ_3 = A1⊗ℤ_3).
Inspect: Run the worked example for `rational-lattices.dual-localization` in `README.md` and compare the result with its independent derivation. Check `rational-lattices.neighbours` (The 2-neighbours of ℤ^8 with respect to (1^8) include E8), `rational-lattices.maximal` (E8 is maximal for 𝔞 = ℤ). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U230: T49026
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49026 id = "T49026"
    order = 84
    prerequisites = ["dzackgarza/lean-categories#280:T49008", "dzackgarza/lean-categories#280:T40057", "T40060"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.407. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.407 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.407; Leaves milestone: lean-cas-dsl-leaves 096 v4.407."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U210: T49006
Paths: tests/fixed/rational-lattices/**, tests/families/rational-lattices.*, tests/generated/rational-lattices.*/**, tests/checked/RationalLattices.lean, tests/checked/RationalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.25h
Agent: standard
- [ ] T49006 id = "T49006"
    order = 85
    prerequisites = ["dzackgarza/lean-categories#280:T49008", "dzackgarza/lean-categories#280:T40057", "T49026"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover a maximal lattice from local modifications and neighbours. Role: test. Items: `rational-lattices.localize`, `rational-lattices.dual-localization`, `rational-lattices.local-modification`, `rational-lattices.neighbours`, `rational-lattices.maximal`. Read the entries of these items in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/rational-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/rational-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/RationalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/RationalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.407; Leaves milestone: lean-cas-dsl-leaves 096 v4.407."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/RationalLattices.lean` exits 0; `python3 tests/checked/RationalLattices.py` exits 0; `just test-commit` exits 0."

### Unit U231: T49027
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49027 id = "T49027"
    order = 86
    prerequisites = ["T49006", "dzackgarza/lean-cas-dsl-leaves#20:T40047", "T40060"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `rational-lattices.dual-localization`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.407. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `rational-lattices` and the runnable examples `rational-lattices.dual-localization`, `rational-lattices.neighbours`, `rational-lattices.maximal`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.407; Leaves milestone: lean-cas-dsl-leaves 096 v4.407."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.32: Recover the pairing of a finite quadratic module and its action in the Weil representation
Deliverable: A reader can recover the pairing of a finite quadratic module and its action in the Weil representation. The worked calculation includes `finite-quadratic-modules.bilinear-of-quadratic` (q(1) = 2/3 on ℤ/3 ↦ b(1,1) = 2/3).
Inspect: Run the worked example for `finite-quadratic-modules.bilinear-of-quadratic` in `README.md` and compare the result with its independent derivation. Check `finite-quadratic-modules.isotropic-submodules` (u(2) has isotropic H = 0, ⟨e⟩, ⟨f⟩), `finite-quadratic-modules.weil-representation` (For A = 0 it is trivial), `finite-quadratic-modules.quadratic` ((ℤ/2, x²/2 mod 2) has b(1,1) = ½). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U66: T40061
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40061 id = "T40061"
    order = 87
    prerequisites = ["dzackgarza/lean-categories#280:T40058", "dzackgarza/lean-categories#280:T40059", "dzackgarza/lean-categories#280:T40060", "dzackgarza/lean-categories#280:T40061", "T49027"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.32. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.32 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.32; Leaves milestone: lean-cas-dsl-leaves 096 v4.32."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U67: T40062
Paths: tests/fixed/finite-quadratic-modules/**, tests/families/finite-quadratic-modules.*, tests/generated/finite-quadratic-modules.*/**, tests/checked/FiniteQuadraticModules.lean, tests/checked/FiniteQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40062 id = "T40062"
    order = 88
    prerequisites = ["dzackgarza/lean-categories#280:T40058", "dzackgarza/lean-categories#280:T40059", "dzackgarza/lean-categories#280:T40060", "T40061"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the pairing of a finite quadratic module and its action in the Weil representation (`finite-quadratic-modules.bilinear-of-quadratic`). Role: test. Items: `finite-quadratic-modules.bilinear`, `finite-quadratic-modules.quadratic`, `finite-quadratic-modules.bilinear-of-quadratic`, `finite-quadratic-modules.to-modules`, `finite-quadratic-modules.primary`, `finite-quadratic-modules.length`. Read the entries of these items in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/finite-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/finite-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/FiniteQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/FiniteQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.32; Leaves milestone: lean-cas-dsl-leaves 096 v4.32."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/FiniteQuadraticModules.lean` exits 0; `python3 tests/checked/FiniteQuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U68: T40063
Paths: tests/fixed/finite-quadratic-modules/**, tests/families/finite-quadratic-modules.*, tests/generated/finite-quadratic-modules.*/**, tests/checked/FiniteQuadraticModules.lean, tests/checked/FiniteQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40063 id = "T40063"
    order = 89
    prerequisites = ["dzackgarza/lean-categories#280:T40060", "dzackgarza/lean-categories#280:T40061", "T40061"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the pairing of a finite quadratic module and its action in the Weil representation (`finite-quadratic-modules.isotropic-submodules`). Role: test. Items: `finite-quadratic-modules.orthogonal-submodule`, `finite-quadratic-modules.isotropic-submodules`, `finite-quadratic-modules.orthogonal-group`, `finite-quadratic-modules.sum-and-twist`, `finite-quadratic-modules.gauss-sum`, `finite-quadratic-modules.weil-representation`. Read the entries of these items in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/finite-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/finite-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/FiniteQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/FiniteQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.32; Leaves milestone: lean-cas-dsl-leaves 096 v4.32."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/FiniteQuadraticModules.lean` exits 0; `python3 tests/checked/FiniteQuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U69: T40064
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40064 id = "T40064"
    order = 90
    prerequisites = ["T40062", "T40063", "dzackgarza/lean-cas-dsl-leaves#20:T40049", "dzackgarza/lean-cas-dsl-leaves#20:T40050", "dzackgarza/lean-cas-dsl-leaves#20:T40051", "T49027"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `finite-quadratic-modules.bilinear-of-quadratic`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.32. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `finite-quadratic-modules` and the runnable examples `finite-quadratic-modules.bilinear-of-quadratic`, `finite-quadratic-modules.isotropic-submodules`, `finite-quadratic-modules.weil-representation`, `finite-quadratic-modules.quadratic`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.32; Leaves milestone: lean-cas-dsl-leaves 096 v4.32."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.33: Recover a lattice’s rational form and its even sublattice
Deliverable: A reader can recover a lattice’s rational form and its even sublattice. The worked calculation includes `034.rational-space` (A1 ⊗ ℚ = ⟨2⟩).
Inspect: Run the worked example for `034.rational-space` in `README.md` and compare the result with its independent derivation. Check `034.norm` (In A2 the norm of e_1+e_2 is 2), `034.even-sublattice` (The even sublattice of ⟨1⟩^{⊥n} is D_n), `034.lattice` ((ℤ, 2xy) is a lattice). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U70: T40065
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40065 id = "T40065"
    order = 91
    prerequisites = ["dzackgarza/lean-categories#280:T40062", "dzackgarza/lean-categories#280:T40063", "dzackgarza/lean-categories#280:T40064", "T40064"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.33. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.33 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.33; Leaves milestone: lean-cas-dsl-leaves 096 v4.33."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U71: T40066
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40066 id = "T40066"
    order = 92
    prerequisites = ["dzackgarza/lean-categories#280:T40062", "dzackgarza/lean-categories#280:T40063", "T40065"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover a lattice’s rational form and its even sublattice (`034.rational-space`). Role: test. Items: `034.lattice`, `034.forget-form`, `034.injective`, `034.rank`, `034.underlying-cardinality`, `034.rational-space`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.33; Leaves milestone: lean-cas-dsl-leaves 096 v4.33."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U72: T40067
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40067 id = "T40067"
    order = 93
    prerequisites = ["dzackgarza/lean-categories#280:T40063", "dzackgarza/lean-categories#280:T40064", "T40065"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover a lattice’s rational form and its even sublattice (`034.norm`). Role: test. Items: `034.to-rational-lattices`, `034.rational-space-comparison`, `034.norm`, `034.even`, `034.to-even-quadratic`, `034.even-sublattice`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.33; Leaves milestone: lean-cas-dsl-leaves 096 v4.33."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U75: T40070
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40070 id = "T40070"
    order = 94
    prerequisites = ["T40066", "T40067", "dzackgarza/lean-cas-dsl-leaves#20:T40053", "dzackgarza/lean-cas-dsl-leaves#20:T40054", "T40064"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `034.rational-space`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.33. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `034-integral-lattice` and the runnable examples `034.rational-space`, `034.norm`, `034.even-sublattice`, `034.lattice`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.33; Leaves milestone: lean-cas-dsl-leaves 096 v4.33."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.408: Compute the discriminant form and determinant from the metric dual of an integral lattice
Deliverable: A reader can compute the discriminant form and determinant from the metric dual of an integral lattice. The worked calculation includes `034.metric-dual` (A1^# = ½A1 and N = ½ at the generator).
Inspect: Run the worked example for `034.metric-dual` in `README.md` and compare the result with its independent derivation. Check `034.discriminant-quadratic-form` (A1: q_A(generator) = ½ mod 2; E7: 3/2 mod 2), `034.determinant` (det E8 = 1, det A_n = n+1, det D_n = 4), `034.unimodular` (E8 and U are unimodular). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U232: T49028
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49028 id = "T49028"
    order = 95
    prerequisites = ["dzackgarza/lean-categories#280:T40065", "dzackgarza/lean-categories#280:T40066", "T40070"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.408. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.408 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.408; Leaves milestone: lean-cas-dsl-leaves 096 v4.408."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U73: T40068
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40068 id = "T40068"
    order = 96
    prerequisites = ["dzackgarza/lean-categories#280:T40065", "dzackgarza/lean-categories#280:T40066", "T49028"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compute the discriminant form and determinant from the metric dual of an integral lattice (`034.metric-dual`). Role: test. Items: `034.metric-dual`, `034.dual-comparison`, `034.discriminant-group`, `034.discriminant-bilinear-form`, `034.discriminant-quadratic-form`, `034.discriminant-form-arrows`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.408; Leaves milestone: lean-cas-dsl-leaves 096 v4.408."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U74: T40069
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
Agent: standard
- [ ] T40069 id = "T40069"
    order = 97
    prerequisites = ["dzackgarza/lean-categories#280:T40066", "T49028"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compute the discriminant form and determinant from the metric dual of an integral lattice (`034.determinant`). Role: test. Items: `034.determinant`, `034.unimodular`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.408; Leaves milestone: lean-cas-dsl-leaves 096 v4.408."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U233: T49029
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49029 id = "T49029"
    order = 98
    prerequisites = ["T40068", "T40069", "dzackgarza/lean-cas-dsl-leaves#20:T49006", "dzackgarza/lean-cas-dsl-leaves#20:T40055", "dzackgarza/lean-cas-dsl-leaves#20:T40056", "T40070"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `034.metric-dual`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.408. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `034-integral-lattice` and the runnable examples `034.metric-dual`, `034.discriminant-quadratic-form`, `034.determinant`, `034.unimodular`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.408; Leaves milestone: lean-cas-dsl-leaves 096 v4.408."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.34: Check characteristic-vector congruences and level in an orthogonal sum
Deliverable: A reader can check characteristic-vector congruences and level in an orthogonal sum. The worked calculation includes `034.characteristic-vector` (For ⟨1⟩^{⊥8}, w = (1,…,1), N(w) = 8 ≡ 8).
Inspect: Run the worked example for `034.characteristic-vector` in `README.md` and compare the result with its independent derivation. Check `034.level` (level A1 = 4, level A2 = 3, level E8 = 1), `034.odd-unimodular` (U ⊥ ⟨1⟩ ≅ I_{2,1}). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U76: T40071
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40071 id = "T40071"
    order = 99
    prerequisites = ["dzackgarza/lean-categories#280:T40067", "dzackgarza/lean-categories#280:T40068", "T49029"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.34. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.34 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.34; Leaves milestone: lean-cas-dsl-leaves 096 v4.34."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U77: T40072
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40072 id = "T40072"
    order = 100
    prerequisites = ["dzackgarza/lean-categories#280:T40067", "dzackgarza/lean-categories#280:T40068", "T40071"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that check characteristic-vector congruences and level in an orthogonal sum (`034.characteristic-vector`). Role: test. Items: `034.characteristic-vector`, `034.elementary`, `034.level`, `034.orthogonal-sum`, `034.rank-one`, `034.hyperbolic-plane`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.34; Leaves milestone: lean-cas-dsl-leaves 096 v4.34."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U78: T40073
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40073 id = "T40073"
    order = 101
    prerequisites = ["dzackgarza/lean-categories#280:T40068", "T40071"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that check characteristic-vector congruences and level in an orthogonal sum (`034.odd-unimodular`). Role: test. Items: `034.odd-unimodular`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.34; Leaves milestone: lean-cas-dsl-leaves 096 v4.34."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U81: T40076
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40076 id = "T40076"
    order = 102
    prerequisites = ["T40072", "T40073", "dzackgarza/lean-cas-dsl-leaves#20:T40058", "T49029"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `034.characteristic-vector`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.34. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `034-integral-lattice` and the runnable examples `034.characteristic-vector`, `034.level`, `034.odd-unimodular`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.34; Leaves milestone: lean-cas-dsl-leaves 096 v4.34."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.409: Recover primitive glue and construct an even overlattice from isotropic data
Deliverable: A reader can recover primitive glue and construct an even overlattice from isotropic data. The worked calculation includes `034.primitive-glue` (E7 and A1 in E8: q_{E7} = 3/2 = −½ mod 2).
Inspect: Run the worked example for `034.primitive-glue` in `README.md` and compare the result with its independent derivation. Check `034.glue` (A2⊥E6 glued along ℤ/3 is E8), `034.maximal-overlattice` (A maximal even overlattice of A1^{⊥8} is E8). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U234: T49030
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49030 id = "T49030"
    order = 103
    prerequisites = ["dzackgarza/lean-categories#280:T49009", "dzackgarza/lean-categories#280:T40069", "dzackgarza/lean-categories#280:T40070", "T40076"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.409. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.409 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.409; Leaves milestone: lean-cas-dsl-leaves 096 v4.409."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U211: T49007
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.25h
Agent: standard
- [ ] T49007 id = "T49007"
    order = 104
    prerequisites = ["dzackgarza/lean-categories#280:T49009", "dzackgarza/lean-categories#280:T40069", "T49030"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover primitive glue and construct an even overlattice from isotropic data (`034.primitive-glue`). Role: test. Items: `034.primitive`, `034.orthogonal-complement` (name `OrthogonalComplement(B, N)`), `034.overlattice`, `034.primitive-glue`, `034.even-overlattice`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.409; Leaves milestone: lean-cas-dsl-leaves 096 v4.409."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U79: T40074
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.0h
Agent: standard
- [ ] T40074 id = "T40074"
    order = 105
    prerequisites = ["dzackgarza/lean-categories#280:T40069", "dzackgarza/lean-categories#280:T40070", "T49030"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover primitive glue and construct an even overlattice from isotropic data (`034.glue`). Role: test. Items: `034.glue`, `034.maximal-overlattice`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.409; Leaves milestone: lean-cas-dsl-leaves 096 v4.409."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U235: T49031
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49031 id = "T49031"
    order = 106
    prerequisites = ["T49007", "T40074", "dzackgarza/lean-cas-dsl-leaves#20:T40059", "dzackgarza/lean-cas-dsl-leaves#20:T40060", "T40076"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `034.primitive-glue`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.409. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `034-integral-lattice` and the runnable examples `034.primitive-glue`, `034.glue`, `034.maximal-overlattice`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.409; Leaves milestone: lean-cas-dsl-leaves 096 v4.409."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.410: Construct the root lattice, its dual and the reflection subgroup of its orthogonal group
Deliverable: A reader can construct the root lattice, its dual and the reflection subgroup of its orthogonal group. The worked calculation includes `034.reflection` (In A2, s_{e_1}(e_2) = e_1+e_2).
Inspect: Run the worked example for `034.reflection` in `README.md` and compare the result with its independent derivation. Check `034.orthogonal-group` (|O(E8)| = 696729600, O(U) ≅ (ℤ/2)²), `034.root-a-dual` (n = 1: ½; n = 2: q_A = 2/3 mod 2). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U236: T49032
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49032 id = "T49032"
    order = 107
    prerequisites = ["dzackgarza/lean-categories#280:T49010", "dzackgarza/lean-categories#280:T40071", "T49031"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.410. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.410 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.410; Leaves milestone: lean-cas-dsl-leaves 096 v4.410."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U212: T49008
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
Agent: standard
- [ ] T49008 id = "T49008"
    order = 108
    prerequisites = ["dzackgarza/lean-categories#280:T49010", "dzackgarza/lean-categories#280:T40071", "T49032"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct the root lattice, its dual and the reflection subgroup of its orthogonal group (`034.reflection`). Role: test. Items: `034.divisibility`, `034.reflection`, `034.roots`, `034.orthogonal-group`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.410; Leaves milestone: lean-cas-dsl-leaves 096 v4.410."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U80: T40075
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
Agent: standard
- [ ] T40075 id = "T40075"
    order = 109
    prerequisites = ["dzackgarza/lean-categories#280:T40071", "T49032"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct the root lattice, its dual and the reflection subgroup of its orthogonal group (`034.root-a-dual`). Role: test. Items: `034.scaling`, `034.root-lattice`, `034.root-a-dual`, `034.even-unimodular`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.410; Leaves milestone: lean-cas-dsl-leaves 096 v4.410."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U237: T49033
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49033 id = "T49033"
    order = 110
    prerequisites = ["T49008", "T40075", "dzackgarza/lean-cas-dsl-leaves#20:T49007", "dzackgarza/lean-cas-dsl-leaves#20:T40061", "T49031"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `034.reflection`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.410. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `034-integral-lattice` and the runnable examples `034.reflection`, `034.orthogonal-group`, `034.root-a-dual`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.410; Leaves milestone: lean-cas-dsl-leaves 096 v4.410."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.35: Compare a lattice isometry with its action on the discriminant and test extension
Deliverable: A reader can compare a lattice isometry with its action on the discriminant and test extension. The worked calculation includes `034.discriminant-representation` (s_v ∈ Õ(L) for N(v) = ±2).
Inspect: Run the worked example for `034.discriminant-representation` in `README.md` and compare the result with its independent derivation. Check `034.extend-isometry` ((−1 on A1, 1 on E7) extends to E8), `034.eichler-criterion` (In Λ_K3 all primitive vectors of norm 2d form one orbit), `rational-lattices.real-space-lattice` (covol(A2) = √3). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U82: T40077
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40077 id = "T40077"
    order = 111
    prerequisites = ["dzackgarza/lean-categories#280:T40072", "dzackgarza/lean-categories#280:T40073", "dzackgarza/lean-categories#280:T40074", "T49033"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.35. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.35 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.35; Leaves milestone: lean-cas-dsl-leaves 096 v4.35."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U83: T40078
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40078 id = "T40078"
    order = 112
    prerequisites = ["dzackgarza/lean-categories#280:T40072", "T40077"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compare a lattice isometry with its action on the discriminant and test extension (`034.discriminant-representation`). Role: test. Items: `034.discriminant-representation`, `034.extend-isometry`, `034.signature`, `034.eichler-transvection`, `034.eichler-criterion`, `034.isotropic-reduction`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.35; Leaves milestone: lean-cas-dsl-leaves 096 v4.35."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U84: T40079
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
Agent: standard
- [ ] T40079 id = "T40079"
    order = 113
    prerequisites = ["dzackgarza/lean-categories#280:T40072", "dzackgarza/lean-categories#280:T40073", "T40077"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compare a lattice isometry with its action on the discriminant and test extension (`034.base-change`). Role: test. Items: `034.base-change`, `034.tensor`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.35; Leaves milestone: lean-cas-dsl-leaves 096 v4.35."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U85: T40080
Paths: tests/fixed/rational-lattices/**, tests/families/rational-lattices.*, tests/generated/rational-lattices.*/**, tests/checked/RationalLattices.lean, tests/checked/RationalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40080 id = "T40080"
    order = 114
    prerequisites = ["dzackgarza/lean-categories#280:T40074", "T40077"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compare a lattice isometry with its action on the discriminant and test extension (`rational-lattices.real-space-lattice`). Role: test. Items: `rational-lattices.real-space-lattice`. Read the entries of these items in the category file [rational-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/rational-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/rational-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/RationalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/RationalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.35; Leaves milestone: lean-cas-dsl-leaves 096 v4.35."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/RationalLattices.lean` exits 0; `python3 tests/checked/RationalLattices.py` exits 0; `just test-commit` exits 0."

### Unit U195: T48006
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1.0h
Agent: frontier
- [ ] T48006 id = "T48006"
    order = 115
    prerequisites = ["T40078", "T40079", "T40080", "dzackgarza/lean-cas-dsl-leaves#20:T40063", "dzackgarza/lean-cas-dsl-leaves#20:T40064", "T49033"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `034.discriminant-representation`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.35. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `034-integral-lattice`, `rational-lattices` and the runnable examples `034.discriminant-representation`, `034.extend-isometry`, `034.eichler-criterion`, `rational-lattices.real-space-lattice`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.35; Leaves milestone: lean-cas-dsl-leaves 096 v4.35."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.202: Test representation of a value and construct a Witt decomposition using local invariants
Deliverable: A reader can test representation of a value and construct a Witt decomposition using local invariants. The worked calculation includes `quadratic-spaces.hasse-minkowski` (⟨1,1⟩ ≅ ⟨5,5⟩ over ℚ).
Inspect: Run the worked example for `quadratic-spaces.hasse-minkowski` in `README.md` and compare the result with its independent derivation. Check `quadratic-spaces.witt-decomposition` (⟨1,−1,2⟩ ≅ H ⊥ ⟨2⟩), `quadratic-spaces.represents` (⟨1,1⟩ over ℚ represents 5), `quadratic-spaces.parametrize-quadric` (x²+y²−z²: (1−t²,2t,1+t²)). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U196: T48005
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: weaker
- [ ] T48005 id = "T48005"
    order = 116
    prerequisites = ["dzackgarza/lean-categories#280:T40075", "dzackgarza/lean-categories#280:T40076", "dzackgarza/lean-categories#280:T40077", "T48006"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.202. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.202 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.202; Leaves milestone: lean-cas-dsl-leaves 096 v4.202."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U86: T40081
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40081 id = "T40081"
    order = 117
    prerequisites = ["dzackgarza/lean-categories#280:T40075", "dzackgarza/lean-categories#280:T40076", "T48005"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that test representation of a value and construct a Witt decomposition using local invariants (`quadratic-spaces.hasse-minkowski`). Role: test. Items: `quadratic-spaces.reflections`, `quadratic-spaces.witt-cancellation`, `quadratic-spaces.local-classification`, `quadratic-spaces.hasse-minkowski`, `quadratic-spaces.isotropic`, `quadratic-spaces.witt-decomposition`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.202; Leaves milestone: lean-cas-dsl-leaves 096 v4.202."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

### Unit U87: T40082
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40082 id = "T40082"
    order = 118
    prerequisites = ["dzackgarza/lean-categories#280:T40076", "dzackgarza/lean-categories#280:T40077", "T48005"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that test representation of a value and construct a Witt decomposition using local invariants (`quadratic-spaces.represents`). Role: test. Items: `quadratic-spaces.witt-ring`, `quadratic-spaces.parametrize-quadric`, `quadratic-spaces.from-invariants`, `quadratic-spaces.represents`, `quadratic-spaces.spinor-norm`, `quadratic-spaces.finite-field-count`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.202; Leaves milestone: lean-cas-dsl-leaves 096 v4.202."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

### Unit U88: T40083
Paths: tests/fixed/quadratic-spaces/**, tests/families/quadratic-spaces.*, tests/generated/quadratic-spaces.*/**, tests/checked/QuadraticSpaces.lean, tests/checked/QuadraticSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40083 id = "T40083"
    order = 119
    prerequisites = ["dzackgarza/lean-categories#280:T40077", "T48005"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that test representation of a value and construct a Witt decomposition using local invariants (`quadratic-spaces.quaternion`). Role: test. Items: `quadratic-spaces.quaternion`. Read the entries of these items in the category file [quadratic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/quadratic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/quadratic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/quadratic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/QuadraticSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/QuadraticSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.202; Leaves milestone: lean-cas-dsl-leaves 096 v4.202."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/QuadraticSpaces.lean` exits 0; `python3 tests/checked/QuadraticSpaces.py` exits 0; `just test-commit` exits 0."

### Unit U89: T40084
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40084 id = "T40084"
    order = 120
    prerequisites = ["T40081", "T40082", "T40083", "dzackgarza/lean-cas-dsl-leaves#20:T40065", "dzackgarza/lean-cas-dsl-leaves#20:T40066", "dzackgarza/lean-cas-dsl-leaves#20:T40067", "T48006"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `quadratic-spaces.hasse-minkowski`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.202. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `quadratic-spaces` and the runnable examples `quadratic-spaces.hasse-minkowski`, `quadratic-spaces.witt-decomposition`, `quadratic-spaces.represents`, `quadratic-spaces.parametrize-quadric`, `quadratic-spaces.finite-field-count`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.202; Leaves milestone: lean-cas-dsl-leaves 096 v4.202."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.36: Recover local Jordan components and compare representation densities of lattices
Deliverable: A reader can recover local Jordan components and compare representation densities of lattices. The worked calculation includes `local-lattices.jordan` (A2 over ℤ_3 ≅ ⟨2⟩⊥⟨6⟩).
Inspect: Run the worked example for `local-lattices.jordan` in `README.md` and compare the result with its independent derivation. Check `local-lattices.isometric` (A2 ≅ ⟨2,6⟩ over ℤ_3), `local-lattices.density` (For x²+y², m = 1, p = 3: α_3 = 4/3), `local-lattices.completion` (A2⊗ℤ_5 is unimodular). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U90: T40085
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40085 id = "T40085"
    order = 121
    prerequisites = ["dzackgarza/lean-categories#280:T40078", "dzackgarza/lean-categories#280:T40079", "dzackgarza/lean-categories#280:T40080", "dzackgarza/lean-categories#280:T40081", "T40084"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.36. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.36 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U91: T40086
Paths: tests/fixed/local-lattices/**, tests/families/local-lattices.*, tests/generated/local-lattices.*/**, tests/checked/LocalLattices.lean, tests/checked/LocalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40086 id = "T40086"
    order = 122
    prerequisites = ["dzackgarza/lean-categories#280:T40078", "dzackgarza/lean-categories#280:T40079", "T40085"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover local Jordan components and compare representation densities of lattices (`local-lattices.completion`). Role: test. Items: `local-lattices.completion`, `local-lattices.to-rational`, `local-lattices.places`, `local-lattices.finite-adeles`, `local-lattices.ring-adeles`, `local-lattices.unimodular-odd`. Read the entries of these items in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/local-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/local-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LocalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LocalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LocalLattices.lean` exits 0; `python3 tests/checked/LocalLattices.py` exits 0; `just test-commit` exits 0."

### Unit U92: T40087
Paths: tests/fixed/local-lattices/**, tests/families/local-lattices.*, tests/generated/local-lattices.*/**, tests/checked/LocalLattices.lean, tests/checked/LocalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40087 id = "T40087"
    order = 123
    prerequisites = ["dzackgarza/lean-categories#280:T40079", "dzackgarza/lean-categories#280:T40080", "dzackgarza/lean-categories#280:T40081", "T40085"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover local Jordan components and compare representation densities of lattices (`local-lattices.jordan`). Role: test. Items: `local-lattices.jordan`, `local-lattices.dyadic-normal-form`, `local-lattices.isometric`, `local-lattices.represents`, `local-lattices.congruence-count`, `local-lattices.density`. Read the entries of these items in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/local-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/local-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LocalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LocalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LocalLattices.lean` exits 0; `python3 tests/checked/LocalLattices.py` exits 0; `just test-commit` exits 0."

### Unit U93: T40088
Paths: tests/fixed/local-lattices/**, tests/families/local-lattices.*, tests/generated/local-lattices.*/**, tests/checked/LocalLattices.lean, tests/checked/LocalLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
Agent: standard
- [ ] T40088 id = "T40088"
    order = 124
    prerequisites = ["dzackgarza/lean-categories#280:T40081", "T40085"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover local Jordan components and compare representation densities of lattices (`local-lattices.mass-factor`). Role: test. Items: `local-lattices.mass-factor`, `local-lattices.spinor-norm-group`. Read the entries of these items in the category file [local-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/local-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/local-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/local-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LocalLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LocalLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LocalLattices.lean` exits 0; `python3 tests/checked/LocalLattices.py` exits 0; `just test-commit` exits 0."

### Unit U95: T40090
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40090 id = "T40090"
    order = 125
    prerequisites = ["T40086", "T40087", "T40088", "dzackgarza/lean-cas-dsl-leaves#20:T40069", "dzackgarza/lean-cas-dsl-leaves#20:T40070", "dzackgarza/lean-cas-dsl-leaves#20:T40071", "T40084"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `local-lattices.jordan`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.36. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `local-lattices` and the runnable examples `local-lattices.jordan`, `local-lattices.isometric`, `local-lattices.density`, `local-lattices.completion`, `local-lattices.congruence-count`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.36; Leaves milestone: lean-cas-dsl-leaves 096 v4.36."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.411: Compare discriminant forms with local normal forms and recover their Witt classes
Deliverable: A reader can compare discriminant forms with local normal forms and recover their Witt classes. The worked calculation includes `finite-quadratic-modules.disc-comparison` (At A1: b = ½ on both sides).
Inspect: Run the worked example for `finite-quadratic-modules.disc-comparison` in `README.md` and compare the result with its independent derivation. Check `finite-quadratic-modules.milgram` (E8: 1 = e^{2πi}), `finite-quadratic-modules.witt-class` (W(ℤ) = ℤ by the signature). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U238: T49034
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49034 id = "T49034"
    order = 126
    prerequisites = ["dzackgarza/lean-categories#280:T40082", "dzackgarza/lean-categories#280:T40083", "T40090"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.411. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.411 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.411; Leaves milestone: lean-cas-dsl-leaves 096 v4.411."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U94: T40089
Paths: tests/fixed/finite-quadratic-modules/**, tests/families/finite-quadratic-modules.*, tests/generated/finite-quadratic-modules.*/**, tests/checked/FiniteQuadraticModules.lean, tests/checked/FiniteQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40089 id = "T40089"
    order = 127
    prerequisites = ["dzackgarza/lean-categories#280:T40082", "dzackgarza/lean-categories#280:T40083", "T49034"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that compare discriminant forms with local normal forms and recover their Witt classes. Role: test. Items: `finite-quadratic-modules.disc-comparison`, `finite-quadratic-modules.normal-form`, `finite-quadratic-modules.isometric`, `finite-quadratic-modules.milgram`, `finite-quadratic-modules.parity-delta`, `finite-quadratic-modules.witt-class`. Read the entries of these items in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/finite-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/finite-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/FiniteQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/FiniteQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.411; Leaves milestone: lean-cas-dsl-leaves 096 v4.411."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/FiniteQuadraticModules.lean` exits 0; `python3 tests/checked/FiniteQuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U239: T49035
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49035 id = "T49035"
    order = 128
    prerequisites = ["T40089", "dzackgarza/lean-cas-dsl-leaves#20:T40072", "dzackgarza/lean-cas-dsl-leaves#20:T40073", "T40090"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `finite-quadratic-modules.disc-comparison`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.411. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `finite-quadratic-modules` and the runnable examples `finite-quadratic-modules.disc-comparison`, `finite-quadratic-modules.milgram`, `finite-quadratic-modules.witt-class`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.411; Leaves milestone: lean-cas-dsl-leaves 096 v4.411."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.37: Recover genus symbols and mass from local data and the discriminant form
Deliverable: A reader can recover genus symbols and mass from local data and the discriminant form. The worked calculation includes `lattice-genera.exists` (1^{+8}_{II}, (8,0) exists).
Inspect: Run the worked example for `lattice-genera.exists` in `README.md` and compare the result with its independent derivation. Check `lattice-genera.discriminant-form` (gen(E7) ↦ q = 3/2 on ℤ/2), `lattice-genera.mass` (mass(II_{8,0}) = 1/696729600), `lattice-genera.same-genus` (E8² and D16⁺ are in one genus). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U96: T40091
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40091 id = "T40091"
    order = 129
    prerequisites = ["dzackgarza/lean-categories#280:T40084", "dzackgarza/lean-categories#280:T40085", "dzackgarza/lean-categories#280:T40086", "T49035"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.37. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.37 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.37; Leaves milestone: lean-cas-dsl-leaves 096 v4.37."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U97: T40092
Paths: tests/fixed/lattice-genera/**, tests/families/lattice-genera.*, tests/generated/lattice-genera.*/**, tests/checked/LatticeGenera.lean, tests/checked/LatticeGenera.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40092 id = "T40092"
    order = 130
    prerequisites = ["dzackgarza/lean-categories#280:T40084", "dzackgarza/lean-categories#280:T40085", "T40091"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover genus symbols and mass from local data and the discriminant form (`lattice-genera.exists`). Role: test. Items: `lattice-genera.same-genus`, `lattice-genera.symbols`, `lattice-genera.exists`, `lattice-genera.nikulin-exists`, `lattice-genera.nikulin-genus`, `lattice-genera.discriminant-form`. Read the entries of these items in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lattice-genera/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lattice-genera/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LatticeGenera.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LatticeGenera.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.37; Leaves milestone: lean-cas-dsl-leaves 096 v4.37."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LatticeGenera.lean` exits 0; `python3 tests/checked/LatticeGenera.py` exits 0; `just test-commit` exits 0."

### Unit U98: T40093
Paths: tests/fixed/lattice-genera/**, tests/families/lattice-genera.*, tests/generated/lattice-genera.*/**, tests/checked/LatticeGenera.lean, tests/checked/LatticeGenera.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
Agent: standard
- [ ] T40093 id = "T40093"
    order = 131
    prerequisites = ["dzackgarza/lean-categories#280:T40085", "dzackgarza/lean-categories#280:T40086", "T40091"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover genus symbols and mass from local data and the discriminant form (`lattice-genera.mass`). Role: test. Items: `lattice-genera.discriminant-comparison`, `lattice-genera.adelic-description`, `lattice-genera.mass`, `lattice-genera.spinor-genus`. Read the entries of these items in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lattice-genera/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lattice-genera/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LatticeGenera.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LatticeGenera.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.37; Leaves milestone: lean-cas-dsl-leaves 096 v4.37."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LatticeGenera.lean` exits 0; `python3 tests/checked/LatticeGenera.py` exits 0; `just test-commit` exits 0."

### Unit U101: T40096
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40096 id = "T40096"
    order = 132
    prerequisites = ["T40092", "T40093", "dzackgarza/lean-cas-dsl-leaves#20:T40075", "dzackgarza/lean-cas-dsl-leaves#20:T40076", "dzackgarza/lean-cas-dsl-leaves#20:T40077", "T49035"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `lattice-genera.exists`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.37. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `lattice-genera` and the runnable examples `lattice-genera.exists`, `lattice-genera.discriminant-form`, `lattice-genera.mass`, `lattice-genera.same-genus`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.37; Leaves milestone: lean-cas-dsl-leaves 096 v4.37."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.412: Construct a genus representative and test uniqueness and primitive embeddings
Deliverable: A reader can construct a genus representative and test uniqueness and primitive embeddings. The worked calculation includes `lattice-genera.nikulin-unique` (U⊥E8(−2) is unique in its genus).
Inspect: Run the worked example for `lattice-genera.nikulin-unique` in `README.md` and compare the result with its independent derivation. Check `lattice-genera.representative` (For II_{8,0} the output is ≅ E8), `lattice-genera.embeds-in-genus` (⟨7⟩ embeds in gen(⟨1⟩^{⊥4})), `finite-quadratic-modules.realize` (v(2) = disc(D4)). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U240: T49036
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49036 id = "T49036"
    order = 133
    prerequisites = ["dzackgarza/lean-categories#280:T49011", "dzackgarza/lean-categories#280:T40087", "dzackgarza/lean-categories#280:T40088", "T40096"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.412. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.412 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.412; Leaves milestone: lean-cas-dsl-leaves 096 v4.412."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U213: T49009
Paths: tests/fixed/lattice-genera/**, tests/families/lattice-genera.*, tests/generated/lattice-genera.*/**, tests/checked/LatticeGenera.lean, tests/checked/LatticeGenera.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.0h
Agent: standard
- [ ] T49009 id = "T49009"
    order = 134
    prerequisites = ["dzackgarza/lean-categories#280:T49011", "T49036"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct a genus representative and test uniqueness and primitive embeddings (`lattice-genera.nikulin-unique`). Role: test. Items: `lattice-genera.strong-approximation`, `lattice-genera.nikulin-unique`. Read the entries of these items in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lattice-genera/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lattice-genera/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LatticeGenera.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LatticeGenera.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.412; Leaves milestone: lean-cas-dsl-leaves 096 v4.412."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LatticeGenera.lean` exits 0; `python3 tests/checked/LatticeGenera.py` exits 0; `just test-commit` exits 0."

### Unit U99: T40094
Paths: tests/fixed/lattice-genera/**, tests/families/lattice-genera.*, tests/generated/lattice-genera.*/**, tests/checked/LatticeGenera.lean, tests/checked/LatticeGenera.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: standard
- [ ] T40094 id = "T40094"
    order = 135
    prerequisites = ["dzackgarza/lean-categories#280:T40087", "T49036"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct a genus representative and test uniqueness and primitive embeddings (`lattice-genera.representative`). Role: test. Items: `lattice-genera.split-hyperbolic`, `lattice-genera.infinite-orthogonal`, `lattice-genera.sum-of-genera`, `lattice-genera.representative`, `lattice-genera.embeds-in-genus`. Read the entries of these items in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lattice-genera/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lattice-genera/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LatticeGenera.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LatticeGenera.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.412; Leaves milestone: lean-cas-dsl-leaves 096 v4.412."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LatticeGenera.lean` exits 0; `python3 tests/checked/LatticeGenera.py` exits 0; `just test-commit` exits 0."

### Unit U100: T40095
Paths: tests/fixed/finite-quadratic-modules/**, tests/families/finite-quadratic-modules.*, tests/generated/finite-quadratic-modules.*/**, tests/checked/FiniteQuadraticModules.lean, tests/checked/FiniteQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40095 id = "T40095"
    order = 136
    prerequisites = ["dzackgarza/lean-categories#280:T40088", "T49036"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct a genus representative and test uniqueness and primitive embeddings (`finite-quadratic-modules.realize`). Role: test. Items: `finite-quadratic-modules.realize`. Read the entries of these items in the category file [finite-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/finite-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/finite-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/finite-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/FiniteQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/FiniteQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.412; Leaves milestone: lean-cas-dsl-leaves 096 v4.412."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/FiniteQuadraticModules.lean` exits 0; `python3 tests/checked/FiniteQuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U241: T49037
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49037 id = "T49037"
    order = 137
    prerequisites = ["T49009", "T40094", "T40095", "dzackgarza/lean-cas-dsl-leaves#20:T49008", "dzackgarza/lean-cas-dsl-leaves#20:T40078", "dzackgarza/lean-cas-dsl-leaves#20:T40079", "T40096"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `lattice-genera.nikulin-unique`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.412. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `lattice-genera`, `finite-quadratic-modules` and the runnable examples `lattice-genera.nikulin-unique`, `lattice-genera.representative`, `lattice-genera.embeds-in-genus`, `finite-quadratic-modules.realize`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.412; Leaves milestone: lean-cas-dsl-leaves 096 v4.412."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.38: Recover a Gram matrix, dual basis and elementary divisors under change of basis
Deliverable: A reader can recover a Gram matrix, dual basis and elementary divisors under change of basis. The worked calculation includes `based-lattices.to-gram-matrix` (Hom([[4]],[[1]]) = {2,−2}).
Inspect: Run the worked example for `based-lattices.to-gram-matrix` in `README.md` and compare the result with its independent derivation. Check `based-lattices.change-basis` (P = [[1,1],[0,1]] sends diag(1,1) to [[1,1],[1,2]]), `based-lattices.elementary-divisors` (D4: (1,1,2,2)), `based-lattices.gram` ([[2,1],[1,2]] gives A2). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U102: T40097
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40097 id = "T40097"
    order = 138
    prerequisites = ["dzackgarza/lean-categories#280:T40089", "dzackgarza/lean-categories#280:T40090", "dzackgarza/lean-categories#280:T40091", "dzackgarza/lean-categories#280:T034", "T49037"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.38. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.38 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.38; Leaves milestone: lean-cas-dsl-leaves 096 v4.38."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U103: T40098
Paths: tests/fixed/based-lattices/**, tests/families/based-lattices.*, tests/generated/based-lattices.*/**, tests/checked/BasedLattices.lean, tests/checked/BasedLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40098 id = "T40098"
    order = 139
    prerequisites = ["dzackgarza/lean-categories#280:T40089", "dzackgarza/lean-categories#280:T40090", "T40097"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover a Gram matrix, dual basis and elementary divisors under change of basis (`based-lattices.to-gram-matrix`). Role: test. Items: `based-lattices.gram`, `based-lattices.forget-basis`, `based-lattices.to-based-module`, `based-lattices.carrier-comparison`, `based-lattices.to-gram-matrix`, `based-lattices.change-basis`. Read the entries of these items in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.38; Leaves milestone: lean-cas-dsl-leaves 096 v4.38."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedLattices.lean` exits 0; `python3 tests/checked/BasedLattices.py` exits 0; `just test-commit` exits 0."

### Unit U104: T40099
Paths: tests/fixed/based-lattices/**, tests/families/based-lattices.*, tests/generated/based-lattices.*/**, tests/checked/BasedLattices.lean, tests/checked/BasedLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.0h
Agent: standard
- [ ] T40099 id = "T40099"
    order = 140
    prerequisites = ["dzackgarza/lean-categories#280:T40091", "T40097"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover a Gram matrix, dual basis and elementary divisors under change of basis (`based-lattices.elementary-divisors`). Role: test. Items: `based-lattices.dual-basis`, `based-lattices.elementary-divisors`. Read the entries of these items in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.38; Leaves milestone: lean-cas-dsl-leaves 096 v4.38."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedLattices.lean` exits 0; `python3 tests/checked/BasedLattices.py` exits 0; `just test-commit` exits 0."

### Unit U106: T40101
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40101 id = "T40101"
    order = 141
    prerequisites = ["T40098", "T40099", "dzackgarza/lean-cas-dsl-leaves#20:T40081", "T49037"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `based-lattices.to-gram-matrix`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.38. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `based-lattices` and the runnable examples `based-lattices.to-gram-matrix`, `based-lattices.change-basis`, `based-lattices.elementary-divisors`, `based-lattices.gram`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.38; Leaves milestone: lean-cas-dsl-leaves 096 v4.38."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.413: Reduce a lattice basis and use it to find a nearby lattice point
Deliverable: A reader can reduce a lattice basis and use it to find a nearby lattice point. The worked calculation includes `based-lattices.is-lll-reduced` ([[2,1],[1,2]] is ¾-reduced).
Inspect: Run the worked example for `based-lattices.is-lll-reduced` in `README.md` and compare the result with its independent derivation. Check `based-lattices.lll` (Input [[1,3],[3,10]] gives diag(1,1)), `based-lattices.nearest-plane` (In ℤ², t = (0.4,0.6) ↦ (0,1)). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U242: T49038
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49038 id = "T49038"
    order = 142
    prerequisites = ["dzackgarza/lean-categories#280:T49012", "dzackgarza/lean-categories#280:T40092", "dzackgarza/lean-categories#280:T40093", "T40101"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.413. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.413 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.413; Leaves milestone: lean-cas-dsl-leaves 096 v4.413."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U214: T49010
Paths: tests/fixed/based-lattices/**, tests/families/based-lattices.*, tests/generated/based-lattices.*/**, tests/checked/BasedLattices.lean, tests/checked/BasedLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
Agent: standard
- [ ] T49010 id = "T49010"
    order = 143
    prerequisites = ["dzackgarza/lean-categories#280:T49012", "dzackgarza/lean-categories#280:T40092", "T49038"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that reduce a lattice basis and use it to find a nearby lattice point (`based-lattices.is-lll-reduced`). Role: test. Items: `based-lattices.gram-schmidt`, `based-lattices.cholesky`, `based-lattices.is-lll-reduced`, `based-lattices.lll`. Read the entries of these items in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.413; Leaves milestone: lean-cas-dsl-leaves 096 v4.413."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedLattices.lean` exits 0; `python3 tests/checked/BasedLattices.py` exits 0; `just test-commit` exits 0."

### Unit U105: T40100
Paths: tests/fixed/based-lattices/**, tests/families/based-lattices.*, tests/generated/based-lattices.*/**, tests/checked/BasedLattices.lean, tests/checked/BasedLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
Agent: standard
- [ ] T40100 id = "T40100"
    order = 144
    prerequisites = ["dzackgarza/lean-categories#280:T40092", "dzackgarza/lean-categories#280:T40093", "T49038"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that reduce a lattice basis and use it to find a nearby lattice point (`based-lattices.nearest-plane`). Role: test. Items: `based-lattices.indefinite-lll`, `based-lattices.size-reduced`, `based-lattices.nearest-plane`, `based-lattices.local-gram-swap`. Read the entries of these items in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.413; Leaves milestone: lean-cas-dsl-leaves 096 v4.413."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedLattices.lean` exits 0; `python3 tests/checked/BasedLattices.py` exits 0; `just test-commit` exits 0."

### Unit U243: T49039
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49039 id = "T49039"
    order = 145
    prerequisites = ["T49010", "T40100", "dzackgarza/lean-cas-dsl-leaves#20:T40082", "dzackgarza/lean-cas-dsl-leaves#20:T40083", "T40101"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `based-lattices.is-lll-reduced`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.413. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `based-lattices` and the runnable examples `based-lattices.is-lll-reduced`, `based-lattices.lll`, `based-lattices.nearest-plane`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.413; Leaves milestone: lean-cas-dsl-leaves 096 v4.413."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.43: Classify hyperbolic isometries and recover geodesics and translation lengths
Deliverable: A reader can classify hyperbolic isometries and recover geodesics and translation lengths. The worked calculation includes `hyperbolic-spaces.geodesic` (Through i and 1+i: circle centre ½, radius √5/2).
Inspect: Run the worked example for `hyperbolic-spaces.geodesic` in `README.md` and compare the result with its independent derivation. Check `hyperbolic-spaces.classification` (S elliptic, T parabolic, [[2,1],[1,1]] hyperbolic), `hyperbolic-spaces.translation-length` (diag(2,½): ℓ = 2 log 2, axis from 0 to ∞), `hyperbolic-spaces.hyperboloid` (n = 1: x = (sinh s,cosh s), d = |s−s'|). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U133: T40127
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40127 id = "T40127"
    order = 146
    prerequisites = ["dzackgarza/lean-categories#280:T40116", "dzackgarza/lean-categories#280:T40117", "dzackgarza/lean-categories#280:T40118", "dzackgarza/lean-categories#280:T40119", "T49039"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.43. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.43 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.43; Leaves milestone: lean-cas-dsl-leaves 096 v4.43."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U134: T40128
Paths: tests/fixed/hyperbolic-spaces/**, tests/families/hyperbolic-spaces.*, tests/generated/hyperbolic-spaces.*/**, tests/checked/HyperbolicSpaces.lean, tests/checked/HyperbolicSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40128 id = "T40128"
    order = 147
    prerequisites = ["dzackgarza/lean-categories#280:T40116", "dzackgarza/lean-categories#280:T40117", "T40127"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that classify hyperbolic isometries and recover geodesics and translation lengths (`hyperbolic-spaces.geodesic`). Role: test. Items: `hyperbolic-spaces.hyperboloid`, `hyperbolic-spaces.models`, `hyperbolic-spaces.distance`, `hyperbolic-spaces.boundary`, `hyperbolic-spaces.geodesic`, `hyperbolic-spaces.geodesic-pairs`. Read the entries of these items in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/hyperbolic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/hyperbolic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/HyperbolicSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/HyperbolicSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.43; Leaves milestone: lean-cas-dsl-leaves 096 v4.43."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/HyperbolicSpaces.lean` exits 0; `python3 tests/checked/HyperbolicSpaces.py` exits 0; `just test-commit` exits 0."

### Unit U135: T40129
Paths: tests/fixed/hyperbolic-spaces/**, tests/families/hyperbolic-spaces.*, tests/generated/hyperbolic-spaces.*/**, tests/checked/HyperbolicSpaces.lean, tests/checked/HyperbolicSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40129 id = "T40129"
    order = 148
    prerequisites = ["dzackgarza/lean-categories#280:T40118", "dzackgarza/lean-categories#280:T40119", "T40127"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that classify hyperbolic isometries and recover geodesics and translation lengths (`hyperbolic-spaces.classification`). Role: test. Items: `hyperbolic-spaces.isometry-group`, `hyperbolic-spaces.classification`, `hyperbolic-spaces.translation-length`, `hyperbolic-spaces.isometry-from-data`, `hyperbolic-spaces.reflection`, `hyperbolic-spaces.horospheres`. Read the entries of these items in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/hyperbolic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/hyperbolic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/HyperbolicSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/HyperbolicSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.43; Leaves milestone: lean-cas-dsl-leaves 096 v4.43."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/HyperbolicSpaces.lean` exits 0; `python3 tests/checked/HyperbolicSpaces.py` exits 0; `just test-commit` exits 0."

### Unit U138: T40132
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40132 id = "T40132"
    order = 149
    prerequisites = ["T40128", "T40129", "dzackgarza/lean-cas-dsl-leaves#20:T40106", "dzackgarza/lean-cas-dsl-leaves#20:T40107", "dzackgarza/lean-cas-dsl-leaves#20:T40108", "T49039"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `hyperbolic-spaces.geodesic`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.43. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `hyperbolic-spaces` and the runnable examples `hyperbolic-spaces.geodesic`, `hyperbolic-spaces.classification`, `hyperbolic-spaces.translation-length`, `hyperbolic-spaces.hyperboloid`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.43; Leaves milestone: lean-cas-dsl-leaves 096 v4.43."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.201: Recover the faces of a hyperbolic polyhedron from cone inequalities and extreme rays
Deliverable: A reader can recover the faces of a hyperbolic polyhedron from cone inequalities and extreme rays. The worked calculation includes `convex-polyhedra.from-inequalities` (x ≥ 0, y ≥ 0, x+y ≤ 1: triangle).
Inspect: Run the worked example for `convex-polyhedra.from-inequalities` in `README.md` and compare the result with its independent derivation. Check `hyperbolic-spaces.polyhedra` (Ideal triangle: area π; regular ideal tetrahedron: volume 1.0149 to four decimals), `rational-cones.face-lattice` (Quadrant: 4 faces), `rational-cones.extreme-rays` (x,y ≥ 0, x+y ≥ 0: rays e_1,e_2). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U194: T48003
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: weaker
- [ ] T48003 id = "T48003"
    order = 150
    prerequisites = ["dzackgarza/lean-categories#280:T40051", "dzackgarza/lean-categories#280:T49014", "dzackgarza/lean-categories#280:T40120", "T40132"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.201. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.201 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.201; Leaves milestone: lean-cas-dsl-leaves 096 v4.201."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U58: T40054
Paths: tests/fixed/convex-polyhedra/**, tests/families/convex-polyhedra.*, tests/generated/convex-polyhedra.*/**, tests/checked/ConvexPolyhedra.lean, tests/checked/ConvexPolyhedra.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40054 id = "T40054"
    order = 151
    prerequisites = ["dzackgarza/lean-categories#280:T40051", "T48003"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the faces of a hyperbolic polyhedron from cone inequalities and extreme rays (`convex-polyhedra.from-inequalities`). Role: test. Items: `convex-polyhedra.from-inequalities`. Read the entries of these items in the category file [convex-polyhedra](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/convex-polyhedra.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/convex-polyhedra/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/convex-polyhedra/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/ConvexPolyhedra.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/ConvexPolyhedra.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.201; Leaves milestone: lean-cas-dsl-leaves 096 v4.201."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/ConvexPolyhedra.lean` exits 0; `python3 tests/checked/ConvexPolyhedra.py` exits 0; `just test-commit` exits 0."

### Unit U136: T40130
Paths: tests/fixed/hyperbolic-spaces/**, tests/families/hyperbolic-spaces.*, tests/generated/hyperbolic-spaces.*/**, tests/checked/HyperbolicSpaces.lean, tests/checked/HyperbolicSpaces.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
Agent: standard
- [ ] T40130 id = "T40130"
    order = 152
    prerequisites = ["dzackgarza/lean-categories#280:T49014", "T48003"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the faces of a hyperbolic polyhedron from cone inequalities and extreme rays (`hyperbolic-spaces.polyhedra`). Role: test. Items: `hyperbolic-spaces.polyhedra`, `hyperbolic-spaces.discrete-group`. Read the entries of these items in the category file [hyperbolic-spaces](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/hyperbolic-spaces.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/hyperbolic-spaces/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/hyperbolic-spaces/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/HyperbolicSpaces.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/HyperbolicSpaces.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.201; Leaves milestone: lean-cas-dsl-leaves 096 v4.201."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/HyperbolicSpaces.lean` exits 0; `python3 tests/checked/HyperbolicSpaces.py` exits 0; `just test-commit` exits 0."

### Unit U137: T40131
Paths: tests/fixed/rational-cones/**, tests/families/rational-cones.*, tests/generated/rational-cones.*/**, tests/checked/RationalCones.lean, tests/checked/RationalCones.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
Agent: standard
- [ ] T40131 id = "T40131"
    order = 153
    prerequisites = ["dzackgarza/lean-categories#280:T40120", "T48003"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the faces of a hyperbolic polyhedron from cone inequalities and extreme rays (`rational-cones.face-lattice`). Role: test. Items: `rational-cones.face-lattice`, `rational-cones.extreme-rays`. Read the entries of these items in the category file [rational-cones](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/rational-cones.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/rational-cones/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/rational-cones/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/RationalCones.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/RationalCones.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.201; Leaves milestone: lean-cas-dsl-leaves 096 v4.201."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/RationalCones.lean` exits 0; `python3 tests/checked/RationalCones.py` exits 0; `just test-commit` exits 0."

### Unit U60: T40055
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40055 id = "T40055"
    order = 154
    prerequisites = ["T40054", "T40130", "T40131", "dzackgarza/lean-cas-dsl-leaves#20:T40042", "dzackgarza/lean-cas-dsl-leaves#20:T40109", "dzackgarza/lean-cas-dsl-leaves#20:T40110", "T40132"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `convex-polyhedra.from-inequalities`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.201. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `convex-polyhedra`, `hyperbolic-spaces`, `rational-cones` and the runnable examples `convex-polyhedra.from-inequalities`, `hyperbolic-spaces.polyhedra`, `rational-cones.face-lattice`, `rational-cones.extreme-rays`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.201; Leaves milestone: lean-cas-dsl-leaves 096 v4.201."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.39: Recover the minimum and covering radius of a definite lattice from short vectors
Deliverable: A reader can recover the minimum and covering radius of a definite lattice from short vectors. The worked calculation includes `definite-lattices.short-vectors` (E8: 240 vectors of norm 2, 2160 of norm 4).
Inspect: Run the worked example for `definite-lattices.short-vectors` in `README.md` and compare the result with its independent derivation. Check `definite-lattices.minimum` (min(E8) = 2, kissing number 240), `definite-lattices.covering-radius` (μ(ℤ^n)² = n/4; μ(E8)² = 1), `definite-lattices.to-euclidean` (A2 ↦ the hexagonal lattice with minimal length √2). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U107: T40102
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40102 id = "T40102"
    order = 155
    prerequisites = ["dzackgarza/lean-categories#280:T40094", "dzackgarza/lean-categories#280:T40095", "dzackgarza/lean-categories#280:T40096", "T40055"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.39. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.39 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.39; Leaves milestone: lean-cas-dsl-leaves 096 v4.39."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U108: T40103
Paths: tests/fixed/definite-lattices/**, tests/families/definite-lattices.*, tests/generated/definite-lattices.*/**, tests/checked/DefiniteLattices.lean, tests/checked/DefiniteLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40103 id = "T40103"
    order = 156
    prerequisites = ["dzackgarza/lean-categories#280:T40094", "dzackgarza/lean-categories#280:T40095", "T40102"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the minimum and covering radius of a definite lattice from short vectors (`definite-lattices.short-vectors`). Role: test. Items: `definite-lattices.to-rational`, `definite-lattices.to-euclidean`, `definite-lattices.short-vectors`, `definite-lattices.minimum`, `definite-lattices.successive-minima`, `definite-lattices.hermite`. Read the entries of these items in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/definite-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/definite-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/DefiniteLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/DefiniteLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.39; Leaves milestone: lean-cas-dsl-leaves 096 v4.39."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/DefiniteLattices.lean` exits 0; `python3 tests/checked/DefiniteLattices.py` exits 0; `just test-commit` exits 0."

### Unit U109: T40104
Paths: tests/fixed/definite-lattices/**, tests/families/definite-lattices.*, tests/generated/definite-lattices.*/**, tests/checked/DefiniteLattices.lean, tests/checked/DefiniteLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.25h
Agent: standard
- [ ] T40104 id = "T40104"
    order = 157
    prerequisites = ["dzackgarza/lean-categories#280:T40095", "dzackgarza/lean-categories#280:T40096", "T40102"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover the minimum and covering radius of a definite lattice from short vectors (`definite-lattices.covering-radius`). Role: test. Items: `definite-lattices.close-vectors`, `definite-lattices.voronoi-cell`, `definite-lattices.covering-radius`. Read the entries of these items in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/definite-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/definite-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/DefiniteLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/DefiniteLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.39; Leaves milestone: lean-cas-dsl-leaves 096 v4.39."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/DefiniteLattices.lean` exits 0; `python3 tests/checked/DefiniteLattices.py` exits 0; `just test-commit` exits 0."

### Unit U112: T40107
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40107 id = "T40107"
    order = 158
    prerequisites = ["T40103", "T40104", "dzackgarza/lean-cas-dsl-leaves#20:T40085", "dzackgarza/lean-cas-dsl-leaves#20:T40086", "T40055"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `definite-lattices.short-vectors`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.39. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `definite-lattices` and the runnable examples `definite-lattices.short-vectors`, `definite-lattices.minimum`, `definite-lattices.covering-radius`, `definite-lattices.to-euclidean`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.39; Leaves milestone: lean-cas-dsl-leaves 096 v4.39."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.414: Distinguish definite lattices by theta series, root systems and explicit isometries
Deliverable: A reader can distinguish definite lattices by theta series, root systems and explicit isometries. The worked calculation includes `definite-lattices.theta-series` (θ_{E8} = 1+240q+2160q²+6720q³+…).
Inspect: Run the worked example for `definite-lattices.theta-series` in `README.md` and compare the result with its independent derivation. Check `definite-lattices.isometry` (A3 ≅ D3), `definite-lattices.root-type` (D16⁺ has root type D16). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U244: T49040
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49040 id = "T49040"
    order = 159
    prerequisites = ["dzackgarza/lean-categories#280:T49013", "dzackgarza/lean-categories#280:T40097", "dzackgarza/lean-categories#280:T40098", "T40107"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.414. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.414 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.414; Leaves milestone: lean-cas-dsl-leaves 096 v4.414."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U215: T49011
Paths: tests/fixed/definite-lattices/**, tests/families/definite-lattices.*, tests/generated/definite-lattices.*/**, tests/checked/DefiniteLattices.lean, tests/checked/DefiniteLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.25h
Agent: standard
- [ ] T49011 id = "T49011"
    order = 160
    prerequisites = ["dzackgarza/lean-categories#280:T49013", "dzackgarza/lean-categories#280:T40097", "T49040"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that distinguish definite lattices by theta series, root systems and explicit isometries (`definite-lattices.theta-series`). Role: test. Items: `definite-lattices.theta-series`, `definite-lattices.theta-modular`, `definite-lattices.theta-harmonic`. Read the entries of these items in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/definite-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/definite-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/DefiniteLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/DefiniteLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.414; Leaves milestone: lean-cas-dsl-leaves 096 v4.414."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/DefiniteLattices.lean` exits 0; `python3 tests/checked/DefiniteLattices.py` exits 0; `just test-commit` exits 0."

### Unit U110: T40105
Paths: tests/fixed/definite-lattices/**, tests/families/definite-lattices.*, tests/generated/definite-lattices.*/**, tests/checked/DefiniteLattices.lean, tests/checked/DefiniteLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40105 id = "T40105"
    order = 161
    prerequisites = ["dzackgarza/lean-categories#280:T40097", "dzackgarza/lean-categories#280:T40098", "T49040"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that distinguish definite lattices by theta series, root systems and explicit isometries (`definite-lattices.isometry`). Role: test. Items: `definite-lattices.theta-degree-g`, `definite-lattices.automorphism-group`, `definite-lattices.isometry`, `definite-lattices.root-type`, `definite-lattices.perfect-form`, `definite-lattices.sublattices`. Read the entries of these items in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/definite-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/definite-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/DefiniteLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/DefiniteLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.414; Leaves milestone: lean-cas-dsl-leaves 096 v4.414."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/DefiniteLattices.lean` exits 0; `python3 tests/checked/DefiniteLattices.py` exits 0; `just test-commit` exits 0."

### Unit U111: T40106
Paths: tests/fixed/definite-lattices/**, tests/families/definite-lattices.*, tests/generated/definite-lattices.*/**, tests/checked/DefiniteLattices.lean, tests/checked/DefiniteLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40106 id = "T40106"
    order = 162
    prerequisites = ["dzackgarza/lean-categories#280:T40098", "T49040"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that distinguish definite lattices by theta series, root systems and explicit isometries (`definite-lattices.niemeier`). Role: test. Items: `definite-lattices.niemeier`. Read the entries of these items in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/definite-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/definite-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/DefiniteLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/DefiniteLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.414; Leaves milestone: lean-cas-dsl-leaves 096 v4.414."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/DefiniteLattices.lean` exits 0; `python3 tests/checked/DefiniteLattices.py` exits 0; `just test-commit` exits 0."

### Unit U245: T49041
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49041 id = "T49041"
    order = 163
    prerequisites = ["T49011", "T40105", "T40106", "dzackgarza/lean-cas-dsl-leaves#20:T49009", "dzackgarza/lean-cas-dsl-leaves#20:T40087", "dzackgarza/lean-cas-dsl-leaves#20:T40088", "T40107"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `definite-lattices.theta-series`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.414. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `definite-lattices` and the runnable examples `definite-lattices.theta-series`, `definite-lattices.isometry`, `definite-lattices.root-type`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.414; Leaves milestone: lean-cas-dsl-leaves 096 v4.414."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.40: Test existence of primitive embeddings and isometries of integral lattices
Deliverable: A reader can test existence of primitive embeddings and isometries of integral lattices. The worked calculation includes `034.primitive-embedding-exists` (Every even lattice of signature (1,ρ−1) with ρ ≤ 10 embeds primitively in Λ_K3).
Inspect: Run the worked example for `034.primitive-embedding-exists` in `README.md` and compare the result with its independent derivation. Check `034.isometric` (U⊥E8² ≅ U⊥D16⁺), `034.represents` (⟨1,1,1⟩ represents 3), `034.orthogonal-decomposition` (A1⊥A1⊥A2 has 3 components). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U113: T40108
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40108 id = "T40108"
    order = 164
    prerequisites = ["dzackgarza/lean-categories#280:T40099", "dzackgarza/lean-categories#280:T40100", "T49041"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.40. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.40 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.40; Leaves milestone: lean-cas-dsl-leaves 096 v4.40."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U114: T40109
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40109 id = "T40109"
    order = 165
    prerequisites = ["dzackgarza/lean-categories#280:T40099", "dzackgarza/lean-categories#280:T40100", "T40108"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that test existence of primitive embeddings and isometries of integral lattices (`034.primitive-embedding-exists`). Role: test. Items: `034.orthogonal-decomposition`, `034.primitive-embedding-exists`, `034.discriminant-surjective`, `034.o-plus`, `034.isometric`, `034.represents`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.40; Leaves milestone: lean-cas-dsl-leaves 096 v4.40."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U115: T40110
Paths: tests/fixed/034-integral-lattice/**, tests/families/034.*, tests/generated/034.*/**, tests/checked/IntegralLattice.lean, tests/checked/IntegralLattice.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40110 id = "T40110"
    order = 166
    prerequisites = ["dzackgarza/lean-categories#280:T40100", "T40108"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that test existence of primitive embeddings and isometries of integral lattices (`034.homogeneous-space`). Role: test. Items: `034.homogeneous-space`. Read the entries of these items in the category file [034-integral-lattice](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/034-integral-lattice.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/034-integral-lattice/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/034-integral-lattice/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/IntegralLattice.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/IntegralLattice.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.40; Leaves milestone: lean-cas-dsl-leaves 096 v4.40."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/IntegralLattice.lean` exits 0; `python3 tests/checked/IntegralLattice.py` exits 0; `just test-commit` exits 0."

### Unit U120: T042
Paths: tests/fixed/034-integral-lattice/**, tests/checked/IntegralLattice.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: weaker
- [ ] T042 id = "T042"
    order = 167
    prerequisites = ["T248", "T041", "dzackgarza/lean-categories#280:T40100", "dzackgarza/lean-categories#280:T40062", "dzackgarza/lean-categories#280:T40063", "dzackgarza/lean-categories#280:T40064", "dzackgarza/lean-categories#280:T40066", "dzackgarza/lean-categories#280:T40071", "dzackgarza/lean-categories#280:T40067", "T40108"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close integral lattices. Role: test. Items: `034.lattice`, `034.forget-form`, `034.rank`, `034.underlying-cardinality`, `034.norm`, `034.even`, `034.determinant`, `034.unimodular`, `034.root-lattice`, `034.even-unimodular`, `034.scaling`, `034.orthogonal-sum`. Agent: weaker. Proves: rank, determinant and parity of the root lattices. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T042. Formal milestone: lean-categories 017 v4.40; Leaves milestone: lean-cas-dsl-leaves 096 v4.40."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/IntegralLattice.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/034-integral-lattice/.*acceptance-v0' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/034-integral-lattice/acceptance-v0.cas` prints `pass tests/fixed/034-integral-lattice/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit U197: T48009
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1.0h
Agent: frontier
- [ ] T48009 id = "T48009"
    order = 168
    prerequisites = ["T40109", "T40110", "T042", "dzackgarza/lean-cas-dsl-leaves#20:T40090", "dzackgarza/lean-cas-dsl-leaves#20:T40091", "T49041"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `034.primitive-embedding-exists`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.40. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `034-integral-lattice` and the runnable examples `034.primitive-embedding-exists`, `034.isometric`, `034.represents`, `034.orthogonal-decomposition`, `034.lattice`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.40; Leaves milestone: lean-cas-dsl-leaves 096 v4.40."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.415: Find a short basis and verify congruence of the resulting Gram matrices
Deliverable: A reader can find a short basis and verify congruence of the resulting Gram matrices. The worked calculation includes `based-lattices.congruent` ([[2,1],[1,2]] and [[2,5],[5,14]] are congruent over ℤ).
Inspect: Run the worked example for `based-lattices.congruent` in `README.md` and compare the result with its independent derivation. Check `based-lattices.short-basis` (For E8 a basis of norm-2 vectors exists), `based-lattices.hkz` (For HKZ bases N(e_1) = min L). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U246: T49042
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T49042 id = "T49042"
    order = 169
    prerequisites = ["dzackgarza/lean-categories#280:T40101", "dzackgarza/lean-categories#280:T40102", "T48009"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.415. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.415 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.415; Leaves milestone: lean-cas-dsl-leaves 096 v4.415."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U116: T40111
Paths: tests/fixed/based-lattices/**, tests/families/based-lattices.*, tests/generated/based-lattices.*/**, tests/checked/BasedLattices.lean, tests/checked/BasedLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
Agent: standard
- [ ] T40111 id = "T40111"
    order = 170
    prerequisites = ["dzackgarza/lean-categories#280:T40101", "dzackgarza/lean-categories#280:T40102", "T49042"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that find a short basis and verify congruence of the resulting Gram matrices. Role: test. Items: `based-lattices.congruent`, `based-lattices.hkz`, `based-lattices.minkowski`, `based-lattices.short-basis`. Read the entries of these items in the category file [based-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.415; Leaves milestone: lean-cas-dsl-leaves 096 v4.415."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedLattices.lean` exits 0; `python3 tests/checked/BasedLattices.py` exits 0; `just test-commit` exits 0."

### Unit U247: T49043
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T49043 id = "T49043"
    order = 171
    prerequisites = ["T40111", "dzackgarza/lean-cas-dsl-leaves#20:T40092", "T48009"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `based-lattices.congruent`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.415. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `based-lattices` and the runnable examples `based-lattices.congruent`, `based-lattices.short-basis`, `based-lattices.hkz`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.415; Leaves milestone: lean-cas-dsl-leaves 096 v4.415."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.203: Enumerate a genus by neighbours and identify its definite root lattices
Deliverable: A reader can enumerate a genus by neighbours and identify its definite root lattices. The worked calculation includes `lattice-genera.representatives` (The genus of ⟨1⟩^{⊥9} gives ⟨1⟩^{⊥9}, E8⊥⟨1⟩).
Inspect: Run the worked example for `lattice-genera.representatives` in `README.md` and compare the result with its independent derivation. Check `lattice-genera.neighbour-graph` (For E8, p = 2, the single entry is 135), `definite-lattices.ade-classification` (A3 = D3 is counted once). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U198: T48007
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: weaker
- [ ] T48007 id = "T48007"
    order = 172
    prerequisites = ["dzackgarza/lean-categories#280:T40103", "dzackgarza/lean-categories#280:T40104", "T49043"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.203. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.203 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.203; Leaves milestone: lean-cas-dsl-leaves 096 v4.203."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U117: T40112
Paths: tests/fixed/lattice-genera/**, tests/families/lattice-genera.*, tests/generated/lattice-genera.*/**, tests/checked/LatticeGenera.lean, tests/checked/LatticeGenera.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
Agent: standard
- [ ] T40112 id = "T40112"
    order = 173
    prerequisites = ["dzackgarza/lean-categories#280:T40103", "T48007"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that enumerate a genus by neighbours and identify its definite root lattices (`lattice-genera.representatives`). Role: test. Items: `lattice-genera.finite-classes`, `lattice-genera.representatives`, `lattice-genera.neighbour-graph`, `lattice-genera.siegel-weil`. Read the entries of these items in the category file [lattice-genera](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lattice-genera.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lattice-genera/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lattice-genera/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LatticeGenera.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LatticeGenera.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.203; Leaves milestone: lean-cas-dsl-leaves 096 v4.203."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LatticeGenera.lean` exits 0; `python3 tests/checked/LatticeGenera.py` exits 0; `just test-commit` exits 0."

### Unit U118: T40113
Paths: tests/fixed/definite-lattices/**, tests/families/definite-lattices.*, tests/generated/definite-lattices.*/**, tests/checked/DefiniteLattices.lean, tests/checked/DefiniteLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40113 id = "T40113"
    order = 174
    prerequisites = ["dzackgarza/lean-categories#280:T40104", "T48007"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that enumerate a genus by neighbours and identify its definite root lattices (`definite-lattices.ade-classification`). Role: test. Items: `definite-lattices.ade-classification`. Read the entries of these items in the category file [definite-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/definite-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/definite-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/definite-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/DefiniteLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/DefiniteLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.203; Leaves milestone: lean-cas-dsl-leaves 096 v4.203."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/DefiniteLattices.lean` exits 0; `python3 tests/checked/DefiniteLattices.py` exits 0; `just test-commit` exits 0."

### Unit U199: T48010
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1.0h
Agent: frontier
- [ ] T48010 id = "T48010"
    order = 175
    prerequisites = ["T40112", "T40113", "dzackgarza/lean-cas-dsl-leaves#20:T40093", "dzackgarza/lean-cas-dsl-leaves#20:T40094", "T49043"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `lattice-genera.representatives`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.203. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `lattice-genera`, `definite-lattices` and the runnable examples `lattice-genera.representatives`, `lattice-genera.neighbour-graph`, `definite-lattices.ade-classification`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.203; Leaves milestone: lean-cas-dsl-leaves 096 v4.203."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.204: Reduce a ternary quadratic form and recover a complementary subform
Deliverable: A reader can reduce a ternary quadratic form and recover a complementary subform. The worked calculation includes `based-quadratic-modules.equivalent` (x²+xy+y² ~ x²−xy+y²).
Inspect: Run the worked example for `based-quadratic-modules.equivalent` in `README.md` and compare the result with its independent derivation. Check `based-quadratic-modules.reduce-ternary` (x²+y²+z² is reduced), `based-quadratic-modules.complementary-subform` (For x²+y², v = (1,1) gives 2z²). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U200: T48008
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: weaker
- [ ] T48008 id = "T48008"
    order = 176
    prerequisites = ["dzackgarza/lean-categories#280:T40105", "T48010"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.204. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.204 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.204; Leaves milestone: lean-cas-dsl-leaves 096 v4.204."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U119: T40114
Paths: tests/fixed/based-quadratic-modules/**, tests/families/based-quadratic-modules.*, tests/generated/based-quadratic-modules.*/**, tests/checked/BasedQuadraticModules.lean, tests/checked/BasedQuadraticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1.75h
Agent: standard
- [ ] T40114 id = "T40114"
    order = 177
    prerequisites = ["dzackgarza/lean-categories#280:T40105", "T48008"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that reduce a ternary quadratic form and recover a complementary subform. Role: test. Items: `based-quadratic-modules.level`, `based-quadratic-modules.equivalent`, `based-quadratic-modules.reduce-ternary`, `based-quadratic-modules.complementary-subform`. Read the entries of these items in the category file [based-quadratic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/based-quadratic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/based-quadratic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/based-quadratic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BasedQuadraticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BasedQuadraticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.204; Leaves milestone: lean-cas-dsl-leaves 096 v4.204."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BasedQuadraticModules.lean` exits 0; `python3 tests/checked/BasedQuadraticModules.py` exits 0; `just test-commit` exits 0."

### Unit U121: T40115
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40115 id = "T40115"
    order = 178
    prerequisites = ["T40114", "dzackgarza/lean-cas-dsl-leaves#20:T40095", "T48010"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `based-quadratic-modules.equivalent`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.204. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `based-quadratic-modules` and the runnable examples `based-quadratic-modules.equivalent`, `based-quadratic-modules.reduce-ternary`, `based-quadratic-modules.complementary-subform`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.204; Leaves milestone: lean-cas-dsl-leaves 096 v4.204."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.41: Relate reduction and composition of binary quadratic forms to ideals and Pell equations
Deliverable: A reader can relate reduction and composition of binary quadratic forms to ideals and Pell equations. The worked calculation includes `binary-quadratic-forms.reduce` ((3,7,5) (D = −11) reduces to (1,1,3)).
Inspect: Run the worked example for `binary-quadratic-forms.reduce` in `README.md` and compare the result with its independent derivation. Check `binary-quadratic-forms.composition` (C(−23) ≅ ℤ/3, generated by (2,1,3)), `continued-fractions.pell` (for d = 2 the least solution of x²−2y² = 1 is (3,2)), `binary-quadratic-forms.fundamental-discriminant` (−4, 5, 8, −23 are fundamental). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U122: T40116
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40116 id = "T40116"
    order = 179
    prerequisites = ["dzackgarza/lean-categories#280:T40106", "dzackgarza/lean-categories#280:T40107", "dzackgarza/lean-categories#280:T40108", "dzackgarza/lean-categories#280:T40109", "dzackgarza/lean-categories#280:T40110", "dzackgarza/lean-categories#280:T40111", "T40115"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.41. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.41 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U123: T40117
Paths: tests/fixed/binary-quadratic-forms/**, tests/families/binary-quadratic-forms.*, tests/generated/binary-quadratic-forms.*/**, tests/checked/BinaryQuadraticForms.lean, tests/checked/BinaryQuadraticForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40117 id = "T40117"
    order = 180
    prerequisites = ["dzackgarza/lean-categories#280:T40106", "dzackgarza/lean-categories#280:T40107", "T40116"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that relate reduction and composition of binary quadratic forms to ideals and Pell equations (`binary-quadratic-forms.reduce`). Role: test. Items: `binary-quadratic-forms.form`, `binary-quadratic-forms.to-quadratic`, `binary-quadratic-forms.fundamental-discriminant`, `binary-quadratic-forms.reduced`, `binary-quadratic-forms.reduce`, `binary-quadratic-forms.equivalent`. Read the entries of these items in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/binary-quadratic-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/binary-quadratic-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BinaryQuadraticForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BinaryQuadraticForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BinaryQuadraticForms.lean` exits 0; `python3 tests/checked/BinaryQuadraticForms.py` exits 0; `just test-commit` exits 0."

### Unit U124: T40118
Paths: tests/fixed/binary-quadratic-forms/**, tests/families/binary-quadratic-forms.*, tests/generated/binary-quadratic-forms.*/**, tests/checked/BinaryQuadraticForms.lean, tests/checked/BinaryQuadraticForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40118 id = "T40118"
    order = 181
    prerequisites = ["dzackgarza/lean-categories#280:T40107", "dzackgarza/lean-categories#280:T40108", "dzackgarza/lean-categories#280:T40109", "T40116"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that relate reduction and composition of binary quadratic forms to ideals and Pell equations (`binary-quadratic-forms.composition`). Role: test. Items: `binary-quadratic-forms.automorphs`, `binary-quadratic-forms.to-ideals`, `binary-quadratic-forms.composition`, `binary-quadratic-forms.class-number`, `binary-quadratic-forms.genera`, `binary-quadratic-forms.solve`. Read the entries of these items in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/binary-quadratic-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/binary-quadratic-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BinaryQuadraticForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BinaryQuadraticForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BinaryQuadraticForms.lean` exits 0; `python3 tests/checked/BinaryQuadraticForms.py` exits 0; `just test-commit` exits 0."

### Unit U125: T40119
Paths: tests/fixed/binary-quadratic-forms/**, tests/families/binary-quadratic-forms.*, tests/generated/binary-quadratic-forms.*/**, tests/checked/BinaryQuadraticForms.lean, tests/checked/BinaryQuadraticForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40119 id = "T40119"
    order = 182
    prerequisites = ["dzackgarza/lean-categories#280:T40109", "T40116"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that relate reduction and composition of binary quadratic forms to ideals and Pell equations (`binary-quadratic-forms.cm-point`). Role: test. Items: `binary-quadratic-forms.cm-point`. Read the entries of these items in the category file [binary-quadratic-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/binary-quadratic-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/binary-quadratic-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/binary-quadratic-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/BinaryQuadraticForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/BinaryQuadraticForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/BinaryQuadraticForms.lean` exits 0; `python3 tests/checked/BinaryQuadraticForms.py` exits 0; `just test-commit` exits 0."

### Unit U126: T40120
Paths: tests/fixed/continued-fractions/**, tests/families/continued-fractions.*, tests/generated/continued-fractions.*/**, tests/checked/ContinuedFractions.lean, tests/checked/ContinuedFractions.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40120 id = "T40120"
    order = 183
    prerequisites = ["dzackgarza/lean-categories#280:T40110", "T40116"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that relate reduction and composition of binary quadratic forms to ideals and Pell equations (`continued-fractions.pell`). Role: test. Items: `continued-fractions.pell`. Read the entries of these items in the category file [continued-fractions](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/continued-fractions.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/continued-fractions/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/continued-fractions/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/ContinuedFractions.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/ContinuedFractions.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/ContinuedFractions.lean` exits 0; `python3 tests/checked/ContinuedFractions.py` exits 0; `just test-commit` exits 0."

### Unit U127: T40121
Paths: tests/fixed/effective-reals/**, tests/families/effective-reals.*, tests/generated/effective-reals.*/**, tests/checked/EffectiveReals.lean, tests/checked/EffectiveReals.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40121 id = "T40121"
    order = 184
    prerequisites = ["dzackgarza/lean-categories#280:T40111", "T40116"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that relate reduction and composition of binary quadratic forms to ideals and Pell equations (`effective-reals.integer-relation`). Role: test. Items: `effective-reals.integer-relation`. Read the entries of these items in the category file [effective-reals](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/effective-reals.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/effective-reals/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/effective-reals/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/EffectiveReals.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/EffectiveReals.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/EffectiveReals.lean` exits 0; `python3 tests/checked/EffectiveReals.py` exits 0; `just test-commit` exits 0."

### Unit U128: T40122
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40122 id = "T40122"
    order = 185
    prerequisites = ["T40117", "T40118", "T40119", "T40120", "T40121", "dzackgarza/lean-cas-dsl-leaves#20:T40097", "dzackgarza/lean-cas-dsl-leaves#20:T40098", "dzackgarza/lean-cas-dsl-leaves#20:T40099", "dzackgarza/lean-cas-dsl-leaves#20:T40100", "dzackgarza/lean-cas-dsl-leaves#20:T40101", "T40115"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `binary-quadratic-forms.reduce`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.41. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `binary-quadratic-forms`, `continued-fractions`, `effective-reals` and the runnable examples `binary-quadratic-forms.reduce`, `binary-quadratic-forms.composition`, `continued-fractions.pell`, `binary-quadratic-forms.fundamental-discriminant`, `effective-reals.integer-relation`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.41; Leaves milestone: lean-cas-dsl-leaves 096 v4.41."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.42: Recover invariant lattices and discriminant actions of finite order isometries
Deliverable: A reader can recover invariant lattices and discriminant actions of finite order isometries. The worked calculation includes `equivariant-lattices.invariant` ((U,swap): L^G = ⟨2⟩, L_G = ⟨−2⟩, index 2).
Inspect: Run the worked example for `equivariant-lattices.invariant` in `README.md` and compare the result with its independent derivation. Check `equivariant-lattices.discriminant-action` (For (U,swap): both groups are ℤ/2), `equivariant-lattices.classify-finite-order` (E8 has one class of f without fixed vectors of order 5: char. poly Φ_5²), `equivariant-lattices.action` ((U, swap) with G = C_2). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U129: T40123
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40123 id = "T40123"
    order = 186
    prerequisites = ["dzackgarza/lean-categories#280:T40112", "dzackgarza/lean-categories#280:T40113", "dzackgarza/lean-categories#280:T40114", "dzackgarza/lean-categories#280:T40115", "T40122"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.42. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.42 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.42; Leaves milestone: lean-cas-dsl-leaves 096 v4.42."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U130: T40124
Paths: tests/fixed/equivariant-lattices/**, tests/families/equivariant-lattices.*, tests/generated/equivariant-lattices.*/**, tests/checked/EquivariantLattices.lean, tests/checked/EquivariantLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40124 id = "T40124"
    order = 187
    prerequisites = ["dzackgarza/lean-categories#280:T40112", "dzackgarza/lean-categories#280:T40113", "T40123"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover invariant lattices and discriminant actions of finite order isometries (`equivariant-lattices.invariant`). Role: test. Items: `equivariant-lattices.action`, `equivariant-lattices.forget-action`, `equivariant-lattices.forget-form`, `equivariant-lattices.module-comparison`, `equivariant-lattices.invariant`, `equivariant-lattices.discriminant-action`. Read the entries of these items in the category file [equivariant-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/equivariant-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/equivariant-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/equivariant-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/EquivariantLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/EquivariantLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.42; Leaves milestone: lean-cas-dsl-leaves 096 v4.42."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/EquivariantLattices.lean` exits 0; `python3 tests/checked/EquivariantLattices.py` exits 0; `just test-commit` exits 0."

### Unit U131: T40125
Paths: tests/fixed/equivariant-lattices/**, tests/families/equivariant-lattices.*, tests/generated/equivariant-lattices.*/**, tests/checked/EquivariantLattices.lean, tests/checked/EquivariantLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40125 id = "T40125"
    order = 188
    prerequisites = ["dzackgarza/lean-categories#280:T40114", "dzackgarza/lean-categories#280:T40115", "T40123"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that recover invariant lattices and discriminant actions of finite order isometries (`equivariant-lattices.classify-finite-order`). Role: test. Items: `equivariant-lattices.centralizer`, `equivariant-lattices.involutions`, `equivariant-lattices.isotypic`, `equivariant-lattices.invariant-forms`, `equivariant-lattices.hermitian-transfer`, `equivariant-lattices.classify-finite-order`. Read the entries of these items in the category file [equivariant-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/equivariant-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/equivariant-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/equivariant-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/EquivariantLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/EquivariantLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.42; Leaves milestone: lean-cas-dsl-leaves 096 v4.42."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/EquivariantLattices.lean` exits 0; `python3 tests/checked/EquivariantLattices.py` exits 0; `just test-commit` exits 0."

### Unit U132: T40126
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40126 id = "T40126"
    order = 189
    prerequisites = ["T40124", "T40125", "dzackgarza/lean-cas-dsl-leaves#20:T40103", "dzackgarza/lean-cas-dsl-leaves#20:T40104", "T40122"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `equivariant-lattices.invariant`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.42. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `equivariant-lattices` and the runnable examples `equivariant-lattices.invariant`, `equivariant-lattices.discriminant-action`, `equivariant-lattices.classify-finite-order`, `equivariant-lattices.action`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.42; Leaves milestone: lean-cas-dsl-leaves 096 v4.42."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.44: Construct a Weyl chamber of a Lorentzian lattice and recover its Coxeter diagram and cusps
Deliverable: A reader can construct a Weyl chamber of a Lorentzian lattice and recover its Coxeter diagram and cusps. The worked calculation includes `lorentzian-lattices.chamber` (For U⊥A1(−1), D/ℝ_{>0} is the (2,3,∞) triangle).
Inspect: Run the worked example for `lorentzian-lattices.chamber` in `README.md` and compare the result with its independent derivation. Check `lorentzian-lattices.vinberg` (U⊥E8(−1), S = {−2}: 10 roots, diagram E10 = T_{2,3,7}), `lorentzian-lattices.cusps` (II_{1,25}: 24 orbits), `lorentzian-lattices.light-cone` (In U: x y > 0 has components x,y>0 and x,y<0). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U139: T40133
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40133 id = "T40133"
    order = 190
    prerequisites = ["dzackgarza/lean-categories#280:T40121", "dzackgarza/lean-categories#280:T40122", "dzackgarza/lean-categories#280:T40123", "dzackgarza/lean-categories#280:T40124", "dzackgarza/lean-categories#280:T40125", "T40126"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.44. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.44 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.44; Leaves milestone: lean-cas-dsl-leaves 096 v4.44."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U140: T40134
Paths: tests/fixed/lorentzian-lattices/**, tests/families/lorentzian-lattices.*, tests/generated/lorentzian-lattices.*/**, tests/checked/LorentzianLattices.lean, tests/checked/LorentzianLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40134 id = "T40134"
    order = 191
    prerequisites = ["dzackgarza/lean-categories#280:T40121", "dzackgarza/lean-categories#280:T40122", "T40133"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct a Weyl chamber of a Lorentzian lattice and recover its Coxeter diagram and cusps (`lorentzian-lattices.light-cone`). Role: test. Items: `lorentzian-lattices.light-cone`, `lorentzian-lattices.forget-cone`, `lorentzian-lattices.o-plus`, `lorentzian-lattices.hyperbolic-space`, `lorentzian-lattices.walls`, `lorentzian-lattices.weyl-group`. Read the entries of these items in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lorentzian-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lorentzian-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LorentzianLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LorentzianLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.44; Leaves milestone: lean-cas-dsl-leaves 096 v4.44."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LorentzianLattices.lean` exits 0; `python3 tests/checked/LorentzianLattices.py` exits 0; `just test-commit` exits 0."

### Unit U141: T40135
Paths: tests/fixed/lorentzian-lattices/**, tests/families/lorentzian-lattices.*, tests/generated/lorentzian-lattices.*/**, tests/checked/LorentzianLattices.lean, tests/checked/LorentzianLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2.5h
Agent: standard
- [ ] T40135 id = "T40135"
    order = 192
    prerequisites = ["dzackgarza/lean-categories#280:T40122", "dzackgarza/lean-categories#280:T40123", "T40133"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct a Weyl chamber of a Lorentzian lattice and recover its Coxeter diagram and cusps (`lorentzian-lattices.chamber`). Role: test. Items: `lorentzian-lattices.chamber`, `lorentzian-lattices.coxeter-diagram`, `lorentzian-lattices.finite-volume`, `lorentzian-lattices.vinberg`, `lorentzian-lattices.subdiagrams`, `lorentzian-lattices.reflective`. Read the entries of these items in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lorentzian-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lorentzian-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LorentzianLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LorentzianLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.44; Leaves milestone: lean-cas-dsl-leaves 096 v4.44."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LorentzianLattices.lean` exits 0; `python3 tests/checked/LorentzianLattices.py` exits 0; `just test-commit` exits 0."

### Unit U142: T40136
Paths: tests/fixed/lorentzian-lattices/**, tests/families/lorentzian-lattices.*, tests/generated/lorentzian-lattices.*/**, tests/checked/LorentzianLattices.lean, tests/checked/LorentzianLattices.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: standard
- [ ] T40136 id = "T40136"
    order = 193
    prerequisites = ["dzackgarza/lean-categories#280:T40124", "dzackgarza/lean-categories#280:T40125", "T40133"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that construct a Weyl chamber of a Lorentzian lattice and recover its Coxeter diagram and cusps (`lorentzian-lattices.cusps`). Role: test. Items: `lorentzian-lattices.cusps`, `lorentzian-lattices.weyl-vector`, `lorentzian-lattices.folding`, `lorentzian-lattices.gram-example`, `lorentzian-lattices.isotropic-exists`. Read the entries of these items in the category file [lorentzian-lattices](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/lorentzian-lattices.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/lorentzian-lattices/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/lorentzian-lattices/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/LorentzianLattices.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/LorentzianLattices.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.44; Leaves milestone: lean-cas-dsl-leaves 096 v4.44."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/LorentzianLattices.lean` exits 0; `python3 tests/checked/LorentzianLattices.py` exits 0; `just test-commit` exits 0."

### Unit U201: T48012
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1.0h
Agent: frontier
- [ ] T48012 id = "T48012"
    order = 194
    prerequisites = ["T40134", "T40135", "T40136", "dzackgarza/lean-cas-dsl-leaves#20:T40112", "dzackgarza/lean-cas-dsl-leaves#20:T40113", "dzackgarza/lean-cas-dsl-leaves#20:T40114", "dzackgarza/lean-cas-dsl-leaves#20:T40115", "T40126"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `lorentzian-lattices.chamber`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.44. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `lorentzian-lattices` and the runnable examples `lorentzian-lattices.chamber`, `lorentzian-lattices.vinberg`, `lorentzian-lattices.cusps`, `lorentzian-lattices.light-cone`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.44; Leaves milestone: lean-cas-dsl-leaves 096 v4.44."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.205: Determine the Hermitian genus of a lattice from its sesquilinear form
Deliverable: A reader can determine the Hermitian genus of a lattice from its sesquilinear form. The worked calculation includes `sesquilinear-forms.hermitian-lattice` (ℤ[i]·½ with xȳ has dual 2ℤ[i]).
Inspect: Run the worked example for `sesquilinear-forms.hermitian-lattice` in `README.md` and compare the result with its independent derivation. Check `sesquilinear-forms.hermitian-genus` (The genus of ⟨1⟩ over ℤ[i] has one class). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U202: T48011
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: weaker
- [ ] T48011 id = "T48011"
    order = 195
    prerequisites = ["dzackgarza/lean-categories#280:T40126", "T48012"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.205. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.205 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.205; Leaves milestone: lean-cas-dsl-leaves 096 v4.205."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U143: T40137
Paths: tests/fixed/sesquilinear-forms/**, tests/families/sesquilinear-forms.*, tests/generated/sesquilinear-forms.*/**, tests/checked/SesquilinearForms.lean, tests/checked/SesquilinearForms.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
Agent: standard
- [ ] T40137 id = "T40137"
    order = 196
    prerequisites = ["dzackgarza/lean-categories#280:T40126", "T48011"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that determine the Hermitian genus of a lattice from its sesquilinear form. Role: test. Items: `sesquilinear-forms.hermitian-lattice`, `sesquilinear-forms.hermitian-genus`. Read the entries of these items in the category file [sesquilinear-forms](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/sesquilinear-forms.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/sesquilinear-forms/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/sesquilinear-forms/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SesquilinearForms.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SesquilinearForms.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.205; Leaves milestone: lean-cas-dsl-leaves 096 v4.205."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SesquilinearForms.lean` exits 0; `python3 tests/checked/SesquilinearForms.py` exits 0; `just test-commit` exits 0."

### Unit U144: T40138
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40138 id = "T40138"
    order = 197
    prerequisites = ["T40137", "dzackgarza/lean-cas-dsl-leaves#20:T40116", "T48012"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `sesquilinear-forms.hermitian-lattice`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.205. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `sesquilinear-forms` and the runnable examples `sesquilinear-forms.hermitian-lattice`, `sesquilinear-forms.hermitian-genus`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.205; Leaves milestone: lean-cas-dsl-leaves 096 v4.205."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.45: Find a Lagrangian and compute the symplectic reduction
Deliverable: A reader can find a Lagrangian and compute the symplectic reduction. The worked calculation includes `symplectic-modules.lagrangian` (In ℤ², every primitive line is Lagrangian).
Inspect: Run the worked example for `symplectic-modules.lagrangian` in `README.md` and compare the result with its independent derivation. Check `symplectic-modules.symplectic-reduction` (For ℤ⁴ and N = ℤe_1: ℤ² with J). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U145: T40139
Paths: lakefile.lean, lake-manifest.json
Budget: 0.25h
Agent: standard
- [ ] T40139 id = "T40139"
    order = 198
    prerequisites = ["dzackgarza/lean-categories#280:T49005", "dzackgarza/lean-categories#280:T40127", "T40138"]
    requirements = ["FR-102", "FR-105"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision to milestone v4.45. Role: integration. Set the lean-categories revision in `lakefile.lean` to the one published by milestone v4.45 and write `lake-manifest.json` anew. The statements of this milestone and the proofs of their values import that revision. Change no other line. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`; `just test-commit` exits 0."

### Unit U208: T49004
Paths: tests/fixed/symplectic-modules/**, tests/families/symplectic-modules.*, tests/generated/symplectic-modules.*/**, tests/checked/SymplecticModules.lean, tests/checked/SymplecticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T49004 id = "T49004"
    order = 199
    prerequisites = ["dzackgarza/lean-categories#280:T49005", "T40139"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that find a Lagrangian and compute the symplectic reduction (`symplectic-modules.symplectic-reduction`). Role: test. Items: `symplectic-modules.symplectic-reduction`. Read the entries of these items in the category file [symplectic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/symplectic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/symplectic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/symplectic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SymplecticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SymplecticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SymplecticModules.lean` exits 0; `python3 tests/checked/SymplecticModules.py` exits 0; `just test-commit` exits 0."

### Unit U146: T40140
Paths: tests/fixed/symplectic-modules/**, tests/families/symplectic-modules.*, tests/generated/symplectic-modules.*/**, tests/checked/SymplecticModules.lean, tests/checked/SymplecticModules.py, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 0.5h
Agent: standard
- [ ] T40140 id = "T40140"
    order = 200
    prerequisites = ["dzackgarza/lean-categories#280:T40127", "T40139"]
    requirements = ["FR-101", "SC-101"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal independent examples that find a Lagrangian and compute the symplectic reduction (`symplectic-modules.lagrangian`). Role: test. Items: `symplectic-modules.lagrangian`. Read the entries of these items in the category file [symplectic-modules](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/items/symplectic-modules.md). Every statement is written from the sentences of these entries, not from a Lean declaration; a declaration that says something else than its sentence is reported to lean-categories. For each item write one file `tests/fixed/symplectic-modules/<item name>.cas` with the fact of its `test:` line as a statement of the language ([contracts/dsl.md](../001-categorical-research-language/contracts/dsl.md)). A `test:` line without a verb names an object with the property of the item, or the result of the construction. `lake exe cas-catalogue-snapshot` prints the rows of the pinned revision; from the row of an item take its name in the language and the kinds of its arguments, and nothing else. Write the sentence after `not:` as a file of its own with the expected outcome `false`, or below `tests/fixed/symplectic-modules/refused/` with the expected outcome `refused:invalid` when it is not well formed. For each item with a value that can be written down, write one family `tests/families/<item id>.family.toml` with `template = \"schema\"` ([architecture/tests.md](../001-categorical-research-language/architecture/tests.md), section 3), whose laws are those of its `statement` line and combine objects, constructions and methods, and generate the seeds 0, 1 and 2 with `just suite-regenerate`. Prove each fixed value as an `example` in `tests/checked/SymplecticModules.lean`, whose comment quotes the statement. For each item that has a value give at least one value a second source: a sequence of the OEIS, a numbered statement of a textbook, or another formula in `tests/checked/SymplecticModules.py`, which uses the standard library only; the comment above the statement names it. Add one row per file to `tests/expected.tsv` and one hash per file to `tests/sealed.sha256`, and raise the second number in `tests/SUITE` by one; change no other existing line and no existing statement. State mathematics only; name no engine and no kernel function. Working rules: [docs/roles/test.md](../../docs/roles/test.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`python3 scripts/check_corpus.py` exits 0; `just suite-regenerate --check` reports no changed file; `just test-file tests/checked/SymplecticModules.lean` exits 0; `python3 tests/checked/SymplecticModules.py` exits 0; `just test-commit` exits 0."

### Unit U203: T48013
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1.0h
Agent: frontier
- [ ] T48013 id = "T48013"
    order = 201
    prerequisites = ["T49004", "T40140", "dzackgarza/lean-cas-dsl-leaves#20:T40118", "T40138"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `symplectic-modules.lagrangian`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Set the contract and backend revisions in `lakefile.lean`, `lake-manifest.json` and `leaves.pin` to the published combination for v4.45. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `symplectic-modules` and the runnable examples `symplectic-modules.lagrangian`, `symplectic-modules.symplectic-reduction`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.206: Compute the induced form on a subobject and a cokernel
Deliverable: A reader can compute the induced form on a subobject and a cokernel. The worked calculation includes `031.cokernel` (For (2·,4·): (ℤ,ℤ,xy) → (ℤ,ℤ,xy), N = 4ℤ+2ℤ = 2ℤ and the cokernel is (ℤ/2,ℤ/2,xy)).
Inspect: Run the worked example for `031.cokernel` in `README.md` and compare the result with its independent derivation. Check `033.lift-mono` (For 2ℤ ≤ ℤ with form xy the lift is ⟨4⟩ on the generator 2), `032.change-value` (ℤ → ℤ/2 sends ⟨2⟩ to the zero form), `034.discriminant-form-arrows` (For ⟨2⟩ the last object is (ℤ/2, ℚ/ℤ, ½xy)). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U147: T074
Paths: tests/fixed/031-bil-wform/**, tests/checked/BilWform.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: weaker
- [ ] T074 id = "T074"
    order = 202
    prerequisites = ["T248", "T042", "dzackgarza/cas-dsl#30:T089", "dzackgarza/lean-categories#280:T40008", "dzackgarza/lean-categories#280:T40007", "dzackgarza/lean-categories#280:T40001", "dzackgarza/lean-categories#280:T40005", "dzackgarza/lean-categories#280:T40003", "dzackgarza/lean-categories#280:T40066", "dzackgarza/lean-categories#280:T40065", "dzackgarza/lean-categories#280:T40071", "T48013"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-006", "FR-007", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close cokernels of maps of forms. Role: test. Items: `031.cokernel`, `031.colimit`, `031.hom`, `031.change-value`, `031.pairing`, `034.discriminant-form-arrows`, `034.metric-dual`, `034.discriminant-bilinear-form`, `034.root-a-dual`. Agent: weaker. Proves: the cokernel divides the values by all pairings with the relations. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T074. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/BilWform.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/031-bil-wform/.*acceptance-v1' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/031-bil-wform/acceptance-v1.cas` prints `pass tests/fixed/031-bil-wform/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit U148: T072
Paths: tests/fixed/033-arrows-bilin-module/**, tests/checked/ArrowsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: weaker
- [ ] T072 id = "T072"
    order = 203
    prerequisites = ["T248", "T041", "T066", "dzackgarza/lean-categories#280:T40023", "dzackgarza/lean-categories#280:T40021", "dzackgarza/lean-categories#280:T40022", "dzackgarza/lean-categories#280:T40013", "T48013"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close lifts of maps of forms. Role: test. Items: `033.lift-mono`, `033.lift-change-value`, `033.lift-composition`, `033.lift-transport`, `033.change-functors`, `033.to-module-arrows`, `033.kernel-lift`, `032.degenerate-plane`. Agent: weaker. Proves: maps into a restricted form are maps whose image lies in the submodule. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T072. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/ArrowsBilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/033-arrows-bilin-module/.*acceptance-v1' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/033-arrows-bilin-module/acceptance-v1.cas` prints `pass tests/fixed/033-arrows-bilin-module/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit U149: T075
Paths: tests/fixed/032-bilin-module/**, tests/checked/BilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 2h
Agent: weaker
- [ ] T075 id = "T075"
    order = 204
    prerequisites = ["T248", "T040", "T072", "dzackgarza/lean-categories#280:T40019", "dzackgarza/lean-categories#280:T40013", "dzackgarza/lean-categories#280:T40014", "dzackgarza/lean-categories#280:T40010", "dzackgarza/lean-categories#280:T40022", "dzackgarza/lean-categories#280:T40023", "T48013"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close change of the value module. Role: test. Items: `032.change-value`, `032.degenerate-plane`, `032.pulled-back`, `032.restriction`, `033.lift-change-value`, `033.lift-composition`, `033.lift-transport`. Agent: weaker. Proves: a second form on the same module survives the restriction to a kernel. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T075. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/BilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/032-bilin-module/.*acceptance-v1' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/032-bilin-module/acceptance-v1.cas` prints `pass tests/fixed/032-bilin-module/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit U204: T48014
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1.0h
Agent: frontier
- [ ] T48014 id = "T48014"
    order = 205
    prerequisites = ["T074", "T072", "T075", "T48013"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `031.cokernel`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Use the contract and backend revisions already pinned for v4.45. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `031-bil-wform`, `034-integral-lattice`, `033-arrows-bilin-module`, `032-bilin-module` and the runnable examples `031.cokernel`, `033.lift-mono`, `032.change-value`, `034.discriminant-form-arrows`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.207: Recover an overlattice from a subgroup of the discriminant form
Deliverable: A reader can recover an overlattice from a subgroup of the discriminant form. The worked calculation includes `034.overlattice` (D8 with a spinor class s, q(s) = 2: L_H = E8).
Inspect: Run the worked example for `034.overlattice` in `README.md` and compare the result with its independent derivation. Check `034.discriminant-quadratic-form` (A1: q_A(generator) = ½ mod 2; E7: 3/2 mod 2), `050.change-lifts` (Over ℤ → ℚ, 2ℤ ≤ ⟨1⟩ becomes the top), `034.metric-dual` (A1^# = ½A1 and N = ½ at the generator). Check the hypotheses and refusals for all listed cases and compare the supported regions with `just audit` and the sealed suite.
Acceptance: just accept

### Unit U150: T084
Paths: tests/fixed/034-integral-lattice/**, tests/checked/IntegralLattice.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3h
Agent: weaker
- [ ] T084 id = "T084"
    order = 206
    prerequisites = ["T248", "T042", "T074", "dzackgarza/lean-categories#280:T40100", "dzackgarza/lean-categories#280:T40065", "dzackgarza/lean-categories#280:T40066", "dzackgarza/lean-categories#280:T40071", "dzackgarza/lean-categories#280:T40068", "dzackgarza/lean-categories#280:T40072", "T48014"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close dual lattices and discriminant groups. Role: test. Items: `034.metric-dual`, `034.dual-comparison`, `034.discriminant-group`, `034.discriminant-bilinear-form`, `034.discriminant-quadratic-form`, `034.discriminant-form-arrows`, `034.root-lattice`, `034.root-a-dual`, `034.determinant`, `034.unimodular`, `034.hyperbolic-plane`, `034.discriminant-representation`. Agent: weaker. Proves: the dual lattice, its quotient and the form on the quotient. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T084. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/IntegralLattice.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/034-integral-lattice/.*acceptance-v1' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/034-integral-lattice/acceptance-v1.cas` prints `pass tests/fixed/034-integral-lattice/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit U151: T092
Paths: tests/fixed/050-subobjects-bilin-module/**, tests/checked/SubobjectsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 1h
Agent: weaker
- [ ] T092 id = "T092"
    order = 207
    prerequisites = ["T248", "T066", "T075", "T084", "dzackgarza/lean-categories#280:T40050", "dzackgarza/lean-categories#280:T40048", "dzackgarza/lean-categories#280:T40049", "dzackgarza/lean-categories#280:T49009", "dzackgarza/lean-categories#280:T40069", "T48014"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the statements that close chains of subobjects with forms. Role: test. Items: `050.subobject`, `050.inclusion`, `050.domain-comparison`, `050.change-lifts`, `050.to-module-subobjects`, `050.inverse-image`, `050.saturation`, `050.meet-join`, `034.primitive`, `034.overlattice`. Agent: weaker. Proves: successive restrictions of a form equal the restriction to the composite. Full text: [records/closing-tasks.md](records/closing-tasks.md), section T092. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `python3 scripts/check_corpus.py` exits with status 0.\n- `lake env lean tests/checked/SubobjectsBilinModule.lean` exits with status 0 and prints nothing.\n- `grep -c '^tests/fixed/050-subobjects-bilin-module/.*acceptance-v1' tests/expected.tsv` prints `1`.\n- After the integration task of the milestone, `just run tests/fixed/050-subobjects-bilin-module/acceptance-v1.cas` prints `pass tests/fixed/050-subobjects-bilin-module/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`."

### Unit U152: T40141
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, releases/v4.cells, README.md
Budget: 1h
Agent: standard
- [ ] T40141 id = "T40141"
    order = 208
    prerequisites = ["T084", "T092", "T48014"]
    requirements = ["FR-102", "FR-103", "FR-105", "SC-102", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Integrate the worked example for `034.overlattice`. Role: integration. Verify the immutable suite tag set on the last independent test commit before backend work. Keep the expected answers fixed during integration. Publish the tag with the accepted capability and verify its row in ai-review-ci pins/suites.tsv before relying on the release. Use the contract and backend revisions already pinned for v4.45. Record all newly passing rows in `tests/green.txt` and every covered obligation and region that passes in `releases/v4.cells`. Use published programs without reading their source. In `README.md` give the audit counts for `034-integral-lattice`, `050-subobjects-bilin-module` and the runnable examples `034.overlattice`, `034.discriminant-quadratic-form`, `050.change-lifts`, `034.metric-dual`, `050.subobject`. Supply their inputs, hypotheses, expected results, refusals and links to the independent sealed statements. Identify unsupported cases. Keep `CasElaborator/` unchanged. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.46: Compute group actions on a lattice and its discriminant
Deliverable: Group generators determine the action on a discriminant form. A reader can recover the isotropic subgroups and the relevant finite images.
Inspect: Compare the action of each generator with the induced action on the finite image and the isotropic orbit computation.
Acceptance: just run tests/research/groups/infinite-groups-through-finite-images.cas tests/research/groups/isotropic-subgroups.cas && just accept

### Unit U153: T250
Paths: tests/research/groups/**, tests/checked/ResearchGroups.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
Agent: weaker
- [ ] T250 id = "T250"
    order = 209
    prerequisites = ["T40141"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the research questions on groups, actions and discriminants. Role: test. Agent: weaker. Proves: the values of the group questions are fixed before a program answers them. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T250. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `grep -c '^test ' tests/research/groups/*.cas` prints four numbers whose sum is at least `37`.\n- `just test-file tests/checked/ResearchGroups.lean` exits with status 0.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit U155: T380
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells, README.md
Budget: 3h
Agent: weaker
- [ ] T380 id = "T380"
    order = 210
    prerequisites = ["T250"]
    requirements = ["FR-001", "FR-002", "SC-003", "SC-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Run the acceptance questions on lattices and bilinear forms. Role: integration. Agent: weaker. Proves: every question of the original acceptance corpus is answered. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T380. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/acceptance/lattices.cas tests/acceptance/extensions/rx08-ordinary-kernel.cas tests/acceptance/extensions/rx-lift-prescribed-stages.cas tests/acceptance/extensions/rx-lift-source-comparison.cas` prints four `pass` lines.\n- `grep -c '^tests/acceptance/' tests/green.txt` prints a number not smaller than `32`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U156: T106
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
Agent: weaker
- [ ] T106 id = "T106"
    order = 211
    prerequisites = ["T380"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on groups given by generators. Role: integration. Agent: weaker. Proves: subgroups given by generators have their orders, orbits, stabilizers and cosets. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T106. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/groups/generated-subgroups.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U157: T107
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
Agent: weaker
- [ ] T107 id = "T107"
    order = 212
    prerequisites = ["T106"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on the action of isometries on the discriminant. Role: integration. Agent: weaker. Proves: the homomorphism from the isometries to the discriminant form is computed as a map. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T107. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/groups/lattice-isometries.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U158: T108
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
Agent: weaker
- [ ] T108 id = "T108"
    order = 213
    prerequisites = ["T107"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-006", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on isotropic subgroups and on finite images. Role: integration. Agent: weaker. Proves: orbits of an infinite group are computed through a finite image only under the two hypotheses. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T108. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/groups/infinite-groups-through-finite-images.cas tests/research/groups/isotropic-subgroups.cas` prints two `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

## Milestone v4.300: Recover affine families and their fibres from presented algebras
Deliverable: A user can construct an affine family over its base, recover the maps between fibres and reproduce the original acceptance corpus.
Inspect: Run `just run tests/research/algebras/families.cas` and compare the result to the specified base and the fibre maps. Confirm all 287 original questions at this revision.
Acceptance: just test-milestone v4.46

### Unit U154: T379
Paths: tests/research/algebras/**, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3h
Agent: weaker
- [ ] T379 id = "T379"
    order = 214
    prerequisites = ["T40141"]
    requirements = ["FR-001", "FR-003", "FR-006", "FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the research questions on algebras and affine schemes. Role: test. Agent: weaker. Proves: nilpotent elements, both factors of a pushout and the base of a family are kept. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T379. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `grep -c '^test ' tests/research/algebras/*.cas` prints three numbers whose sum is at least `22`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit U159: T112
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3h
Agent: weaker
- [ ] T112 id = "T112"
    order = 215
    prerequisites = ["T379"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-006", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on presented algebras and their differentials. Role: integration. Agent: weaker. Proves: the pushout of two algebras keeps nilpotent elements and both factors. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T112. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/category-versions/affine-fibre-maps-v1.cas tests/research/algebras/presented.cas tests/research/algebras/differentials.cas` prints three `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U160: T113
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
Agent: weaker
- [ ] T113 id = "T113"
    order = 216
    prerequisites = ["T112"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-006", "FR-007", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on affine families as schemes. Role: integration. Agent: weaker. Proves: the pullback of affine schemes is computed from the maps of rings with its two projections. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T113. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/algebras/families.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U161: T114
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2h
Agent: weaker
- [ ] T114 id = "T114"
    order = 217
    prerequisites = ["T113"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-006", "FR-007", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on schemes over a base. Role: integration. Agent: weaker. Proves: a map over a base is accepted only when its triangle commutes. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T114. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/algebras/families.cas` prints one `pass` line.\n- `just run tests/spike/negative/noncommuting-affine-triangle.cas tests/research/algebras/refused/negation-over-the-identity-family.cas` prints two lines that begin with `refused invalid`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U162: T381
Paths: scripts/milestones/**
Budget: 1h
Agent: weaker
- [ ] T381 id = "T381"
    order = 218
    prerequisites = ["T108", "T114"]
    requirements = ["FR-008", "SC-002", "SC-003"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Check the affine family calculations and the earlier algebraic controls. Role: integration. Agent: weaker. Proves: the milestone is checked again by one command. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T381. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just test-milestone v4.46` ends with `milestone v4.46 holds`.\n- `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

## Milestone v4.47: Compute a point configuration, its Picard lattice and its plane curves
Deliverable: The calculation recovers intersection numbers, ideals, normalizations and singularity lengths from the selected points and curves.
Inspect: Compare the plane curve data with the point conditions and Picard intersections in the three worked files.
Acceptance: just run tests/research/geometry/points.cas tests/research/geometry/picard-lattices.cas tests/research/geometry/curves.cas && just accept

### Unit U163: T382
Paths: tests/research/geometry/points.cas, tests/research/geometry/picard-lattices.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
Agent: weaker
- [ ] T382 id = "T382"
    order = 219
    prerequisites = ["T381"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the questions on point configurations and Picard lattices. Role: test. Agent: weaker. Proves: the exact conditions on points and the intersection numbers are fixed. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T382. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `grep -c '^test ' tests/research/geometry/points.cas tests/research/geometry/picard-lattices.cas` prints two numbers, at least `11` and `16`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit U164: T383
Paths: tests/research/geometry/curves.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3h
Agent: weaker
- [ ] T383 id = "T383"
    order = 220
    prerequisites = ["T382"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the questions on plane curves and their singular points. Role: test. Agent: weaker. Proves: the ideals, normalizations and lengths of the singular points are fixed. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T383. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `grep -c '^test ' tests/research/geometry/curves.cas` prints a number not smaller than `22`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit U167: T386
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
Agent: weaker
- [ ] T386 id = "T386"
    order = 221
    prerequisites = ["T383"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on points, lattices and plane curves. Role: integration. Agent: weaker. Proves: the exact geometry of points, lattices and curves is computed in the language. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T386. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/geometry/points.cas tests/research/geometry/picard-lattices.cas tests/research/geometry/curves.cas` prints three `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

## Milestone v4.301: Compare geometric families and their automorphisms, covers and pairs
Deliverable: A researcher can reproduce the families, distinguish automorphisms of the specified data and check covers and stable pairs with their required choices.
Inspect: Run the families and automorphism examples beside the fan, cover and sextic certificates. Check the corrected statements with the full geometry command.
Acceptance: just test-milestone v4.47

### Unit U165: T384
Paths: tests/research/geometry/families.cas, tests/research/geometry/automorphisms.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3h
Agent: weaker
- [ ] T384 id = "T384"
    order = 222
    prerequisites = ["T383"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the questions on families and on automorphisms. Role: test. Agent: weaker. Proves: the exact computations behind the families and their automorphisms are fixed. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T384. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `grep -c '^test ' tests/research/geometry/families.cas tests/research/geometry/automorphisms.cas` prints two numbers, at least `11` and `14`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit U166: T385
Paths: tests/research/geometry/fans-and-polytopes.cas, tests/research/geometry/covers.cas, tests/research/geometry/sextic-and-pairs.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
Agent: weaker
- [ ] T385 id = "T385"
    order = 223
    prerequisites = ["T384"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the questions on fans, covers, the sextic and pairs. Role: test. Agent: weaker. Proves: the certificates of the remaining corrected statements are fixed. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T385. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `grep -c '^test ' tests/research/geometry/fans-and-polytopes.cas tests/research/geometry/covers.cas tests/research/geometry/sextic-and-pairs.cas` prints three numbers, at least `8`, `9` and `13`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit U168: T387
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
Agent: weaker
- [ ] T387 id = "T387"
    order = 224
    prerequisites = ["T386", "T385"]
    requirements = ["FR-001", "FR-004", "FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on families, automorphisms, covers and pairs. Role: integration. Agent: weaker. Proves: the exact geometry of families and covers is computed in the language. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T387. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/geometry/families.cas tests/research/geometry/automorphisms.cas tests/research/geometry/fans-and-polytopes.cas tests/research/geometry/covers.cas tests/research/geometry/sextic-and-pairs.cas` prints five `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U169: T388
Paths: scripts/milestones/**
Budget: 1h
Agent: weaker
- [ ] T388 id = "T388"
    order = 225
    prerequisites = ["T387"]
    requirements = ["FR-008", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Verify the exact geometric calculations on the recorded inputs. Role: integration. Agent: weaker. Proves: the milestone is checked again by one command. Full text: [records/V4-RES-A.md](records/V4-RES-A.md), section T388. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just test-milestone v4.47` ends with `milestone v4.47 holds`."

## Milestone v4.49: Overlattices, isotropic quotients and discriminant actions as maps
Deliverable: The discriminant group of an overlattice, both quotients by an isotropic submodule and the action of the isometries are computed with their maps.
Inspect: `just run tests/research/lattices/discriminant-of-an-overlattice.cas tests/category-versions/isotropic-quotient-v2.cas`; compare the first file with the entry of research.md that it names.
Acceptance: just test-milestone v4.49

### Unit U170: T251
Paths: tests/research/lattices/**, tests/checked/ResearchLattices.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
Agent: weaker
- [ ] T251 id = "T251"
    order = 226
    prerequisites = ["T388"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the research questions on overlattices and isotropic submodules. Role: test. Agent: weaker. Proves: the maps between a lattice, its overlattice and the discriminant groups are fixed. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T251. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `grep -c '^test ' tests/research/lattices/*.cas` prints five numbers whose sum is at least `37`.\n- `just test-file tests/checked/ResearchLattices.lean` exits with status 0.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit U171: T115
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
Agent: weaker
- [ ] T115 id = "T115"
    order = 227
    prerequisites = ["T251"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007", "FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on overlattices with their discriminant maps. Role: integration. Agent: weaker. Proves: the discriminant group of an overlattice is the quotient of an orthogonal subgroup by the glued subgroup. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T115. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/lattices/overlattices.cas tests/research/lattices/discriminant-of-an-overlattice.cas tests/research/lattices/hyperbolic-plane-quotients.cas tests/research/lattices/rank-five-isometry.cas` prints four `pass` lines.\n- `just run tests/research/lattices/refused/isometry-that-moves-the-subgroup.cas tests/research/lattices/refused/form-on-a-quotient-that-is-not-orthogonal.cas tests/spike/negative/nonprimitive-isotropic-reduction.cas` prints three lines that begin with `refused invalid`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U172: T126
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2h
Agent: weaker
- [ ] T126 id = "T126"
    order = 228
    prerequisites = ["T115"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on submodules of a module with a form. Role: integration. Agent: weaker. Proves: the orthogonal submodule and the factors of a map through it are computed. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T126. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/lattices/two-quotients.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U173: T122
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
Agent: weaker
- [ ] T122 id = "T122"
    order = 229
    prerequisites = ["T126"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on the literal quotient by an isotropic submodule. Role: integration. Agent: weaker. Proves: the quotient keeps the torsion that a submodule without saturation produces. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T122. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/category-versions/isotropic-quotient-v2.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U174: T123
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
Agent: weaker
- [ ] T123 id = "T123"
    order = 230
    prerequisites = ["T122"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on the maps between modules with a form. Role: integration. Agent: weaker. Proves: the projection, the inclusion and both factors preserve the form and the value module. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T123. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/category-versions/isotropic-quotient-v2.cas tests/research/lattices/two-quotients.cas` prints two `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U175: T124
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2h
Agent: weaker
- [ ] T124 id = "T124"
    order = 231
    prerequisites = ["T123"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on kernels and images of discriminant actions. Role: integration. Agent: weaker. Proves: the kernel, the image and an inverse image of the discriminant action are subgroups with inclusions. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T124. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/groups/lattice-isometries.cas tests/research/lattices/discriminant-of-an-overlattice.cas` prints two `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U176: T389
Paths: scripts/milestones/**
Budget: 1h
Agent: weaker
- [ ] T389 id = "T389"
    order = 232
    prerequisites = ["T124"]
    requirements = ["FR-008", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone of overlattices and isotropic submodules. Role: integration. Agent: weaker. Proves: the milestone is checked again by one command. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T389. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just test-milestone v4.49` ends with `milestone v4.49 holds`."

## Milestone v4.50: Compute orbits of indefinite lattices with checked hypotheses
Deliverable: A researcher can recognize equivalent isotropic data, compute involutions and boundary points and see which theorem reduces the infinite action.
Inspect: Compare the orbit representatives and basis changes in the indefinite lattice examples.
Acceptance: just run tests/research/lattices/indefinite/basis-changes.cas tests/research/lattices/indefinite/involutions.cas && just accept

### Unit U177: T390
Paths: tests/research/lattices/indefinite/**, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
Agent: weaker
- [ ] T390 id = "T390"
    order = 233
    prerequisites = ["T389"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the questions on indefinite lattices, involutions and boundary points. Role: test. Agent: weaker. Proves: the orbits, reductions and gluings of indefinite lattices are fixed. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T390. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `grep -c '^test ' tests/research/lattices/indefinite/*.cas` prints four numbers whose sum is at least `30`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit U179: T392
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
Agent: weaker
- [ ] T392 id = "T392"
    order = 234
    prerequisites = ["T390"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007", "FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on isotropic orbits, involutions and boundary points. Role: integration. Agent: weaker. Proves: orbits of an infinite group are answered by a theorem with checked hypotheses. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T392. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/lattices/indefinite/basis-changes.cas tests/research/lattices/indefinite/involutions.cas tests/research/lattices/indefinite/isotropic-orbits.cas tests/research/lattices/indefinite/boundary-points.cas` prints four `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

## Milestone v4.302: Reconstruct the invariant and definite lattice classifications
Deliverable: The two classifications display a lattice for every one of the 75 invariant and 128 definite entries.
Inspect: Compare both lists entry by entry, check the realization of each representative and rerun the indefinite orbit examples.
Acceptance: just test-milestone v4.50

### Unit U178: T391
Paths: tests/research/lattices/two-elementary/**, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
Agent: weaker
- [ ] T391 id = "T391"
    order = 235
    prerequisites = ["T390"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the 75 invariant lattices and the 128 definite lattices. Role: test. Agent: weaker. Proves: two finite classifications are available as lists with a lattice for each entry. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T391. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `grep -c '^test ' tests/research/lattices/two-elementary/*.cas` prints numbers that are at least `154`, `99` and `7`, in the order of the names definite, invariant, two.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit U180: T393
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
Agent: weaker
- [ ] T393 id = "T393"
    order = 236
    prerequisites = ["T392", "dzackgarza/lean-categories#7:T049", "T391"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007", "FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on the two lists of lattices. Role: integration. Agent: weaker. Proves: the two lists are checked entry by entry. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T393. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/lattices/two-elementary/invariant-lattices.cas tests/research/lattices/two-elementary/definite-lattices.cas tests/research/lattices/two-elementary/two-lattices-in-one-genus.cas` prints three `pass` lines.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U181: T394
Paths: scripts/milestones/**
Budget: 1h
Agent: weaker
- [ ] T394 id = "T394"
    order = 237
    prerequisites = ["T393"]
    requirements = ["FR-008", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Reproduce both lattice lists and check their invariants. Role: integration. Agent: weaker. Proves: the milestone is checked again by one command. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T394. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just test-milestone v4.50` ends with `milestone v4.50 holds`."

## Milestone v4.51: Modules, resolutions and localizations over polynomial rings
Deliverable: Kernels, resolutions, Tor, Ext, Fitting ideals and localizations over polynomial rings and their quotients are computed with their maps.
Inspect: `just run tests/research/modules/resolutions.cas tests/research/modules/fitting-ideals.cas`; open both files next to the output.
Acceptance: just test-milestone v4.51

### Unit U182: T395
Paths: tests/research/modules/**, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3.5h
Agent: weaker
- [ ] T395 id = "T395"
    order = 238
    prerequisites = ["T394"]
    requirements = ["FR-001", "FR-006", "FR-010", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the research questions on modules over polynomial rings. Role: test. Agent: weaker. Proves: relations, resolutions, Fitting ideals and localizations over a ring without normal form are fixed. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T395. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `grep -c '^test ' tests/research/modules/*.cas` prints four numbers whose sum is at least `32`.\n- `python3 scripts/check_corpus.py` exits with status 0."

### Unit U183: T116
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
Agent: weaker
- [ ] T116 id = "T116"
    order = 239
    prerequisites = ["T395"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on localizations with zero divisors. Role: integration. Agent: weaker. Proves: a localization returns its map, also when it kills nonzero elements. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T116. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/category-versions/localization-maps-v3.cas tests/research/modules/localizations.cas` prints two `pass` lines.\n- `just run tests/spike/negative/nonunit-prime-localization-factor.cas` prints a line that begins with `refused invalid`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U184: T119
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2.5h
Agent: weaker
- [ ] T119 id = "T119"
    order = 240
    prerequisites = ["T116"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on maps and relations over polynomial rings. Role: integration. Agent: weaker. Proves: kernel, image and cokernel of a map between modules over a polynomial ring are computed with their maps. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T119. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/modules/presentations.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U185: T120
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2h
Agent: weaker
- [ ] T120 id = "T120"
    order = 241
    prerequisites = ["T119"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on submodules over polynomial rings. Role: integration. Agent: weaker. Proves: membership, intersection and saturation of submodules are decided. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T120. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/modules/presentations.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U186: T125
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 2h
Agent: weaker
- [ ] T125 id = "T125"
    order = 242
    prerequisites = ["T120"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on quotients and homology over polynomial rings. Role: integration. Agent: weaker. Proves: a map descends to a quotient exactly when it kills the relations. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T125. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/modules/presentations.cas tests/research/modules/resolutions.cas` prints two `pass` lines.\n- `just run tests/research/modules/refused/map-that-does-not-descend.cas` prints a line that begins with `refused invalid`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U187: T117
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3h
Agent: weaker
- [ ] T117 id = "T117"
    order = 243
    prerequisites = ["T125"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on resolutions, Tor and Ext. Role: integration. Agent: weaker. Proves: the derived functors are computed from a free resolution and do not depend on it. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T117. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/research/modules/resolutions.cas` prints one `pass` line.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U188: T121
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v4.cells
Budget: 3.5h
Agent: weaker
- [ ] T121 id = "T121"
    order = 244
    prerequisites = ["T117"]
    requirements = ["FR-001", "FR-003", "FR-004", "FR-005", "FR-007", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer the questions on Fitting ideals and the two rank loci. Role: integration. Agent: weaker. Proves: Fitting ideals commute with every change of rings, and constant fibre dimension is not freeness. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T121. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just run tests/category-versions/fitting-ideal-transport-v2.cas tests/research/modules/fitting-ideals.cas` prints two `pass` lines.\n- `just run tests/spike/negative/nonfree-local-trivialization.cas` prints a line that begins with `refused invalid`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit U189: T396
Paths: scripts/milestones/**
Budget: 1h
Agent: weaker
- [ ] T396 id = "T396"
    order = 245
    prerequisites = ["T121"]
    requirements = ["FR-008", "SC-002"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone of modules over polynomial rings. Role: integration. Agent: weaker. Proves: the milestone is checked again by one command. Full text: [records/V4-RES-B.md](records/V4-RES-B.md), section T396. Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "- `just test-milestone v4.51` ends with `milestone v4.51 holds`.\n- `python3 scripts/check_frozen.py \"$(cat frozen.tag)\"` prints `frozen: no kernel change`."

### Unit U190: T40142
Paths: releases/v4.toml, releases/v4.cells, README.md
Budget: 1h
Agent: frontier
- [ ] T40142 id = "T40142"
    order = 246
    prerequisites = ["T396", "dzackgarza/lean-categories#248:T062", "dzackgarza/lean-categories#7:T504", "dzackgarza/lean-categories#7:T009", "dzackgarza/lean-categories#7:T012", "dzackgarza/lean-categories#7:T065", "dzackgarza/lean-categories#7:T074", "dzackgarza/lean-categories#7:T083", "dzackgarza/lean-categories#7:T092", "dzackgarza/lean-categories#7:T101", "dzackgarza/lean-categories#7:T022", "dzackgarza/lean-categories#7:T515", "dzackgarza/lean-categories#7:T026", "dzackgarza/lean-categories#7:T029", "dzackgarza/lean-categories#7:T525", "dzackgarza/lean-categories#7:T039", "dzackgarza/lean-categories#7:T059", "dzackgarza/lean-categories#7:T534", "dzackgarza/lean-categories#7:T537", "dzackgarza/lean-categories#7:T543", "dzackgarza/lean-categories#30:T023"]
    requirements = ["FR-106", "SC-102", "SC-103", "SC-104"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Release version 4. Role: integration. Agent: frontier. Write `releases/v4.toml` with the revisions of the four repositories and the tag of the test suite. Freeze `releases/v4.cells`: the pairs of obligation and region that the version promises. State in `README.md` what the version computes and what the audit lists as open. Create the tag `v4.0` on the pushed commit. Working rules: [docs/roles/integration.md](../../docs/roles/integration.md). Formal milestone: lean-categories 017 v4.45; Leaves milestone: lean-cas-dsl-leaves 096 v4.45."
    acceptance = "`just accept` ends `result: CONSISTENT`; `just audit --require releases/v4.cells` exits 0; `git describe --exact-match` prints `v4.0` after the milestone is pushed."

<!-- itree-task-document:v1:end -->
