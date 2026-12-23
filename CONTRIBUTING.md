# Contributing

Read the [constitution](.specify/memory/constitution.md), the active feature's
mathematical acceptance and its current implementation plan. Work on main
using the shared research environment and native Spec Kit workflow.

## Specify and plan a mathematical capability

For a design or prior-art decision, start from the [architectural history](HISTORY.md)
and the existing design/category research. The predecessor comparisons
and actual native integrations are already substantial; distinguish a new
finding from a known decision or a previously rejected proposal.

Start from the literal mathematical questions, their required results and
continuations, or a concrete ordinary CAS construction with a mathematical
use. Derive the typed interface and the earliest dependency-closed version
at its mathematical owner. Compare existing implementations against those
same requirements before selecting the actual native APIs and architecture;
use the category-local research rather than a general engine preference.
Keep the decision, alternatives and reasons in that research, including
superseded decisions. Reconcile the specification, plan, tasks and affected
owners. This is specification work: running example computations does not
establish a mathematical definition or complete an API comparison.

## Implement a mathematical capability

Start from a concrete mathematical workload and its exact category-version
interfaces. Read the source declarations and determine the actual typed
inputs, outputs, selected maps, parameters and hypotheses of each demanded
port. Develop the required interfaces together: a structural functor is not
a requirement to complete its entire target category before its source. Establish the formal interface at lean-categories and the public
category interface at lean-cas-dsl-leaf-contracts. Reuse existing CAS routines
through the appropriate native language binding at lean-cas-dsl-leaves.
Connect that real implementation to the common checked Lean runtime. Add
surface elaboration through the same runtime and execute the required literal
DSL acceptance. Preserve the actual selected objects, maps and dependencies
across subsequent operations.

## Work at the right owner

| Work | Implementation |
| --- | --- |
| Mathematical definition (including derived operations), interface or comparison | The typed declarations of lean-categories. |
| Generic language or execution behavior | Use the checked catalogue, explicit typed occurrences, exact selections and the common typed contract in the common Lean kernel; co-develop the initial contract and checked consumer before release as specified in the [plan](specs/001-categorical-research-language/plan.md#repository-ownership-and-handoff), then use the released contract. |
| Invocation, data representation or provider binding | Extend the reusable public contract and bindings. |
| Primitive computational obligation | Bind existing CAS or mathematical-library routines in the leaf that implements the category; derived definitions execute through generic kernel composition without new leaf ports. |
| Independent acceptance | Specify the complete mathematical question and independently justified result, then execute it through the common public session. |

Use the engine's natural language. Retain native values and actual dependent
outputs; let the shared kernel supply categorical composition and the
contract supply reusable invocation and lifetime machinery. If a common
operation requires extensive glue, simplify its public interface at its owner.

## Establish correctness

Observe actual checked reading, selection, calls, reply admission and retained
context in kernel mechanism tests. Use the genuine engine-backed computation
and the independent mathematical expectations for category-version acceptance.
Exercise the smallest real regression during development and the complete
required workload at its milestone. Measure relevant setup and execution
costs; simplify the architecture when support work displaces mathematics.

Commit and push coherent changes directly to main, following the shared
review and publication policies.

## Core order and separate owners

**CORE001:** Complete the actual core order (T160–T172, T179/T180 and T182–T184) and the [transport contract](specs/001-categorical-research-language/contracts/functorial-transport.md) before substantive downstream mathematics. Use only the exact minimal real leaf domain needed to qualify the generic mechanism. A constructor consumes typed public API results; it never consumes a remembered packet or class ancestry as mathematical authority.

**OWNER001:** A cross-repository dependency names a real receiving spec, concrete child tasks, approved revision and separate implementer. Its consumer remains incomplete until those tasks are implemented and its own integration acceptance passes. Use [the owner mapping](specs/001-categorical-research-language/owner-tasks.md); do not duplicate a formal or native implementation in the kernel.

**SPEC001:** Before publishing changed planning, analyze all operative instructions and receiving dependencies for consistent priority, source guarantees, ownership, task coverage and acyclic release order. Correct the conflicting document itself; a new summary does not override contradictory older instructions. Keep the original mathematical and acceptance scope. The native hook path (`just test-commit`/`test-push`, called by `pre-commit`/`pre-push`) runs `just check-projections`: it validates the 149 version pins, anchors, domains and row memberships in the owner map and task list against the committed derived `formal-version-projection.json`, checks the derived `core-dependencies.dot`/SVG against the task prerequisite clauses and acyclicity, checks the itree task records, their `spec.md` requirement IDs and the task view of `workflow.md` that it derives from `tasks.md`, `category-versions.md` and `quickstart.md`, and runs retained negative controls for a stale row membership, a wrong dependency edge, a stale rendering, an empty or undefined requirement, a late prerequisite, a wrong order, a repeated unit, a stray checkbox line, CRLF line endings and a stale task view. During authoring, analysis and publication, run `just verify-version-projection <FORMAL_CHECKOUT>` against the clean pinned `lean-categories` checkout (or set `FORMAL_CATEGORIES_CHECKOUT` so the hook also runs the full authority check); after an authorized formal revision change, regenerate with `just refresh-version-projection <FORMAL_CHECKOUT>` and regenerate the projection SVG with `python3 scripts/check_core_dependencies.py --write-svg`. After a change to `tasks.md`, regenerate the task view with `python3 scripts/check_task_document.py --write`. Reevaluate the affected specification-quality checklist and actual document purpose under the native Spec Kit revision procedure; reconcile displaced requirements at their authoritative cross-repository owners. Obtain independent review through the shared workflow, invoked as its [reviewer invocation](https://github.com/dzackgarza/ai/blob/236651a/spec-kit/workflows/README.md#reviewer-invocation) says: a fresh rack one-shot, or a fresh independent subagent when the rack service is unavailable.
