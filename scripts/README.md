# Repository scripts

## Focused checks

Use `just --list` for the public interface. Each command reads one working file.

| Command | Evidence |
| --- | --- |
| `just lint-file edit.cas` | Checks UTF-8, quoted strings, quoted names and matching parentheses, brackets and braces, accounting for line comments. Reports the position of a source error. |
| `just check-file edit.cas` | Asks the prepared `cas-elaborator parse` to read this file. An unavailable parser is a failed check. |
| `just check-file lakefile.lean` | Runs the shared Lean profile on this declaration file. For a module, use its path and have the workflow prepare its imports first. |
| `just test-file scripts/test_check_plan.py test_a_correct_plan_has_no_findings` | Runs that pytest case. Omit the case to select its file. The focused runner keeps the native test counts, report and log. |

The source linter runs before a kernel is available. It cannot determine whether
a statement parses or has a mathematical interpretation. Parsing alone evaluates
no assertions. The corpus runner and the independent suite retain those checks.
The workflow owns preparation, builds, and the commit and milestone checks.

## Project tools

- `check_version_links.py`: validates the 149 links from versions of categories
  to their closing tasks. Each version heading `### T004 …` of
  `specs/001-categorical-research-language/owner-tasks.md` has exactly one task
  record with the same id in `specs/*/tasks.md`; no version is lost, repeated or
  linked to another version. The versions are compared with the committed
  projection `formal-version-projection.json` and, with `--formal-checkout`,
  with the pinned `lean-categories` checkout, by running that owner's
  `scripts/category_version_projection.py`; the owner's documents are not parsed
  again. `--write-projection` regenerates the projection; `--self-test` runs the
  negative controls.
- `check_core_dependencies.py`: derives `core-dependencies.dot` and its SVG
  rendering from the prerequisites in
  `specs/001-categorical-research-language/tasks.md` and fails when a committed
  copy differs. The rendering records the SHA-256 of its DOT source, so the
  check does not depend on the Graphviz version. `--write` regenerates both and
  needs Graphviz; `--check-svg` also checks the rendering; `--self-test` runs
  the negative controls.
- `check_task_document.py`: checks what cas-dsl requires of its task documents
  `specs/*/tasks.md` in addition to `check_plan.py`: every task names a
  requirement that its feature's `spec.md` or the requirements register defines,
  every record section that a description names exists, and every version of
  `owner-tasks.md` has its task. It derives the task-by-task view in
  `specs/001-categorical-research-language/workflow.md`. `--write` regenerates
  the view; `--self-test` runs the negative controls.
- `check_requirements.py`: checks
  `docs/owner-requirements-traceability.tsv` against the register
  `docs/owner-requirements.md`. It fails when the table is missing, when an R, E
  or A entry has no row or two rows, when a cited path, heading, clause or task
  does not exist, and when a proposal is neither adopted nor rejected with a
  reason. `--repo NAME=DIR`, repeated for each checkout, checks the citations of
  the companion repositories too; without it they are counted as not checked.
  `--self-test` runs the negative controls.
- `check_plan.py`: parses the task documents of all repositories of the plan and
  checks sizes, budgets, prerequisites and named milestones across them. Totals by
  repository and version estimate planned hours. For each versioned construction
  one formalization must reach all the items it needs, including the inputs
  named in a derived definition. The first matching allocation rule and a
  version 1 proof together identify a construction already delivered there.
  A correction may use that construction before its later generalization.
  A cycle requires a correction to the catalogue.
  Each backend pin must match
  its feature’s `sealed-inputs.tsv` and the corresponding CAS test delivery.
  See `test_check_plan.py` for the focused cases.
- `plan_versions.py` and `plan_records.py` generate the plan. Start with the
  result a reader can inspect and the example or proof that establishes it.
  Record the ordered outcomes of versions 2 to 5 in `plan/outcomes.tsv`.
  Write the contributing milestones, units and tasks in each feature's
  `plan.json`. Each row of `plan/deliveries.tsv` identifies a repository,
  feature, delivery, outcome, ordered task IDs and sorted catalogue item IDs.
  `plan/issues.tsv` identifies the companion plans.
  Run `plan_versions.py generate --repos .. --out DIR` with a fresh directory.
  The generator reads Git evidence for completion, renders the task lists,
  matches backend items to sealed tests and builds `plan/milestones.tsv`.
  Review the results against the worked examples before updating the files.
  `plan_versions.py check --repos ..` checks the dependencies, bindings,
  roadmap and every generated file against the working repositories.
  For a new plan without approved outcomes, the bootstrap writer derives the
  records of versions 2 to 5 from the catalogue of
  lean-categories and `plan/allocation-rules.tsv`; `plan/surface-names.tsv`
  gives the name that a user writes where it differs from the item, and
  `plan/value-forms.tsv` lists the derived items whose input or output needs a
  form of its own in the contract. The command `plan_versions.py
  render` writes a repository's task documents from its structured plans
  and checks existing evidence before writing. The tests are
  `test_plan_versions.py`.
- `sage_inventory_consolidate.py`: builds the T190 (#20) Sage functionality
  inventory in `data/sage-functionality/` by consolidating the existing
  enumerations (the lean-sage-port `sage-inventory index` output, the
  sage-stubs stubs, the research `sage.categories` 10.9 census and the
  research lattice method checklist), joined by `<module>:<qualified name>`,
  each source keeping its Sage version as provenance, with the bindings, file
  manifest and construction candidates of the raw observer's source pass over
  the same Sage checkout. It parses nothing itself; it decides from that
  source every row that no binding defines (exclusions, star re-exports,
  inherited and category-provided members, names the source does not
  define), and launches no Sage. `diff` lists added,
  removed and changed rows between two snapshots; `check` runs the #20
  fixtures against the committed files. Schema, ID rule and
  regeneration are in `data/sage-functionality/README.md`.
- `sage_classification_consolidate.py`: classifies every row of the T190
  snapshot (T191/T192, #21, #23) by the lean-sage-port correspondence
  (capability, category and operation records, exclusions, per-entity ledger)
  joined by `<module>:<qualified name>`, follows the snapshot's own relations
  and the target modules' Sage source (sha256-checked) for rows the ledger
  lacks, and records every remaining input with its owner
  (lean-sage-port#1, lean-categories, #20). `check` runs the fixtures. Details
  in `data/sage-functionality/README.md`, section *Classification*.
- `sage_functionality_inventory.py`, `sage_inventory_raw.py` and
  `sage_source_identity.py`: the raw observer, vendored from research PR 278.
  Its source pass (`source_observations`) supplies the consolidated
  inventory's bindings and file manifest; it records source facts only,
  without mathematical classification or route assignment. ~~Its runtime
  pass is the later verification step against the registered engine.~~
  Its runtime pass is not used: the inventory is static analysis of the
  pinned source (correction 2026-12-18, #20). ~~Mathematical classification and
  execution remain due at #21–#23, as T191–T193 of `tasks.md`.~~ The classification
  is `sage_classification_consolidate.py` (T191/T192, #21, #23); execution remains
  due at #22, as T193 of `tasks.md`.
