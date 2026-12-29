# Milestone v3.119: Connected computations in the installed notebook
Deliverable: A notebook of nine cells runs in the installed program; later cells use the results of earlier ones, and a restart or a failure never mixes two sessions.
Inspect: open `notebooks/research-session.ipynb` in Jupyter and run all cells; `cat releases/notebook-v3.txt` shows the recorded run.
Acceptance: just test-milestone v3.119

The plugin exists since v3.116, and lean-jupyter-kernel 002 installs it. This milestone runs the installed program as a reader of the repository would use it: a notebook with several cells in which a later cell uses what an earlier one returned. It also measures the two budgets of the original specification that apply in version 3 and collects the state of each of its obligations.

## T254: Seal the notebook and the controls of its session
Role: test
Agent: weaker
Budget: 2.5h
Prerequisites: T377
Paths: notebooks/research-session.ipynb, tests/notebook/**, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 005 v3.111
Leaves milestone: lean-cas-dsl-leaves 090 v3.118
Requirements: FR-007, FR-008, SC-004
Catalogue items: none, infrastructure
Proves: what a user sees in the notebook is fixed before it is run

### Write
1. `notebooks/research-session.ipynb` has the six cells of the following table, whose text is that of `tests/session/connected/` without a change, and no stored output:

| Cell | Text | Result |
| --- | --- | --- |
| 1 | the first file, all lines up to and including `arithmetic_quotient` and its test | three assertions hold |
| 2 | the rest of the first file | five assertions hold; the first uses the value 144/35 of cell 1 |
| 3 | the second file | two assertions hold |
| 4 | the third file, up to and including `repeated_v2` and its test | two assertions hold |
| 5 | the rest of the third file | one assertion holds, for M applied to the vector of cell 4 |
| 6 | the fourth file | four assertions hold |

   Cells 7 to 9 use the results in other ways. Cell 7: `assert |pb_square × pb_square| = 81` with the product in the category of sets. Cell 8: the last block of `tests/category-versions/algebra-v0.cas` with its set X and its table; its displayed results are `unknown`, then `true` after the assumption, then the object with the same set and table. Cell 9: `let Q := DihedralQuandle(3)` and `assert |Hom(Q, Q)| = 9`, an addition that came after the baseline.
2. `tests/notebook/session-controls.tsv` has the columns `CONTROL`, `ACTION`, `EXPECTED`:

   | CONTROL | ACTION | EXPECTED |
   | --- | --- | --- |
   | rerun | run cell 3 a second time | the same two results, one new display each, and `pb_P` bound to the new value |
   | failure | run a cell that binds `x := 1 in ℤ` and asserts `x = 2 in ℤ` | the statement is reported as false, and `x` is not bound afterwards |
   | cancellation | interrupt a cell that asks for the number of elements of `Hom(Fin(9) in Sets, Fin(9) in Sets)` by enumeration | the cell ends as cancelled; cell 2 run again gives its five results |
   | restart | restart the session and run cell 2 alone | `arithmetic_quotient` is an unknown name, and nothing is replayed silently |
   | stale owner | after the restart, use a returned object of the old session through its old reference | refused; no value of the old session reaches the new one |
   | inspection | inspect `pb_f`, `repeated_M` and `F9translation` and complete `pb_P.` | source, target, chosen structures and applicable methods, and no call of a leaf |

   F9x and F9y are fields with 9 elements, and 9⁹ = 387420489 maps go from a set with 9 elements to itself.

### Accept
- `python3 -c "import json;d=json.load(open('notebooks/research-session.ipynb'));c=[x for x in d['cells'] if x['cell_type']=='code'];print(len(c),sum(len(x['outputs']) for x in c),sum(''.join(x['source']).count('\\ntest ')+''.join(x['source']).startswith('test ') for x in c[:6]))"` prints `9 0 17`.
- `python3 scripts/check_corpus.py` exits with status 0.

## T055: Run the notebook through the installed program
Role: integration
Agent: weaker
Budget: 4h
Prerequisites: T254, lean-jupyter-kernel 002 T007
Paths: releases/notebook-v3.txt, README.md, docs/notebook.md
Formal milestone: lean-categories 005 v3.111
Leaves milestone: lean-cas-dsl-leaves 090 v3.118
Requirements: FR-008, FR-009, SC-004
Catalogue items: none, infrastructure
Proves: the same session serves files, the notebook and later the Python client

### Write
1. Install the revisions of `baseline-v3` with the additions of T177 and the worker of lean-jupyter-kernel 002 T007 in an empty environment, by the commands that `docs/notebook.md` states. When a command is missing there, add it.
2. Execute `notebooks/research-session.ipynb` with `jupyter execute` in that environment. All 17 assertions hold, each name occurs exactly once, and each of the four connected computations has at least one completed call of a leaf. The computations belong to four areas: number systems, finite sets, linear algebra, and finite fields.
3. Run the six controls of `tests/notebook/session-controls.tsv`.
4. Compare the texts of all cells with `tests/session/connected/`; they are equal.
5. `releases/notebook-v3.txt` has the revisions, one line per assertion with its name and result, one line per control, and the elapsed time of each cell. After the first cell a cell without a new computation takes less than two seconds.
6. `README.md` says how to start the notebook, in at most ten lines, and links `docs/notebook.md`.

The nine additions of v3.118 run in the notebook as well: lean-jupyter-kernel 002 T007 runs their files through the installed program, and its result is cited in `releases/notebook-v3.txt`. A failure of the worker, of the plugin or of the display is repaired by the role that owns it; the notebook text does not change.

### Accept
- `grep -c '^v1\..*holds$' releases/notebook-v3.txt` prints `17`.
- `grep -c '^control .* ok$' releases/notebook-v3.txt` prints `6`.
- `python3 scripts/check_frozen.py core-notebook` prints `frozen: no kernel change`.

## T056: Measure the budgets and record the state of the obligations
Role: integration
Agent: weaker
Budget: 3.5h
Prerequisites: T055, lean-cas-dsl-leaves 000 T003, lean-cas-dsl-leaf-contracts 001 T035
Paths: releases/assessment-v3.md, releases/timing/**
Formal milestone: lean-categories 005 v3.111
Leaves milestone: lean-cas-dsl-leaves 090 v3.118
Requirements: FR-001, FR-002, FR-012, SC-005, SC-006
Catalogue items: none, infrastructure
Proves: the finished part of the specification and the open part are distinguished in public

### Write
1. **The kernel of the 3 × 3 matrix.** The question `subspaces.kernel` of `tests/acceptance/linear_algebra.cas` is run with all lines before it, in a new process, with the installed revisions of T055. The total time from the start of the process to the printed result is less than 60 seconds. The time is split into reading and elaboration, start of the leaf, computation, and output. Installation and compilation are not included and are stated separately. No line is left out, no matrix is made smaller, and no process is started before the measurement. Three runs are recorded with the shared timing recorder; all three are below the limit.
2. **The ordinary feedback.** `just test-commit` on a change of one test file ends in less than 60 seconds, and the build and check of a changed file of this repository in less than 300 seconds. Both times are recorded.
3. **The complete program.** `lake env lean --run tests/checked/FullExtensionAcceptance.lean` without an argument runs all four modes.
4. `releases/assessment-v3.md` has the following table with the revision and the last line of output for each entry of the second column:

| Obligation | Evidence in version 3 | Later part |
| --- | --- | --- |
| FR-001 mathematical questions in the language | the 238 assertions of v3.115 | the 49 on lattices and forms in v4.46 |
| FR-002 meaning does not depend on the implementation | `tests/additions/exchange/smith.cas` with its five manifests; every green row under `default`, `gap` and `mixed` | the same rows in versions 4 and 5 |
| FR-009 growth in both directions | the nine additions of v3.118 | none |
| FR-012 universes and realization | the ordinary categories of versions 1 to 3 | T001 in v5.518 |
| SC-004 connected computations and additions | `releases/notebook-v3.txt`, `audits/additions-v3.md` | none |
| SC-005 invariance, correct primitive operations, composition | `tests/checked/CoreCorrectness.lean` proves safety, evaluation and preservation of the session for the evaluator itself; the suite tests the claims of the leaves | T003 in v5.518 |
| SC-006 budgets | the time of `subspaces.kernel` below | the budget of the lifts in v4.46 |

A time over its limit is repaired in the part that takes it, by a core or a leaf task, and the measurement is repeated. The limit does not change.

### Accept
- `lake env lean --run tests/checked/FullExtensionAcceptance.lean` exits with status 0 and prints four lines that end with `ok` and begin with `baseline:`, `source-check:`, `new-construction:` and `trials:`.
- `ls releases/timing/v3-kernel-*.json | wc -l` prints `3`, and each file has a total of less than 60 seconds.
- `just accept` ends with `result: CONSISTENT`.

## T378: Close the milestone of the notebook
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T056
Paths: scripts/milestones/**
Formal milestone: lean-categories 005 v3.111
Leaves milestone: lean-cas-dsl-leaves 090 v3.118
Requirements: FR-008, FR-010
Catalogue items: none, infrastructure
Proves: the notebook is executed again by one command

### Write
Write `scripts/milestones/v3.119.txt` with the two commands `$ jupyter execute notebooks/research-session.ipynb` and `$ lake env lean --run tests/checked/FullExtensionAcceptance.lean trials`. Below each command stands its output.

### Accept
- `just test-milestone v3.119` ends with `milestone v3.119 holds`.
