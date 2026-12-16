# Technical debt: Categorical Mathematical Research Language

Each row is one finding that a short edit does not close. The owner is the issue that holds the decision or the work.

| Finding | Evidence | Owner |
|---|---|---|
| `speckit-flow assign dzackgarza/cas-dsl` offers the unit of T160 while its receiving tasks are open. | A task record cannot name a task of another repository: the reader resolves a qualified prerequisite to a local task document only. #2 has no blocker on a receiving issue. | [#2](https://github.com/dzackgarza/cas-dsl/issues/2) |
| Five work units of the issue tree have no task. | No task in [tasks.md](tasks.md) and no `Authority:` line names #17, #24, #25, #26 or #27. | [#17](https://github.com/dzackgarza/cas-dsl/issues/17), [#24](https://github.com/dzackgarza/cas-dsl/issues/24), [#25](https://github.com/dzackgarza/cas-dsl/issues/25), [#26](https://github.com/dzackgarza/cas-dsl/issues/26), [#27](https://github.com/dzackgarza/cas-dsl/issues/27) |
| The title of [tasks.md](tasks.md) links #2 only. | After the last task of #2, `speckit-flow assign` finds no local task plan for #3 until a planner changes the title or divides the document. | [#3](https://github.com/dzackgarza/cas-dsl/issues/3) |
| 115 of the 183 task records have an empty `requirements` field. | [tasks.md](tasks.md), field `requirements = []`. | [#2](https://github.com/dzackgarza/cas-dsl/issues/2) |
| Three links cite an external source on a moving branch. | [spec.md](spec.md) FR-012, and the constitution links to the formal `FOUNDATIONS.md` and to the research foundations. | [#29](https://github.com/dzackgarza/cas-dsl/issues/29) |
| SC-006 gives the bound of 60 s on the measured host and names no host. | [spec.md](spec.md) SC-006. | [#16](https://github.com/dzackgarza/cas-dsl/issues/16) |
| The language contract gives no value for bare `=` between two objects of one category. | [contracts/dsl.md](contracts/dsl.md) states the value between objects of different categories only. | [#28](https://github.com/dzackgarza/cas-dsl/issues/28) |
