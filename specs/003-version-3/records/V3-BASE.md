# Milestone v3.116: Run a CAS session through the notebook plugin
Deliverable: A notebook author can execute connected cells, inspect the committed context and see each committed result once through the public worker interface.
Inspect: Replay `tests/notebook/display.tsv` through the plugin. Compare the selected parents and displayed results with the sealed transcript and verify the published adapter against the generic worker.
Acceptance: lake exe cas-elaborator notebook tests/notebook/display.tsv && just test-push

**The notebook plugin and one fixed baseline**

A notebook cell is evaluated by the session of the kernel, and one set of revisions passes all questions, refusals, notebook runs and the audit.

`cat releases/baseline-v3.toml` prints the revisions; `lake env lean --run tests/checked/FullExtensionAcceptance.lean baseline v1.additional.arithmetic.integer` runs one question of the baseline.

Run `just test-milestone v3.116` for this check.

This milestone makes the notebook reach the kernel and then fixes one combination of revisions, called baseline B, on which everything of the versions 1 to 3 has been run. Mathematics that is added later is compared with this combination: v3.118 runs nine additions and checks that nothing of B had to change.

The notebook program is a separate repository, `dzackgarza/lean-jupyter-kernel`. Its worker is a Lean library with a plugin interface: a plugin registers a session, and for each cell the operations prepare, commit, cancel, force and drain. `CasElaborator/Notebook.lean` is the plugin of this repository. It contains no mathematics and no second evaluator: it hands the text of a cell to the session of the kernel and returns what the session committed.

The order between the two repositories is fixed: lean-jupyter-kernel 002 T008 publishes the worker library for the Lean version of this repository; T173 and T371 write the plugin against it; lean-jupyter-kernel 002 T001 to T006 install it and run the 17 assertions of v3.115 in the installed notebook; T178 then fixes B.

