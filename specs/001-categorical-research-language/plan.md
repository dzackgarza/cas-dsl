# Implementation Plan: Categorical Mathematical Research Language

**Branch:** main. **Authority:** [roadmap #1](https://github.com/dzackgarza/cas-dsl/issues/1), [specification](spec.md), and the core-first planning amendment. **Implementation:** open.

## Technical context

| Concern | Selected context and boundary |
|---|---|
| Language and dependencies | Lean with the checked lean-categories catalogue, Mathlib and released leaf contracts. The inspected formal [toolchain](https://github.com/dzackgarza/lean-categories/blob/a1cee9e98fb3c5a0365d1179655783e808c33f6d/lean-toolchain) and contract [toolchain](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/2bc9fd49c656c3039687f7a6862eb632cbc46ea6/lean-toolchain) use 4.37.0-rc2; the formal [manifest](https://github.com/dzackgarza/lean-categories/blob/a1cee9e98fb3c5a0365d1179655783e808c33f6d/lake-manifest.json) pins Mathlib 9f5e3ee2890d150b4b0cd169c90365256c03287b. T160 resolves the actual common compatible closure and T172 publishes its tested revisions. |
| Runtime and platform | One persistent Lean session on the supported Linux development/CI environment. Native primitive leaves use their existing engine and natural language; the core witness uses Sage and an independent CAP/GAP finite-set implementation. The shared primitive invocation binding is cas-computation/3. |
| State and storage | Typed session bindings and resource lifetimes under the existing execution contract. Mathematical capabilities come from checked interfaces; storage does not retain constructor history as a substitute. No new persistence service is required. |
| Testing | Existing just test-commit/test-push gates plus the actual independently authored public C01–C14 driver, formal laws at lean-categories and native-domain checks at leaves. The current source-only checks are not runtime evidence. |
| Constraints and scale | Preserve the 400-line active spec/plan and 6000/2000 kernel/bridge caps, all existing warm/full-input budgets and complete original acceptance. The first finite domain is deliberately small; no new latency target or broader completed version is inferred. |

## Constitution check

The [constitution](../../.specify/memory/constitution.md) is checked against this plan before and after its detailed design. The entries below identify the enforcing artifact or task; they are planning checks, not completed implementation claims. No exception is requested.

| Principle | Enforced by |
|---|---|
| I: compositional mathematical growth | T160–T172 and the transport contract require both object and arrow actions, minimal real leaves, both extension directions and subsequent public use. |
| II: one independent mathematical authority | Formal010 publishes checked Lean definitions, domains and laws; T160/T161 consume those declarations and existing derivation objects. |
| III: preserve selected mathematical data | Exact typed public objects, arrows and cone data in data-model.md and C03–C09/C14; no inference from construction history or equality of carriers. |
| IV: one Lean kernel and typed public contract | T162/T163 retain the existing checked-term mechanism and primitive protocol binding, with no second expression language or interpreter. |
| V: prove the actual claim | All C01–C14, original source assertions and budgets remain mandatory; owner-local formal proofs and real-runtime execution have distinct obligations. |
| VI: composable category versions | Complete original versions and 149 receiving decompositions follow T172; a skeleton does not close a version. |
| VII: simplicity and fast feedback | Existing term/registry/codec machinery and engine APIs are reused; focused checks, hooks and current-core CI are co-developed, while shared timing retains its actual owner. |
| VIII: mathematical delivery and supporting work | Receiving tasks name a separate implementer, source, artifact and acceptance; release and engineering tasks cannot substitute for mathematical delivery. |

## Project structure

| Location | Responsibility |
|---|---|
| specs/001-categorical-research-language | Specification, design, exact transport contract, ordered tasks and links to receiving tasks. |
| CasElaborator | Planned checked catalogue consumer, generic evaluation, selection, primitive invocation, persistent session and reader; T160–T170 create the missing implementation. |
| tests/core-transport | Independent public questions and rejection controls, then actual direct/session execution through T168–T171. |
| lakefile.lean, lake-manifest.json, lean-toolchain | The compatible formal/contract/leaf dependency tuple, resolved and tested at the named release boundaries. |
| Existing lean-categories / contract / leaf repositories | Mathematical declarations and proofs / shared primitive binding / native algorithms respectively; no copy of these owners is added here. |

The [dependency graph](core-dependencies.dot) ([rendering](core-dependencies.svg)) gives the core owner prerequisites, baseline freeze and publication order. The task files own allocation and completion.

## Governing order

Prove the generic core and public-API functorial transport before scheduling substantive downstream mathematics. The small real leaves in M1–M3 exist to test that mechanism. The complete acceptance in [contracts/functorial-transport.md](contracts/functorial-transport.md), including both extension directions and interchangeable implementations, is the exit at **T172**. A declaration export, protocol peer or unexecuted acceptance file cannot close it.

The [task list](tasks.md) owns scheduling. [Category versions](category-versions.md) describe the complete mathematical domains and independent version acceptance after the core exit; they do not override it. Requirements remain unchanged when a task moves later. Within a later milestone, run only tasks whose actual mathematical and implementation prerequisites are complete. A structural functor graph is not a serial traversal of categories.

| Milestone | Tasks and work | Exit |
|---|---|---|
| M0: checked public interfaces | T160–T162; first-use focused semantic checks, formal constructor arguments, guaranteed source methods, object/arrow laws and the candidate invocation binding. | Exact receiving tasks have published usable declarations and candidate signatures; the kernel consumes them without a second registry. |
| M1: smallest real evaluator | T163–T164; generic checked application and real finite/pointed primitive leaves. | Returned objects and maps can be consumed by later public calls through the same Lean runtime. |
| M2: compositional transport | T165–T168; free-pointing, forgetting, product and map actions, domain/equality checks, then the same public DSL. | C01–C09 and C14 work on the whole admitted finite interface; laws are formally checked at their owner. |
| M3: core qualification | T169–T172; frozen extension trials, second representation, actual lifecycle, focused feedback, tested release tuple. | All C01–C14 and the core formal/release obligations pass; T172 closes. |
| M4: finite construction calculus | T174–T175 complete the selected finite mono/Arrow/Over and cone/image/factor prerequisites, then Frontier A tasks, including full finite diagrams, subobjects, quotients, slices, pointed objects and endofunctors. | Each complete selected version and its exact independent continuation tests pass. Skeleton coverage does not complete these versions. |
| M5: ordinary algebra and modules | Frontier B tasks, including native scalar/group/ring maps, presentations, tensor/scalar change, actions, grading, filtrations and complexes. | Complete version APIs and their real maps, mediators and formal comparisons pass. |
| M6: algebraic and symbolic recovery | Frontier C tasks and their already specified source cases. | Exact algebraic/symbolic/calculus and original spike obligations on these domains pass. |
| M7: formed and lattice mathematics | Frontier D tasks. | Actual forms, kernels, duals, quotients, discriminant comparisons and original lattice acceptance pass. |
| M8: research and complete delivery | Frontier E; T052–T056, T153 and the notebook adapter T173 at their actual prerequisite boundaries. | Full original acceptance, live notebook, independent extension trial, B0/parity and research requirements pass; T001–T003 close their complete original obligations. |

M4–M8 preserve the existing dependency-closed mathematical domain ordering and may overlap only after T172 and their stated prerequisites. Focused checks, staged/outgoing hooks and current-core CI are co-developed from M0 under #16. Before the first actual implementation feedback invocation, AI000 T001 and QC000 T001/T002/T003/T006/T008/T009 must supply the complete shared recording/publication interface for the selected Lean and Python/Sage/GAP paths, including preparation, fixtures, constructors, maps and nested work. Its separate T010 all-profile closure is not a core prerequisite. No new performance target or universal completion claim is inferred from the finite witness.

## Constructor and evaluation rule

For F:C→D, every argument to a public D constructor is produced by a checked composition of APIs guaranteed on C. Its arrow action constructs an actual D arrow on the selected images and satisfies identity/composition. Composite functors are ordinary application of those actions. The [transport contract](contracts/functorial-transport.md) fixes the exact domain, witness and rejection cases.

No class inheritance, forwarding, saved constructor-argument packet, provenance lookup or replay supplies a missing operation. A genuine point, map, cone or selected presentation is a mathematical object exposed through its public interface. Session handles and wire values implement invocation/lifetime; they never become a second authority for the mathematics. Derived definitions and proofs remain at lean-categories; computational algorithms remain in leaves.

Structural lookup retains the original mathematical first-binding rule: stop at the first explicit binding along each declared structural path. An incompatible arity does not permit a farther binding. Compare the complete surviving family or use an explicitly permitted designation before execution; provider availability cannot change that family. This selection rule does not send a residual action to a leaf.

## Architecture retained

Use one Lean kernel and persistent checked session with the actual `LeanCategories.Catalogue` declarations. Reuse `CasContract.Registration`, `CasContract.Interface`, `CasContract.Port`, `CasContract.Failure`, the existing connection/frame codecs and Lean process APIs. Use the current compatible shared Lean/Mathlib closure. There is no separate semantic export interpreter, host VM, category-name table or provider-specific kernel.

The existing formal owner supplies `CasCatalogue.checkedComputationDerivations`: whole-family checked Lean `Expr` templates, exact typed prerequisite slots, rigid universe parameters and the proof that the applied plan equals its published target. That equality is at the registered chosen-sum/product family; its comparison to Mathlib's Option model is an actual natural isomorphism, not equality of different carriers. Formal010 T001/T011 adds the missing exact `ObjectId` arm to the existing `ComputationRef`, so parameterized object constructors are addressed as objects. Reuse [Registry/Computation.lean](https://github.com/dzackgarza/lean-categories/blob/a1cee9e98fb3c5a0365d1179655783e808c33f6d/LeanCategories/Catalogue/Registry/Computation.lean) and its [consumer contract](https://github.com/dzackgarza/lean-categories/blob/a1cee9e98fb3c5a0365d1179655783e808c33f6d/LeanCategories/Catalogue/Registry/computation-derivations.md), not a second expression language or a table of downstream recipes.

T161/T163 establish computational closure from that same checked term: retain its ordered typed slots and public computational heads resolved to exact checked references, expand transparent helpers, and reject any remaining unregistered/private computational leaf before dispatch. A Lean declaration Name need not identify a unique API: method and functor references can share it. Require a unique authoritative tagged ComputationRef or an applicable upstream identity/comparison preserving the complete operation; otherwise express the call through the existing exact-reference typed slots. Identity comes from the typed publication, never by counting currently loaded matching Names; adding an alias cannot reinterpret an addressed call. Never choose by name, type, declaration order or installed provider. Slot-use validation alone is not this closure check. Keep law-bearing functor and cone definitions well typed; do not replace them with arbitrary raw functions. Erase proof/type computations only after whole-family checking. Generic evaluation follows finite prerequisite derivations, considers the available proved alternatives and reports an unsupported expression or ungrounded cycle as a computational gap without changing the mathematical operation. Adding a public composite upstream must work through this unchanged consumer.

Each native implementer imports its accepted category interface and an existing engine in that engine's natural language, then binds genuine primitive operations. The common binding owns codecs, invocation and resource lifetime. The initial skeleton is free-pointing on finite sets, forgetting a selected point, and products with actual maps; retain the existing Core(Sets) cardinal regression as an additional case. The formal owner reuses Mathlib's pointed/Option and finite-category constructions. No general arithmetic, module or lattice implementation precedes the core exit.

Build the direct checked API before the corresponding surface reader. Then execute the identical independent questions through that public session. The live notebook and typed Python client consume the same session; they do not introduce another interpreter. Preserve all existing higher-universe declarations and adequacy obligations; the first executable witness is their specified ordinary finite realization.

## Repository ownership and handoff

[owner-tasks.md](owner-tasks.md) maps every cas-dsl task requiring external work to actual receiving specs and task decompositions. For each prerequisite, the coordinator dispatches a separate implementer in the receiving repository with exact task IDs, approved planning revision, required result and acceptance. The cas-dsl implementer does its own kernel/integration work and consumes the published result. An issue link or an unimplemented child cannot satisfy a parent.

The release order is explicit: formal declarations; contract002 T001/T007 generic binding; leaves089 T001–T003 actual native candidates; contract002 T002/T003 real-provider conformance; T162 direct invocation and later public-session checks; contract release; leaf release against it; the exact compatible tuple pinned and verified by T172. Candidate interfaces may be co-developed inside this order. No task waits for another repository to publish a release that in turn waits for that same task. Later native repairs stay at sage-extensions. Notebook002 T008 publishes its actual worker/plugin library on T172's exact compiler tuple before CAS T173 compiles the adapter; notebook002 T001–T007 then qualifies the live CAS consumer before T055. The generic notebook001 T003/T008/T013 interface prerequisites remain independent of the CAS adapter.

The [downstream implementation notes](downstream-implementation.md) retain the source-backed native decisions, supported domains, maps and exact controls from the earlier plan. Their detail constrains the corresponding downstream task; it does not create another scheduling authority. [research.md](research.md), the category-local research and [HISTORY.md](../../HISTORY.md) retain the comparative evidence and predecessor failures.

## Verification and publication

Each [task](tasks.md) names its exact focused command and fixed input/outcome or full-domain proposition; [quickstart.md](quickstart.md) fixes the common core cases. T160/T161/T162 provide their native semantic checks before execution work; T163/T168 add the direct and public source forms. T171 does not postpone their availability.

At each task boundary, establish the named public behavior at its owner, not merely an internal helper result. The mathematical owner checks the general laws; leaves verify the actual admitted primitive domain; cas-dsl checks the genuine composed runtime and independent source expectations. Protocol peers test protocol behavior only. Run the smallest affected public case during development, then the complete required milestone acceptance once at its delivery boundary, retaining still-valid evidence.

T171 delivers the actual core edit/diagnostic/current-consumer loop, staged/outgoing hooks and current-core CI required by #16, consuming formal010 T013 and leaves000 T001/T002/T004. After the working T168/T011 baseline has been frozen and records the new API absent, formal010 T009 first publishes the diagonal source and its fixed projection/naturality laws; T013 checks that actual edit and refreshes a separate current consumer, preserving the frozen consumer for T169. The exact dependency is T168→T009→T013→T171; neither T010 nor T012 is a prerequisite for this focused refresh. Formal editing, diagnostics and dependent-consumer refresh retain the formal owner's E4/#248 budgets; separately, warm CAS cell feedback remains <2 s after explicit initialization on the refreshed current tuple. Full shared timing work remains with its concrete AI/QC, leaf000 T003 and contract001 T035 receiving tasks and is not a new core blocker. The broader formal T088/issue248 obligation retains its full original domain. Preserve the original 153 permanent and 134 positive extension assertions, protected negatives, RX-LIFT's full 22 bindings and budget, the 99-root workload, B0, spike and later parity requirements. The combined active spec/plan cap remains 400 lines; the kernel and mechanical-bridge caps remain 6000/2000. Source caps are not runtime or mathematical acceptance.

Use the shared research-plan workflow for authorized changes to this plan and its tasks. Apply the native cross-artifact analysis after tasks exist, resolve every ordering/ownership/coverage contradiction, and obtain independent review through a fresh Chat On Steroids one-shot on rack before publication. Future implementers receive fixed tasks and cannot rewrite their own acceptance. The vendored legacy workflow is not an alternative planning route.
