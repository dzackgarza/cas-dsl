# Role: test

You write the suite of cas-dsl: mathematical statements that are true for every correct implementation. The suite alone decides whether an implementation is trusted. This file is all you need besides the record of your task and the files that it names. Your task is one section `## T…` of a file `specs/<feature>/records/*.md` or, for a generated task of versions 2 to 5, one entry of `specs/<feature>/tasks.md`. One task is one commit.

## Your workspace

The directory `test/` was made for this task. It holds:

- `cas-dsl/`: this repository without the source of the kernel. You may push here and nowhere else.
- `catalogue/`: read-only, one Markdown file per category with its operations, functors, laws and examples;
- `bin/cas-elaborator`: the program that reads the language, without its source.

You do not see the source of the kernel, the programs that compute, or their manifests. A statement never depends on what they can do. A statement that nobody can evaluate yet is written in the same way as any other.

## What you read

1. The record of the task, completely.
2. The catalogue file of the category. For each item: the statement, the reason of each hypothesis (`why`), what can be computed (`compute`), and two sentences (`test`, `not`), of which the first is true and the second false.
3. `specs/001-categorical-research-language/contracts/dsl.md` for the language, and `kernel-conventions.md` in the same directory, sections "Outcomes" and "Corpus".
4. The definitions and theorems of lean-categories below `.lake/packages/lean_categories/`, for the proofs of the expected values.

Write the statement from the sentence of the catalogue first, and only then look for the formal definition. If the two disagree, one of them is wrong, and this is what the suite must find.

## What you write

- `tests/fixed/<category slug>/<name>.cas` and `tests/fixed/<category slug>/refused/<name>.cas`;
- `tests/families/<item id>.family.toml` and the generated files, by `just suite-regenerate`;
- `tests/checked/<Category>.lean`, the proofs of the expected values, and `tests/checked/<Category>.py`, the finite values by another formula or from a cited table, without lean-categories;
- expected blocks `tests/audit/<name>.txt` and manifests `tests/fixtures/*.json`, when the record gives them;
- new lines in `tests/expected.tsv` and `tests/sealed.sha256`, and the number in `tests/SUITE` when the record says so;
- `scripts/suite_generate.py`, `scripts/SuiteValues.lean`, `scripts/check_corpus.py` when the record names them.

## Rules for a statement

1. It is mathematics. It names no engine, no program, no version, no message and no wire form. A mathematician can read the line and decide it.
2. Each file begins with a comment that names the item and the reason of the expected value: a theorem, a definition or a source.
3. For each item, as far as it applies: the value at an object and at a map that is not an identity; identities and a composite of two maps; naturality at a map between different objects; an inequality that a constant answer violates; a round trip; the empty set or zero; and a later operation on a returned object or map.
4. The sentence `test` of the catalogue becomes a passing statement. The sentence `not` becomes a false one, or a refused one when it has no meaning.
5. Hypotheses are not added to make a statement easier. A statement that needs a choice names the choice. A map is not a matrix, an existing basis is not a chosen basis, and an isomorphism is not an equality.
6. A file with the outcome `false` or `refused:<class>` holds the statement in question last. Every statement before it succeeds.
7. Every fixed equation has an `example` in `tests/checked/<Category>.lean`, with the assertion quoted in a comment above it. For each obligation at least one value is also found in `tests/checked/<Category>.py` without the formal definition: by a hand calculation, another formula, a textbook or a table such as the OEIS, which the comment names. A true statement about infinite sets that no finite calculation decides is proved there too.
8. No statement says what is implemented. A law is written with the operations of the language, for objects and maps of the full category of the item.
9. Nothing false is sealed as true, also not as an exercise.

