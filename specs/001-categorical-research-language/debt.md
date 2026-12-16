# Technical debt: Categorical Mathematical Research Language

Each row is one finding that a short edit does not close. The owner is the issue that holds the decision or the work.

| Finding | Evidence | Owner |
|---|---|---|
| `speckit-flow assign` does not read the receiving tasks of a unit. | A task record cannot name a task of another repository: the reader resolves a qualified prerequisite to a local task document only. #2 has native blockers on ai#119 and ai#102. The owning issues of formal010, contract002, contract001 and leaves089 have tasks before and after tasks of #2, so #2 has no blocker on them. [owner-tasks.md](owner-tasks.md) and the [checked graph](core-dependencies.dot) state that order. | [#2](https://github.com/dzackgarza/cas-dsl/issues/2) |
| The title of [tasks.md](tasks.md) links #2 only. | After the last task of #2, `speckit-flow assign` finds no local task plan for #3 until a planner changes the title or divides the document. | [#3](https://github.com/dzackgarza/cas-dsl/issues/3) |
| 114 of the 188 task records have an empty `requirements` field. | [tasks.md](tasks.md), field `requirements = []`. | [#2](https://github.com/dzackgarza/cas-dsl/issues/2) |
| SC-006 gives the bound of 60 s on the measured host and names no host. | [spec.md](spec.md) SC-006. | [#16](https://github.com/dzackgarza/cas-dsl/issues/16) |
| Run `c389b845` changed language behavior under the intake route `source`. | The owner-sdd intake gives `source` to work that defines no new product behavior. [contracts/dsl.md](contracts/dsl.md) changed in that run, and its analysis and its contribution reviews read the changes. | [#28](https://github.com/dzackgarza/cas-dsl/issues/28) |
| The repair of the core-dependency gate at `90fd12c` has no separate red proof. | [check_core_dependencies.py](../../scripts/check_core_dependencies.py) changed in the commit that the failing gate stopped. | [#16](https://github.com/dzackgarza/cas-dsl/issues/16) |
| No rack one-shot review covers the changed planning contribution. | The rack connector of Chat On Steroids was absent during run `c389b845`. Its contribution reviews are reviews by a fresh subagent, which the reviewer-invocation rule gives for that case. The last line of [checklists/requirements.md](checklists/requirements.md) and the review box of #28 stay open. | [#28](https://github.com/dzackgarza/cas-dsl/issues/28) |
