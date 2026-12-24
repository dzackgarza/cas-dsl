# Plan of version 3: algebras, presented groups, commutative algebra, topology, geometry

## Order

The milestones are done in the order of their numbers `v3.1`, `v3.2`, … in [tasks.md](tasks.md). The same number stands for the same part of the mathematics in every repository. The scopes come in the order of the table in [spec.md](spec.md), and inside a scope an item comes after the items that it needs. The complete list with titles, hours and categories is [plan/milestones.tsv](../001-categorical-research-language/plan/milestones.tsv) of cas-dsl.

A milestone passes through the repositories in this order:

1. lean-categories publishes the declarations and rows of `v3.N`.
2. cas-dsl commits the sealed statements, milestone `v3.Na`.
3. lean-cas-dsl-leaf-contracts exports the obligations of `v3.N`.
4. lean-cas-dsl-leaves implements them and publishes its audit.
5. cas-dsl integrates the published revisions, milestone `v3.Nb`.

A repository without work in a part has no milestone with that number.

## Roles

| Work | Role | Milestones | Procedure |
| --- | --- | --- | --- |
| sealed statements | test | `v3.Na` | [docs/roles/test.md](../../docs/roles/test.md) |
| pins, green statements, audit, closing tasks, release | integration | `v3.Na` (formal pin), `v3.Nb` | [docs/roles/integration.md](../../docs/roles/integration.md) |

One task is one commit by one agent in one role. A task names the files that it may change, a budget of at most 4 hours and the commands that show that it is done. When the budget is used up, the task is handed back and divided along its items; the budget is not raised. A milestone has at most 48 planned hours over all repositories and is pushed as a whole.

## Where the tasks come from

The generated tasks were written by [`scripts/plan_versions.py`](../../scripts/plan_versions.py) of cas-dsl from the category catalogue, with the rule of the [roadmap](../001-categorical-research-language/roadmap.md#rule-that-turns-catalogue-items-into-tasks). Since then [tasks.md](tasks.md) is the authority: a change is made there, and `python3 scripts/plan_versions.py check` in cas-dsl prints each difference from the catalogue.

The tasks without generated text are described in full in [records/](records/): one file for each scope without categories, and `closing-tasks.md` for the earlier tasks that close a version of a category. A closing task stands in the last milestone of its category, after the integration task; a closing task with the role test stands with the sealed statements.

## When something is missing

A statement that is refused although its region is claimed is a defect of the contract or of the implementation. It is reported to the repository that owns it with the statement and the output, and it stays outside `tests/green.txt` until it passes. A sealed statement that is false is withdrawn with a proof of its negation.
