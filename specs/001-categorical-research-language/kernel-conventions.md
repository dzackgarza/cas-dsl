# Conventions of the kernel, the corpus and the recipes

These conventions hold for every milestone of this feature. Task records link to the sections below by heading and do not repeat them. The meaning of the suite is in [architecture/tests.md](architecture/tests.md), the surface language in [contracts/dsl.md](contracts/dsl.md), the wire protocol in lean-cas-dsl-leaf-contracts.

## The kernel command

The kernel is the executable `cas-elaborator` of `lakefile.lean`. Its subcommands are added by the milestones in the last column:

| Subcommand | Effect | From |
| --- | --- | --- |
| `parse FILE...` | syntax only | v1.2 |
| `check FILE...` | syntax and meaning; no leaf is started. `check` uses the answers of the manifest that `run` would use | v1.2 |
| `run [--leaves MANIFEST] [--separate] [--trace FILE] [--states FILE] [--summary] FILE...` | check, then evaluate through leaves | v1.2; `--trace` v1.4; `--states`, `--summary` v1.11 |
| `route [--leaves MANIFEST] FILE...` | prints for each `#explain_route` of the files the steps of the evaluation and the backend of each call; no leaf is started | v1.7 |
| `audit [--leaves MANIFEST] [--category ID] [--claimed] [--states FILE] [--strict] [--require FILE]` | prints what the manifest covers of every published obligation; no leaf is started | v1.11 |
| `gaps [--leaves MANIFEST] [EXPR]` | prints what is not covered, in general or for the object EXPR; no leaf is started | v1.11 |
| `routes [--leaves MANIFEST] FUNCTOR` | prints the pairs of parallel routes from the source category of the functor, with their answers, those of the manifest included; no leaf is started | v1.12 |
| `session [--leaves MANIFEST]` | reads cells from standard input and answers each with one line | v1.15 |
| `notebook` | the kernel of a notebook, with the same cells as `session` | version 3 |

