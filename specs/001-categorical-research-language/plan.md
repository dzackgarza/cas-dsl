# Implementation Plan: Categorical Mathematical Research Language

**Branch:** main. **Authority:** [constitution](../../.specify/memory/constitution.md), [specification](spec.md) and [roadmap](roadmap.md). **Implementation:** open.

## Technical context

| Concern | Selected context and boundary |
|---|---|
| Language and dependencies | Lean with the checked lean-categories catalogue, Mathlib and released leaf contracts. The inspected formal [toolchain](https://github.com/dzackgarza/lean-categories/blob/a1cee9e98fb3c5a0365d1179655783e808c33f6d/lean-toolchain) and contract [toolchain](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/2bc9fd49c656c3039687f7a6862eb632cbc46ea6/lean-toolchain) used 4.37.0-rc2 at the inspected revisions; the formal [manifest](https://github.com/dzackgarza/lean-categories/blob/a1cee9e98fb3c5a0365d1179655783e808c33f6d/lake-manifest.json) pins Mathlib 9f5e3ee2890d150b4b0cd169c90365256c03287b. Milestone v1.3 moves the formal and contract repositories, and v1.4 this repository, to the common toolchain, which `lean-toolchain` of the pinned lean-categories revision fixes; T172 publishes the tested revisions. |
| Runtime and platform | One persistent Lean session on the supported Linux development/CI environment. Native primitive leaves use their existing engine and natural language; the core witness uses Sage and an independent CAP/GAP finite-set implementation. The shared primitive invocation binding is cas-computation/3. The measured host of SC-006 is the rack, the project's execution machine, running the final tuple in the shared Sage research container of the [container guide](https://github.com/dzackgarza/ai-review-ci/blob/80daea83443866c1f263803c3bfd91c35075f7fe/SAGE-CONTAINER.md). A recorded correction keeps a large build on that machine ([history](../../docs/history-evidence.md), section *December 7–10*), the environment policy keeps one shared project in the research image ([history](../../docs/history-evidence.md), §12.2), and [#2](https://github.com/dzackgarza/cas-dsl/issues/2#issuecomment-7683461011) records the rack and its `sage-research` container. |
| State and storage | Typed session bindings and resource lifetimes under the existing execution contract. Mathematical capabilities come from checked interfaces; storage does not retain constructor history as a substitute. No new persistence service is required. |
| Testing | The shared commit and push tiers, the sealed suite run by `just accept` from its tag, formal laws at lean-categories and conformance scenarios at the leaves. |
| Constraints and scale | The 400-line cap of spec and plan together, the 6000/2000-line caps of kernel and bridge, all existing warm and full-input budgets and the complete original acceptance; the task, milestone and version budgets of the constitution. |

## Constitution check

The [constitution](../../.specify/memory/constitution.md) is checked against this plan before and after its detailed design. The entries below identify the enforcing artifact or task; they are planning checks, not completed implementation claims. The governing artifact and owner boundaries in IV and Development Workflow apply to every revision and all receiving owners. No exception is requested.

| Principle | Enforced by |
|---|---|
| I: compositional mathematical growth | v1.4 to v1.9 and the transport contract require object and arrow actions, one owner for the traversal algorithm and minimal real leaves; v1.10 and v1.11 obligations, regions and claims; v1.12 the answers to parallel routes; v1.17 both extension directions. |
| II: one independent mathematical authority | lean-categories publishes checked definitions, domains and laws, general category first; T160 and T161 consume those declarations and the existing derivation objects. The [statement rules](architecture/statement-rules.md) bind catalogue, registry and tests. |
| III: preserve selected mathematical data | Exact typed public objects, arrows and cone data in data-model.md and C03–C09/C14; no inference from construction history or equality of carriers. |
| IV: one Lean kernel and typed public contract | T162 and T163 retain the checked-term mechanism and the primitive protocol, with no second expression language; T310 to T315 compute the residual from published sources only. |
| V: prove the actual claim | The suite is sealed before each leaf; v1.13 audits its protection. All C01–C17 and original source assertions and budgets remain mandatory; formal proofs, the evaluator and session theorems and real execution are distinct obligations. |
| VI: composable category versions | The complete interface of every category is in the catalogue before its first leaf; the closing task of each version runs its original statements; a skeleton does not close a version. |
| VII: simplicity and fast feedback | Existing term, registry and codec machinery and engine APIs are reused; the tiers come from the shared recipes; acceptance runs the tagged suite and never the working tree of the author. |
| VIII: mathematical delivery and supporting work | Every version-1 item names the claim for which it is evidence; every task names its role, source, paths and acceptance; engineering tasks do not substitute for mathematical delivery. |

## Project structure

| Location | Responsibility |
|---|---|
| specs/001-categorical-research-language | Specification, [roadmap](roadmap.md), [architecture](architecture/README.md), contracts, task records of version 1 and links to receiving tasks; `specs/002-version-2` to `specs/005-version-5` hold the later versions. |
| CasElaborator | Planned checked catalogue consumer, generic evaluation, selection, primitive invocation, persistent session and reader; T160–T170 create the missing implementation. |
| tests | The sealed suite: `tests/core`, `tests/core-transport`, `tests/slice`, `tests/session`, `tests/fixed` and `tests/generated`, with its [layout and rules](architecture/tests.md). |
| lakefile.lean, lake-manifest.json, lean-toolchain | The compatible formal/contract/leaf dependency tuple, resolved and tested at the named release boundaries. |
| Existing lean-categories / contract / leaf repositories | Mathematical declarations and proofs / shared primitive binding / native algorithms respectively; no copy of these owners is added here. |

The [dependency graph](core-dependencies.dot) ([rendering](core-dependencies.svg)) gives the core owner prerequisites, baseline freeze and publication order. It is generated from the prerequisites of the version-1 task records. The native-build chain of the shared tooling (ai-review-ci QC002, QC011, QC006, QC009, QC012, QC005, Lean001–011, Cargo001–005) follows its own order and is no prerequisite of the core.

## Governing order

The [roadmap](roadmap.md) owns the order: five versions, their milestones, the claim that each version-1 milestone proves, the strategy and its reason, and the examples from which tasks are derived. The core comes before the leaves, version 1 contains only what its demonstrations need, and advanced mathematics is in versions 4 and 5. The [structured plan](plan.json), [task list](tasks.md) and [records](records/) hold version 1. the features `002-version-2` to `005-version-5` hold the later versions. No earlier task is discarded: the scope tables of the roadmap give its place. The [architecture documents](architecture/README.md) own the contract language, the residual, the route audit, the suite, the roles and the budgets.

A task is one commit, checked by `just test-commit`; the last task of a repository milestone is followed by `just test-push` and the push, and by the acceptance recipe that the milestone names. Both tiers come from the shared recipes of ai-review-ci. A tier that prints "No result" is not evidence. `just test-ci` is the full build with the axiom audit.

[Category versions](category-versions.md) describe the complete mathematical domains and the acceptance of each version; they do not schedule. The inventory T190 and the classifications T191 and T192 state documented Sage operations against the formal catalogue by static analysis; they schedule no leaf mathematics.

## Constructor and evaluation rule

For F:C→D, every argument to a public D constructor is produced by a checked composition of APIs guaranteed on C. Its arrow action constructs an actual D arrow on the selected images and satisfies identity/composition. Composite functors are ordinary application of those actions. The [transport contract](contracts/functorial-transport.md) fixes the exact domain, witness and rejection cases. The canonical selected point is h:1→X. Its element presentation is the public correspondence ev_X(h)=app(h,unitElt) and const_X(x), with both inverse laws and naturality fixed at formal010; star=id_1 is the global point arrow and unitElt is the carrier element. These types are distinct, and both presentations use the same checked constructor through public composition.

No class inheritance, forwarding, saved constructor-argument packet, provenance lookup or replay supplies a missing operation. A genuine point, map, cone or selected presentation is a mathematical object exposed through its public interface. Session handles and wire values implement invocation/lifetime; they never become a second authority for the mathematics. Derived definitions and proofs remain at lean-categories; computational algorithms remain in leaves.

Structural lookup retains the original mathematical first-binding rule: stop at the first explicit binding along each declared structural path. An incompatible arity does not permit a farther binding. Compare the complete surviving family or use an explicitly permitted designation before execution; provider availability cannot change that family. This selection rule does not send a residual action to a leaf.

## Architecture retained

Use one Lean kernel and persistent checked session with the actual `LeanCategories.Catalogue` declarations. Reuse `CasContract.Registration`, `CasContract.Interface`, `CasContract.Port`, `CasContract.Failure`, the existing connection/frame codecs and Lean process APIs. Use the current compatible shared Lean/Mathlib closure. There is no separate semantic export interpreter, host VM, category-name table or provider-specific kernel.

The existing formal owner supplies `CasCatalogue.checkedComputationDerivations`: whole-family checked Lean `Expr` templates, exact typed prerequisite slots, rigid universe parameters and the proof that the applied plan equals its published target. That equality is at the registered chosen-sum/product family; its comparison to Mathlib's Option model is an actual natural isomorphism, not equality of different carriers. Formal010 T001/T011 adds the missing exact `ObjectId` arm to the existing `ComputationRef`, so parameterized object constructors are addressed as objects. Reuse [Registry/Computation.lean](https://github.com/dzackgarza/lean-categories/blob/a1cee9e98fb3c5a0365d1179655783e808c33f6d/LeanCategories/Catalogue/Registry/Computation.lean) and its [consumer contract](https://github.com/dzackgarza/lean-categories/blob/a1cee9e98fb3c5a0365d1179655783e808c33f6d/LeanCategories/Catalogue/Registry/computation-derivations.md), not a second expression language or a table of downstream recipes.

T161/T163 establish the required [executable fragment, grounding, reduction and actual runtime correctness](contracts/execution.md#generic-evaluator-semantics-and-correctness) from that same checked term: retain its ordered typed slots and public computational heads resolved to exact checked references, expand transparent helpers, and reject any remaining unregistered/private computational leaf before dispatch. A Lean declaration Name need not identify a unique API: method and functor references can share it. Require a unique authoritative tagged ComputationRef or an applicable upstream identity/comparison preserving the complete operation; otherwise express the call through the existing exact-reference typed slots. Identity comes from the typed publication, never by counting currently loaded matching Names; adding an alias cannot reinterpret an addressed call. Never choose by name, type, declaration order or installed provider. Slot-use validation alone is not this closure check. Keep law-bearing functor and cone definitions well typed; do not replace them with arbitrary raw functions. Erase proof/type computations only after whole-family checking. Generic evaluation follows finite prerequisite derivations, considers the available proved alternatives and reports an unsupported expression or ungrounded cycle as a computational gap without changing the mathematical operation. Adding a public composite upstream must work through this unchanged consumer.

Each native implementer imports its accepted category interface and an existing engine in that engine's natural language, then binds genuine primitive operations. The common binding owns codecs, invocation and resource lifetime. The initial skeleton is free-pointing on finite sets, forgetting a selected point, and products with actual maps; retain the existing Core(Sets) cardinal regression as an additional case. The formal owner reuses Mathlib's pointed/Option and finite-category constructions. No general arithmetic, module or lattice implementation precedes the core exit.

Build the direct checked API before the corresponding surface reader. Then execute the identical independent questions through that public session. The live notebook and typed Python client consume the same session; they do not introduce another interpreter. Preserve all existing higher-universe declarations and adequacy obligations; the first executable witness is their specified ordinary finite realization. After T172, the separate [formal005 T204–T209 and T213–T372 decomposition](owner-tasks.md#full-higher-interface-and-realization) establishes the full model, classifiers, ordinary/derived comparisons and the separately proved generic theorem plus all 149 version-specific comparison proofs for T001/T056. Ordinary version releases remain independent of those later comparisons. The existing complex constructor/action children precede T208; their full law release consumes that comparison.

## What counts as a delivery

A reader can check the laws of maps on ordinary and pointed sets before
using those maps in the language. The same independent corpus covers
both cases. The next deliveries first evaluate ordinary maps and then
show how choosing a point restricts the maps a user can apply.

For polynomials, the reference result includes both the coordinate
examples and the Lean proofs. Evaluate them against the implementation
only after those values have been fixed. For multiple engines, demonstrate
the same laws with Sage and GAP and show that the same kernel can use
the new diagonal and arrow constructions. Freeze the reproducible
combination only after the constructions work. The independent trial
then answers whether someone outside the original team can extend it.
The report and the post-trial comparison are part of that answer.

The [task list](tasks.md) defines publication. Lettered names inside
transcripts, test selectors and tags also identify intermediate evidence.
Keep those identifiers for reproducibility. They do not trigger a push.
The [ownership table](owner-tasks.md) identifies the current boundaries.

## Repository ownership and handoff

Each cas-dsl record names in `Formal milestone:` and `Leaves milestone:` the published milestones of lean-categories and lean-cas-dsl-leaves that it uses, and lists other prerequisites by repository, feature and task. The table at the head of [owner-tasks.md](owner-tasks.md) gives the milestones of the companion repositories for every version-1 milestone, and its sections map the 149 later category versions to their formal statements. The work is done by the role that owns it; the cas-dsl task consumes the published result. An issue link or an unfinished task cannot satisfy a prerequisite.

The order inside version 1 is the order of the roadmap: formal declarations, then sealed statements, then the generated contract, then the leaf, then the kernel and the integration. The kernel is frozen by the tag `core-baseline-A` in v1.15, the final base by `core-B` in v1.18 before the independent statements are chosen, and the released revisions are `releases/core-exit.toml`. Additions after a freeze never change the base.

In v3.116 a notebook plugin author can run the session. In v3.303 a researcher can install and reproduce the baseline. The independent additions and backend exchange in v3.118 run in the installed notebook in v3.119. Notebook 002 T008 supplies the worker library on the compiler revision of T172. T173 and T371 implement the adapter and its display against that library. T372 publishes the usable plugin. Notebook 002 T001–T006 then check the installed session. T178 qualifies and freezes the complete baseline before the authors of the independent contributions (lean-categories 005 T373–T391, lean-cas-dsl-leaves 090) choose their additions. The integrator verifies T181, T373 and T374 at the held test commit before the native implementations. T177 runs the complete trials, and T055 and T056 make the final assessment. T173 carries T153's committed context, comparisons, hypotheses, operations and realization distinctions through the existing observation interface.

The [downstream implementation notes](downstream-implementation.md) retain the source-backed native decisions, supported domains, maps and exact controls; they constrain the corresponding task and do not schedule. [research.md](research.md), the category-local research and [HISTORY.md](../../HISTORY.md) retain the comparative evidence and the failures of the predecessors.

## Verification and publication

The author of a change runs `just test-file` on the file that shows the behaviour, `just test-commit` before the commit, and `just test-push` at the end of the milestone. These are the author's feedback. Acceptance is `just accept`, run by the integration role or CI: it takes the suite from its published tag, runs it against the pinned revisions and prints the state of every claim and the residual. The author of an implementation sees the rows that the task names, never the runner or the other rows. [quickstart.md](quickstart.md) gives the commands.

At each task boundary, establish the named public behaviour at its owner, not merely an internal helper result. T163, T166 and T170 check actual evaluator, selection and session preservation proofs; T172 checks the core theorem imports and T056 the complete required executable coverage. The mathematical owner checks the general laws; leaves verify the primitive domain that they claim; cas-dsl checks the composed runtime and the independent expectations. Protocol peers test protocol behaviour only.

T171 delivers the edit, diagnostic and refresh loop of the core and the current-core CI of #16; T179 completes the refresh of a consumer after an upstream addition, with the diagonal of v1.17 as its source. Warm cell feedback remains below 2 s after explicit initialization, and the budgets of formal editing remain those of lean-categories. The original 153 permanent and 134 positive extension assertions, the protected negatives, the 22 bindings of RX-LIFT with their budget, the 99-root workload, B0, the spike and the later parity requirements are preserved. The combined active spec/plan cap remains 400 lines; kernel and mechanical-bridge caps remain 6000/2000. Source caps are not runtime or mathematical acceptance.

A changed artifact is validated under its Spec Kit rules and reviewed before publication by a reviewer other than its author, as the [reviewer invocation](https://github.com/dzackgarza/ai/blob/236651a/spec-kit/workflows/README.md#reviewer-invocation) says; where no other reviewer is available, the agent uses its own review subagents. Implementers receive fixed tasks and do not rewrite their own acceptance.