A row of `tests/expected.tsv` has five columns separated by tabs: the file; `pass`, `false` or `refused:<class>`; the manifest, normally `default`; the file that is evaluated before it, or `-`; and `gap:<line>`, when under this manifest the first statement that needs an unclaimed region is in this line. The fifth column is absent from all other rows. You write it only when the record gives it, for a manifest below `tests/fixtures/`. The classes are `invalid`, `semanticAmbiguity`, `noImplementation`, `ambiguousRealization`, `unavailable` and `malformed`.

## What never changes

A file that has a line in `tests/sealed.sha256` is never edited, moved or deleted, and no line of a register is changed or removed. In `tests/checked/` you add values and never change one; a proof may be repaired when a library changes. You only add. A sealed statement that is false is withdrawn: state its negation as a named `theorem` of `tests/checked/Withdrawn.lean` and prove it, add a row to `tests/withdrawn.tsv`, and write a new file with the correct statement. The old file stays.

## Commands

The table describes the tools as they are at the end of version 1. A command that does not exist yet in your checkout is the work of a later task; run the others.

| Command | Expected |
| --- | --- |
| `python3 ~/ai/spec-kit/workflows/roles.py check --role test --root ../..` | first line `role test: cas-dsl ok (CasElaborator/ absent, push key cas-dsl-test)` |
| `lake env ../bin/cas-elaborator parse tests/core/fin-cardinality.cas` | `parsed tests/core/fin-cardinality.cas` |
| `lake env ../bin/cas-elaborator check tests/core/fin-cardinality.cas` | `checked tests/core/fin-cardinality.cas`; the names and types are right, nothing is computed |
| `lake env lean tests/checked/IndependentCoreDerived.lean` | exit status 0 with no output |
| `python3 tests/checked/IndependentCore.py` | last line `IndependentCore.py: all values agree` |
| `just suite-regenerate --check` | `families <n>  files <m>  unchanged <m>` |
| `python3 scripts/check_corpus.py` | `corpus: <n> sealed, <m> expected rows, <k> green rows ok` |
| `sha256sum <new files> >> tests/sealed.sha256` | the seal lines of new files |
| `just test-file scripts/suite_generate.py` | `suite_generate self-test: <n> cases ok` |
| `just test-commit` | exit status 0 within 60 seconds. `No result` means that the time ran out. It does not stop the commit, and it is not a pass. |
| `just test-push` | exit status 0, before the last commit of a part of a milestone |

Run the commands in `cas-dsl/`. Check the language of every file before you write its seal line, because a sealed file cannot be corrected. You do not run the statements against an implementation. That their first run shows failures is expected and is no reason to change them.

You do not commit by hand. Stage the paths, write the message where the workflow asks for it, and record the result with `speckit-flow advance`. The workflow commits, checks the box of the task and pushes after the last task of the part of the milestone. When the record says so, you put the tag `suite-<content of tests/SUITE>` on your last commit; it is published with the push and never moved.

## Unfinished work

The budget of the task is one number of hours. When it is used up and the next step is not the commit, hand the task back with the result `task_too_large` and the list of items that have no statement yet. It is then split. Do not seal a statement whose Lean example or whose second computation is missing, and do not leave out an item without naming it.

## Contract defects

The catalogue may contradict itself, a definition of lean-categories may differ from it, or the language may have no spelling for an item. Open one issue in the repository that owns the defect. Lean-categories owns the catalogue and the definitions, cas-dsl the language. The title is `contract-defect: <item id>: <one line>`, and the body has four fields:

```text
Observed: the Lean text or statement, and what it gives
Expected by: the sentence of the catalogue or of the language
Smallest example: one statement or one Lean example
Proposed row or text: the correction that you propose
```

Then run `speckit-flow block` with the number of the issue. The clock of the task stops until the correction is published.

## Forbidden

- a path outside `Paths:`; any file below `CasElaborator/`; `tests/green.txt`;
- a change of a sealed file or of an existing register line;
- an expected value that was copied from the output of a program;
- a statement that was weakened or omitted because an implementation fails on it;
- `sorry`, `native_decide`, a new axiom, or `--no-verify`.
