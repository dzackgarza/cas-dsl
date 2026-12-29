# Milestone v5.517: Trace evaluation of a notebook cell through the public kernel
Deliverable: Every expression reaches the same evaluator. A user can inspect how a cell was answered and distinguish a mathematical refusal, a missing implementation and a broken call.
Inspect: Compare `CompleteCatalogue.lean` and `CompleteInvocation.lean` against the trace of a notebook cell. Replaying it produces the same answer.
Acceptance: lake env lean --run tests/checked/CompleteKernel.lean && lake env lean --run tests/checked/NotebookExecutionTrace.lean && python3 scripts/check_kernel_generic.py

**Every obligation of the specification has a command that shows it**

One table lists all 25 requirements and success criteria with a command and its output; a session can be traced and used from Python.

Open `releases/assessment-v5.md` and run the command of any row; `uv run --project python/cas_client pytest tests/client -q`.

Run `just test-milestone v5.517` for this check.

All categories, both parity tables and the higher mathematics exist when this milestone starts. What remains are the obligations of the original specification that speak about the whole: every published statement is checked in one environment, every form of the language runs through the one evaluator, every way in which a call can end is exercised, a session can be observed and used from Python, and each requirement has a command that shows it.

T003 and T185 change `CasElaborator/`. They are the only tasks of versions 2 to 5 besides the notebook plugin that do so, and T403 fixes the new state by a tag.

