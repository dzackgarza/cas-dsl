# Plan of version 3: algebras, presented groups, commutative algebra, topology, geometry

## Order

Start with a mathematical question from the specification. A reader must
be able to run the example, compare its answer to the independent proof
and distinguish a false statement from a computation outside the claimed
domain. The [task list](tasks.md) gives the approved deliveries. The
catalogue numbers still locate the inputs across the four repositories.
An allocation, a change of pin and a role handoff do not authorize a push.

1. The formal author publishes declarations, laws and route answers.
2. The CAS test author writes the positive, false and refused examples
   before the backend work. The integration role tags the last test commit
   locally as `suite-<content of tests/SUITE>`. Keep the ordinary held
   revision available until the capability is accepted. Do not push the
   suite or run push checks to release the next role.
3. The contract author exports the public obligations and law scenarios.
   The leaf integration role verifies the sealed inputs before landing
   the contract pin. The backend author sees only the published contract,
   the catalogue and the permitted scenarios.
4. The backend author implements and publishes the supported regions and
   their audit. The CAS integration role uses those revisions, runs the
   mathematical example and its negative controls, and compares the
   results against the original seal. Publish the accepted capability
   and its immutable tag together. Confirm the tag target and the suite
   guard entry after publication.

### Independent seal handoff

The grammar and family generator come from the published language
(cas-dsl 002 T361 and its prerequisites). For each catalogue delivery,
the contract pin task lists the exact additional CAS test tasks for each
backend task. These tests are required before implementation. Their
commits are held until the mathematical result is ready for publication.

Every contract pin requires the published integration check from
lean-cas-dsl-leaves 000 T611. The matching leaf feature's
`sealed-inputs.tsv` lists the CAS issue and independent examples required
for each backend. The commit check compares that map with the approved
task list and verifies the tag, target, manifest and task ancestry in the
integration workspace. A missing or stale receipt keeps the pin open and
its backend tasks unavailable. The backend author sees only public
obligations. The integrator compares the published release to that
receipt. The held tag never requires a preliminary push.

The first catalogue generation also depends on cas-dsl 002 T613 through
the grammar delivery. Each [structured plan](plan.json) owns its units. The delivery map in
cas-dsl binds each outcome to its ordered tasks and catalogue items.
Regenerate in a fresh directory and compare the test bindings before use.

## Roles

| Work | Role | Milestones | Procedure |
| --- | --- | --- | --- |
| sealed statements | test | before backend work | [docs/roles/test.md](../../docs/roles/test.md) |
| pins, green statements, audit, closing tasks, release | integration | the same delivery as the examples | [docs/roles/integration.md](../../docs/roles/integration.md) |

One task is one commit by one agent in one role. A task names the files that it may change, a budget of at most 4 hours and the commands that show that it is done. When the budget is used up, the task is handed back and divided along its items; the budget is not raised. A milestone has at most 48 planned hours over all repositories. Each repository publishes its accepted contribution as a whole.

## Where the tasks come from

The [structured plan](plan.json) owns the outcomes, tasks, budgets and
prerequisites. The [task list](tasks.md) shows the resulting order and the
completed work supported by Git evidence. The [roadmap](../001-categorical-research-language/roadmap.md#rule-that-turns-catalogue-items-into-tasks)
describes how to derive the units from each worked example. When the
assignment changes, update the [delivery assignments](../001-categorical-research-language/plan/deliveries.tsv)
and the [outcome order](../001-categorical-research-language/plan/outcomes.tsv) with the plan. Regenerate into a fresh directory
and run `python3 scripts/plan_versions.py check --repos ..` from cas-dsl.

The tasks without generated text are described in full in [records/](records/): one file for each scope without categories, and `closing-tasks.md` for the earlier tasks that close a version of a category. A closing task stands in the last milestone of its category, after the integration task; a closing task with the role test stands with the sealed statements.

## When something is missing

A statement that is refused although its region is claimed is a defect of the contract or of the implementation. It is reported to the repository that owns it with the statement and the output, and it stays outside `tests/green.txt` until it passes. A sealed statement that is false is withdrawn with a proof of its negation.
