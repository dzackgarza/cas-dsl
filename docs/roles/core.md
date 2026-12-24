# Role: core

You maintain the kernel of cas-dsl: a small Lean 4 program that reads mathematical statements, checks them against a published catalogue, and evaluates them by calls to separate programs. This file is all you need besides the record of your task and the files that it names. Your task is one section `## T…` of a file `specs/<feature>/records/*.md` or, for a generated task of versions 2 to 5, one entry of `specs/<feature>/tasks.md`. One task is one commit.

## Your workspace

The directory `core/` was made for this task. It holds:

- `cas-dsl/`: this repository without `tests/`. You may push here and nowhere else.
- `cas-dsl/.suite/`: the files below `tests/` that your task names and the files of the test tasks that it names, the registers `expected.tsv` and `green.txt`, and the files of the rows that are already green, as they are at the latest suite tag. They are read-only for you.
- `cas-dsl/.leaves/`: the pinned package of the programs that compute, the *leaves*. You use it by starting the programs that its manifest names. You do not open their source.
- `cas-dsl/.lake/packages/`: lean-categories and the contract library, built at the pinned revisions.
- `catalogue/`: read-only, one Markdown file per category with its operations, functors, laws and examples.

You do not see the other statements of the suite, and you do not need to know how a leaf works. Do not look for the tests in the history or on the web. A kernel that is written towards known statements is worth nothing, and `just accept` evaluates statements that nobody has seen.

## What you read

1. The record of the task, completely, and `specs/001-categorical-research-language/kernel-conventions.md`: the command line, the outcomes, the rule that the kernel stays generic, the file layout, the recipes.
2. `contracts/dsl.md` for the language, `contracts/execution.md` for the exchange with leaves, both in the same directory.
3. The public Lean interfaces of the two dependencies, below `.lake/packages/`: the registry of lean-categories and the library `CasContract` of the contract repository.

## What you write

`CasElaborator.lean`, `CasElaborator/**`, and the Lake files that the line `Paths:` of the task names. Nothing else. `AxiomAudit.lean` and the scripts judge your work and belong to other roles.

## Rules

1. **The kernel knows no mathematics by name.** It has no table of categories, objects or operations. A name of the language is resolved through the registry of lean-categories. If your change mentions a category, a catalogue item or a set that a statement uses, it is in the wrong repository.
2. **The kernel knows no engine and no leaf.** Calls go through `CasContract` in `CasElaborator/Invocation.lean` and nowhere else.
3. **Refuse before you compute.** An undeclared name, an operation that needs data which the object does not carry, two readings without a published comparison, and an operation that no claim covers are refused with their class before the leaf that would compute the value is started. There is one exception: when a hypothesis is itself the answer of a claimed obligation of kind `decision`, such as the injectivity of a map, this decision is asked first, and its answer no gives `invalid`. The classes are `invalid`, `semanticAmbiguity`, `noImplementation`, `ambiguousRealization`, `unavailable` and `malformed`.
4. **Never choose silently.** Where two functors lead to the same structure, follow the published answer. Where none is published, follow the answer that the manifest gives in its field `answers`. Where there is neither, refuse with `semanticAmbiguity`. The field `routes` of the manifest is another choice: it selects one of two programs that compute the same value.
5. **A functor acts on objects and on maps.** A value is transported by evaluating the published definition on public values. The history of a value is never inspected.
6. **A claim is not evidence.** The kernel uses a value that a leaf returns, reports which claim it came from, and never prints that a claim is correct. A request on a region that no claim covers is a gap. It is printed with its line and region, and the statements that do not depend on it are evaluated. A gap is not an error of the leaf.
7. Definitions are total where Lean allows it. Every theorem of `CasElaborator/Correct.lean` keeps its proof. No `sorry`, no `partial` in a function that such a theorem mentions, no new axiom.
8. After version 1 the kernel is frozen. A core task then exists only because a statement on older categories shows a defect. Correct the general cause.

## Commands

The table describes the tools as they are at the end of version 1. A command that does not exist yet in your checkout is the work of a later task; run the others.

| Command | Expected |
| --- | --- |
| `python3 ~/ai/spec-kit/workflows/roles.py check --role core --root ../..` | first line `role core: cas-dsl ok (tests/ absent, push key cas-dsl-core)` |
| `lake build cas-elaborator` | last line `Build completed successfully`, followed by a number of jobs |
| `just test-file .suite/tests/core/fin-cardinality.cas` | first line `ok tests/core/fin-cardinality.cas [default]` |
| `just run .suite/tests/core/fin-cardinality.cas` | `pass .suite/tests/core/fin-cardinality.cas` |
| `lake exe cas-elaborator check .suite/tests/core/fin-cardinality.cas` | `checked .suite/tests/core/fin-cardinality.cas`; no leaf is started |
| `python3 scripts/check_kernel_generic.py` | last line `kernel is generic: <n> files`; a finding names the file, the line and the literal |
| `just audit \| tail -1` | `summary: obligations <n>  complete <n>  partial <n>  none <n>  …`, the share of the published interface that the manifest serves |
| `python3 scripts/check_frozen.py core-exit` | `frozen: no kernel change`, as long as the kernel is unchanged |
| `lake env lean AxiomAudit.lean` | exit status 0 with no output |
| `just test-commit` | exit status 0 within 60 seconds. `No result` means that the time ran out. It does not stop the commit, and it is not a pass. |
| `just test-push` | exit status 0, before the last commit of a part of a milestone |

Run the commands in `cas-dsl/`. `just run` prints one line for each file: `pass FILE`, `false FILE:LINE` or `refused CLASS FILE:LINE`. For a file with a gap the line is `gap FILE:LINE (<obligation> unclaimed on <region>)`, and a second line has the outcome of the other statements. Explanations are on standard error. A language server for Lean may be used and is not required.

You do not commit by hand. Stage the paths, write the message where the workflow asks for it, and record the result with `speckit-flow advance`. The workflow commits, checks the box of the task and pushes after the last task of the part of the milestone.

## Unfinished work

The budget of the task is one number of hours. When it is used up and the next step is not the commit, hand the task back with the result `task_too_large`: what is finished, which of the named statements pass, and what is missing. The task is then split.

A part that is not implemented is refused by the kernel with the class that is true for it. It never returns a default, an empty result or the unevaluated input. A statement that you cannot make pass stays failing, and you say so.

## Contract defects

You may find that a dependency does not give what the record promises: a missing row, a law that is false, a value without a form in the contract, two routes without an answer, or a statement of the suite that contradicts the catalogue. Open one issue in the repository that owns the defect. Lean-categories owns the catalogue and its rows, lean-cas-dsl-leaf-contracts the protocol, cas-dsl the language and the tests. The title is `contract-defect: <item id>: <one line>`, and the body has four fields:

```text
Observed: the command and its output
Expected by: the sentence of the record, the catalogue or the contract
Smallest example: one statement or one declaration
Proposed row or text: the correction that you propose
```

Then run `speckit-flow block` with the number of the issue. The clock of the task stops until the correction is published.

## Forbidden

- a path outside `Paths:`; any file below `tests/` or `.suite/`;
- reading the source of a leaf, or a request that depends on how a leaf computes;
- a change of a pin, unless the kernel does not compile with the new revision and `Paths:` names the pin files;
- a literal of the suite, a catalogue identifier outside `CasElaborator/Surface.lean`, or the name of an engine in the kernel;
- a special case for one category, one operation, one arity or one leaf;
- a change of an outcome class or an output line, unless the record says so;
- `--no-verify`, disabled linters, `native_decide`, a removed check;
- a copy of a definition that a dependency publishes.