## T253: Seal the transcripts of the plugin and the acceptance program
Role: test
Agent: weaker
Budget: 3.5h
Prerequisites: T370
Paths: tests/notebook/**, tests/fixtures/**, tests/checked/FullExtensionAcceptance.lean, tests/additions/modes.tsv, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-007, FR-008, FR-010, SC-004
Catalogue items: none, infrastructure
Proves: what a notebook cell may keep, lose and show is fixed before the plugin exists

### Write
**Transcripts.** `tests/notebook/lifecycle.tsv` has the columns `STEP`, `ACTION`, `TEXT`, `RESULT`, separated by tabs. The plugin is driven through these steps in one session:

| STEP | ACTION | TEXT | RESULT |
| --- | --- | --- | --- |
| 1 | commit | `let arithmetic_integer := 17 - 29 in ℤ` | `ok` |
| 2 | commit | `assert arithmetic_integer = -12 in ℤ` | `ok` |
| 3 | commit | `let lost := 5 in ℤ` followed by the line `assert lost = 6 in ℤ` | `false` |
| 4 | commit | `assert lost = 5 in ℤ` | `refused invalid` |
| 5 | cancel | `let gone := arithmetic_integer · arithmetic_integer in ℤ` | `cancelled` |
| 6 | commit | `assert gone = 144 in ℤ` | `refused invalid` |
| 7 | commit | `assert arithmetic_integer + 12 = 0 in ℤ` | `ok` |
| 8 | drain | | `drained` |
| 9 | close | | `closed` |
| 10 | commit | `assert 1 = 1 in ℤ` | `closed` |

A failed cell leaves none of its bindings (step 4), and neither does a cancelled one (step 6); the earlier bindings stay (step 7); after the end of the session nothing runs (step 10).

`tests/notebook/display.tsv` has the columns `CELL`, `BUNDLES`, `FIRST`, `SECOND`. Its one row is a cell with `let P := Product(Fin(2) in Sets, Fin(3) in Sets)`, `P.leg(0)` and `P.leg(1)`: two displayed results in this order, the projection to the set with 2 elements and the projection to the set with 3 elements, each shown exactly once.

`tests/notebook/observations.tsv` has the columns `BINDING`, `FIELD`, `VALUE` for the bindings `let R := ℤ/6 in Rings` and `let f := {0 ↦ 0, 1 ↦ 1, 2 ↦ 1} : (Fin(3) in FiniteSets) → (Fin(2) in FiniteSets)`: the category of R is `Rings`; the two routes from R to a monoid, additive and multiplicative, are both listed; the source of f has 3 and the target 2 elements; for `R.is_field()` the state is `false`, not `missing`; and with the manifest `tests/session/empty-leaves.json` a method whose computation has no implementation is listed with the state `no implementation`, which differs from a method that does not exist.

**Fixtures.** Three manifests in `tests/fixtures/` name leaves that must not start: `leaf-missing.json` a command that does not exist, `leaf-without-sage.json` an interpreter without the package that the leaf needs, and `leaf-import-only.json` the program `tests/fixtures/import_only.py`, whose one line is `pass` and which ends with status 0 without the opening exchange of the protocol.

**The acceptance program.** `tests/checked/FullExtensionAcceptance.lean` has a `main` that takes a mode and reads `tests/additions/modes.tsv`. That table has the columns `MODE`, `FILE`, `OUTCOME`, `LEAVES`. For every row of the mode the program runs the file with the evaluator that `cas-elaborator run` uses and compares the outcome. It prints `ok FILE` or `MISMATCH FILE expected X got Y` for every row, then `<mode>: <n> ok`, and exits with status 1 on a mismatch. A further argument selects the one file that contains the test with this name. The modes are

- `baseline`: all files of `tests/acceptance/areas.tsv` whose area is not `forms-and-lattices`, the files of `tests/spike/` and `tests/session/connected/`, with their rows of `tests/expected.tsv`;
- `source-check`: the files of `tests/additions/`, which are parsed and checked and not run; no leaf is started;
- `new-construction`: the file `tests/additions/quandles.cas` alone;
- `trials`: all files of `tests/additions/`, positive and refused, with every manifest of their rows;
- without an argument: all modes in this order.

The rows of the last three modes are added by T181, T373 and T374.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `awk -F'\t' '$1=="baseline"' tests/additions/modes.tsv | wc -l` prints `42`: 16 permanent files, 12 files of the extensions, 10 files of `tests/spike/` and 4 connected files.
- `lake env lean tests/checked/FullExtensionAcceptance.lean` exits with status 0.

## T173: Write the notebook plugin over the session of the kernel
Role: core
Agent: frontier
Budget: 4h
Prerequisites: T253, lean-jupyter-kernel 002 T008
Paths: CasElaborator/Notebook.lean, CasElaborator/Main.lean, lakefile.lean, lake-manifest.json
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-007, FR-008, FR-014
Catalogue items: none, infrastructure
Proves: a notebook cell and a file are evaluated by the same program

### Write
1. `lakefile.lean` requires the worker library of lean-jupyter-kernel at the commit that lean-jupyter-kernel 002 T008 publishes. It is built for the Lean version of this repository.
2. `CasElaborator/Notebook.lean` imports `Worker.Cell` and `Worker.Output` and defines one value of `Worker.Cell.Plugin`, registered with `Worker.Cell.register`. Its operations call the session of `CasElaborator/Session.lean`:
   - start: reads the manifest and creates one session;
   - begin: fixes the state after the last committed cell as the parent;
   - prepare: parses, checks and evaluates the cell against the parent and keeps the result apart;
   - commit: publishes bindings and results together, exactly once;
   - cancel and force: discard the prepared result; force also ends a running call of a leaf;
   - drain: reports the calls that were still open and waits for them, in the form that the published interface gives for its report;
   - close: ends the processes of the leaves. Every later operation is refused.
3. The plugin is selected with `--prelude-module CasElaborator.Notebook` or with the environment variable `NBDSL_PRELUDE`; the option wins over the variable.
4. The command and the argument list of a leaf are passed on as the manifest gives them, without a shell.

The file does not evaluate a term itself. It has no table of operations and no name of a category.

### Accept
- `lake env lean CasElaborator/Notebook.lean` exits with status 0 and prints nothing.
- `lake exe cas-elaborator notebook tests/notebook/lifecycle.tsv` prints ten lines `ok <step>`; the subcommand `notebook` of `CasElaborator/Main.lean` drives the registered plugin through the steps of a file.
- `python3 scripts/check_kernel_generic.py` prints `kernel is generic: <n> files` as its last line.

## T371: Show committed results and their context in the notebook
Role: core
Agent: frontier
Budget: 4h
Prerequisites: T173
Paths: CasElaborator/Notebook.lean
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-008, FR-014
Catalogue items: none, infrastructure
Proves: what the notebook shows about an object is what the session has recorded

### Write
1. **Observations.** After a commit the plugin hands the observations of the session to `Worker.Cell.setObservations` as values of `Worker.Cell.Observation`. The field `details` has the category of the object, the chosen structures and comparisons, the hypotheses that are needed, proved and missing, and for every method whether an implementation covers the object. The field `members` has the names of the applicable methods. A missing hypothesis and a missing implementation are two different states.
2. Completion and inspection read these observations. They parse nothing, prove nothing and start no leaf.
3. **Display.** Each displayed result of a cell gives one display bundle, at the commit and in the order of the cell. A cell with two projections gives exactly two bundles. A failed cell gives none.
4. **Start of a leaf.** The plugin uses the leaf whose command the manifest names. When this command does not exist, lacks a required package, or starts a program that exits without the opening exchange of the protocol, the start is refused with that reason. Another installed program is not tried. The three controls are run with `tests/fixtures/leaf-missing.json`, `tests/fixtures/leaf-without-sage.json` and `tests/fixtures/leaf-import-only.json`; the positive control starts Sage as a modular package and as a classic installation, whichever of the two the image contains, and computes 17 - 29 = -12.

### Accept
- `lake exe cas-elaborator notebook tests/notebook/display.tsv tests/notebook/observations.tsv` prints one line `ok <row>` for each row of the two files.
- The trace of the previous command, written with `--trace .tmp/trace.tsv`, has no line for an inspection or a completion.
- With each of the three fixtures the command prints a line that begins with `refused unavailable`.

## T372: Publish the plugin and tag the kernel that contains it
Role: integration
Agent: frontier
Budget: 1.5h
Prerequisites: T371
Paths: frozen.tag, README.md, releases/notebook-plugin.toml
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-007, FR-015
Catalogue items: none, infrastructure
Proves: later work compares the kernel with the state that has the plugin

### Write
1. `releases/notebook-plugin.toml` has the keys `toolchain`, `lean_categories`, `leaf_contracts`, `leaves`, `worker`, each with the version or the commit of the present state.
2. After the push and a green CI run, create the tag `core-notebook` on this commit and push it. `frozen.tag` contains the one line `core-notebook` from this commit on. The only files below `CasElaborator/` that differ from the tag that `frozen.tag` named before are `CasElaborator/Notebook.lean` and the import line of `CasElaborator/Main.lean` for the command `notebook`.
3. `README.md` has the section "Notebook" with the option `--prelude-module` and the variable `NBDSL_PRELUDE`.

The installation, the display in the browser and the complete tests of the installed program are lean-jupyter-kernel 002 T001 to T006.

### Accept
- `python3 scripts/check_frozen.py "$(cat frozen.tag)"` prints `frozen: no kernel change`.
- `git diff --name-only <previous tag> core-notebook -- CasElaborator` prints at most the two paths of point 2.

# Milestone v3.303: Reproduce the original calculations at one installed baseline
Deliverable: A reader can install baseline B from the exact worker, plugin, contract and backend revisions and repeat all connected workflows, refusals and session controls.
Inspect: Read `releases/baseline-v3.toml`, verify the notebook receipt for the same revisions and run `lake env lean --run tests/checked/FullExtensionAcceptance.lean baseline`.
Acceptance: just test-milestone v3.116

## T178: Fix baseline B after a complete run on one set of revisions
Role: integration
Agent: frontier
Budget: 4h
Prerequisites: T372, lean-jupyter-kernel 002 T006, lean-categories 005 T025
Paths: releases/baseline-v3.toml, releases/baseline-v3.txt, lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-002, FR-015, SC-005
Catalogue items: none, infrastructure
Proves: all later additions are compared with one state that passed everything before

### Write
1. Set the revisions of lean-categories, the contract, the leaves and the worker to published commits that belong together. All following runs use exactly these.
2. Run the baseline. It has five parts, and all five must pass on the same commit:
   - the questions: `lake env lean --run tests/checked/FullExtensionAcceptance.lean baseline`;
   - the protected refusals: every row of `tests/expected.tsv` whose outcome begins with `refused`, under the manifests `default` and `gap`;
   - the notebook: the result that lean-jupyter-kernel 002 T006 published for the 17 assertions, the session, the cancellation, the inspection and a stale owner; its five revisions are those of point 1;
   - the audit: `just accept`, and `just audit --require` with `releases/v1.cells`, `releases/v2.cells` and `releases/v3.cells`;
   - one time: the statement `subspaces.kernel` of `tests/acceptance/linear_algebra.cas` together with all lines before it, started in a new process, in less than 60 seconds.
3. `releases/baseline-v3.toml` has the keys `toolchain`, `lean_categories`, `leaf_contracts`, `leaves`, `worker`, `suite`, `sealed_sha256`, `expected_sha256`, `kernel_tag`, with the hashes computed as in `releases/core-B.toml`. `releases/baseline-v3.txt` has the last line of each run and the elapsed time of the last one.
4. After a green CI run create and push the tag `baseline-v3`.

A part that fails is repaired by the role that owns the defect, in its repository, by a task that this role opens after section 4 of [roles.md](../../001-categorical-research-language/architecture/roles.md); then the five parts are run again on the new revisions. The baseline has 238 of the 287 assertions of the original corpus; the 49 on forms and lattices are not part of it.

### Accept
- `lake env lean --run tests/checked/FullExtensionAcceptance.lean baseline v1.additional.arithmetic.integer` prints `baseline: 1 ok`.
- `lake env lean --run tests/checked/FullExtensionAcceptance.lean baseline` ends with a line `baseline: <n> ok`, where n is the number of rows of the mode.
- `git tag --list baseline-v3` prints `baseline-v3`.
- `python3 scripts/check_frozen.py core-notebook` prints `frozen: no kernel change`.

## T375: Close the milestone of the baseline
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T178
Paths: scripts/milestones/**
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-010, FR-015
Catalogue items: none, infrastructure
Proves: the baseline is run again by one command

### Write
Write `scripts/milestones/v3.116.txt` with the two commands `$ lake exe cas-elaborator notebook tests/notebook/lifecycle.tsv tests/notebook/display.tsv tests/notebook/observations.tsv` and `$ lake env lean --run tests/checked/FullExtensionAcceptance.lean baseline`. Below each command stands its output.

### Accept
- `just test-milestone v3.116` ends with `milestone v3.116 holds`.

# Milestone v3.118: Extend the frozen kernel with nine contributions and exchange the Smith form implementation
Deliverable: Nine additions of new mathematics and an exchanged implementation pass statements fixed after the baseline, with no change to an old file.
Inspect: Before implementation, `just run tests/additions/quandles.cas` prints a line `gap` with the obligation and the region of the first statement; open `tests/additions/quandles.cas` for the statements on quandles. Keep the sealed suite local at T374. After integration, compare both Smith forms and run `just run tests/additions/quandles.cas tests/additions/heisenberg.cas` against `audits/additions-v3.md`.
Acceptance: python3 scripts/check_corpus.py && just test-milestone v3.118

**Nine independent additions on the unchanged baseline**

Nine additions of new mathematics and an exchanged implementation pass statements fixed after the baseline, with no change to an old file.

Before implementation, `just run tests/additions/quandles.cas` prints a line `gap` with the obligation and the region of the first statement; open `tests/additions/quandles.cas` for the statements on quandles. Keep the sealed suite local at T374. After integration, compare both Smith forms and run `just run tests/additions/quandles.cas tests/additions/heisenberg.cas` against `audits/additions-v3.md`.

Run `python3 scripts/check_corpus.py && just test-milestone v3.118` for this check.

Nine additions of new mathematics are published in lean-categories 005 T373 to T391 by an author who has not worked on the registry. Each of them tests one way in which the language must grow without a change of the kernel, of an old leaf or of an old statement:

| Mechanism | Addition | Names in the language |
| --- | --- | --- |
| a new construction reaches the old operations | quandles | `DihedralQuandle(n)`, `ConjugationQuandle(G)`, `TrivialQuandle(X)`, `QuandleMap(Q, R, graph)` |
| a new operation reaches the old objects | commuting pairs | `CommutingPairs(G)`, for a homomorphism f `CommutingPairs(f)` |
| a construction whose values are groups | Heisenberg group of a bilinear map | `MultiplicationPairing(n)`, `HeisenbergGroup(b)`, `HeisenbergElement(b, x, y, z)` |
| a classifier and its refinement | a central element of order at most two | `WithCentralInvolution(G, z)`, `CentralInvolutions(G)` |
| two routes with a chosen comparison | two underlying sets of A × A | `SquareComparison(M, A)` |
| change of the base | double covers of sets | `TrivialDoubleCover(X)`, `CoverPullback(E, f)`, `Sections(E)`, `SectionsMap(E, f)` |
| two presentations that are not equal | ℤ[x]/(x² - 2) and ℤ[y]/(y² - 2y - 1) | `RootTwoFirst()`, `RootTwoSecond()`, `RootTwoShift()`, `RootEightInclusion()`, `RootTwoNorm(z)` |
| a binder with a condition | index of a disjoint family | `FamilyIndex(A, h)` |
| structured results and lifts | lifts of a homomorphism along a surjection | `Lifts(q, h)`, `LiftPostcompose(q, h, u)` |

T376 checks that the published registry has these names. The statements are written by the test role, who sees the definitions of lean-categories and [contracts/dsl.md](../../001-categorical-research-language/contracts/dsl.md), and neither the kernel nor a leaf. The implementers in lean-cas-dsl-leaves 090 are not shown the statements.

A second set of statements has parameters that nobody knows before B is fixed. Let h be the integer whose hexadecimal digits are the first eight of the commit of the tag `baseline-v3`, `git rev-parse 'baseline-v3^{commit}' | cut -c1-8`. Then p is the entry of (5, 7, 11) with the index h mod 3, and k = 3 + (h mod 4).

## T376: Set the formal revision of the nine additions
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T375, lean-categories 005 T616
Paths: lakefile.lean, lake-manifest.json, releases/additions.txt
Formal milestone: lean-categories 005 v3.111
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-009, FR-015
Catalogue items: none, infrastructure
Proves: the additions arrive as rows of the registry and change nothing else

### Write
Set the lean-categories revision to the commit that lean-categories 005 T616 publishes. The contract, the leaves and the kernel stay at the revisions of `baseline-v3`. Write `releases/additions.txt` with the output of `lake exe cas-elaborator gaps`, which lists the new obligations as unclaimed.

Check that every name of the table in the preamble of this milestone is a name of the registry: write a scratch file with one `let` per name and run `lake exe cas-elaborator check` on it. For a name that is missing the integration role opens a task for the formalization role that adds the name to the row of the declaration, and this task ends after that publication.

### Accept
- `python3 scripts/check_frozen.py core-notebook` prints `frozen: no kernel change`.
- `just accept` ends with `result: CONSISTENT`.
- `git diff --name-only HEAD~1` lists the three paths of this task.

## T181: State what the first five additions must satisfy
Role: test
Agent: weaker
Budget: 4h
Prerequisites: T376
Paths: tests/additions/**, tests/checked/Additions.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 005 v3.111
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-009, FR-010, SC-004
Catalogue items: none, infrastructure
Proves: the expected mathematics comes from the definitions and not from a program

### Write
Write the five files and the refused files with the following content. The comment line above a test names the theorem of lean-categories 005 T374, T376, T378, T380 or T382 from which the value follows.

**`tests/additions/quandles.cas`** (new construction, old operations)

```cas
let Q := DihedralQuandle(3)
let U := Fin(3) in Sets
let f := QuandleMap(Q, Q, {0 ↦ 0, 1 ↦ 2, 2 ↦ 1})
let d := DirectImage(f)
test additions.quandles.maps "x ↦ ax + b with a, b modulo 3":
  assert |Hom(Q, Q)| = 9
test additions.quandles.image "f(0) = 0 and f(1) = 2":
  assert d({0, 1} in 𝒫(U)) = {0, 2} in 𝒫(U)
test additions.quandles.composition "f is x ↦ 2x, and 2 · 2 = 1 modulo 3":
  assert f ∘ f = id(Q)
test additions.quandles.functoriality "direct image respects the composite":
  assert d ∘ d = DirectImage(f ∘ f)
test additions.quandles.product "the product with a set of two elements":
  assert |Q × (Fin(2) in Sets)| = 6
```

Refused, `tests/additions/refused/quandle-map.cas`: `QuandleMap(DihedralQuandle(4), DihedralQuandle(4), {0 ↦ 1, 1 ↦ 0, 2 ↦ 2, 3 ↦ 3})` is refused as `invalid`. The operation of the dihedral quandle is x ◃ y = 2x - y. Here 0 ◃ 2 = 2 is sent to 2, but 1 ◃ 2 = 0.

**`tests/additions/commuting-pairs.cas`** (new operation, old objects)

```cas
let S3 := Sym(3) in Groups
let S4 := Sym(4) in Groups
let r := {0 ↦ 1, 1 ↦ 2, 2 ↦ 3, 3 ↦ 0} in S4
let s := {0 ↦ 2, 1 ↦ 1, 2 ↦ 0, 3 ↦ 3} in S4
let D := GeneratedSubgroup(S4, {r, s})
let C := GeneratedSubgroup(S4, {r})
let T := GeneratedSubgroup(S4, {s})
test additions.pairs.s3 "order 6 times 3 conjugacy classes":
  assert |CommutingPairs(S3)| = 18
test additions.pairs.s4 "order 24 times 5 conjugacy classes":
  assert |CommutingPairs(S4)| = 120
test additions.pairs.dihedral "order 8 times 5 conjugacy classes":
  assert |CommutingPairs(D)| = 40
test additions.pairs.cyclic "an abelian group of order 4":
  assert |CommutingPairs(C)| = 16
test additions.pairs.reflection "a group of order 2":
  assert |CommutingPairs(T)| = 4
test additions.pairs.inclusion "the inclusion of a subgroup is injective on pairs":
  assert |CommutingPairs(D.inclusion()).image()| = 40
```

**`tests/additions/heisenberg.cas`** (values are groups)

```cas
let b := MultiplicationPairing(2)
let H := HeisenbergGroup(b)
let x := HeisenbergElement(b, 1, 0, 0)
let y := HeisenbergElement(b, 0, 1, 0)
let z := HeisenbergElement(b, 0, 0, 1)
test additions.heisenberg.order "three coordinates modulo 2":
  assert |H| = 8
test additions.heisenberg.product "the third coordinate of x · y is 1 · 1":
  assert x · y = HeisenbergElement(b, 1, 1, 1) in H
test additions.heisenberg.commutator "xy = yx · z":
  assert x · y = y · x · z in H
test additions.heisenberg.centre "z is central and x is not":
  assert z · x = x · z in H
  assert (x · y = y · x in H) = false
test additions.heisenberg.pairs "a later new operation on a new group: 8 times 5":
  assert |CommutingPairs(H)| = 40
```

**`tests/additions/central-involutions.cas`** (classifier and refinement)

```cas
let S3 := Sym(3) in Groups
let S4 := Sym(4) in Groups
let r := {0 ↦ 1, 1 ↦ 2, 2 ↦ 3, 3 ↦ 0} in S4
let s := {0 ↦ 2, 1 ↦ 1, 2 ↦ 0, 3 ↦ 3} in S4
let D := GeneratedSubgroup(S4, {r, s})
let V := (ZMod(2) in Groups) × (ZMod(2) in Groups)
test additions.central.s3 "the centre is trivial":
  assert |CentralInvolutions(S3)| = 1
test additions.central.dihedral "the centre is {1, r²}":
  assert |CentralInvolutions(D)| = 2
test additions.central.four_group "every element":
  assert |CentralInvolutions(V)| = 4
test additions.central.forget "the refined group has the same underlying group":
  assert |WithCentralInvolution(ZMod(4) in Groups, 2)| = 4
```

Refused as `invalid`, one file each below `tests/additions/refused/`: `central-transposition.cas` with `WithCentralInvolution(Sym(3) in Groups, {0 ↦ 1, 1 ↦ 0, 2 ↦ 2})`, because a transposition does not commute with (0 1 2); and `central-order-four.cas` with `WithCentralInvolution(ZMod(4) in Groups, 1)`, because 1 + 1 = 2 is not 0.

**`tests/additions/square-comparisons.cas`** (two routes)

```cas
let A := ZMod(2) in AdditiveGroups
let i := SquareComparison([1, 0; 0, 1], A)
let s := SquareComparison([0, 1; 1, 0], A)
let t := SquareComparison([1, 1; 0, 1], A)
test additions.square.identity "the preferred comparison":
  assert i((0, 1)) = (0, 1)
test additions.square.exchange "the coordinates are exchanged":
  assert s((0, 1)) = (1, 0)
test additions.square.shear "(0 + 1, 1)":
  assert t((0, 1)) = (1, 1)
test additions.square.composites "st and ts are different matrices":
  assert s(t((0, 1))) = (1, 1)
  assert t(s((0, 1))) = (1, 0)
```

Refused as `semanticAmbiguity`, `tests/additions/refused/square-unchosen.cas`: the file binds A as above and asserts `SquareComparison(A)((0, 1)) = (0, 1)`, which names no matrix.

For the subgroup D of the symmetric group on 4 points the numbers 40, 16 and 4 are those of the group of the form x² + y² on ℤ², its subgroup of determinant 1 and the stabilizer of (1, 0): these three groups are isomorphic to D, C and T.

`tests/checked/Additions.lean` has one `example` for each assertion, by `decide` or by the named theorem. The modes `source-check`, `new-construction` and `trials` of `tests/additions/modes.tsv` get a row for each file.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Additions.lean` exits with status 0 and prints nothing.
- `lake env lean --run tests/checked/FullExtensionAcceptance.lean source-check new-construction` ends with `source-check: 1 ok`.
- `lake exe cas-elaborator check tests/additions/quandles.cas tests/additions/commuting-pairs.cas tests/additions/heisenberg.cas tests/additions/central-involutions.cas tests/additions/square-comparisons.cas` prints five lines that begin with `checked`.

## T373: State what the other four additions must satisfy
Role: test
Agent: weaker
Budget: 4h
Prerequisites: T181
Paths: tests/additions/**, tests/checked/Additions.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 005 v3.111
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-009, FR-010, SC-004
Catalogue items: none, infrastructure
Proves: some of the questions cannot be known before the baseline is fixed

### Write
Write the following files, and the same proofs and rows as in T181, now with lean-categories 005 T384, T386, T388 and T390.

**`tests/additions/double-covers.cas`** (change of the base)

```cas
let X := Fin(3) in Sets
let B := Fin(2) in Sets
let O := Fin(1) in Sets
let f := {0 ↦ 0, 1 ↦ 1, 2 ↦ 1} : X → B
let j := {0 ↦ 0} : O → B
let E := TrivialDoubleCover(B)
test additions.covers.sections "two choices over each of 2 points":
  assert |Sections(E)| = 4
test additions.covers.pullback "two choices over each of 3 points":
  assert |Sections(CoverPullback(E, f))| = 8
test additions.covers.injective "f is surjective, so a section is determined by its pullback":
  assert |SectionsMap(E, f).image()| = 4
test additions.covers.restriction "over one point two sections remain":
  assert |SectionsMap(E, j).image()| = 2
```

Refused as `invalid`, `tests/additions/refused/cover-without-involution.cas`: a file that applies `Sections` to the projection {0 ↦ 0, 1 ↦ 0} : Fin(2) → Fin(1), which is a map and not a double cover, because no involution is given.

**`tests/additions/root-two.cas`** (two presentations). The shift sends x to y - 1, and its inverse sends y to x + 1; (x + 1)² - 2(x + 1) - 1 = x² - 2.

```cas
let R := RootTwoFirst()
let S := RootTwoSecond()
let i := RootTwoShift()
let j := i.inverse()
let g := generator(R)
let h := generator(S)
test additions.root.shift "1 + x is sent to y":
  assert i(1 + g) = h in S
test additions.root.square "x² = 2 is preserved":
  assert i(g) · i(g) = 2 in S
test additions.root.return "the inverse returns the element":
  assert j(h) = 1 + g in R
test additions.root.norm "1 - 2 = -1 in both presentations":
  assert RootTwoNorm(1 + g) = -1 in ℤ
  assert RootTwoNorm(h) = -1 in ℤ
```

Refused as `invalid`, `tests/additions/refused/root-eight-inverse.cas`: `RootEightInclusion().inverse()`. The map ℤ[u]/(u² - 8) → ℤ[x]/(x² - 2) with u ↦ 2x has an image of index 2 that does not contain x, so it has no inverse.

**`tests/additions/family-index.cas`** (binder with a condition). The family on the positive integers is A_i = {n ≥ 1 : 2^i divides n and 2^(i+1) does not}. The proof of disjointness is the theorem that lean-categories 005 T388 publishes for this family.

```cas
let e := FamilyIndex(TwoAdicFamily(), TwoAdicDisjoint())
let c := FamilyIndex({0 ↦ {0, 1}, 1 ↦ {2}} : (Fin(2) in Sets) → 𝒫(Fin(4) in Sets), decided())
test additions.family.twelve "12 = 4 · 3":
  assert e(12) = 2 in ℕ
test additions.family.odd "7 is odd":
  assert e(7) = 0 in ℕ
test additions.family.finite "0 and 1 lie in the first set, 2 in the second":
  assert c(1) = 0 in Fin(2)
  assert c(2) = 1 in Fin(2)
```

Refused as `invalid`: `tests/additions/refused/family-overlap.cas`, the family of the multiples of 2 and of the multiples of 3 below 7 with `decided()`, where 6 lies in both; and `tests/additions/refused/family-outside.cas`, which asserts `c(3) = 0`, although 3 lies in no set of the family.

**`tests/additions/lifts.cas`** (structured results)

```cas
let E := ZMod(4) in AdditiveGroups
let B := ZMod(2) in AdditiveGroups
let q := {0 ↦ 0, 1 ↦ 1, 2 ↦ 0, 3 ↦ 1} in Hom(E, B)
let u := {0 ↦ 0, 1 ↦ 3, 2 ↦ 2, 3 ↦ 1} in Hom(E, E)
let a := {0 ↦ 0, 1 ↦ 1, 2 ↦ 2, 3 ↦ 3} in Lifts(q, q)
test additions.lifts.number "1 can be sent to 1 or to 3":
  assert |Lifts(q, q)| = 2
test additions.lifts.none "an element of order 2 in ℤ/4 is even":
  assert |Lifts(q, id(B))| = 0
test additions.lifts.pullback "pairs with equal image":
  assert |pullback(q, q)| = 8
test additions.lifts.exchange "multiplication by 3 exchanges the two lifts":
  assert LiftPostcompose(q, q, u)(a) = u in Lifts(q, q)
  assert (LiftPostcompose(q, q, u)(a) = a in Lifts(q, q)) = false
```

Refused as `invalid`, `tests/additions/refused/lift-unchosen.cas`: `LiftPostcompose(q, q, u)` applied to `Lifts(q, q)` itself. The set of lifts is not a lift, and no lift is chosen for the user.

**`tests/additions/chosen.cas`** with the numbers p and k of the preamble written as numerals. The comment at the head of the file gives the eight hexadecimal digits, h, p and k. The values in the table are true for every prime p ≥ 5 and every k ≥ 3:

| Statement | Value |
| --- | --- |
| `\|Hom(DihedralQuandle(p), DihedralQuandle(p))\|` | p² |
| `\|CommutingPairs((Sym(3) in Groups) × (ZMod(p) in Groups))\|` | 18p² |
| `\|HeisenbergGroup(MultiplicationPairing(p))\|` | p³ |
| `\|CommutingPairs(HeisenbergGroup(MultiplicationPairing(p)))\|` | p³(p² + p - 1) |
| `\|CentralInvolutions(ZMod(2p) in Groups)\|` | 2 |
| `\|Sections(TrivialDoubleCover(Fin(k) in Sets))\|` | 2ᵏ |
| `RootTwoNorm(k + generator(RootTwoFirst()))` | k² - 2 |
| `FamilyIndex(TwoAdicFamily(), TwoAdicDisjoint())(2ᵏ·p)` | k |
| `\|Lifts(q, q)\|` for the reduction q : ℤ/p² → ℤ/p | p |

For p = 5 the first four values are 25, 450, 125 and 3625; for p = 7 they are 49, 882, 343 and 18865; for p = 11 they are 121, 2178, 1331 and 174361.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Additions.lean` exits with status 0 and prints nothing.
- `head -3 tests/additions/chosen.cas | grep -c "$(git rev-parse 'baseline-v3^{commit}' | cut -c1-8)"` prints `1`.
- `lake exe cas-elaborator check tests/additions/double-covers.cas tests/additions/root-two.cas tests/additions/family-index.cas tests/additions/lifts.cas tests/additions/chosen.cas` prints five lines that begin with `checked`.

## T374: State what an exchange of implementations may change
Role: test
Agent: weaker
Budget: 2.5h
Prerequisites: T373
Paths: tests/additions/exchange/**, tests/fixtures/**, tests/checked/Additions.lean, tests/additions/modes.tsv, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 005 v3.111
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-002, FR-009, SC-004, SC-005
Catalogue items: none, infrastructure
Proves: the meaning of a question does not depend on who computes it

### Write
The exchanged operation is the Smith form of an integer matrix with its two transformations: for a map d it returns D, P and V with P ∘ d ∘ V = D, P and V invertible over ℤ, D diagonal with nonnegative entries d₁ | d₂ | …. D is determined by d, while P and V are not. A replacement can therefore return other transformations, and only the relations below are compared. lean-cas-dsl-leaves 090 T002 supplies the second implementation; its author is given the interface and these relations, not the matrices.

**`tests/additions/exchange/smith.cas`**

```cas
let R := ℤ in CommutativeRings
let F := FreeModule(R, Fin(3))
let zero := (a,b,c) ↦ (0,0,0) in Hom(F,F)
let d := (a,b,c) ↦ (2*a+4*b+4*c, -6*a+6*b+12*c, 10*a+4*b+16*c) in Hom(F,F)
let S := SmithForm(d)
let P := S.target_change()
let V := S.source_change()
let D := S.diagonal()
let M := Coequalizer(zero,d).obj()
test additions.exchange.diagonal "gcd of the entries 2, of the 2 × 2 minors 4, determinant 624":
  assert D((1,0,0) in F) = (2,0,0) in F
  assert D((0,1,0) in F) = (0,2,0) in F
  assert D((0,0,1) in F) = (0,0,156) in F
test additions.exchange.relation "the transformations belong to d":
  assert P ∘ d ∘ V = D
test additions.exchange.invertible "both transformations have an inverse over ℤ":
  assert P⁻¹ ∘ P = id(F)
  assert V⁻¹ ∘ V = id(F)
test additions.exchange.later_use "the cokernel has order 2 · 2 · 156":
  assert |M| = 624
```

The fixtures in `tests/fixtures/` differ only in the claims for the Smith form; the file is run with each of them:

| Fixture | Claims for the Smith form | Outcome |
| --- | --- | --- |
| `default` | the old leaf | `pass` |
| `additions-replacement.json` | the replacement alone | `pass` |
| `additions-both.json` | the old leaf, then the replacement, on the same region | `refused:ambiguousRealization` |
| `additions-both-reversed.json` | the same two in the other order | `refused:ambiguousRealization` |
| `additions-none.json` | none | `refused:noImplementation` |

A question with two mathematical readings stays `refused:semanticAmbiguity` with two, one and no implementation: `tests/fixed/020-rings/refused/magma-of-ring.cas` gets a row with each of the last three fixtures. An addition that is defined from old operations needs no new implementation: `tests/additions/commuting-pairs.cas` and `tests/additions/central-involutions.cas` get a row `pass` with the manifest of the leaves of `baseline-v3`, `tests/fixtures/leaves-baseline-v3.json`.

The six fixtures are manifests that name the programs in `.leaves/current/`. A file `tests/fixtures/README.md` states in one line per fixture what it contains.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `grep -c 'exchange/smith.cas' tests/expected.tsv` prints `5`.
- `python3 -c "import json;[json.load(open('tests/fixtures/additions-'+n+'.json')) for n in ('replacement','both','both-reversed','none')]"` exits with status 0.


The statements of the preceding milestone run against the Sage leaf and the GAP leaf of lean-cas-dsl-leaves 090.

## T177: Run the nine additions and the exchange against the baseline
Role: integration
Agent: weaker
Budget: 4h
Prerequisites: T374, lean-cas-dsl-leaves 090 T003
Paths: leaves.pin, tests/green.txt, releases/v3.cells, audits/additions-v3.md
Formal milestone: lean-categories 005 v3.111
Leaves milestone: lean-cas-dsl-leaves 090 v3.118
Requirements: FR-002, FR-009, SC-004, SC-005
Catalogue items: none, infrastructure
Proves: new mathematics and new implementations reach old users without a change of the old parts

### Write
1. Set `leaves.pin` to the commit that lean-cas-dsl-leaves 090 T003 publishes. It adds implementations for the new primitive operations and the second implementation of the Smith form, and changes no old file.
2. Run `lake env lean --run tests/checked/FullExtensionAcceptance.lean new-construction` and then `… trials`.
3. Show that nothing old was changed:
   - `python3 scripts/check_frozen.py core-notebook` finds no change of the kernel;
   - `git diff --name-only baseline-v3 HEAD -- tests` lists only added files and the tables `tests/expected.tsv`, `tests/green.txt`, `tests/sealed.sha256`, `tests/SUITE` and `tests/additions/modes.tsv`, in which lines are only added, except for the number in `tests/SUITE`;
   - in the checkouts of lean-categories and of the leaves, `git diff --diff-filter=MDR --name-only <revision of baseline-v3> <present revision>` lists only the files that collect the additions: import lists, the exported registry, `leaves.json` and task documents.
4. Run the mode `baseline` again with the new revisions. The result is the same as in T178.
5. Write `audits/additions-v3.md` with the sections of `audits/independent-trial.md`: what was asked, how the additions and the parameters p and k were chosen, what was added after the baseline, statements and outcomes, hours, defects and what follows.

**When a statement fails.** The cause decides the repair, and the statement is not changed. A wrong new row of lean-categories or a wrong new implementation is corrected in its repository, and points 1 to 4 are repeated. When the kernel, the contract library, an old row or an old leaf must change, the baseline was not general enough: the owner corrects the old part; T178 is repeated under the tag `baseline-v3b`; T373 is repeated for the new numbers p and k; then T177 is repeated. The report names the failed statement in both cases.

### Accept
- `lake env lean --run tests/checked/FullExtensionAcceptance.lean trials` ends with `trials: <n> ok`, where n is the number of rows of the mode.
- `python3 scripts/check_frozen.py core-notebook` prints `frozen: no kernel change`.
- `just accept` ends with `result: CONSISTENT`.
- `sed -n 2p audits/additions-v3.md` prints `result: passed`.

## T377: Close the milestone on the nine additions
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T177
Paths: scripts/milestones/**, README.md
Formal milestone: lean-categories 005 v3.111
Leaves milestone: lean-cas-dsl-leaves 090 v3.118
Requirements: FR-009, FR-010
Catalogue items: none, infrastructure
Proves: the additions are run again by one command

### Write
Write `scripts/milestones/v3.118.txt`. For each file it contains the command `$ just test-file FILE` followed by the lines `ok FILE [LEAVES]` that the command prints. The files are the ten positive files of `tests/additions/` and `tests/additions/exchange/smith.cas`. The last command is `$ lake env lean --run tests/checked/FullExtensionAcceptance.lean trials`, with its output. Add to `README.md` a table with the nine mechanisms, one statement for each and the file that contains it.

### Accept
- `just test-milestone v3.118` ends with `milestone v3.118 holds`.