## T256: Seal the tests that close the specification
Role: test
Agent: weaker
Budget: 4h
Prerequisites: T402, 004 T40142, lean-categories 005 T209
Paths: tests/closure/**, tests/trace/**, tests/client/**, tests/checked/CompleteKernel.lean, tests/checked/CompleteInvocation.lean, tests/checked/NotebookExecutionTrace.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-002, FR-004, FR-005, FR-007, FR-008, SC-001, SC-005
Catalogue items: none, infrastructure
Proves: the closing obligations are fixed as tables and programs before they are met

### Write
1. **Forms.** `tests/closure/forms.tsv` has the columns `FORM`, `SECTION`, `FILE`, `TEST`. There is one row for each production of the grammar in the section "Source syntax" of [dsl.md](../../001-categorical-research-language/contracts/dsl.md) and for each constructor, method and word that the later sections of that file introduce, with its section and with a test of the suite in which it occurs. A form that no test contains gets a test in `tests/closure/forms.cas`, with a value that the section states.
   Eight rows are about continuations, that is, uses of a returned value: a returned map is composed; a leg of a returned limit is applied; a returned factor is compared with another map; a returned isomorphism is inverted; a component of a natural transformation is applied to an element; a lift along a fibration is used as the input of the next lift; a member of an indexed family is selected after the family was returned; a returned function is evaluated later than the cell that returned it.
2. `tests/checked/CompleteKernel.lean` has a `main` that reads this table, runs every file once with the evaluator that `cas-elaborator run` uses, and prints `ok FORM` or `MISSING FORM: <outcome>` for each row and `forms: <n> ok` at the end. The exit status is 1 when a line `MISSING` occurs.
3. **Ends of a call.** `tests/closure/invocation.tsv` has the columns `CONTROL`, `FILE`, `LEAVES`, `EXPECTED`:

   | CONTROL | What happens | EXPECTED |
   | --- | --- | --- |
   | typed-result | a map, an object with maps, a finite list, an integer, a truth value and a lazy enumeration are returned | `pass` for one file each |
   | domain | the input lies outside every claimed region | `gap` with the item and the region |
   | hypothesis | a hypothesis of the operation is false for the input | `refused invalid`, before a process starts |
   | duplicate | two registrations for one obligation on one region | `refused ambiguousRealization` |
   | no-leaf | `tests/session/empty-leaves.json` | `refused noImplementation` |
   | missing-program | `tests/fixtures/leaf-missing.json` | `refused unavailable` |
   | missing-package | `tests/fixtures/leaf-without-sage.json` | `refused unavailable` |
   | import-only | `tests/fixtures/leaf-import-only.json` | `refused unavailable` |
   | malformed-reply | a leaf that answers with a value of another type | `refused unavailable`, and the message names the leaf and the expected type |
   | crash | a leaf that ends in the middle of a call | `refused unavailable`; the next statement on another leaf passes |
   | cancelled | a call that is interrupted | no binding, and the process is ended |
   | stale-owner | a returned map is used after its process ended | `refused unavailable`; the map is not computed again |
   | closed | a use after the end of the session | refused |

   A leaf for `malformed-reply` and `crash` is a Python program of at most 60 lines in `tests/fixtures/`, written against the published contract.
4. `tests/checked/CompleteInvocation.lean` has a `main` that runs these rows through the public client of the contract library, prints `ok CONTROL` for each and `invocation: 13 ok` at the end.
5. **Trace.** `tests/trace/states.tsv` has the columns `STATE`, `SUMMARY`, `DETAIL`, `RECORDS`, for the statement `let arithmetic_integer := 17 - 29 in ℤ`: both options off, no record; summary alone, one summary record; detail alone, one detail record; both, one of each. In all four the value is −12, the number of calls of a leaf is the same, and a later cell uses the same binding. `tests/trace/scope.tsv` has six further rows: an option set for one command applies to this command alone; an option set for the session applies until it is switched off; after switching it off no record appears; a cell that fails and a cell that is cancelled, each of which sets a session option, leave the option unchanged; inspection and completion give no record and no call. `tests/checked/NotebookExecutionTrace.lean` has a `main` with the arguments `summary`, `states` and `scope`; `summary` runs the row "summary alone" and prints `trace summary: 1 record, value -12`.
6. **Python.** `tests/client/test_direct_image.py` and `tests/client/test_session.py`, for `pytest`. For f : {0,…,5} → {0,1,2}, f(n) = n mod 3, and S = {0, 3, 4}: `direct_image(f, S)` has the elements 0 and 1. The returned reference is used again: its number of elements is 2, its union with {2} is the whole target, and the inverse image of it has the elements 0, 1, 3, 4. The second file: a request that is refused raises `Refused` with its class and leaves the earlier references valid; after `restart` an old reference raises `StaleReference`; two requests from two threads are executed one after the other; after `close` every request raises `Closed`; no test starts a second kernel.
7. **Requirements.** `tests/closure/obligations.tsv` has the columns `ID`, `COMMAND`, `EXPECTED`, with one row or more for each of FR-001 to FR-015 and SC-001 to SC-010; the commands are those of the table in T405.

### Accept
- `cut -f1 tests/closure/obligations.tsv | tail -n +2 | sort -u | wc -l` prints `25`.
- `tail -n +2 tests/closure/invocation.tsv | cut -f1 | sort -u | wc -l` prints `13`.
- `lake env lean tests/checked/CompleteKernel.lean`, the same for `CompleteInvocation.lean` and for `NotebookExecutionTrace.lean` exit with status 0.
- `python3 scripts/check_corpus.py` exits with status 0.

## T001: Check every published statement in one environment
Role: integration
Agent: frontier
Budget: 4h
Prerequisites: T256, lean-categories 005 T209
Paths: tests/checked/CompleteCatalogue.lean, lake-manifest.json, lakefile.lean
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-012, FR-013, FR-005
Catalogue items: 022.quotient, 025.free, 030.rank
Proves: the ordinary catalogue and its higher interface are consistent with each other in one Lean environment

### Write
Create `tests/checked/CompleteCatalogue.lean`. It imports the library of lean-categories and has three parts.

1. **The catalogue.** For every declaration that the registry exports, the program checks that the constant exists, that its type is the one that the export states, and that `Lean.collectAxioms` gives no axiom besides `propext`, `Classical.choice` and `Quot.sound`. The last line is `catalogue: <n> declarations ok`; n is the number of entries of the export, and the program compares it with the length of the export file.
2. **The arity and presentation operations of FR-013.** `#check` with the full type for: ideals generated by a finite family with the family as part of the data; the comparison of finite families indexed by `Fin n` and by a finite type; the rank of a free module and its independence of the basis over a commutative ring that is not 0; the quotient by an ideal with its presentation. The names are those that the registry has for the items `022.quotient`, `025.free` and `030.rank`.
3. **The higher interface of FR-012.** `#check (CasCatalogue.HigherChecks.fullFR012Publication)`, the conjunction of T204 to T208 of lean-categories 005: the model by quasi-categories with mapping objects and universes; the classifiers of operations, boundaries and operads with their fibres; the nerve of ordinary categories with its comparisons and the ordinary realization; the adequacy of composition and substitution; the stable model with the comparison of homology, cones, scalar extension, tensor product, Hom, Tor and Ext under their hypotheses. Under each part, one `example` uses the statement: the mapping object between two objects of a nerve is the discrete set of maps, and a composite in the ordinary catalogue goes to the composite of the images.

All revisions are those of one lock file. A declaration that fails is repaired in lean-categories by the task of the scope that owns it, and the revision is raised here. The statement of a requirement is not changed so that a proof fits.

### Accept
- `lake env lean tests/checked/CompleteCatalogue.lean` exits with status 0, and its output has a line `catalogue: <n> declarations ok`.
- `lake env lean tests/checked/CompleteCatalogue.lean | grep -c sorryAx` prints `0`.
- `just accept` ends with `result: CONSISTENT`.

## T002: Exercise every end of a call through the public client
Role: integration
Agent: frontier
Budget: 4h
Prerequisites: T001
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v5.cells
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-002, FR-005, FR-009
Catalogue items: none, infrastructure
Proves: a user can distinguish wrong mathematics, a missing implementation and a broken program in all cases

### Write
Run `tests/checked/CompleteInvocation.lean` with the published revisions of the contract, the leaves and lean-categories. For each control compare the outcome, and also the following, which the program prints in brackets after the name:

- the number of processes that were started: 0 for `hypothesis`, `duplicate`, `no-leaf`;
- the number of processes that still run after the end: 0 for all;
- the class of refusal is the same with the leaves in the opposite order of the manifest.

Then run the complete list of `tests/expected.tsv` twice: with the manifest `default`, and with a manifest in which each obligation that two engines claim is assigned to the second one. The outcome of every row is the same. The second manifest is a copy of the default manifest in which, for each obligation that two leaves claim on the same region and that names a preferred leaf, the preference names the other one. It is written to `.tmp/second-engine.json` by a script of this task and is not committed.

An error in the contract library or in a leaf is repaired in its repository by the role that owns it. No control is weakened.

### Accept
- `lake env lean --run tests/checked/CompleteInvocation.lean` ends with `invocation: 13 ok`.
- `just accept` ends with `result: CONSISTENT`.

## T003: Complete the evaluator for every form of the language
Role: core
Agent: frontier
Budget: 4h
Prerequisites: T002
Paths: CasElaborator/**
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-003, FR-004, FR-006, FR-007, FR-013, SC-005
Catalogue items: none, infrastructure
Proves: every form that the language defines runs through the one evaluator

### Write
Run `lake env lean --run tests/checked/CompleteKernel.lean`. For each line `MISSING` complete the generic part of the evaluator:

- a form that the parser does not read is added to the grammar as [dsl.md](../../001-categorical-research-language/contracts/dsl.md) states it;
- a form that is read and refused with `noImplementation` because the elaborator has no case for it gets the case, on the shape of the registry entry and never on its identifier;
- a continuation that loses the identity of a returned value keeps the reference of the value and its owner, as the section on sessions in [execution.md](../../001-categorical-research-language/contracts/execution.md) requires.

Afterwards the elaborator has no branch that refuses a form of the grammar as not implemented: `noImplementation` is produced only by the selection of a leaf. The theorems of `CasElaborator/Correct.lean` are extended to each new case; none loses a case or gets a new hypothesis.

The following stay as they are: no name of a category, operation or engine in `CasElaborator/`; no second evaluator; no table of operations; the expected results of all existing tests. When all lines are `ok` before any change, the task consists of the removal of branches that no form reaches, and the test of the next paragraph.

### Accept
- `lake env lean --run tests/checked/CompleteKernel.lean` prints no line that begins with `MISSING` and ends with a line `forms: <n> ok`.
- `python3 scripts/check_kernel_generic.py` ends with a line `kernel is generic: <n> files`.
- `lake build` exits with status 0, and `lake env lean CasElaborator/Correct.lean` prints no warning.
- `just test-corpus` ends with `mismatch 0`.

## T185: Record the execution of a cell in two trace classes
Role: core
Agent: frontier
Budget: 3.5h
Prerequisites: T003
Paths: CasElaborator/Session.lean, CasElaborator/Runtime.lean, CasElaborator/Notebook.lean, README.md
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-008, FR-014
Catalogue items: none, infrastructure
Proves: a user can see which calls answered a cell without changing the answer

### Write
1. Register two trace classes with `registerTraceClass` of Lean: `CasDsl.execution.summary` and `CasDsl.execution.detail`, both with `inherited := false`. Their options are `trace.CasDsl.execution.summary` and `trace.CasDsl.execution.detail`; switching one on does not switch on the other.
2. A summary record has the request, the occurrence of the statement, the outcome and the elapsed time. A detail record has for one call the operation, the category, the region, the leaf, the types of the inputs, the type of the result and the owner of a returned object. It has no private data of the leaf and not more than the first 200 characters of a value.
3. A record is written where the fact becomes known: the detail when the call returns, the summary when the statement ends. It is taken from the request that was completed; the evaluator does not compute anything for it. When both options are off, no record is built.
4. The scope is that of Lean: `set_option … in` for one command, `set_option` for the session. The option belongs to the state of the session that a cell commits, so a cell that fails or is cancelled does not change it.
5. In the notebook the records appear as diagnostics of the reply of `execute`; the display of the results does not change.
6. `README.md` has the section "What a cell has executed" with the four states of the two options, the two scopes and one example with its output.

The order of the calls, their number, the selected leaf and the bindings are the same in all four states.

### Accept
- `lake env lean --run tests/checked/NotebookExecutionTrace.lean summary` prints `trace summary: 1 record, value -12`.
- The same program with `states` prints four lines that begin with `ok`, and with `scope` six.
- `python3 scripts/check_kernel_generic.py` ends with a line `kernel is generic: <n> files`.
- `just test-corpus` ends with `mismatch 0`.

## T403: Tag the final kernel and measure it
Role: integration
Agent: frontier
Budget: 3h
Prerequisites: T185
Paths: scripts/check_kernel_generic.py, frozen.tag, releases/timing/**, releases/kernel-v5.txt
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-009, FR-011, FR-015, SC-005, SC-006
Catalogue items: none, infrastructure
Proves: the kernel of version 5 is one fixed state that answers everything the earlier ones answered

### Write
1. Add to `scripts/check_kernel_generic.py` the check that the word `noImplementation` occurs in `CasElaborator/` only in the file that selects a leaf and in the definition of the outcomes, with the message `refusal outside the selection: <file>:<line>` and one case of the self-test. After the push commit the new hash of the program to `pins/workflows.tsv` of ai-review-ci, with this task as the reason.
2. Run all rows of `tests/expected.tsv` with the kernel of this commit and with the one that `frozen.tag` names. Every row that passed before passes now, and no other outcome changes except from `refused noImplementation` to the outcome that the table states.
3. Run `lake env lean --run tests/checked/FullExtensionAcceptance.lean trials`: the nine additions of version 3 work without a change of their files.
4. Measure three times with the shared timing recorder: `subspaces.kernel` of `tests/acceptance/linear_algebra.cas` in a new process, below 60 seconds; a cell without a new computation after the first one, below 2 seconds; `just test-commit` on a change of one test file, below 60 seconds. The measurements have both trace options off.
5. After a green CI run create and push the tag `core-final`. `frozen.tag` contains the one line `core-final`. `releases/kernel-v5.txt` has the tag, the commit, the numbers of points 2 to 4, and the list of the files below `CasElaborator/` that changed since the tag before.

### Accept
- `python3 scripts/check_kernel_generic.py` ends with a line `kernel is generic: <n> files`.
- `python3 scripts/check_frozen.py "$(cat frozen.tag)"` prints `frozen: no kernel change`.
- `git tag --list core-final` prints `core-final`.
- `lake env lean --run tests/checked/FullExtensionAcceptance.lean trials` ends with a line `trials: <n> ok`.

# Milestone v5.620: Run the notebook calculation from an existing Python application
Deliverable: A Python caller uses the same session as the notebook. The research application replaces its duplicate computation with a checked call.
Inspect: Compare the application result at the recorded revision with the first-party client examples and the notebook transcript.
Acceptance: uv run --project python/cas_client pytest tests/client -q && just accept

## T186: Provide a Python client for the session
Role: integration
Agent: weaker
Budget: 4h
Prerequisites: T403, lean-jupyter-kernel 002 T008
Paths: python/cas_client/**, docs/python-client.md, README.md
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-007, FR-009
Catalogue items: none, infrastructure
Proves: a Python program uses the same session as the notebook and keeps no mathematics of its own

### Write
1. `python/cas_client/` is a package with a `pyproject.toml` that depends on the package of lean-jupyter-kernel at the version of `releases/notebook-plugin.toml` and on nothing else. It has the class `Session` over `WorkerClient(project_root, prelude="CasElaborator.Notebook")` of `nbdsl_kernel.worker.client`:
   - `Session(root)` calls `start`; the class is a context manager;
   - `run(text)` executes one cell with `execute_at(text, cell_id, parent)`, where the parent is the snapshot of the last successful cell, and returns the results; `execute_at` keeps no list of cells for a later repetition, and the client does not repeat a cell either;
   - `restart()` calls `restart_fresh`; all references of the time before raise `StaleReference`;
   - `close()` calls `shutdown`; every later request raises `Closed`.
2. A `Reference` has the name of the binding in the session, the category that the session reports, and the number of the incarnation of the worker. It has no copy of the mathematical object. `elements()`, `cardinality()`, `union(other)` and `inverse_image(f)` are texts of the language that the session answers.
3. `direct_image(f, S)` takes a dictionary and a set of its keys, binds the finite map and the finite subset in the session and returns a `Reference` to the image. A key of S that is not in f raises `ValueError` before the request.
4. A refused statement raises `Refused(kind, line, message)` with the class of the refusal; a gap raises `Gap(item, region)`; a false assertion returns `False` and is no exception.
5. One lock serializes the requests of a session, because each request has the snapshot of the one before as its parent.
6. `docs/python-client.md` has the installation, the example with f(n) = n mod 3, and the sentence: "The session in the kernel is the only owner of the results; the client holds names."

The package has no evaluator, no table of operations and no translation of mathematical notation besides the finite maps and sets of point 3.

### Accept
- `uv run --project python/cas_client pytest tests/client -q` reports no failure.
- `grep -rnE 'sage|sympy|numpy' python/cas_client --include=*.py --include=pyproject.toml` prints nothing.
- `just accept` ends with `result: CONSISTENT`.

## T404: Use the client for the direct image in sage-extensions
Role: integration
Agent: weaker
Budget: 2h
Prerequisites: T186
Paths: docs/python-client.md
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-009
Catalogue items: none, infrastructure
Proves: one existing research program uses the client for a computation it had implemented itself

### Write
The class `_FinitePowerSetFunctor` in `set_constructions.py` of https://github.com/dzackgarza/sage-extensions maps a finite set to its power set and a map f to the direct image S ↦ f[S].

1. In sage-extensions add the client as an optional dependency at the commit of T186, and let the action of the functor on a map call `direct_image`. The conversion of the result to a finite set of Sage is done by `Reference.elements()`. The tests of that repository do not change; add one that compares the result for all 64 subsets of {0,…,5} and f(n) = n mod 3 with the set {f(x) : x ∈ S}, which the test computes itself.
2. Commit it there with the message "Use the session for direct images of finite sets".
3. `docs/python-client.md` gets the section "Programs that use the client" with one row: the repository, the class, the operation and the commit.

No other computation of that repository moves in this task.

### Accept
- The tests of sage-extensions pass at the commit that `docs/python-client.md` names.
- `grep -c 'sage-extensions' docs/python-client.md` prints a number greater than 0.

# Milestone v5.621: Reproduce a research session and locate each unsatisfied request
Deliverable: A researcher can reproduce each of the 25 requirements and success criteria and route a session question to the responsible interface.
Inspect: Run `python3 scripts/research_sessions.py check`, then replay the commands and compare their output with every row of `releases/assessment-v5.md`.
Acceptance: just test-milestone v5.517

## T187: Turn research sessions into statements with an owner
Role: integration
Agent: weaker
Budget: 3h
Prerequisites: T404
Paths: justfile, docs/research-sessions/**, notebooks/sessions/**, scripts/research_sessions.py, specs/001-categorical-research-language/research.md
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-001, FR-008, FR-014
Catalogue items: none, infrastructure
Proves: a question that a session could not answer becomes a statement for the part that has to answer it

### Write
1. `notebooks/sessions/` is the place for notebooks from research. `docs/research-sessions/README.md` states the rule: a notebook counts when its questions come from a research problem that the notebook names in its first cell. A notebook that a test, a release or this documentation wrote does not count, and neither does a copy of an example of the specification.
2. `scripts/research_sessions.py extract NOTEBOOK` writes `docs/research-sessions/<name>.tsv` with one row for each statement of the notebook: `CELL`, `TEXT`, `RESULT` (the recorded outcome with its class), `CALLS`, and the empty columns `INPUTS`, `NEXT-USE`, `STATEMENT`, `OWNER`. Text and result are copied without a change; failures and refusals are rows like all others.
3. Fill the last four columns: the chosen structures of the inputs; the cell that uses the result, or `none`; the mathematical statement with its objects, maps and universal property; and the owner. The owner of a row that was answered is `answered`. Otherwise it is

   - `lean-categories`: the definition or the statement does not exist in the catalogue;
   - `kernel`: the definition exists and cannot be written or composed in the language;
   - `leaf`: the statement can be written, and the region of the input is not claimed;
   - `lean-jupyter-kernel`: the transport, the display or the life of the session failed.

4. For each row with one of these four owners write a test file with the statement and its value, and open an issue in the repository of the owner with the row, by the form of [roles.md](../../001-categorical-research-language/architecture/roles.md), section 4.
5. `scripts/research_sessions.py check` requires that every notebook below `notebooks/sessions/` has a complete table, and prints `research sessions: <n> notebooks, <m> statements, <k> with an owner`. With no notebook the numbers are 0.
6. Add the section "Research sessions" to `research.md` with one paragraph for each notebook, or with the sentence "No notebook from research has been added yet; `scripts/research_sessions.py check` counts them."

The task applies points 2 to 4 to the notebooks that are there. Later notebooks are treated by the same three steps, each in the commit that adds it, and `check` is part of `just accept` from this task on.

### Accept
- `python3 scripts/research_sessions.py check` exits with status 0 and prints a line that begins with `research sessions:`.
- `python3 scripts/research_sessions.py extract notebooks/research-session.ipynb` refuses the notebook with the message that it belongs to the documentation.
- `just accept` ends with `result: CONSISTENT`.

## T405: Show each requirement with the command that proves it
Role: integration
Agent: frontier
Budget: 4h
Prerequisites: T187
Paths: releases/assessment-v5.md, docs/owner-requirements.md, specs/001-categorical-research-language/spec.md, HISTORY.md
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-010, FR-012, SC-005
Catalogue items: none, infrastructure
Proves: the state of every requirement can be reproduced by a reader

### Write
Write `releases/assessment-v5.md`. Its first part is the following table with two further columns, the revision and the last line of the output. Every command runs on one set of revisions, which the head of the file names.

| Requirement | Command | Result |
| --- | --- | --- |
| FR-001 | `just test-corpus` | the last field is `mismatch 0` |
| FR-002 | the two runs of T002 with both manifests | the outcomes agree |
| FR-003 | `cas-elaborator routes` for each category | `result: 0 unanswered, 0 coherence equations open` |
| FR-004 | `lake env lean --run tests/checked/CompleteKernel.lean` | the eight rows on continuations are `ok` |
| FR-005 | `just audit --require releases/v5.cells` | no promised region is missing |
| FR-006 | `python3 scripts/check_kernel_generic.py` | the last line is `kernel is generic: <n> files` |
| FR-007 | `lake exe cas-elaborator notebook tests/notebook/lifecycle.tsv` | ten `ok` lines |
| FR-008 | `jupyter execute notebooks/research-session.ipynb` | exit status 0 |
| FR-009 | `lake env lean --run tests/checked/FullExtensionAcceptance.lean trials` | `trials: <n> ok` |
| FR-010 | `lake env lean CasElaborator/Correct.lean` | no output |
| FR-011 | the three files of `releases/timing/` from T403 | each time is below its limit |
| FR-012 | `lake env lean tests/checked/CompleteCatalogue.lean` | the statement `fullFR012Publication` is accepted |
| FR-013 | the same command | part 2 is accepted |
| FR-014 | `lake exe cas-elaborator notebook tests/notebook/observations.tsv` | all rows are `ok` |
| FR-015 | `just run` with the files of `tests/core-transport/` | the outcomes of `tests/expected.tsv` |
| SC-001 | `lake env lean --run tests/checked/CompleteInvocation.lean` | `invocation: 13 ok` |
| SC-002 | `just test-milestone` for v4.46 and v3.115 | both end with `holds` |
| SC-003 | `lake env lean --run tests/checked/FullExtensionAcceptance.lean baseline`, and the 49 questions of v4.46 | 238 and 49 assertions |
| SC-004 | `just test-milestone v3.119` | `milestone v3.119 holds` |
| SC-005 | `just accept` | `result: CONSISTENT` |
| SC-006 | `releases/kernel-v5.txt` | the kernel of the 3 × 3 matrix is below 60 seconds |
| SC-007 | the files C01 to C17 of `tests/core-transport/` | `pass` for each |
| SC-008 | `just audit --leaves tests/fixtures/leaves.lying.json` | `result: INCONSISTENT` with the name of the claim |
| SC-009 | `just tamper-audit` | each attempt is found |
| SC-010 | `git log` of the addition of the sets with injective maps | no file below `CasElaborator/` |

The second part has one row for each entry of `docs/owner-requirements.md`: its id, the file or the command that meets it, and `met` or the id of the open task. The third part answers three questions with one paragraph each:

- What is proved: the theorems about the evaluator and the session, and the statements of the catalogue.
- What is tested: the results of the leaves, on the statements of the suite and on the regions that a test reaches. The passing of a test is not a proof that a leaf is correct on its whole region.
- What is not claimed: the regions that the audit lists as gaps, with their number.

A requirement whose command does not give its result is not listed as met. The role that owns the defect gets a task with the failing command as its acceptance, and this task ends after the command gives its result.

### Accept
- `grep -cE '^\| (FR-0(0[1-9]|1[0-5])|SC-0(0[1-9]|10)) ' releases/assessment-v5.md` prints `25`.
- `just accept` ends with `result: CONSISTENT`.
- `python3 scripts/check_requirements.py` exits with status 0.

## T406: Close the milestone of the closing obligations
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T405
Paths: scripts/milestones/**
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-010, SC-005
Catalogue items: none, infrastructure
Proves: the closing obligations are checked again by one command

### Write
Write `scripts/milestones/v5.517.txt` with the commands `$ lake env lean tests/checked/CompleteCatalogue.lean`, `$ lake env lean --run tests/checked/CompleteInvocation.lean`, `$ lake env lean --run tests/checked/CompleteKernel.lean`, `$ lake env lean --run tests/checked/NotebookExecutionTrace.lean states`, `$ uv run --project python/cas_client pytest tests/client -q` and `$ python3 scripts/research_sessions.py check`. Below each command stands its output.

### Accept
- `just test-milestone v5.517` ends with `milestone v5.517 holds`.

# Milestone v5.518: Compute positivity and sections of a linear system on a surface
Deliverable: The answer uses the actual surface and point conditions. A K3 example exhibits a nonvanishing higher cohomology group, and the examples distinguish big from nef.
Inspect: Compare the dimensions of sections for the special and general configurations in the del Pezzo and K3 examples.
Acceptance: just run tests/research/surfaces/del-pezzo.cas tests/research/surfaces/k3-and-elliptic.cas && just accept

**The corrected research statements on surfaces, curves and pairs**

The examples of the research files on surfaces, covers, toric varieties and stable curves are answered as statements about these objects.

`just run tests/research/surfaces/covers.cas tests/research/surfaces/stability-and-pairs.cas`; compare the rows marked "corrected" with the entries of research.md.

Run `just test-milestone v5.518` for this check.

v4.47 answered the exact part of the corrected statements on surfaces, curves and families: matrices, ideals, lattices and finite groups. The categories of curves, surfaces, toric varieties, stable curves and pairs now exist, and the same examples are asked as statements about these objects. The source is [the entries on geometry](../../001-categorical-research-language/research.md#issue-9-geometry-sources) with their proofs. A row with the word "corrected" is one that the research files had wrong.

The spelling of an item `C.k` in the language is the one that `tests/fixed/C/k.cas` uses; these files exist since the version of the category. A statement that is written out below is used without a change.

Varieties are over ℂ and are given by equations over ℚ or a number field; an answer that needs a larger field returns the field with the answer.

A file passes only when every statement in it passes. When a file prints a line that begins with `gap`, the integration role opens the task for the leaf role by section 4 of [roles.md](../../001-categorical-research-language/architecture/roles.md), and the task that names the file ends after the region is published. When a file prints `false`, the answer of the leaf is wrong and not the file.

## T407: Seal the questions on surfaces and their linear systems
Role: test
Agent: weaker
Budget: 3.5h
Prerequisites: T406
Paths: tests/research/surfaces/del-pezzo.cas, tests/research/surfaces/k3-and-elliptic.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-001, FR-006, FR-010, SC-002
Catalogue items: none, infrastructure
Proves: ampleness, sections and invariants of surfaces are fixed

### Write
**`tests/research/surfaces/del-pezzo.cas`.** S_r is the plane blown up at P_i = (i : 1 : i³) for i = 1, …, r, with H, E_i and K as usual, and d = 9 − r.

| Statement | Value |
| --- | --- |
| −K is ample on S_r for r = 1, …, 8 | true |
| h⁰(−K) on S_r for r = 1, …, 8 | 9, 8, 7, 6, 5, 4, 3, 2 |
| the map by the sections of −K: for d ≥ 3; for d = 2; for d = 1 | an embedding in ℙ^d; a double cover of ℙ² with a smooth quartic as branch curve; not defined at one point (corrected) |
| the plane blown up at (1:0:0), (0:1:0), (1:1:0): −K is ample; its degree on H − E₁ − E₂ − E₃ | false; 0 (corrected) |
| the plane blown up at the nine points (i : i² + 1 mod 11 : 1), i = 0, …, 8: D = −K is nef; it is big; it is ample | false; true (corrected); false |
| S₉ from the nine points P₁, …, P₉: D = −K is nef; D²; it is big; h⁰(nD) for n = 1, 2, 3 | true; 0; false; 1, 1, 1 |
| deg H on ℙ¹; H² on ℙ²; H² in the Chow ring of ℙ¹ | 1; 1; 0 (corrected) |
| (1/2)L for a line L on ℙ²: degree; it is a Cartier divisor | 1/2; false |

Items: `algebraic-surfaces.blow-up`, `divisors-line-bundles.positivity`, `divisors-line-bundles.linear-system`, `divisors-line-bundles.chow-ring`, `divisors-line-bundles.cartier`.

**`tests/research/surfaces/k3-and-elliptic.cas`.** X is the quartic u⁴ + v⁴ + s⁴ + w⁴ = 0, H its hyperplane class, R the line u = αv, s = βw with α⁴ = β⁴ = −1.

| Statement | Value |
| --- | --- |
| X is a K3 surface; its Hodge numbers h^{2,0}, h^{1,1} | true; 1, 20 |
| h⁰(H); h⁰(2H) | 4; 10 (corrected) |
| h⁰(2H + R); h⁰(2H + 3R); h¹(2H + 3R); χ(2H + 3R) | 11; 11; 4; 7 (corrected) |
| 2H + R has no base point; it is very ample; its map is birational onto the image | true; false; true |
| Y²Z = X³ − 3XZ² + τ⁶Z³ over ℙ¹: number and type of the singular fibres; Euler number | 12 of type I₁; 12 |
| y² = x³ − t: the j-invariant of the fibre for t ≠ 0 | 0, constant (corrected) |
| the family q₁q₂ + tf = 0 with q₁ = a² + b² + c² + d², q₂ = a² + 2b² + 3c² + 4d², f = a⁴ + b⁴ + c⁴ + d⁴: the fibre at 0 has two components that meet in a smooth curve of genus | 1 |
| its total space near this fibre: number of singular points; after a small resolution the type of the degeneration | 16; II |
| the family a⁴ + b⁴ + c⁴ + d⁴ + t(a²b² + c²d²): the fibre at 0 is smooth; the monodromy around 0 on H² | true; the identity (corrected) |

Items: `algebraic-surfaces.k3`, `.hodge-decomposition`, `.neron-severi`, `.elliptic-surface`, `.kulikov-degeneration`, `.monodromy` with the prefix `algebraic-surfaces`.

### Accept
- `grep -c '^test ' tests/research/surfaces/del-pezzo.cas tests/research/surfaces/k3-and-elliptic.cas` prints `8` and `9` or greater numbers.
- `python3 scripts/check_corpus.py` exits with status 0.

## T410: Answer the questions on surfaces and linear systems
Role: integration
Agent: weaker
Budget: 3.5h
Prerequisites: T407
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v5.cells
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-001, FR-004, FR-005, FR-006
Catalogue items: none, infrastructure
Proves: positivity and sections are computed from the actual surface and not from a generic formula

### Write
Run the two files. The formulas for general points hold only under conditions on the points, and the examples are chosen so that these conditions fail or hold visibly: a leaf that uses the generic value for the three collinear points or for the nine points gives a wrong answer. The conditions are checked by the determinants of `tests/research/geometry/points.cas`.

The number of sections of a line bundle on a K3 surface is χ only when the higher cohomology vanishes. For 2H + 3R it does not. The leaf computes sections from the graded module of the line bundle.

"Big" and "nef" are separate: D² = 0 excludes that a nef divisor is big, and says nothing about a divisor that is not nef.

Add the files that pass to `tests/green.txt`.

### Accept
- `just run tests/research/surfaces/del-pezzo.cas tests/research/surfaces/k3-and-elliptic.cas` prints two `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

# Milestone v5.622: Distinguish normalization, embedded resolution and surface resolution
Deliverable: A researcher can recover the relevant resolution maps of a cusp and double points and compute automorphisms of the specified quartic.
Inspect: Compare the exceptional loci of the three resolutions and verify that the listed automorphisms preserve the quartic.
Acceptance: just run tests/research/surfaces/curves-and-resolutions.cas tests/research/surfaces/automorphisms.cas && just accept

## T408: Seal the questions on curves, resolutions and automorphisms
Role: test
Agent: weaker
Budget: 3.5h
Prerequisites: T407
Paths: tests/research/surfaces/curves-and-resolutions.cas, tests/research/surfaces/automorphisms.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-001, FR-006, FR-010, SC-002
Catalogue items: none, infrastructure
Proves: a curve, its normalization, a surface singularity and an embedded resolution are kept apart

### Write
**`tests/research/surfaces/curves-and-resolutions.cas`**

| Statement | Value |
| --- | --- |
| h¹(𝒪) of an integral plane curve of degree 3; of degree 6 | 1; 10 |
| y²z = x²(x − z) and y²z = x³: arithmetic genus; genus of the normalization | 1; 0, for both |
| number of points of the normalization over the singular point, for the two curves | 2; 1 |
| Betti numbers of the two curves over ℂ | (1, 1, 1); (1, 0, 1) (corrected) |
| an integral rational sextic with ten nodes: Betti numbers; h⁰(ω^m) for m = 1, 2, 3 | (1, 10, 1); 10, 27, 45 |
| Y⁵Z = X⁶: arithmetic genus minus geometric genus; number of singular points | 10; 1 (corrected) |
| the cusp y² = x³ in the plane: number of blow-ups until the strict transform is smooth; until the total transform has normal crossings | 1; 3 (corrected) |
| after the three blow-ups: squares of E₁, E₂, E₃; multiplicities in the total transform | −3, −2, −1; 2, 3, 6 |
| the surfaces uv = x^{n+1} for n = 1, 2, 3; z² + x³ + xy² = 0; z² + x³ + y⁴ = 0; z² + x³ + xy³ = 0; z² + x³ + y⁵ = 0: type of the singularity | A₁, A₂, A₃; D₄; E₆; E₇; E₈ |
| the exceptional curves of the minimal resolution of uv = x³: number, squares, product | 2; −2 each; 1 |
| z(xy − z²) = 0: number of components, of nodes; arithmetic genus | 2; 2; 1 |
| three (−2)-curves in a cycle are the exceptional divisor of a resolution of a normal surface singularity | false (corrected) |

**`tests/research/surfaces/automorphisms.cas`.** X is the quartic of T407, and G the group of the monomial matrices of v4.47.

| Statement | Value |
| --- | --- |
| diag(1, i, 1, 1) on X: its value on the two-form; its fixed points | i; a smooth curve of genus 3 |
| diag(−1, −1, 1, 1) on X: symplectic; its fixed points | true; 8 points |
| diag(ζ, 1, 1, 1), ζ a primitive third root of unity, on u³v + v⁴ + s⁴ + w⁴ = 0: fixed points; trace on H² | a smooth curve of genus 3 and one point; −5 |
| diag(i, −i, −1, 1) on X: its value on the two-form; its square is symplectic | −1; true |
| automorphisms of X that preserve H: order; order of the symplectic subgroup | 1536; 384 |
| the automorphism group of X is finite | false (corrected) |
| the covering involution of the K3 cover of an Enriques surface: trace on H²; dimensions of the eigenspaces for 1 and −1 on H² and on H^{1,1} | −2; 10 and 12; 10 and 10 (corrected) |
| the involution of the Kummer surface of A that the translation by a point of order 2 gives: number of fixed points; trace on H²; dimensions of the eigenspaces | 8; 6; 14 and 8 (corrected) |
| automorphisms of the elliptic curve y² = x³ − 1 that fix the point at infinity | cyclic of order 6 |

Items: `algebraic-curves.genus`, `algebraic-curves.plane-curve`, `algebraic-surfaces.rational-double-points`, `algebraic-surfaces.blow-up`, `algebraic-surfaces.k3-automorphisms`, `algebraic-surfaces.automorphism-isometry`, `algebraic-surfaces.enriques`.

### Accept
- `grep -c '^test ' tests/research/surfaces/curves-and-resolutions.cas tests/research/surfaces/automorphisms.cas` prints `12` and `9` or greater numbers.
- `python3 scripts/check_corpus.py` exits with status 0.

## T411: Answer the questions on curves, resolutions and automorphisms
Role: integration
Agent: weaker
Budget: 3.5h
Prerequisites: T410, T408
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v5.cells
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-001, FR-004, FR-005, FR-006
Catalogue items: none, infrastructure
Proves: three different resolutions of the cusp and of double points are three different objects

### Write
Run the two files. The normalization of a curve, the embedded resolution of a curve in a surface, and the minimal resolution of a surface singularity have different sources, and each answer returns its map. The Betti numbers of a singular curve are those of its space of complex points; they are not computed from the arithmetic genus.

The trace of an automorphism on the second cohomology follows from the Euler number of the fixed points by the fixed point formula: for a K3 surface it is this number minus 2. The three values are −4 + 1 − 2 = −5, 0 − 2 = −2 and 8 − 2 = 6. An automorphism without a structure that it preserves is a different question from an automorphism of the pair of the surface and a line bundle; the first group is infinite for the Fermat quartic, the second has order 1536.

Add the files that pass to `tests/green.txt`.

### Accept
- `just run tests/research/surfaces/curves-and-resolutions.cas tests/research/surfaces/automorphisms.cas` prints two `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

# Milestone v5.623: Recover covers and stable pairs with their polarization data
Deliverable: A reader can reconstruct covers, toric varieties and stable objects with the required choices, then reproduce all surface, curve and pair calculations at the recorded version.
Inspect: Compare the inputs in the covers, toric and stability examples with their outputs, check the negative controls and replay the full release inventory.
Acceptance: just test-milestone v5.518

## T409: Seal the questions on covers, toric varieties, stable curves and pairs
Role: test
Agent: weaker
Budget: 3.5h
Prerequisites: T408
Paths: tests/research/surfaces/covers.cas, tests/research/surfaces/toric.cas, tests/research/surfaces/stability-and-pairs.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-001, FR-006, FR-010, SC-002
Catalogue items: none, infrastructure
Proves: covers, polarizations and stability are fixed with all the data on which they depend

### Write
**`tests/research/surfaces/covers.cas`**

| Statement | Value |
| --- | --- |
| the smooth projective model of zⁿ = x(x − 1)⋯(x − r + 1) for r = 2, 4, 6: genus for n = 2; n = 3; n = 4 | 0, 1, 2; 1, 3, 4; 1, 3, 7 (corrected) |
| covers of ℙ¹ with the branch permutations (132), (23), (13), product from right to left: genus | 0 (corrected) |
| the same with (123), (123), (123) | 1 |
| the same with (12), (12) on three sheets: it is connected | false |
| the double cover of ℙ² branched along a smooth sextic: χ(𝒪); type | 2; K3 |
| the curve (a⁴ + b⁴)c⁴ + (a⁴ + 2b⁴)d⁴ = 0 in ℙ¹ × ℙ¹: smooth; genus; the double cover: type, Euler number | true; 9; K3, 24 (corrected) |
| the double cover of ℙ² branched along u⁴ + v⁴ + w⁴ = 0: χ(𝒪); Euler number; K²; −K is ample | 1; 10; 2; true (corrected) |
| for an Enriques surface Y the covers given by 𝒪 and by ω with an isomorphism of its square with 𝒪: connected | false; true |
| the second cover: étale of degree; type | 2; K3 |
| T, the plane blown up at the ten nodes of the sextic of `tests/research/geometry/sextic-and-pairs.cas`, B the strict transform: K_T²; B²; genus of B; −2K_T is linearly equivalent to B | −1; −4; 0; true |
| the double cover of T branched along B: type; Euler number | K3; 24 |

**`tests/research/surfaces/toric.cas`**

| Statement | Value |
| --- | --- |
| the toric variety of the fan with the ten cones of `tests/research/geometry/fans-and-polytopes.cas`: smooth; proper; projective | true; true; false (corrected) |
| orbits of the torus on ℙ(1,1,2): number; dimensions | 7; 2, 1, 1, 1, 0, 0, 0 (corrected) |
| the singular points of ℙ(1,1,2) | (0:0:1) |
| the polytope of 𝒪(1) and of 𝒪(3) on ℙ²: lattice points | 3; 10 |
| the polytopes of 𝒪(1,1) and 𝒪(2,1) on ℙ¹ × ℙ¹: lattice points | 4; 6 (corrected: the polytope depends on the line bundle) |

**`tests/research/surfaces/stability-and-pairs.cas`**

| Statement | Value |
| --- | --- |
| the curve x²y² + y²z² + z²x² = 0: stable; genus of the normalization; dual graph | true; 0; one vertex with three loops (corrected) |
| a smooth curve of genus 1 without a marked point; with one marked point: stable | false; true (corrected) |
| a chain of two rational curves with one node and marked points 2 and 1: stable | false |
| the triangle of three lines: dimension of the identity component of its automorphism group; of the group of the projective transformations that preserve it | 3; 2 (corrected) |
| Hilbert polynomial of a smooth plane quartic for 𝒪(1); for ω³ | 4m − 2; 12m − 2 (corrected) |
| Hilbert polynomial of a stable curve of genus 2 for ω³; dimension of the projective space | 6m − 1; 4 |
| a curve D with ordinary nodes on a smooth surface: the pair with coefficient 1/2; with coefficient 1 | klt; lc and not klt |
| the log canonical threshold of the cusp in the plane | 5/6 |
| ℙ² with B + aC for B: x⁴ + y⁴ + z⁴ = 0 and C: y²z = x³: stable for a = 1/2; for a = 5/6; for a = 9/10 | true; true; false (corrected) |
| ℙ² with ⅓L₁ + ½L₂ + ¼Q for the lines x + y + z = 0, x − y + 2z = 0 and the conic x² + y² − z² = 0: klt; degree of K + Δ; stable | true; −5/3; false (corrected) |
| the sextic surface x⁶ + y⁶ + z⁶ + w⁶ = 0 with the coefficients 1/2 and 9/10 on w = 0: stable | true; true |

Items: `divisors-line-bundles.cyclic-cover`, `algebraic-curves.hurwitz`, `algebraic-curves.riemann-surface`, `algebraic-surfaces.enriques`, `algebraic-surfaces.coble-surface`, `toric-varieties.from-fan`, `toric-varieties.orbits`, `toric-varieties.polytope-variety`, `algebraic-stacks.stable-curves`, `algebraic-stacks.dual-graph`, `log-pairs.singularity-class`, `log-pairs.lc-threshold`, `log-pairs.stable-pair`.

### Accept
- `grep -c '^test ' tests/research/surfaces/covers.cas tests/research/surfaces/toric.cas tests/research/surfaces/stability-and-pairs.cas` prints `11`, `5` and `11` or greater numbers.
- `python3 scripts/check_corpus.py` exits with status 0.

## T412: Answer the questions on covers, toric varieties and stability
Role: integration
Agent: weaker
Budget: 3.5h
Prerequisites: T411, T409
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v5.cells
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-001, FR-004, FR-005, FR-006
Catalogue items: none, infrastructure
Proves: a cover, a polytope and a stable object are determined only with their additional data

### Write
Run the three files. A double cover is given by a line bundle, a section of its square and the multiplication, not by the branch curve: the two covers of an Enriques surface have the same empty branch curve. For the branch permutations the convention is that products are taken from right to left, and the leaf checks that the product is the identity and that the group is transitive before it uses the genus formula.

A complete smooth fan gives a smooth proper variety; that it is projective is a separate computation, the existence of a strictly convex function that is linear on each cone. The polytope belongs to a line bundle and not to the variety.

A pointed nodal curve is stable when 2g_v − 2 + n_v > 0 for each component of the normalization, where n_v counts the marked points and the preimages of nodes; a node of a component with itself counts twice. A pair is stable when it is log canonical and K + Δ is ample, and the two conditions fail in different rows.

Add the files that pass to `tests/green.txt`.

### Accept
- `just run tests/research/surfaces/covers.cas tests/research/surfaces/toric.cas tests/research/surfaces/stability-and-pairs.cas` prints three `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

## T413: Close the milestone of research geometry
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T412
Paths: scripts/milestones/**
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-008, SC-002
Catalogue items: none, infrastructure
Proves: the milestone is checked again by one command

### Write
Write `scripts/milestones/v5.518.txt`. For each file it contains the command `$ just test-file FILE` followed by the lines `ok FILE [LEAVES]` that the command prints. The files are the seven files of `tests/research/surfaces/`.

### Accept
- `just test-milestone v5.518` ends with `milestone v5.518 holds`.