The output of `audit` and `gaps` is defined in [architecture/residual.md](architecture/residual.md#7-the-report). The rest of this section is about `parse`, `check` and `run`.

`just run ARGS` builds it and calls `cas-elaborator run ARGS`. The executable is always started under `lake env` in the repository root, because it loads the compiled modules of lean-categories at run time.

- The files are evaluated in the given order in one session: later files see the bindings of earlier ones. With `--separate` each file has its own session; the registry and the leaf processes are still loaded once.
- One file is one cell. Either every statement succeeds and the bindings of the file are kept, or none is kept. Evaluation of a file stops at its first statement that does not succeed.
- `--leaves` names a manifest. Its default is `.leaves/current/leaves.json`, the leaves package made by `just leaves`.

- `--trace FILE` writes one line for each call of a backend, `OPERATION<tab>INPUT<tab>BACKEND`, in the order of the calls, and `missing<tab>OPERATION<tab>INPUT` for an operation without a claim. A gap is written as `gap<tab>FILE:LINE<tab>OBLIGATION<tab>REGION`.
- `--states FILE` writes for each claimed obligation and region the backend, the number of statements that passed and used the claim, and the first line that shows a failure.
- `--summary` adds after the lines of the files the line that counts the claims by state and the line `result: CONSISTENT` or `result: INCONSISTENT`, as in [architecture/tests.md](architecture/tests.md#6-states-and-output).

Standard output has exactly one line for each file, in order, and nothing else. A file with a gap has a second line, described below the table:

| Subcommand | Lines |
| --- | --- |
| `parse` | `parsed FILE`, or `refused malformed FILE:LINE` |
| `check` | `checked FILE`, or `refused CLASS FILE:LINE` |
| `run` | `pass FILE`, `false FILE:LINE`, or `refused CLASS FILE:LINE` |

`FILE` is printed as it was given. `LINE` is the line on which the statement begins, counted from 1; for text that cannot be read it is the line of the first character that cannot be read. The exit status is 0 when every line begins with `parsed`, `checked` or `pass`, and 1 otherwise. Explanations go to standard error. No test and no recipe compares them.

**Gaps.** From v1.11 on, a statement that needs an obligation on a region that the manifest does not claim is a *gap*. It is found before a leaf is started. The first line of the file is then `gap FILE:LINE (<obligation> unclaimed on <region>)` with the first such statement. A gap is not evaluated, and neither is a later statement that uses a name bound by it. All other statements of the file are evaluated. The second line is `pass FILE:LINE` with the last statement that was evaluated, or `false FILE:LINE`, or `refused CLASS FILE:LINE`; it is absent if no statement was left to evaluate. A file with a gap keeps no binding, and the exit status is 1.

`just accept`, written by T332, evaluates the suite of the latest suite tag and adds the states of the claims and the summary described in [architecture/tests.md](architecture/tests.md#6-states-and-output).

## Outcomes

An outcome is `pass`, `false`, or `refused` with one class. The classes are the constructors of `CasCatalogue.Stratum` in the contract package, spelled as there:

| Class | Meaning | Example |
| --- | --- | --- |
| `invalid` | the statement has no mathematical meaning in the catalogue | an unknown name; a wrong number of arguments; an operation that needs data which the object does not carry; the inverse of a map that is not bijective |
| `semanticAmbiguity` | several readings exist, no published 2-cell identifies them, and no answer prefers one ([architecture/ambiguity.md](architecture/ambiguity.md)) | two distinct functors to the category that owns the operation, none named |
| `noImplementation` | the statement is meaningful and no claim covers it | a manifest without a claim for the operation at this object; a form of the language that a later milestone adds |
| `ambiguousRealization` | claims of two backends cover it and the manifest prefers neither | the same obligation claimed by two backends on regions that both contain the object |
| `unavailable` | a computation was selected and could not be completed | the manifest file does not exist; the backend does not start, ends early or reports an error |
| `malformed` | text outside the grammar, or data outside the protocol | an unreadable source line; a manifest that is not admitted; a reply of the wrong form |

Rules:

- The class is determined before the backend that would compute the value is called. A statement refused as `invalid`, `semanticAmbiguity`, `noImplementation` or `ambiguousRealization` sends nothing to that backend, and starts no backend at all except for a decision, in these two cases:
  - A hypothesis of the operation is itself the answer of a claimed obligation of kind `decision`, for example the injectivity of a map. This decision is asked first. Its answer no gives `invalid`.
  - A claim places the object in its region by a decision (evidence `decided`). The decision is asked first. Its answer no gives `noImplementation`.
- `false` is given only to an assertion whose sides were both computed and differ. A refusal is never reported as `false`.
- A form of [contracts/dsl.md](contracts/dsl.md) that the parser does not read yet is `refused malformed`; a form that it reads and the elaborator does not support yet is `refused noImplementation`. Neither is skipped.
- `assert implemented E` passes exactly when one claim, or one extension with all the claims that it needs, is selected for the operation at the head of `E` at its actual input. It starts no process. Without a selection it is refused as `noImplementation`.

## Test corpus

The corpus is everything below `tests/`. The test role writes it; the integration role appends to `green.txt`. The layout is:

```text
tests/
  core/  core-transport/  slice/  session/        statements of the kernel milestones
  core/engines/*.json                             manifests that name a missing or an empty backend
  acceptance/  category-versions/  spike/         the independent questions
  fixed/<category slug>/<name>.cas                other statements written by hand, each with a reason comment
  fixed/<category slug>/refused/<name>.cas        statements that must be refused
  families/<item id>.family.toml                  specifications of generated statements
  generated/<item id>/<seed>.cas                  files generated from the families
  checked/<Category>.lean                         Lean proofs of expected values
  checked/<Category>.py                           the same values by another formula or from a cited table
  checked/Withdrawn.lean                          theorems that negate withdrawn statements
  audit/<name>.txt                                expected blocks of the audit for a manifest of fixtures/
  fixtures/*.json                                 manifests used by tests
  fixtures/lying_backend.py                       a backend that is wrong on purpose
  fixtures/second_name.py                         gives a backend a second name, for transfers between two processes
  expected.tsv  green.txt  withdrawn.tsv  sealed.sha256  SUITE  README.md
```

Files of the directories in the first three lines keep their paths. New statements outside the kernel milestones go below `fixed/`.

| Register | A line is | Rule |
| --- | --- | --- |
| `tests/sealed.sha256` | a line of `sha256sum`; lines are in order of addition | every sealed file has one line, and its hash is right |
| `tests/expected.tsv` | `FILE`, `OUTCOME`, `LEAVES`, `AFTER` and, from v1.11 on, `LINES`, separated by tabs | `OUTCOME` is `pass`, `false` or `refused:CLASS`; `LINES` is absent or `gap:<line>`; `FILE` is sealed |
| `tests/green.txt` | `FILE`, `LEAVES`, `AFTER`, separated by tabs, below a line `# <milestone>` | the row occurs in `expected.tsv`; it held at the milestone and must hold from then on |
| `tests/withdrawn.tsv` | `FILE`, `REASON`, `REPLACEMENT`, `LEAN`, separated by tabs | `LEAN` is a `theorem` of `tests/checked/Withdrawn.lean` whose statement is the negation of the assertion |
| `tests/SUITE` | the suite version, such as `1.0` or `1.6.2` | equal to the latest suite tag without the prefix `suite-` |

Lines that begin with `#` are comments. Sealed are all files below `tests/` except the five registers, `tests/README.md` and the files in `tests/checked/`. A file in `tests/checked/` is evidence for the expected values of its category. Later tasks add values to it; no line of a `.py` file and no comment that quotes an assertion in a `.lean` file is changed or removed. The Lean proof below such a comment may be repaired when a library changes.

- Every register except `SUITE` only grows. It is compared with two bases: `HEAD` at a commit, the state of `origin/main` before the push at a push, and in both cases also the latest suite tag. Every line of the bases is still there and unchanged. The merge base with `main` is never used, because work is committed on `main` and the merge base would be the examined commit.
- A row with `gap:<line>` in `LINES` states that, under this manifest, the first statement that needs an unclaimed region is in this line. `OUTCOME` is then the outcome of the other statements of the file. A gap that no row states is reported as `refused:noImplementation`.
- `LEAVES` is `default` (the manifest `leaves.json` of the pinned leaves package), `gap` or `mixed` (its manifests `leaves.gap.json` and `leaves.mixed.json`), or the path of a manifest below `tests/`. A file may have several rows with different `LEAVES`.
- `AFTER` is `-`, or the file that is evaluated before `FILE` in the same session. When that file has a row with an `AFTER` of its own and the same `LEAVES`, the chain is followed.
- One `.cas` file is one row for each manifest. A file whose expected outcome is `false` or a refusal therefore holds the statement in question last, and every statement before it succeeds.
- A test states mathematics that is true for every correct implementation. It has no provider name, no version, no message text and no count of what is implemented. A refusal is given by its class.
- `scripts/check_corpus.py` checks the rules. It also refuses a commit that changes both `tests/**` (other than `tests/green.txt`) and `CasElaborator/**` or `lakefile.lean`.
- A sealed statement that is found to be false is withdrawn, never edited ([architecture/tests.md](architecture/tests.md#7-growth-without-change)). No statement is sealed here that is known to be false; the procedure is exercised in the temporary repository of `scripts/check_corpus.py --self-test`.

The rows of a behaviour are committed before its kernel or leaf code. Until then they are only expected. The task that closes a milestone appends them to `green.txt`. The core role works in a checkout without `tests/`; the files below `tests/` that the record of its task names, the files of the test tasks that the record names, `expected.tsv`, `green.txt`, `session/empty-leaves.json` and the files that the rows of `green.txt` name are in `.suite/tests/`, as they are at the latest suite tag, and every recipe that reads `tests/` reads `.suite/tests/` when `tests/` is not there.

## The kernel stays generic

- The kernel resolves a name of the language (`Fin`, `PointedSet`, …) through the `name` fields of the lean-categories registry. It has no table of names. An object, functor or operation that lean-categories publishes is usable without a kernel change.
- A catalogue identifier is a string such as `obj.sets.fin`, with one of the prefixes `obj`, `mor`, `op`, `meth`, `cmp`, `cell`, `incl`, `fun`, `bind`, `cat`, `lim`, `colim`, `prop`, `derive`, `clf`, `lit`, `num`, `graph`, `fib`, `con`, `ctor`, `lift`, `pow` and `adj`. It occurs in one kernel file only, `CasElaborator/Surface.lean`. That file is a table from the symbols of [contracts/dsl.md](contracts/dsl.md) (`|X|`, `∘`, `×`, …) to identifiers. It has no functions.
- The kernel names no provider (`sage`, `cap`, `oscar`, `pari`, `julia`, `macaulay2`, `singular` or `libgap` in any case, or `GAP` in capitals) and does not contain the string `cas-computation/`. The wire format belongs to the contract package.
- The kernel contains no literal of the suite: no test id, no path of a test and no name of an object that the corpus uses.
- `CasElaborator/Invocation.lean` is the only kernel file that imports the contract package, apart from the outcome classes in `Outcome.lean`.

`scripts/check_kernel_generic.py` checks these rules in the commit tier and later. From the milestone that writes `frozen.tag` on, `scripts/check_frozen.py` also compares the kernel with the tag named in that file. It fails when a path below `CasElaborator/` or any line of `lakefile.lean` other than the two pinned revisions has changed, and prints `frozen: no kernel change` otherwise.

## Kernel file layout

| File | Content |
| --- | --- |
| `CasElaborator.lean` | the library root; imports every kernel module except `Main` and the test modules |
| `CasElaborator/Outcome.lean` | the outcome type and the output lines |
| `CasElaborator/Syntax.lean` | the syntax tree and the parser for [contracts/dsl.md](contracts/dsl.md) |
| `CasElaborator/Surface.lean` | the table from symbols to catalogue identifiers |
| `CasElaborator/Catalogue.lean` | loading of the registry; lookup of declarations, parameters, endpoints and `ComputationRef`s |
| `CasElaborator/CatalogueTests.lean` | checks of the lookups against the whole registry; not part of the executable |
| `CasElaborator/Checked.lean` | checked terms; admission of derivations from `checkedComputationDerivations` |
| `CasElaborator/Elaboration.lean` | syntax to checked terms; endpoint checks; selection of structural routes |
| `CasElaborator/Invocation.lean` | manifests, backend processes, calls and values, through the contract package |
| `CasElaborator/Runtime.lean` | the evaluator of checked terms |
| `CasElaborator/Session.lean` | contexts, cells and ownership of values |
| `CasElaborator/Audit.lean` | the output of `audit` and `gaps`, computed by the contract package |
| `CasElaborator/Main.lean` | the subcommands |
| `AxiomAudit.lean` | the check that kernel declarations use only `propext`, `Classical.choice` and `Quot.sound` |

A task adds a file only when its record says so. The kernel has at most 6000 lines, checked by `just check-caps`.

## Recipes and tiers

The recipes of a Lean repository belong to `justfiles/lean.just` of [ai-review-ci](https://github.com/dzackgarza/ai-review-ci). The `justfile` of this repository calls them and adds only what concerns the corpus, the leaves and the plan. An error in a shared recipe is corrected there.

| Recipe | Effect |
| --- | --- |
| `just setup` | makes a clean clone usable: shared recipes, dependencies, Mathlib cache, registry, leaves |
| `just leaves` | builds the compiled package of the leaves revision of `leaves.pin` into `.leaves/` |
| `just run ARGS` | builds the kernel and runs it |
| `just test-file FILE` | checks one file: a `.cas` file against its expected rows, a Lean file by elaboration, a script by its self-test |
| `just test-corpus [--leaves NAME \| --all-leaves]` | all green rows |
| `just test-milestone ID` | the green rows of a milestone and its transcript |
| `just accept [--leaves MANIFEST]` | evaluates the suite of the latest suite tag, from v1.4 on |
| `just audit ARGS` | builds the kernel and runs `cas-elaborator audit ARGS`, from v1.11 on |
| `just suite-regenerate [--check]` | writes the generated statements, or compares them with the committed files |

| Tier | Runs | Limit |
| --- | --- | --- |
| `just test-commit` | the shared commit tier on the staged files; the corpus and genericity checks; the parser on staged `.cas` files; for a change of the kernel or a pin, as many green rows as 45 seconds allow | 60 s |
| `just test-push` | the shared push tier on the outgoing files; the corpus check against `origin/main` and the latest suite tag; equality of the contract pins; all green rows; the plan check; from the freeze on, `check_frozen.py` | as set in ai-review-ci |
| `just test-ci` | the shared CI tier and all green rows, from a clean clone after `just setup` | none |

A commit tier that passes its limit prints a line that begins with `No result` and does not refuse the commit. That line is evidence of nothing; the push tier decides. Errors, `sorry`, deprecated names and linter warnings refuse a commit and a push. Implementers use `just test-file`; the workflow runs the tiers. A language server for Lean may be used beside it and is not required ([quickstart.md](quickstart.md)).

`just test-file FILE.cas` prints for each row of the file `ok FILE [LEAVES]` or `MISMATCH FILE [LEAVES] expected X got Y`, and fails on a mismatch and for a file without a row. `just test-corpus` prints the mismatches and a last line `corpus <n> rows  ok <a>  mismatch <b>`. A withdrawn file is printed as `withdrawn FILE` and is not run.

`just test-milestone ID` has two parts and needs at least one of them: the rows of `tests/green.txt` below the line `# ID`, and the transcript `scripts/milestones/ID.txt`. In a transcript a line `$ COMMAND` is run by `bash` in the repository root, and the following lines are its standard output. In an output line, `<word>` stands for any nonempty text without a space; an output line that is exactly `...` stands for any number of lines. A command must exit with 0; a line `$! COMMAND` marks one that must exit with 1. The recipe ends with `milestone ID holds`.

Lean and the engines run in the research image that `sage-image.pin` names by its digest. The private recipe `_in-image` starts it when the caller is not already inside it. `just setup` followed by any other recipe works in a clean clone with `git`, `just`, `uv`, Python 3.11 and a container engine.

CI has two workflow files. `.github/workflows/ci.yml` calls `just setup` and `just test-ci`. `.github/workflows/suite-guard.yml` calls the shared guard of ai-review-ci, which compares the registers with the state before the push and with the latest suite tag and checks the role of every commit.

The commit of a task also sets the box of the task in `specs/001-categorical-research-language/tasks.md`, because the role check finds the task there. `Paths:` and the lists of changed files in the records do not name this file.

## Pins and publications

| Pin | File | Changed by |
| --- | --- | --- |
| lean-categories and the contract | the two `require` revisions of `lakefile.lean`, with `lake-manifest.json` | an integration task |
| the leaves | `leaves.pin`, one line with a full commit hash | an integration task |
| the research image | `sage-image.pin`, one line `ghcr.io/dzackgarza/sage@sha256:<digest>` | an integration task that names the file in its `Paths:` |
| Lean | `lean-toolchain`, equal to that of the pinned lean-categories revision | the same task as the first row |

- The leaves repository records in `contract.pin` the contract revision that it conforms to. The push tier fails unless it equals the contract revision of `lakefile.lean`.
- A pin names a published commit, never a branch.
- A part of a milestone that needs new revisions begins with one integration task that sets all pins. No other task of the part changes a pin. There is one exception: if the kernel does not compile with the new revision, the core task that adapts it sets the pin in the same commit and lists the pin files in its `Paths:`.
- A core task runs against the pinned leaves in `.leaves/`, which it uses by starting their programs. It does not read them, and no check of this repository scans their source.
- A part of a milestone is pushed as a whole when its last task is committed, and nothing is pushed before. The closing task of the milestone tags it `core-v1.N`. A commit on which the statements of the next kernel work are complete is tagged `suite-1.M`, or `suite-1.M.k` between two of these, by the integration role, and `tests/SUITE` holds that number. A tag inside a part is local until the push, which publishes all tags of the part. No published tag is ever moved.

## Existence and chosen data

A category whose objects have a property is different from the category whose objects carry a chosen witness of it. A finite set can be enumerated; an enumerated finite set has an enumeration.

1. An operation that uses the chosen data is declared in lean-categories on the category whose objects carry it, and nowhere else.
2. The functor that forgets the choice is declared. An operation of the property category applies to an object with chosen data along this functor.
3. There is no functor back. A statement that needs the choice for an object of the property category is refused as `invalid` before any leaf is called. The user can give the choice with a declared constructor.
4. Two declared functors to the same chosen-data category are two choices. A statement that uses one without naming it is refused as `semanticAmbiguity`.

The first instance in the kernel is the finite pointed sets over the finite sets: a point may exist in a finite set, and a finite pointed set has one. The functor `U` forgets the point; its left adjoint `F` adds a new point and does not choose an old one. The category under a fixed two-element set has two functors to the finite pointed sets, one for each element, so an operation on points must say which one it uses.

The list of all pairs, with their functors and the operations that need the choice, is [existence-and-choice.md](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/existence-and-choice.md) of lean-categories.
