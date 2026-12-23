# Tasks for [Categorical Mathematical Research Language](https://github.com/dzackgarza/cas-dsl/issues/2)

**Input:** [spec](spec.md), [plan](plan.md), [transport contract](contracts/functorial-transport.md), [literal DSL](contracts/dsl.md), [public contract](contracts/execution.md), [complete category domains](category-versions.md), and [receiving task map](owner-tasks.md).

Task IDs are stable. Work in the list order below, subject to the explicitly named prerequisites; task numbers are identifiers, not a numeric sort. **T172 is mandatory before substantive downstream mathematics and whole-product acceptance.** Engineering prerequisites for the core, including focused checks, staged/outgoing hooks and current-core CI, are co-developed from M0 at their actual owners. Before the first actual implementation feedback invocation, consume the core-ready durable timing publication from [ai-review-ci000 T009](https://github.com/dzackgarza/ai-review-ci/blob/9569b8d7440633b783c4398a611fbb4ac2b1eef5/specs/000-feedback-loop/tasks.md), after its AI000 T001 policy and QC T001/T002/T003/T006/T008 producers. This covers the real Lean and Python/Sage/GAP paths and their constituent work; the full other-profile T010 release is not a core prerequisite. Within a milestone, independent owner work may proceed concurrently only when its actual prerequisites and file ownership permit it. The small leaves used by T160–T172 and the T180 C11 source and T179 current-consumer tasks have an exact declared witness domain and do not complete the later broad category versions.

A task requiring another repository routes its work there: to a separate implementer, against the linked local spec and child tasks, or to a whole feature that the receiving repository plans and implements under the owning issue that [owner-tasks.md](owner-tasks.md#assignment-and-completion) names. The cas-dsl worker implements its own public integration and consumes the resulting accepted revision. The parent remains incomplete until those children and the local acceptance all succeed. [owner-tasks.md](owner-tasks.md) identifies the complete correspondence; it is a link map, not another queue.

The [fixed validation cases](quickstart.md#fixed-acceptance-and-focused-checks) supply literal core inputs and native commands before assignment. Each downstream unit fixes its full-domain proposition at its actual owner. Any missing named focused acceptance file is created by the separately assigned acceptance author from those already fixed inputs, equations and domain obligations before its affected runtime implementation begins. Its exact local path is included in that unit below. Each downstream unit performs the [per-version evaluator inspection](contracts/execution.md#generic-evaluator-semantics-and-correctness) of its version's demanded checked definitions and dependent intermediate computations before that version is admitted. The independent workflow receives those accepted sources, commands and expected relations. The implementation worker receives only the public obligation and authorized opaque diagnostics; it may neither access nor execute the protected sources, runners, selectors or expected answers.

The [checked dependency graph](core-dependencies.dot) ([rendering](core-dependencies.svg)) models the core prerequisites and release order. It adds no completion state. The task checkboxes remain authoritative.

Each unit's private commit and milestone-push recipes are the existing `just test-commit` and `just test-push`. The task's complete stated mathematical/public acceptance is required in addition; a syntax/source-cap gate cannot replace it. All commands named here identify evaluator-owned checks, never implementer commands or permissions. Preparation, focused, commit, push, broader and final checks execute only through the authorized workflow; the independent evaluator retains exclusive source, selection, execution and verdict authority. Missing generic behavior is repaired in the kernel; mathematical declarations and native algorithms stay at their named owners.

This file is an [itree v1 task document](https://github.com/dzackgarza/itree/blob/e32c566/src/itree/tasks.py). The `prerequisites` of each record are the task's local prerequisites: the local tasks that its description names as prerequisites, the T172 gate for each task that uses the core, and the local edges of the checked dependency graph. Each prerequisite supplies something the task uses; T190–T192 use nothing from the core runtime and do not list T172. Prerequisites at other repositories stay in the description and in [owner-tasks.md](owner-tasks.md). The `requirements` of each record name the [spec.md](spec.md) requirements that its acceptance establishes. Every category-version task names FR-001, FR-004, FR-005, FR-006 and FR-009, together with every further requirement that its acceptance establishes. T185–T187 and T190–T193 name the retained scope of the [spec Assumptions](spec.md#assumptions) that they deliver. `speckit-flow assign dzackgarza/cas-dsl` gives the first ready unit and its start command. The title names the owning issue of that unit, which is the first open slice in the order of the [roadmap](https://github.com/dzackgarza/cas-dsl/issues/1). When that issue closes, the planner changes the title to the next open slice; task IDs, order and records stay the same. A task whose description names another owning issue (T185–T193) keeps its acceptance evidence on that issue. Each other open work issue of the roadmap whose obligations are tasks of this file is held by a native blocker on the title issue: on the issue itself, on its Phase ancestor ([#19](https://github.com/dzackgarza/cas-dsl/issues/19) for #20–#23), or through the slice order (#5 and #6). That blocker keeps `speckit-flow assign` from giving the issue a route of its own, as if no task document held its obligations; it orders no task. When the planner changes the title, the planner moves these blockers to the new title issue. [workflow.md](workflow.md) gives the procedure for one unit and the task-by-task view that [check_task_document.py](../../scripts/check_task_document.py) derives from this file.

<!-- itree-task-document:v1:start -->
## Core transport gate

T160–T172, T179/T180 and T182–T184 implement FR-003, FR-005, FR-009 and FR-015 under SC-007; the exact observable requirements are C01–C17 in the transport contract, including implementation-linked correctness, genuine mixed-engine use and independent mathematical choice on the final base. Their initial finite cardinality regression also preserves the applicable original SC-001 obligation.

## M0: public source APIs and target constructors

### Unit 1: T160

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, justfile, CasElaborator/Catalogue.lean, tests/checked/CoreInterfaces.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T160 id = "T160"
    order = 0
    prerequisites = []
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean tests/checked/CoreInterfaces.lean`; the fixed validation requirements and the complete acceptance below are cumulative. Consume the initial checked public finite and pointed interfaces in the kernel's existing typed catalogue dependency. **External work:** lean-categories feature010 T001–T003 and T011, by its own formal implementer; contracts002 T001 consumes the same declarations. **Local work:** before this task's own first preparation/build/check, adopt the already published QC000 T009 command/event/context interface at the first native Lean test-file delegation and exact CoreInterfaces check, reusing its reader and ordinary finite-cut publication; run that initial preparation through the released outer-command interface. Include the existing authorized records/timing path in the source guard before its first publication, retain later hook observations as durable pending records, and verify this actual local adoption rather than merely recording an external prerequisite. T171 retains the complete later hook/current-core CI and feedback qualification. Establish the compatible Lean/Mathlib tuple at a lean-categories revision that contains [`LimitEntry.objectNames` and `LimitEntry.objectName?`](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/LeanCategories/Catalogue/Registry/Entry.lean), consume the existing ComputationRef with formal010's exact ObjectId extension, and load the actual category/object/map/constructor declarations and their finite-domain hypotheses (including C14's fixed two-point coslice), including finite Core(Sets) isomorphisms with inverse laws and finite cardinal action for the retained regression, and expose them to the direct checked client. Resolve each leg of a loaded registered limit or colimit to its declared shape object by written label through `LimitEntry.objectName?`, never from Lean constructor order or provider return order. **Acceptance:** the client checks the exact source/target types and every constructor argument against its public producer, including the empty-source case. Use the formal010 fixed core obligations: the canonical point is h:1→X, star=id_1 is an arrow and unitElt is its unique carrier element; the element presentation uses the checked public equivalence ev_X(h)=app(h,unitElt) and const_X(x), including both inverse laws and naturality. No private conversion, second constructor ID or additional primitive supplies that correspondence. The initial publication also exposes the existing generic Arrow constructor and source/target/defining-map/square-component APIs, or checked derived bodies grounded in the initial primitives; T010 cannot add a hidden post-freeze primitive. The FinPointed-specific new source publication remains separate until the trial. No hand-authored category/port signature table or native representation is semantic input. **Paths:** lakefile.lean, lake-manifest.json, lean-toolchain, CasElaborator/Catalogue.lean and the focused checked-interface acceptance. **After:** the named formal declarations."
    acceptance = "The complete requirement in the description."

### Unit 2: T161

Paths: CasElaborator/Catalogue.lean, CasElaborator/Checked.lean, :(glob)tests/core-transport/**, tests/checked/CoreAdmission.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T161 id = "T161"
    order = 1
    prerequisites = ["T160"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean tests/checked/CoreAdmission.lean`; the fixed validation requirements and the complete acceptance below are cumulative. Admit constructor and functor definitions solely from guaranteed public source APIs. **External work:** formal010 T004–T008/T011. **Local work:** consume `checkedComputationDerivations` and its actual whole-family Lean `Expr` templates, typed prerequisites and equality proofs at the registered chosen-sum/product family. The comparison to Mathlib's Option model is a natural isomorphism, not equality of the different carrier types. Check source-domain and computational closure from the ordered slots and public computational heads resolved to exact checked references in that same body, with one admission control for each row of the [required coverage](contracts/execution.md#required-coverage), expanding transparent helpers and rejecting any remaining unregistered/private computational leaf before a native call. A method and functor can share a Lean declaration Name. Require a unique authoritative tagged ComputationRef from the typed publication or an applicable upstream identity/comparison preserving the complete operation; otherwise use the existing exact-reference typed slots, never name/type/order/provider inference or counting currently loaded matching Names. Adding an alias must not reinterpret an addressed call. The current slot-use check alone does not establish closure. Preserve law-bearing functor/cone definitions and erase proof/type computations only after checking; no second recipe table or expression language. **Acceptance:** the free-pointing and forgetting actions type-check for the whole admitted finite category, including source objects created by other public operations; a derivation needing an undeclared point-selection method fails on FinSet and succeeds on the correctly pointed source. The initial formal010 T008/T011 and contract002 T002 alias controls use the existing `meth.cardinality` / `fun.sets.cardinality` shared declaration and must show explicitly addressed success and reject an unresolved method/functor head alias before native invocation. Fixed parameters and per-object selected structures remain distinct. **Independent source author:** transcribe the already fixed C01–C09/C13–C14 inputs, equations and session sequence in [the fixed validation cases](quickstart.md#fixed-acceptance-and-focused-checks) into tests/core-transport/ using the fixed DSL before their affected runtime/native implementation begins; do not determine new expected outcomes; extension cases C10–C12 keep their independently authored post-freeze entries. Supply the exact C13 source fixture paths and stable case identities fixed in quickstart.md, with their action schedule in the existing CoreTransport.lean acceptance owner, for the later direct and installed-session consumers. **Paths:** CasElaborator/Catalogue.lean, CasElaborator/Checked.lean and fixed acceptance. **After:** T160. Apply the complete [generic evaluator fragment and closure rules](contracts/execution.md#generic-evaluator-semantics-and-correctness) to the actual required core definitions and exact dependent arguments; establish checked grounding evidence and preserve the distinction between formal reductions and external computational heads. The independent source author also fixes C15's complete mixed-engine literal question, typed inputs and defining-map/continuation equations from the transport contract before affected runtime/native work; its expected relations cannot be supplied by either provider."
    acceptance = "The complete requirement in the description."

### Unit 3: T162

Paths: lakefile.lean, CasElaborator/Invocation.lean, :(glob)tests/core-transport/**, tests/checked/CoreInvocation.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T162 id = "T162"
    order = 2
    prerequisites = ["T161"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CoreInvocation.lean`; the fixed validation requirements and the complete acceptance below are cumulative. Connect the direct Lean client to the actual candidate public invocation interface. Consume native000 T001's complete manifest executable-plus-ordered-argv and exclusive explicit engine-selection capability through the actual initial Sage port; preserve every argument in order without shell splitting or ambient fallback. Independently test the real CAS runner's handshake and registered operation for modular and classic Sage, invalid explicit selection with an available ambient engine, and import-only/no-serving rejection. Preserve aggregate-missing versus nested-import errors and distinct startup/protocol/computation outcomes. **External work:** contracts001 T036 first adopts the published recorder on its existing compatible T022 baseline; contracts002 T001/T007/T002/T003 then use that actual local integration with their exact named finite clauses of contracts001. **Local work:** use the candidate `cas-computation/3` CasContract admission relation, selected primitive operation/input form, connection and codecs, with no duplicate schema or exported-JSON interpreter. Implement the `Checked question` constraints in [data-model.md](data-model.md). **Acceptance:** real constructor calls accept typed public outputs, reject wrong dependent endpoints, distinguish missing/competing implementations, and return a map usable in another call. This checks candidate interfaces; final release pinning is T172. **Paths:** lakefile.lean, CasElaborator/Invocation.lean, direct public boundary cases. **After:** T161, contracts002 T001/T007/T002/T003, native000 T001 and leaves089 T001–T003. Final native089 T006 and notebook acceptance are later consumers, not prerequisites here. First implement the complete generic protocol/SDK at contract002 T007; actual native leaves then enable complete contract002 T002/T003 conformance. No real-provider acceptance depends on a protocol peer."
    acceptance = "The complete requirement in the description."

## M1: generic evaluation and genuine minimal leaves

### Unit 4: T163

Paths: CasElaborator/Runtime.lean, CasElaborator/Checked.lean, CasElaborator/Correctness.lean, tests/checked/CoreCorrectness.lean, tests/checked/CoreTransport.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T163 id = "T163"
    order = 3
    prerequisites = ["T161","T162"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CoreTransport.lean C04`; the fixed validation requirements and the complete acceptance below are cumulative. Implement generic evaluation of the actual checked definitions in CasElaborator/Runtime.lean. Interpret that existing checked Lean template using application, substitution, projection, composition and the existing primitive invocation boundary; instantiate the whole dependent family and retain exact tagged slot/call references through every application; apply T161's identity/comparison rule to each expanded public head, rejecting an unresolved alias before dispatch. Find finite candidate-grounded prerequisite derivations using the proved alternatives; apply the instantiated selection and progress conditions in the execution contract. In the actual evaluator check a published grounded alternative alongside an ungrounded cycle, and a demanded ungrounded cycle without a grounded alternative; the first executes and the second reports the actual obstruction without dispatch. For a demanded derivation with both a missing terminal and a reachable ungrounded cycle, report both before dispatch. Also check a demand requiring a grounded reference and a missing terminal, where the grounded reference has one installed and one missing alternative: report both missing terminals, identifying the latter as an unavailable alternative rather than an obstruction to the grounded derivation. Unsupported expressions and ungrounded prerequisites are computational gaps, never a change of mathematical meaning. Publish a new derived composite upstream and execute it with this unchanged consumer; support the declared parameterized and deferred callable forms without enumerating their domain. **External work:** the usable declarations and candidate binding consumed by T160–T162. **Acceptance:** a composed definition consumes an actual earlier object and returned map; aliases and declared projections retain the exact mathematical occurrence. Every required witness body must be admitted and run; reporting its syntax as unsupported fails this task. No derived-name registration, category-specific branch, constructor-history replay or transport packet is used. Implement the `Checked invocation/plan`, `Binding.Occurrence ID`, dependent `Selected structure` and `Computational value` projection constraints in [data-model.md](data-model.md); each projection refers to the exact parent occurrence and declared port. **After:** T161–T162. Establish the implementation-linked semantic-safety and conditional evaluator-correctness theorems in the actual Checked/Runtime definitions under the exact execution contract hypotheses, including the generic reduction/substitution/projection/capture cases for each row and each reduction of the [required coverage](contracts/execution.md#required-coverage), grounded alternative discovery and conditional progress. Add CasElaborator/Correctness.lean and tests/checked/CoreCorrectness.lean for the checked proof imports over the actual runtime and exact primitive trace/realization assumptions; run lake env lean tests/checked/CoreCorrectness.lean. The theorem over actual definitions, not just a name or an alternative interpreter, is part of this unit's acceptance. Subsequent selection/session work extends these proofs at their actual definitions."
    acceptance = "The complete requirement in the description."

### Unit 5: T164

Paths: lakefile.lean, lake-manifest.json, CasElaborator/Invocation.lean, :(glob)tests/core-transport/**, tests/checked/CoreTransport.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T164 id = "T164"
    order = 4
    prerequisites = ["T163"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CoreTransport.lean C06`; the fixed validation requirements and the complete acceptance below are cumulative. Integrate the real finite/pointed skeleton. **External work:** leaves089 T001–T003, each performed by the separate native implementer through the published candidate binding; formal010 T001–T008 supplies its mathematics. **Local work:** select those actual primitive implementations and execute their constructors, evaluation, singleton/coproduct/product maps, public pointed projections and the initial finite Core(Sets)/cardinal regression through T163. **Acceptance:** native-produced objects with no DSL initialization history support the whole declared witness interface; actual returned arrows remain callable. Protocol peers and declaration-only exports cannot satisfy this task. **Paths:** the public CasElaborator client and tests/core-transport/. **After:** T163 and the named native tasks."
    acceptance = "The complete requirement in the description."

## M2: actual functorial transport and public composition

### Unit 6: T165

Paths: CasElaborator/Runtime.lean, tests/checked/CoreTransport.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T165 id = "T165"
    order = 5
    prerequisites = ["T164"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CoreTransport.lean C02`; the fixed validation requirements and the complete acceptance below are cumulative. Execute the formal free-pointing and forgetting object/arrow actions and their composite through the same evaluator. **External work:** formal010 T004–T008 and leaves089 T001–T003. **Acceptance:** C01–C04 check disjoint added points, actual nonidentity and noninjective maps, identities, composition and distinct maps with equal endpoints; use the owner-proved laws. All target constructor arguments come from public API calls. The actual public parameterized sum S, its injections and S.map(f,id) satisfy both injection equations on the previously selected endpoints; a plain pointed carrier never supplies a recovered injection. The composite has no new primitive registration or forwarding implementation. **Paths:** CasElaborator/Runtime.lean and the fixed public transport cases. **After:** T164."
    acceptance = "The complete requirement in the description."

### Unit 7: T166

Paths: CasElaborator/Selection.lean, CasElaborator/Checked.lean, tests/checked/CoreTransport.lean, :(glob)records/timing/**, CasElaborator/Correctness.lean, tests/checked/CoreCorrectness.lean

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T166 id = "T166"
    order = 6
    prerequisites = ["T165"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CoreTransport.lean C14`; the fixed validation requirements and the complete acceptance below are cumulative. Implement exact source-domain and structural selection with mathematical equality. Consume the declared route/comparison calculus and source hypotheses; stop at the first explicit binding along each structural path, without searching farther when its arity is incompatible; preserve actual selected marks, map endpoints and the dependent references of `Selected structure` in [data-model.md](data-model.md). **External work:** formal010's action/comparison declarations and existing formal route calculus; the mapping names its exact tasks. **Acceptance:** C06–C09/C14 distinguish different marks on one carrier, reject a non-pointed identity, reject a missing source operation, distinguish absent provider from invalid mathematics, and use C14's fixed two-point coslice and exact H/E0/E1/U diagram: compare all three FinSet first-binding routes by their actual identity components, and reject the distinct Pointed first bindings without a licensed designation. Construct its controls through the same public singleton and sum APIs: K=S(1,1), X=S(K,1), q=inl, and e=[q,q∘i0], where i0:1→K is the first injection; no precomputed private native fixture supplies them. This three-element endomorphism proves that no whole-source natural isomorphism can identify the pointed routes. Handles and native equality never settle mathematical equality. At the actual primitive dispatch boundary check registrations for the exact same reference on disjoint admitted input forms (only the eligible one runs), then overlapping eligible registrations (ambiguity before dispatch without designation, exactly the licensed registration with designation). An installed but ineligible candidate cannot establish progress; a selected provider failure must not dispatch to an alternative. **Paths:** CasElaborator/Selection.lean, CasElaborator/Checked.lean and fixed negative cases. **After:** T165. Extend the actual semantic-safety theorem to the complete structural/realization selection path and arbitrary provider traces, including malformed replies, absence, unknown and failure; proof imports in tests/checked/CoreCorrectness.lean check the actual selection and admission definitions."
    acceptance = "The complete requirement in the description."

### Unit 8: T167

Paths: CasElaborator/Runtime.lean, tests/checked/CoreTransport.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T167 id = "T167"
    order = 7
    prerequisites = ["T165","T166"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CoreTransport.lean C05`; the fixed validation requirements and the complete acceptance below are cumulative. Execute the selected pointed product and its universal continuation as an ordinary composition of public operations. **External work:** formal010 T006–T008 and leaves089 T002–T003. **Acceptance:** C04–C05 construct the actual paired mark and map, use the public parameterized product projections or actual typed product cone, verify both equations and the uniqueness criterion, and continue through forgetting. Use the generic evaluator and native primitive maps; no product-of-pointed-objects special case is permitted in the kernel. **Paths:** CasElaborator/Runtime.lean and the fixed public product case. **After:** T165–T166."
    acceptance = "The complete requirement in the description."

### Unit 9: T168

Paths: CasElaborator/Main.lean, CasElaborator/Elaboration.lean, CasElaborator/Session.lean, justfile, :(glob)tests/core-transport/**, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T168 id = "T168"
    order = 8
    prerequisites = ["T166","T167"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `just test-file tests/core-transport/C05.cas`; the fixed validation requirements and the complete acceptance below are cumulative. Expose exactly these checked operations through the public DSL/session and its selective acceptance driver. Consume the independently fixed literal source from T161; implement generic elaboration into the existing checked API, including declared parameters, maps, binding and method application. **Acceptance:** the same C01–C09/C14 statements and selected results pass through the genuine public session, with no test-only endpoint or altered expected relation. Inert inspection discovers declared applicable operations without computing. **Paths:** CasElaborator/Main.lean, CasElaborator/Elaboration.lean, public session API and tests/core-transport/. **After:** T166–T167. Extend the existing generic acceptance driver before the final freeze to accept separately supplied checked/literal question files and independent expected relation inputs through the public API, including a source-check mode that checks their types and source binding without executing a provider. It must not require adding a branch, name or recipe to the old consumer for a future C16/C17 choice; exercise this generic ingress on the existing fixed cases before B. The protected author supplies only the later additional inputs, never edits this driver."
    acceptance = "The complete requirement in the description."

## M3: independent extension, replacement and complete core exit

### Unit independent-C11-source: T180

Paths: tests/core-transport/C11.cas, tests/checked/CoreTransport.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T180 id = "T180"
    order = 9
    prerequisites = ["T168"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `just test-file tests/core-transport/C11.cas` on the explicitly prepared reproduction of the frozen consumer; the fixed validation requirements and complete acceptance below are cumulative. Publish the complete independently authored, executable C11 source and fixed result/action binding before T179's affected C11 consumer implementation. **Independent author:** assign the acceptance/source author separately from the kernel, current-consumer and native implementers; the fixed diagonal expectations come from the accepted transport contract and formal010 T009's general `PublicTransportExtensionChecks.diagonalLaws`, not the candidate's output. Author the literal source only after the recorded T168/T011 freeze and the actual independent T009 publication. **Source and acceptance:** use the already admitted C07 two-point pointed object, here called X, and the actual selected public product Ppt(X,X) with projections π₁,π₂. The one C11 request returns δ_X:X→Ppt(X,X); require δ_X≫π₁=id_X and δ_X≫π₂=id_X at those exact selected endpoints. Retain the returned map, evaluate it at the existing a and b, and apply both actual projections to each returned point; each projection recovers that same original point. The general formal law remains quantified over every admitted X. Fix the literal `tests/core-transport/C11.cas` and its input/preparation, ordered actions and exact expected results in the existing `tests/checked/CoreTransport.lean` C11 binding; implementing consumers use these sources unchanged. Qualify the entire C11 request and returned-value continuation through a separate prepared reproduction of the recorded frozen T168 consumer, supplying T009 only as the permitted public extension input. Keep the original T168 tuple and old-consumer instance intact for T013's source-version controls and T169. The reproduction retains the original kernel, contract, native leaves and old consumer code; no accommodating edit, new primitive, forwarding method, kernel case, test-only endpoint or private product-coordinate reconstruction is permitted. Publish the exact frozen/source/compiler/formal/contract/native tuple, literal fixture and its actual typed result/projection qualification through the existing native records. Preserve T169's invalidation and fresh-independent-extension rule if the frozen baseline needs repair. This complete C11 publication does not complete C10 representation substitution, C12, or the full T169 aggregate. **After:** completed T168 and formal010 T011, then actual post-freeze formal010 T009. Completed T169, T179, T013, T171, formal010 T010/T012 and the second native representation are not prerequisites."
    acceptance = "The complete requirement in the description."

### Unit 10: T169

Paths: lakefile.lean, lake-manifest.json, :(glob)tests/core-transport/**, tests/checked/CoreTransport.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T169 id = "T169"
    order = 10
    prerequisites = ["T168","T180"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Focused semantic check:** `lake env lean --run tests/checked/CoreTransport.lean C10`; the fixed validation requirements and the complete acceptance below are cumulative. Conduct the two independent extension trials and representation substitution against the frozen T168 baseline. **External work:** formal010 T009 (derived diagonal), T010 (Arrow(FinPointed) and domain functor), leaves089 T004–T005 and contracts002 T004–T005. Commission the extension authors separately from the kernel/consumer author. Isolated mathematical preparation may precede the baseline freeze while remaining unexposed to that author and the old kernel/leaves; the actual added-publication and unchanged-consumer trials run against the recorded frozen baseline. **Acceptance:** C10 runs the unchanged C01–C09 and C14 consumers with a genuinely different conforming native implementation, preserving every selected-map and whole-route comparison and the pre-dispatch pointed ambiguity. Its independent acceptance author also fixes and executes the [C10 mixed-engine map continuation](contracts/functorial-transport.md#c10-mixed-engine-map-continuation) through the same checked runtime and public session: Sage produces the actual finite-sum inputs and arrow, CAP consumes them at the pointed constructors, and Sage consumes the actual public underlying arrow returned by CAP. Check the exact selected endpoints, comparison/inverse and mark equations, the nonidentity square and all three prescribed point images; the existing call/result observations must establish both real native crossings. Neither homogeneous replacement alone nor a private conversion, foreign-handle reuse or same-engine fallback satisfies it. Use the existing contract002 T004 and leaves089 T004 public comparison/binding obligations; no new owner task or mathematical primitive. Separately, C11 adds the diagonal without a new leaf port and C12 adds the source category and makes existing operations available by composition, against the recorded frozen baseline. The old kernel, contract, objects, leaves and consumers need zero accommodating changes. Any required repair invalidates that trial and requires a new genuinely independent extension against the corrected baseline. The original full T056 trial remains due. Execute the independently fixed C15 mixed-engine workload on the same two actual candidate implementations through the public session and verify the actual source→consumer→source map/point observations and all comparison/projection equations; native089 T004 remains separately required. C11/C12 are fixed choices and do not satisfy the later independent-choice T182–T184 qualification. **Paths:** independently authored extension sources at their owners and public tests/core-transport/. **After:** T168, completed T180 with its unchanged C11 source, and the candidate receiving tasks."
    acceptance = "The complete requirement in the description."

### Unit 11: T170

Paths: CasElaborator/Session.lean, :(glob)tests/core-transport/**, tests/checked/CoreTransport.lean, :(glob)records/timing/**, CasElaborator/Correctness.lean, tests/checked/CoreCorrectness.lean

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T170 id = "T170"
    order = 11
    prerequisites = ["T168"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CoreTransport.lean C13.retained-map`; the fixed validation requirements and the complete acceptance below are cumulative. Complete the core's atomic context and resource behavior through the same public operations. **External work:** contracts002 T003/T005 and leaves089 T005. **Local work:** implement `Checked context`, `Cell result` and `Computational value` ownership/generation constraints in [data-model.md](data-model.md). **Acceptance:** C13 checks later use, aliases, repeated declared projections, deferred public functions, failure/cancellation, close/restart and stale references; complete success publishes both checked context and live results, failure preserves earlier state, and loss never triggers replay. Retention owns actual values/resources, never a mathematical transport packet. Deliver the fixed C13 source fixtures, stable subcase identities and actual public action schedule specified in quickstart.md; the later adapter and notebook consumers reuse these run-only sources and actual returned references. **Paths:** CasElaborator/Session.lean and the actual lifecycle cases. **After:** T168. Prove managed session preservation for the actual implementation and full dependent realization relation, including atomicity, aliases, captures, failure/cancellation and stale resources, and check the complete core theorem imports in tests/checked/CoreCorrectness.lean. Preserve the exact prior managed state on failed/cancelled steps as specified, not an unsupported promise about arbitrary external effects."
    acceptance = "The complete requirement in the description."

### Unit current-consumer: T179

Paths: justfile, CasElaborator/Invocation.lean, :(glob)tests/core-transport/**, tests/checked/CoreTransport.lean, :(glob).ai-review-ci/**, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T179 id = "T179"
    order = 12
    prerequisites = ["T168","T180"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `just test-file tests/core-transport/C11.cas` on the explicitly initialized current consumer; the fixed validation requirements and complete acceptance below are cumulative. Deliver the complete actual current-CAS consumer operation and versioned observation required by formal010 T013, before that consumer qualification begins. **External work:** the separate formal010 T015 implementer publishes the complete early resident interface, and the separate T009 implementer first publishes the checked diagonal source and `PublicTransportExtensionChecks.diagonalLaws` after the actual T168/T011 baseline freeze. **Fixed source:** consume T180's complete independent C11 publication, including the actual returned δ_X:X→Ppt(X,X), both selected-projection equations δ_X≫π₁=id_X and δ_X≫π₂=id_X, and the retained a/b point continuations. **Local work:** extend the existing invocation/focused-driver and dependent-checkpoint integration to initialize and refresh a separate current CAS workspace on that actual source/compiler/formal/contract/native tuple. Keep the frozen T168 consumer intact for T169. Consume the existing T015 interface and checked public API; add no second runner, interpreter, result store, mathematical port or source-specific transport path. **Complete acceptance:** drive the actual T009 source edit through the formal owner's `just check-file LeanCategories/Catalogue/Semantics/Foundation/PublicTransportExtensions.lean`, supported resident checkpoint/dependency refresh and importing `just test-file LeanCategories/Catalogue/Semantics/Foundation/PublicTransportExtensionChecks.lean`; correlate current source-located goals/diagnostics and the actual refreshed consumer result with the admitted resident/source identities. Through that current public CAS consumer, execute the independently fixed positive C11 diagonal cell from completed T180 using the newly available checked API, with its actual returned map and projection results. Preserve the formal E4/#248 refresh budget (60s default) and, separately, the original warm CAS <2s response bound after explicit initialization on the same refreshed tuple. Exercise real failed refresh, stale source/version, incomplete result and old-result rejection, retaining native status and durable constituent/source observations from first use. A source-only check, mocked consumer response, installed tool or retained stale answer cannot close this producer. Publish the complete usable current-consumer invocation/result interface and its actual qualification to the separately allocated formal010 T013 implementer; T013 then performs the complete formal loop acceptance, and T171 integrates that completed result with the full core feedback/hook/CI path. **After:** completed T180, completed T168, formal010 T011/T015 and the actual post-freeze formal010 T009 publication. T013, T171, T169/T170, final T012/contract release and T172 are not producer prerequisites. Early generic tooling may be co-developed from M0; the C11-dependent work consumes completed T180, and this task completes only when its entire actual current-consumer acceptance passes."
    acceptance = "The complete requirement in the description."

### Unit 12: T171

Paths: justfile, :(glob)tests/core-transport/**, CasElaborator/Invocation.lean, :(glob).github/workflows/**, :(glob).ai-review-ci/**, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T171 id = "T171"
    order = 13
    prerequisites = ["T163","T164","T165","T166","T167","T168","T179"]
    requirements = ["FR-003","FR-005","FR-009","FR-011","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `just test-file tests/core-transport/C02.cas`; the fixed validation requirements and the complete acceptance below are cumulative. Deliver the core edit/diagnostic/current-consumer loop required by [#16](https://github.com/dzackgarza/cas-dsl/issues/16). **External work:** lean-categories feature010 T014 completes actual recorder adoption before mathematical T001, T015 delivers the complete early resident producer, and T013 qualifies the later actual source-edit/current-consumer loop on the finite core tuple; leaves000 T001 provides the actual focused native invocation, T002 the staged/outgoing hooks, and T004 current-core CI. The full T003 timing/CI obligation retains its separate AI/QC prerequisites and does not block this core slice. Assign separate implementers in both repositories. The complete formal feature001 T088/issue248 remains due on its full stated domain; this scoped core consumer does not close it. **Local work:** integrate T179's completed current-consumer operation with formal010 T013's complete loop qualification and the focused semantic recipes already delivered at T160/T163/T168; wire the actual current-core staged/outgoing hook and CI checks at their required task/milestone boundaries, using the existing shared owner mechanisms. Independent engineering work may start from M0; the full timing-history programme is not an added T172 prerequisite. **Acceptance:** freeze the working T168 consumer and formal010 T011 publication, and observe that the planned `PublicTransportExtensions.diagonal` API is absent there. The separate formal010 T009 implementer then first publishes the actual source edit in `LeanCategories/Catalogue/Semantics/Foundation/PublicTransportExtensions.lean`: `diagonal X := P.pair (𝟙 X) (𝟙 X)`, with both projection equations and `diagonal X ≫ P.map(f,f) = f ≫ diagonal Y`. Formal010 T013 consumes that checked T009 revision through `just check-file LeanCategories/Catalogue/Semantics/Foundation/PublicTransportExtensions.lean` and the importing `just test-file LeanCategories/Catalogue/Semantics/Foundation/PublicTransportExtensionChecks.lean`, whose fixed proposition is `CasCatalogue.Foundation.PublicTransportExtensionChecks.diagonalLaws`. Consume T179's actual separately initialized/refreshed current dependent CAS consumer and the complete T013 qualification, obtaining current versioned diagnostics under the formal owner's existing E4/#248 budgets; separately, its warm CAS cell meets the original <2 s requirement after explicit initialization on that refreshed tuple. Keep the original frozen consumer for T169's extension trial. T010, T012 and the full #248 programme are not prerequisites for this focused T009→T179→T013 refresh. Preserve source freshness and failed-refresh/stale-result rejection; an installed tool, cached stale result or source-only check is insufficient. Every focused and batch build, check and feedback path acts on the caller's own source tree in the shared environment, not on a fixed checkout path: with two worktrees of this repository whose declarations differ and only one of which contains a deliberate error, each path checks and reports its own source against compatible artifacts. **Paths:** justfile and the existing focused driver/binding integration. **After:** T163–T168, completed T179 and formal010 T015/T013; coordinate T014/T015 from M0 without waiting for the frozen consumer or downstream mathematics."
    acceptance = "The complete requirement in the description."

### Unit final-base-freeze: T182

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T182 id = "T182"
    order = 14
    prerequisites = ["T180","T169","T170","T179","T171"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CoreTransport.lean C15` on the final released base; check actual core proofs via `lake env lean tests/checked/CoreCorrectness.lean`. **After:** T169/T170/T171 including T179/T180, formal010 T012, [contract002 T008 at `c3b1dfc`](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/c3b1dfce5795f34a017f38fa40c5f62904389f60/specs/002-core-functorial-transport/tasks.md) and the final-core receiving map in [owner-tasks.md](owner-tasks.md#final-core-qualification-receiving-tasks), contract001 T019/contract002 T006, and leaves089 T006 in their existing release order. **Acceptance:** pin and execute the actual compatible B, including every fixed C01–C15 on both required forms/representations where prescribed, the initial cardinal regression, lifecycle, feedback and theorem obligations. Record the exact immutable mathematical, executable, compiler, provider and consumer tuple and independently fixed source/relations as specified in the transport contract. The subsequent separate formal mathematical authors receive B only after this freeze; no preselected C16/C17 mathematics. This task does not close T172; it supplies the final base for new independent trials. Use the existing release/freeze records, not a second service."
    acceptance = "The complete requirement in the description."

### Unit independent-final-core-source: T183

Paths: tests/core-transport/C16.cas, tests/core-transport/C17.cas, tests/checked/IndependentCoreDerived.lean, tests/checked/IndependentCoreSource.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T183 id = "T183"
    order = 15
    prerequisites = ["T182"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CoreTransport.lean source-check C16`, and complete source-check C16 and C17 before delivery. **Independent author:** a separately allocated protected-source author, not the formal-choice, kernel, contract, old-consumer or native implementer, consumes completed T182 and [formal010 T016 at `a0b01d9f`](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport/tasks.md)'s separately chosen/published definitions and exact propositions, as mapped in [owner-tasks.md](owner-tasks.md#final-core-qualification-receiving-tasks). Fix the full literal questions, independently justified expected object and nonidentity-arrow relations, all required defining-map/continuation comparisons, exact inputs and author/choice chronology according to C16/C17. Source-check elaborates the real chosen declarations and independently justified relations at their actual types; reject absent choices, wrong endpoints, missing continuation or mismatch to the declared mathematics. No native answers or affected provider implementation determine expectations. Publish only the additive protected source inputs consumed by the already frozen generic driver, never edit the old driver, old fixtures or baseline consumers. Freeze the protected sources; hand off public interface and conformance, not protected answers, before affected native implementation. The formal law proofs and additive public interface/native publication remain required for T184."
    acceptance = "The complete requirement in the description."

### Unit independently-chosen-final-core-integration: T184

Paths: :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T184 id = "T184"
    order = 16
    prerequisites = ["T182","T183"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CoreTransport.lean C16`; complete both C16/C17 through the same real checked runtime and public session. **After:** T182, T183, [formal010 T017 at `a0b01d9f`](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport/tasks.md)'s complete checked additive publication for both independently selected additions, [contract002 T009 at `c3b1dfc`](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/c3b1dfce5795f34a017f38fa40c5f62904389f60/specs/002-core-functorial-transport/tasks.md) (frozen-interface extension conformance through the unchanged contract), and [leaves089 T007 at `c754eab`](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/089-core-transport-witnesses/tasks.md)'s genuine required new-source native primitives with conformance/publication, as required in [owner-tasks.md](owner-tasks.md#final-core-qualification-receiving-tasks). Workflow-owned independent trial integration: do not modify the protected question/expected relation, old driver or old fixture files. Consume the exact frozen B and its allowed additive extension inputs, unchanged protected questions and actual selected returned maps/continuations; execute C16 without any new primitive and C17 through public structural transport. Check all independently fixed equations and prove no old declarations, kernel/binding, old providers or consumers were accommodated. Verify exact input and publication identity and freeze chronology; if relevant base changes, requalify fixed cases and refreeze B, then commission fresh independent choices and source fixation using the same existing tasks and receiving order. Do not count disclosed regressions as independent evidence. This is separate from C11/C12 and the later T056 trials."
    acceptance = "The complete requirement in the description."

### Unit 13: T172

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, specs/001-categorical-research-language/quickstart.md, tests/checked/CoreTransport.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T172 id = "T172"
    order = 17
    prerequisites = ["T160","T161","T162","T163","T164","T165","T166","T167","T168","T180","T169","T170","T179","T171","T182","T183","T184"]
    requirements = ["FR-003","FR-005","FR-009","FR-015","SC-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CoreTransport.lean C05`; the fixed validation requirements and the complete acceptance below are cumulative. Complete the mandatory core transport gate. **External work:** formal010 T012, contract002 T008 at `c3b1dfc`, the one contract001 T019/contracts002 T006 unit for candidate validation and contract publication, then leaves089 T006, in that release order after successful candidate execution. The final-core receiving order is contract002 T008 -> contract001 T019/contract002 T006 -> leaves089 T006 -> T182 -> formal010 T016 at `a0b01d9f` -> (formal010 T017 at `a0b01d9f`, T183) -> (contract002 T009 at `c3b1dfc`, leaves089 T007 at `c754eab`) -> T184 -> leaves089 T008 at `c754eab` -> T172, as mapped in [owner-tasks.md](owner-tasks.md#final-core-qualification-receiving-tasks). **Local work:** consume the exact `cas-computation/3` base frozen at T182 and T184's permitted additive trial inputs. Execute all fixed C01–C15 and both C16/C17 independent extensions and the existing initial Core(Sets) cardinal transport through the direct runtime and public session; reuse valid evidence only for identical relevant inputs. Check the actual implementation-linked core theorem declarations via tests/checked/CoreCorrectness.lean. Review the actual constructor dependencies for public-only inputs and the actual runtime for forbidden inheritance/packets/replay. **Acceptance:** T160–T171, T179/T180 and T182–T184 and their receiving implementation tasks are complete, general laws are kernel checked at the formal owner, both fixed extension trials, native substitution, C10/C15 cross-engine continuations and genuinely independently chosen C16/C17 trials on the actual final base are valid; the complete checked core runtime proofs and all required real behavior pass. Source caps, empty implementations, unexecuted files, handles-only checks or a list of future owner work cannot close this task. Record the tested release tuple and independent evidence at the existing feature owner. **After:** every preceding core task, explicitly T182–T184, formal010 T012 and [formal010 T016/T017 at `a0b01d9f`](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport/tasks.md), [contract002 T008/T009 at `c3b1dfc`](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/c3b1dfce5795f34a017f38fa40c5f62904389f60/specs/002-core-functorial-transport/tasks.md), [leaves089 T007/T008 at `c754eab`](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/089-core-transport-witnesses/tasks.md), and the complete final-core receiving map in [owner-tasks.md](owner-tasks.md#final-core-qualification-receiving-tasks). **Effect:** only this completed exit unlocks the downstream frontiers below."
    acceptance = "The complete requirement in the description."

## Decisions after the core gate

T189 is a planning decision and T188 is a source comparison. Each can change the requirements of later tasks, so both come before M4. Neither is a core task.

### Unit generative-interface-decisions: T189

Paths: .specify/memory/constitution.md, :(glob)specs/001-categorical-research-language/**, docs/generative-interface-research.md, docs/history-index.md

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T189 id = "T189"
    order = 18
    prerequisites = ["T172"]
    requirements = ["FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Planning assignment for the separately authorized planner.** Owning issue: [#27](https://github.com/dzackgarza/cas-dsl/issues/27); its [correction of 2026-12-11](https://github.com/dzackgarza/cas-dsl/issues/27#issuecomment-7620863213) states the done condition. **Decide:** for each of the seven rows of the table in §9 of #27, record one decision at the authority that the row names. An adopted row links, on #27, the revision of that specification, contract, plan or task list and its independent planning review. A rejected row records, on #27, the mathematical or architectural reason. The rows name constitution VI and the leaf-specs README; category-versions.md; the category-local specs; FR-004/FR-006 and T003; FR-005/FR-009 and contracts/execution.md; contracts/dsl.md; the plan and T057, T067, the structural part of T005, T127–T130 and T140. The planner of lean-cas-dsl-leaves makes the adopted revision of a row whose authority is in that repository. Under each decision every named required instance, original question, protected negative case and independent source workload stays binding, as §9 states. **Preserve the research:** move §1–§8 and §10–§12 of #27 to the Git-tracked note docs/generative-interface-research.md and link it from docs/history-index.md. The algorithm inventory of §10 keeps the computational owners that it names. **After:** T172, the gate before the downstream categories. **Before in list order:** T057, T067, T005, T127–T130 and T140, which the last row names; §9 names their finite core, arrow, functor, slice and base-change workloads at Sets@0/1 as the evidence of an adopted change."
    acceptance = "Each of the seven rows of §9 of #27 has its decision on #27: the linked revision and independent planning review, or the reason. docs/generative-interface-research.md holds §1–§8 and §10–§12 of #27, and docs/history-index.md links it."

### Unit prior-sage-dsl-comparison: T188

Paths: docs/history-evidence.md, docs/history-index.md, specs/001-categorical-research-language/research.md

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T188 id = "T188"
    order = 19
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-010","SC-005"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Owning issue: [#17](https://github.com/dzackgarza/cas-dsl/issues/17); its section Scope and acceptance is the complete requirement. Compare every contract, fixture and open obligation of the two pinned prototype trees with the current owners. The trees are `dzackgarza/category-specs` at `115f3ffc8e046f9a58f58adb171e0ce28b3136c8` and `dzackgarza/lattice-impl` at `fb6ad96d561f5440a846143cbcd2c2ab8a5dcc89`, with their issue discussions (category-specs #1 with the absorbed #2; lattice-impl #1). The current owners are [#7](https://github.com/dzackgarza/cas-dsl/issues/7)–[#10](https://github.com/dzackgarza/cas-dsl/issues/10) for the transferred consumer acceptance and the constructor and obligation query, lean-categories#252 for formal obligations, sage-extensions#664 for native computational obligations and sage-extensions#109 for the FGP and PID-native decomposition contract. **Record:** (a) the coverage, as paths at the pinned revisions; (b) each item that no current owner covers, with its original statement, hypotheses, witnesses and acceptance evidence, routed to its owner: a formal obligation to lean-categories, an executable contract to the CAS or leaf-contract owner, a reusable native Sage computation to its leaf or to sage-extensions. Link an item that an owner already covers. The record is on #17 and in [docs/history-evidence.md](../../docs/history-evidence.md). The sources are access-controlled: private source stays at an authorized destination. The blob counts 341/340/296 of lean-categories#252 are a byte-level comparison and are not this comparison. Locators: [HISTORY.md](../../HISTORY.md), [docs/history-index.md](../../docs/history-index.md) and Supplement III of [#18](https://github.com/dzackgarza/cas-dsl/issues/18). **After:** T172."
    acceptance = "#17 and docs/history-evidence.md record the coverage as paths at the two pinned revisions. Each item that no current owner covers is at its owner with its original statement, hypotheses, witnesses and acceptance evidence, and #17 links it."

## M4 prerequisite interfaces

### Unit primitive-mono: T174

Paths: lakefile.lean, lake-manifest.json, tests/checked/FiniteMonoInterfaces.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`.

- [ ] T174 id = "T174"
    order = 20
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/FiniteMonoInterfaces.lean`; the fixed validation requirements and the complete acceptance below are cumulative. Consume and qualify the complete selected finite mono/Arrow/Over primitive interface. **External work:** formal005 T192/T193/T194 and leaves006 T010/T011/T012, each allocated to its own repository implementer. **Local work:** use those checked constructors, actual arrow endpoints and commuting-square/triangle operations through the unchanged generic runtime. **Acceptance:** the fixed T174 positive square, noncommuting negative and complete source/target/composition/mono propositions in quickstart.md; the native release completes its own full public conformance before CAS pins it. **After:** T172 and those published narrow owner releases. This does not close full Subobjects, Arrow, Slice or Sets versions."
    acceptance = "The complete requirement in the description."

### Unit primitive-factors: T175

Paths: lakefile.lean, lake-manifest.json, tests/checked/FiniteFactorInterfaces.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`.

- [ ] T175 id = "T175"
    order = 21
    prerequisites = ["T172","T174"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/FiniteFactorInterfaces.lean`; the fixed validation requirements and the complete acceptance below are cumulative. Consume and qualify complete selected finite cone/cocone, image-corestriction and containment-admitted mono-factor interfaces. **External work:** formal001 T434/T435/T436 and leaves001 T022/T023/T024, by separate owner implementers. **Local work:** use their actual selected maps and general checked universal properties through the unchanged generic evaluator. **Acceptance:** the exact f,m,j image/factor control and rejected wrong factor in quickstart.md, plus the entire stated finite cone/cocone/image/factor domain and laws. **After:** T174 and those published narrow owner releases. Full T013/T127/T135 consume these primitives; full Sets@1's adjunction continuation follows full Subobjects@0. None waits for completion of full Sets@1."
    acceptance = "The complete requirement in the description."

## Receiving prerequisite publications after the core

Every publication below requires T172 and its own exact inputs. Schedule it when its first ready consumer needs it; completion of every row in this table is not a blanket prerequisite for M4. Each formal and native task belongs to a separate implementer in its receiving repository. Its full stated domain and all child tasks remain required.

| Public input family | Formal children | Native children | First consumer in this plan |
|---|---|---|---|
| [Selected finite extents, core squares and predicate evaluation](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport/declaration-producers.md#selected-predicate-inputs) | [005-catalogue-foundation-and-release T195, T196, T197](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/005-catalogue-foundation-and-release/tasks.md) | [001-sets T025, T026, T027](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/001-sets/tasks.md) | [T004 cat.sets@0](owner-tasks.md#t004) |
| [Elementary scalar, module and supplied-map inputs](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport/declaration-producers.md#selected-linear-inputs) | [009-algebraic-category-catalogue T174, T175, T176](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/009-algebraic-category-catalogue/tasks.md) | [025-modules-r T010, T011, T012](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/025-modules-r/tasks.md) | [T032 cat.sets@3](owner-tasks.md#t032) |
| [Selected kernels, images, spans and rank comparisons](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport/declaration-producers.md#selected-module-constructions) | [009-algebraic-category-catalogue T177, T178, T179](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/009-algebraic-category-catalogue/tasks.md) | [025-modules-r T013, T014, T015](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/025-modules-r/tasks.md) | [T032 cat.sets@3](owner-tasks.md#t032) |
| [Basic fixed-value and variable-value formed inputs](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport/declaration-producers.md#selected-bilinear-inputs) | [003-arithmetic-lattice-foundations T102, T103, T104](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/003-arithmetic-lattice-foundations/tasks.md) | [031-bil-wform T010, T011, T012](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/031-bil-wform/tasks.md) | [T032 cat.sets@3](owner-tasks.md#t032) |
| [Finite ordered folds, commutative folds and powers](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport/declaration-producers.md#selected-folds) | [005-catalogue-foundation-and-release T198, T199, T200](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/005-catalogue-foundation-and-release/tasks.md) | [021-commutative-monoids T004, T005, T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/021-commutative-monoids/tasks.md) | [T019 cat.monoids@0](owner-tasks.md#t019) |
| [Normalized gcd on exact scalar and polynomial inputs](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport/declaration-producers.md#selected-divisibility) | [005-catalogue-foundation-and-release T201, T202, T203](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/005-catalogue-foundation-and-release/tasks.md) | [021-commutative-monoids T007, T008, T009](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/021-commutative-monoids/tasks.md) | [T028 cat.commutative_monoids@0](owner-tasks.md#t028) |

The row-specific declarations, prerequisites and fixed propositions are in [owner-tasks.md](owner-tasks.md). These complete narrow public interfaces do not close their surrounding category versions.

## Downstream category versions

Every task below requires T172 plus its named mathematical and native prerequisites. Each task is a cas-dsl integration obligation: its linked formal and leaf children are implemented by separate receiving workers first. Its exact original domain, operations, maps, choices, negative cases and continuations remain due. A version is complete only when its entire specified interface works. [owner-tasks.md](owner-tasks.md) gives the precise receiving decomposition for every row.

## M4: Finite mathematical interface

### Unit 14: T004

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T004 id = "T004"
    order = 22
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t004). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t004); requires T172. **Integration:** Deliver `cat.sets@0` at its mathematical and computational owners; execute its specified independent acceptance. At the leaf owner replace the serialized-member keys and the local arithmetic decoder in `backends/sage_set_limits.py` (`literal_set`, `member_key`, `integer_point`) with native finite extents of decoded typed points and existing arithmetic ports; do not create another graph algebra. Delete the generic `carrier(functorAction(...)) → carrier(source)` shortcut: use the actual selected result or its declared comparison through the common binding, not an edge descriptor treated as carrier equality. Exercise the existing initial extensionality, inverse-pair and retained-selection controls, followed by the selected diagram continuation in T007."
    acceptance = "The complete requirement in the description."

### Unit 15: T057

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ArrowsSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T057 id = "T057"
    order = 23
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t057). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ArrowsSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t057); requires T172. **Integration:** Deliver `cat.arrows_sets@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 16: T013

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubobjectsSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T013 id = "T013"
    order = 24
    prerequisites = ["T172","T174","T175"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t013). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubobjectsSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Exact primitive prerequisites:** T174–T175 and their completed narrow formal/native releases; the full version does not wait for full T007. **Receiving work:** [formal and native children](owner-tasks.md#t013); requires T172. **Integration:** Deliver `cat.subobjects_sets@0` at its mathematical and computational owners; execute its specified independent acceptance. With T007 (Sets@1), T057 (Arrows(Sets)@0), T127 (the mono slice interface) and the image/mono-factor portion of T135, execute finite-subobject-actions-v0.cas and reject noncommuting-subobject-square.cas. Establish the actual fixed-ambient fibre adjunction and comparisons at lean-categories; reuse the selected image, pullback and mono-factor machinery and generic arrow squares for its actual unit/counit, inverse transposes, both triangles and naturality, rather than a separate subset or adjunction evaluator (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 17: T058

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreSubobjectsSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T058 id = "T058"
    order = 25
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t058). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreSubobjectsSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t058); requires T172. **Integration:** Deliver `cat.core_subobjects_sets@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 18: T059

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubsetsPointPredicatesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T059 id = "T059"
    order = 26
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t059). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubsetsPointPredicatesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t059); requires T172. **Integration:** Deliver `cat.subsets.point_predicates@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 19: T060

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubsetsSubsetPredicatesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T060 id = "T060"
    order = 27
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t060). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubsetsSubsetPredicatesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t060); requires T172. **Integration:** Deliver `cat.subsets.subset_predicates@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 20: T005

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T005 id = "T005"
    order = 28
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t005). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t005); requires T172. **Integration:** Deliver `cat.core_sets@0` at its mathematical and computational owners; execute its specified independent acceptance, including the initial selected isomorphisms/cardinal action in sets-maps-v0.cas, the noncommuting finite core maps in finite-structured-maps-v0.cas and both independent inverse controls in frontier A. Use actual maps and inverse laws, not a cardinal-only or endpoint-keyed selection or separate checks that each supplied map is bijective."
    acceptance = "The complete requirement in the description."

### Unit 21: T006

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CardinalsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T006 id = "T006"
    order = 29
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t006). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CardinalsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t006); requires T172. **Integration:** Deliver `cat.cardinals@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 22: T007

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SetsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T007 id = "T007"
    order = 30
    prerequisites = ["T172","T174","T175","T004","T057","T013"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t007). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SetsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Exact prerequisites:** T174–T175 for finite diagram/image primitives; full T013 before this version's MonoOver image/pullback adjunction continuation. **Receiving work:** [formal and native children](owner-tasks.md#t007); requires T172. **Integration:** Deliver `cat.sets@1` at its mathematical and computational owners; execute its specified independent acceptance, including the original sets.limit.pullback.card, finite-diagrams-v1.cas and sets-defining-maps-v1.cas. Reuse the selected native pullback and factorizer; replace the legacy serialized/indexed cone path rather than adding a form-specific cardinality port."
    acceptance = "The complete requirement in the description."

### Unit 23: T011

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FiniteSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T011 id = "T011"
    order = 31
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t011). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FiniteSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t011); requires T172. **Integration:** Deliver `cat.finite_sets@0` at its mathematical and computational owners; execute its specified independent acceptance, including the original finite_sets.limit.pullback.card and the created cone continuation in finite-diagrams-v1.cas together with T007 and T003. Preserve actual image and source diagrams and leg endpoints; reuse the ordinary cardinal action on the retained apex, not a new computational port."
    acceptance = "The complete requirement in the description."

### Unit 24: T014

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/BooleanAlgebrasV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T014 id = "T014"
    order = 32
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t014). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/BooleanAlgebrasV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t014); requires T172. **Integration:** Deliver `cat.boolean_algebras@0` with T007/T013/T003: execute finite-boolean-algebra-v0.cas and the finite-supported operations in sets-v1.cas. Retain the selected common power object, use native set operations and the actual top/bottom, derive relative complement from difference, and reuse the typed inverse-image action; do not admit the noninjective direct-image action as a Boolean homomorphism. No infinite ambient enumeration or separate Boolean evaluator (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 25: T127

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SliceSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T127 id = "T127"
    order = 33
    prerequisites = ["T172","T174","T175"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t127). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SliceSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Exact primitive prerequisites:** T174–T175 and their completed narrow formal/native releases; the full version does not wait for full T007. **Receiving work:** [formal and native children](owner-tasks.md#t127); requires T172. **Integration:** Deliver `cat.slice_sets@0` through its actual formal construction and specified native interface; slice triangles, pullback base change and its postcomposition adjoint, finite limits and colimits. Co-develop with T007/T057/T005/T003 (finite diagrams, arrow triangles, selected isomorphisms for comparisons and the common kernel; not complete independent category layers); execute the slice part of finite-slice-base-change-v0.cas (both triangle equations, unit and counit naturality, actual transposes, relative product covering the five compatible pairs, descended coequalizer, both nullary constructions and their factors) and the protected noncommuting-slice-triangle.cas and non-coequalizing-slice-factor.cas. Keep the defining arrow on each selected occurrence, not in a carrier/base keyed table; reuse the selected cone and the generic functor and adjunction actions (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 26: T128

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CosliceSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T128 id = "T128"
    order = 34
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t128). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CosliceSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t128); requires T172. **Integration:** Deliver `cat.coslice_sets@0` through its actual formal construction and specified native interface; coslice triangles, pushout and precomposition adjunction, finite limits and colimits. Co-develop with T007/T057/T005/T003 (the same finite diagram, arrow and comparison interfaces); execute the coslice part of finite-slice-base-change-v0.cas (both triangle equations, unit and counit naturality, actual transposes, relative coproduct with four distinct tagged injection classes and required identifications, induced equalizer, both nullary constructions and their factors) through the actual selected pushout and generic adjunction; reject noncommuting-coslice-triangle.cas and non-equalizing-coslice-factor.cas. Do not introduce a second quotient engine (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 27: T129

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/PointedSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T129 id = "T129"
    order = 35
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t129). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/PointedSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t129); requires T172. **Integration:** Deliver `cat.pointed_sets@0` through its actual formal construction and specified native interface; Co-develop with T007/T128 and T003; execute the pointed portion of finite-structured-maps-v0.cas and nonpointed-identity.cas. Retain distinct marks on the same carrier; use the actual terminal coslice equivalence and selected generic diagram legs/mediators for all finite diagrams, including the arbitrary nonzero parallel-map coequalizer with its transitive unmarked classes and both inverse comparisons, pullback, pushout, and both nullary factors. Reject non-coequalizing-pointed-factor.cas. Use the induced marks and the zero-map factorization; no pointed-specific evaluator, additive quotient, or unaugmented disconnected carrier colimit (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 28: T130

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/EndofunctorsSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T130 id = "T130"
    order = 36
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-009","FR-010"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t130). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/EndofunctorsSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t130); requires T172. **Integration:** Deliver `cat.endofunctors_sets@0` through its actual formal construction and specified native interface; Co-develop with Sets@0/1; reuse the verified native finite parent, power and tagged coproduct constructors from Sets research (not raw unordered Set factors for native point construction); execute finite-endofunctors-v0.cas and finite-functor-actions-v1.cas through the actual functor objects, natural components, composition and pointwise mediators; register the singleton cell and product/exponential adjunction at the formal owner; reject noncomposable-singleton-cells.cas during checked reading. No List or named-carrier requirement at this finite frontier (FR-003, FR-004, FR-005, FR-010)."
    acceptance = "The complete requirement in the description."

### Unit 29: T156

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/MonoSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T156 id = "T156"
    order = 37
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t156). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/MonoSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t156); requires T172. **Integration:** Deliver `MonoSets@0` with Sets@0/1: at the formal owner register the wide mono subcategory, the parameterized Mathlib powersetCard embedding action, its inclusion into the direct-image power functor restricted to monos, and the n=2 comparison with the existing core action. Bind the existing native fixed-cardinality subset and map operations, retain the actual inclusion and injection, and execute finite-functor-actions-v1.cas (identity, non-surjective composition, naturality, zero/impossible arity, core restriction). Reject both noninjective-fixed-subset-action.cas and noninjective-zero-subset-action.cas at admission; no named infinite carrier or separate subset evaluator (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 30: T131

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/WellOrderedSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T131 id = "T131"
    order = 38
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t131). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/WellOrderedSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t131); requires T172. **Integration:** Deliver `cat.well_ordered_sets@0` through its actual formal construction and specified native interface; Actual finite well-order and ℕ order, monotone maps and forgetful comparisons. Co-develop the finite linear order interface T016 and named ℕ order domain of T085 with T007/T010; execute ordered-cardinals-ordinals-v0.cas, retaining the actual underlying maps, not a label sort (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 31: T132

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreWellOrderedSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T132 id = "T132"
    order = 39
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t132). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreWellOrderedSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t132); requires T172. **Integration:** Deliver `cat.core_well_ordered_sets@0` through its actual formal construction and specified native interface; Actual order isomorphism and ordinal-valued order-type action. Co-develop T131/T134/T003; execute both selected comparison arrows and the actual order-type functor on their core isomorphism in ordered-cardinals-ordinals-v0.cas. Do not infer an ordinal inequality from an arbitrary monotone map (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 32: T133

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/EnumeratedMonotoneSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T133 id = "T133"
    order = 40
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t133). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/EnumeratedMonotoneSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t133); requires T172. **Integration:** Deliver `cat.enumerated_monotone_sets@0` through its actual formal construction and specified native interface; Selected enumeration and monotone-map refinement, order and carrier comparison. Co-develop the finite ranking portion of T062 with T131 and the finite set core/arrow interface; no dependency on later product or transported rankings. Use the formal wide subcategory and its natural comparison to Sets; execute the nonidentity relabeling and noninjective map, both forgetful paths and composition in ordered-cardinals-ordinals-v0.cas; reject nonmonotone-enumerated-map.cas while admitting the same graph in EnumeratedSets. Reuse the selected native rank/unrank and Sage order-morphism predicate; no second enumeration or ordinal solver (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 33: T134

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/OrdinalsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T134 id = "T134"
    order = 41
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t134). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/OrdinalsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t134); requires T172. **Integration:** Deliver `cat.ordinals@0` through its actual formal construction and specified native interface; Finite ordinal/ω comparisons and actual cardinal observation; ordinary versus natural arithmetic. Co-develop the finite/named countable cardinal interface with T006/T008/T009 and T131/T132; execute ordered-cardinals-ordinals-v0.cas including natural sum/product map composition, nullary identities and the nonidentity ordinal arrow sent to a cardinal identity; preserve the actual ordinal and cardinal arrow endpoints (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 34: T135

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/QuotientsSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T135 id = "T135"
    order = 42
    prerequisites = ["T172","T174","T175"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t135). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/QuotientsSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Exact primitive prerequisites:** T174–T175 and their completed narrow formal/native releases; the full version does not wait for full T007. **Receiving work:** [formal and native children](owner-tasks.md#t135); requires T172. **Integration:** Deliver `Quotients(Sets)@0` through its actual formal construction and specified native interface; Effective relation quotients and actual epi-arrow maps; subquotient presentations and defining maps. Co-develop with T007/T057/T013/T003 (finite supplied mono arrows of Subobjects(Sets)@0, not the later named-ambient @1 transport); execute finite-quotient-actions-v0.cas and reject nonconstant-quotient-descent.cas, nonimage-mono-factor.cas and noncommuting-subquotient-span.cas. Establish the typed image/mono-factor and generic span/natural-transformation declarations at lean-categories. With T007 use the native image predicate and finite ambient condition_set with its actual inclusion, corestriction, selected mono factors, kernel-pair coequalizer and inverse comparison. The raw native image leaves ordinary factor admission undecided; do not require a public enumeration or replace undecided predicates by False; retain the selected span diagrams and their natural transformation, preserving both squares and all three actual components. Use the full epi-arrow subcategory and the generic diagram interface, not a quotient-representative identity, a reverse projection registry or a second descent engine (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 35: T136

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/TopologicalSpacesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T136 id = "T136"
    order = 43
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t136). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/TopologicalSpacesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t136); requires T172. **Integration:** Deliver `Top@0` through its actual formal construction and specified native interface: exact finite topology, continuous maps, subspace and finite limits/colimits via initial/final topology, and discrete/indiscrete adjunctions. Co-develop with T007/T135/T003 and the finite subset interfaces; execute finite-topology-maps-v0.cas, invalid-finite-topology.cas, noncontinuous-identity.cas and non-equalizing-topology-factor.cas. In the same fixture lift the actual Sets@1 equalizer and pullback via the existing subspace/product operations; check the relabeled comparison, empty equalizer with its unique open, both pullback projections, unique factor and actual inverse comparison to the selected product of S with itself. For finite colimits use the existing set cocone and final topology; check the pushout via the coproduct/coequalizer composition and both nullary factors, with no metric dependency. First repair the finite open-family path in sage-extensions categories/topological_spaces.py: _FiniteTopologyData.open_subsets must return the actual stored opens using their native subset/carrier maps, without demanding a ranking of the whole power object. Replace subspace's open_witness/combinations loop with the distinct inverse images of the actual ambient opens under the selected set mono; do not require a preexisting topology on its source. Retain the actual inclusion and use the generic initial-topology factor. Commit focused failing native regressions for the three-point-chain restriction and checked continuity before the corresponding fixes at the native owner. The same fixture checks coproduct injections/factor and both adjunctions' actual components, nonidentity transpose round trips and naturality. Use the selected finite set cones/cocones and label comparisons; arbitrary caller arrows need a proved continuity condition, not unchecked native `_from_continuous_set_map` or default `check=False`. No second Mor owner or topology-specific dispatcher (FR-003, FR-004, FR-005, FR-006, FR-007)."
    acceptance = "The complete requirement in the description."

## M5: Broad elementary algebra and named carriers

### Unit 36: T010

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SetsV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T010 id = "T010"
    order = 44
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t010). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SetsV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t010); requires T172. **Integration:** Deliver `cat.sets@2` at its mathematical and computational owners; execute its specified independent acceptance, including mixed-products-v2.cas with both actual projection/mediator equations. Develop its named cardinal action together with T008/T079. Replace the legacy `backends/sage_set_limits.py` descriptor-only infinite `carrier`/`op_product` and `PROJECTIONS` token-index table at the leaf owner with the actual native product and its projections/mediator through the released handles; remove any implicit enumeration fallback. Preserve the legitimate finite graph restriction."
    acceptance = "The complete requirement in the description."

### Unit 37: T159

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/EndofunctorsSetsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T159 id = "T159"
    order = 45
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-009","FR-010"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t159). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/EndofunctorsSetsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t159); requires T172. **Integration:** Deliver `cat.endofunctors_sets@1` with T010: consume the registered List functor and cells, bind actual supplied sequence computations at the Sets owner and execute list-functor-actions-v1.cas including noninjective map actions, join, reversal, both unit laws and associativity. Reuse selected functor composition and component dispatch; no enumeration of List(X), duplicate monad interpreter or equality oracle for arbitrary infinite maps (FR-003, FR-004, FR-005, FR-010)."
    acceptance = "The complete requirement in the description."

### Unit 38: T008

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CardinalsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T008 id = "T008"
    order = 46
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t008). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CardinalsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t008); requires T172. **Integration:** Deliver `cat.cardinals@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 39: T009

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CardinalitiesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T009 id = "T009"
    order = 47
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t009). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CardinalitiesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t009); requires T172. **Integration:** Deliver `cat.cardinalities@0` at its mathematical and computational owners; execute its specified independent acceptance, including the actual arithmetic maps in ordered-cardinals-ordinals-v0.cas and reject zero-source-base-power-map.cas before dispatch (FR-004, FR-005)."
    acceptance = "The complete requirement in the description."

### Unit 40: T061

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CountableSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T061 id = "T061"
    order = 48
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t061). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CountableSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t061); requires T172. **Integration:** Deliver `cat.countable_sets@0` through the existing formal full-subcategory classifier and FiniteToCountable/EnumeratedToCountable functors. Co-develop the finite part with T011/T062 and Sets@0/Cardinals@0: execute countable-actions-v0.cas using the actual noninjective graph and its composite, and the selected finite product with both forgotten mediator equations (Sets@1), without an enumeration or synthetic leaf. Extend the same actions to the named domain with T010 and Cardinals@1; execute the actual countable product and both defining equations in mixed-products-v2.cas and the finite/named-power N26 observations. (FR-003, FR-004, FR-007)"
    acceptance = "The complete requirement in the description."

### Unit 41: T158

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CountableSetsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T158 id = "T158"
    order = 49
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009","FR-014"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t158). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CountableSetsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t158); requires T172. **Integration:** Deliver `cat.countable_sets@1` with T032 and the corresponding ordinary module carrier comparisons: execute N26 polynomial and actual finite-dimensional module cases and formed.card.* B0, including rank zero; retain the full later #10 uncountable and rank-zero controls. At the admitted real-carrier frontier reject uncountable-refinement.cas before dispatch, without gating the countable polynomial/module work on the real domain. Reuse the formal countability theorem and native parent, not an Infinity-to-countability conversion."
    acceptance = "The complete requirement in the description."

### Unit 42: T062

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/EnumeratedSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T062 id = "T062"
    order = 50
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t062). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/EnumeratedSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t062); requires T172. **Integration:** Deliver `cat.enumerated_sets@0` at its mathematical and computational owners; execute its specified independent acceptance. First repair lean-categories Foundation/Sets.lean realizedPositions/nthMap: use decode₂ and prove the two inverses between the carrier and image, then update Catalogue/Semantics/Foundation/Rankings.lean specializations and the existing nthMap_indexMap proof. Add the singleton-at-2 raw constant-decoder formal regression; neither the old raw-decoder domain nor replacing an encoding by a contiguous rank satisfies it. Register the finite supplied encoding using the existing finite image/mono-factor interfaces (T007/T057/T013) and natural points/maps (T010); execute finite-encoded-positions-v0.cas, unrealized-encoded-position.cas and noninjective-encoding.cas. No module or later ranking dependency. Use the actual finite graph and its image inverse; no second enumeration backend. (FR-003, FR-004, FR-007)"
    acceptance = "The complete requirement in the description."

### Unit 43: T015

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/PartialOrdersV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T015 id = "T015"
    order = 51
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t015). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/PartialOrdersV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t015); requires T172. **Integration:** Deliver `cat.partial_orders@0` at its mathematical and computational owners; execute RX01, finite-partial-orders-v0.cas and the invalid-partial-order-table.cas / nonmonotone-order-map.cas controls. Admit exact relation tables before native construction, use the selected native relation and shared graph action for noninjective monotone maps, dual, relabeled induced subposet and product maps; exercise the actual nonidentity subposet factor and reject monotone admission of the inverse of the bijective discrete-to-chain map and factorization outside the image (order-isomorphism-not-reflecting.cas / order-factor-outside-image.cas). Preserve the actual bounds result and proved nonexistence. Lift the selected finite set limit with the induced componentwise order; for the colimit compose its actual set projection with the native graph mutual-reachability quotient. Exercise the relabeled equalizer and the four-chain coequalizer and its actual descent and inverse comparison, the four-point pullback and nullary factors in the same fixture; reject non-equalizing-order-factor.cas and non-coequalizing-order-factor.cas (FR-003, FR-004, FR-007). Co-develop with T007/T003 and the finite set quotient interface, without a dependency on total orders."
    acceptance = "The complete requirement in the description."

### Unit 44: T016

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/LinearOrdersV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T016 id = "T016"
    order = 52
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t016). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/LinearOrdersV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t016); requires T172. **Integration:** Deliver `cat.linear_orders@0` at its mathematical and computational owners; execute its specified independent acceptance. With T015/T003 recover the archived actual whole-family restriction regression (research.md, finite order admission): check the first binding, original generic scope and declared weak-relation comparison; do not infer a strict-relation comparison without a declaration. Execute finite-linear-orders-v0.cas and reject non-total-linear-order.cas. Reuse T015 exact table admission and native is_chain, with the existing LinOrd monotone maps, dual and registered carrier comparison; register the selected finite total-order constructor, dual action and actual double-dual equivalence unit at the mathematical owner. The actual composite and naturality square must retain the maps even when two strictly ordered points collapse. Do not introduce a linear-extension chooser or inherit a PartialOrders product as a LinearOrders product (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 45: T070

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FiniteSetsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T070 id = "T070"
    order = 53
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t070). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FiniteSetsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t070); requires T172. **Integration:** Deliver `cat.finite_sets@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 46: T012

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreSetsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T012 id = "T012"
    order = 54
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t012). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreSetsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t012); requires T172. **Integration:** Deliver `cat.core_sets@1` at its mathematical and computational owners; execute its specified independent acceptance. Co-develop finite Aut, conjugation and the group-valued pre/postcomposition actions on Iso(X,Y) with T020/T137 using the actual selected label comparisons; recover the displacement group points from the ordinary core composites of T005 and exercise both displacement equations in pointed-stabilizers-v0.cas; do not wait for T079. Replace the Fin(n)-only descriptor/encoder branches for permutation groups in backends/gap_groups.py at the leaf owner by the retained native group and its selected label bijection; reuse the same point comparison for the subgroup."
    acceptance = "The complete requirement in the description."

### Unit 47: T069

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubobjectsSetsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T069 id = "T069"
    order = 55
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t069). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubobjectsSetsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t069); requires T172. **Integration:** Deliver `cat.subobjects_sets@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 48: T017

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/MagmasV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T017 id = "T017"
    order = 56
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t017). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/MagmasV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t017); requires T172. **Integration:** Deliver `cat.magmas@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 49: T018

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SemigroupsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T018 id = "T018"
    order = 57
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t018). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SemigroupsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t018); requires T172. **Integration:** Deliver `cat.semigroups@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 50: T019

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/MonoidsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T019 id = "T019"
    order = 58
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t019). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/MonoidsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t019); requires T172. **Integration:** Deliver `cat.monoids@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 51: T020

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/GroupsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T020 id = "T020"
    order = 59
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t020). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/GroupsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t020); requires T172. **Integration:** Deliver `cat.groups@0` at its mathematical and computational owners; execute its specified independent acceptance. In free-algebraic-constructions-v0.cas exercise the actual free-map action and transpose naturality on distinct overlapping finite generator indices with a finite cyclic target. Bind the selected unit to native generators and construct the actual map from their images; compare free-source homomorphisms on the whole selected generator family, not by enumerating the free group or reconstructing a map from its endpoints. Co-develop with the ordinary Sets graph action and T003. Restore the Groups coequalizer controls in the same fixture: selected subgroup generator input with a finite quotient, nonnormal transposition normal closure, and the rank-one free presentation with actual reduction factor. Co-develop T068 and T067; bind native normal closure, quotient and descended map rather than a coset cardinality or reconstructed group. Reject noncoequalizing-group-factor.cas. Execute finite-group-limits-v0.cas with T067/T068 and the selected finite Sets@1 diagram interfaces: retain the general equalizer subgroup and the product pullback subgroup with actual restricted projections, factor compatible maps using their generator images and compare the non-epi pullback to the actual kernel product. Reuse the native product map and subgroup preimage of the diagonal intersected with its actual image, for both general pullbacks and equalizers (see leaf research); do not call GAP PreImage on the full diagonal unless its containment in the image is established. Exercise the nonnormal S₃ equalizer as well as the C₄ control. Reject non-equalizing-group-factor.cas and noncompatible-group-pullback-factor.cas before dispatch. Check actual nullary factors and their composite; no separate group-diagram evaluator or requirement of a public group ranking. Co-develop T157: the same fixture exercises the actual abelianization functor on sign and two parallel maps C₂→C₄, one with proper image; retain both selected quotient endpoints, corestrict finite native quotient units to their actual images, bind the native descent on quotient generators and test its composition. For free groups use the native maximal abelian quotient on the selected free generators; test its distinct induced relabelings without infinite enumeration. Do not replace the codomain by the image of the induced map or publicly reinterpret an already constructed native arrow as generator data (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 52: T157

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/AbelianGroupsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T157 id = "T157"
    order = 60
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t157). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/AbelianGroupsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t157); requires T172. **Integration:** Deliver `AbelianGroups@0` and its inclusion/abelianization, free and biproduct maps at the actual owners; execute free-algebraic-constructions-v0.cas, including the finite coequalizer equality/descent regression; run mixed-abelian-coequalizer-v0.cas independently, using two nonzero parallel arrows with nonzero common projected value. Co-develop its integral presentation image, quotient and lift with T087/T073; compare the quotient of the selected rank-two free group by the relation (2,2) to the selected C₂⊕ℤ using both actual inverse maps, and reject noncoequalizing-abelian-factor.cas. Execute mixed-abelian-equalizer-v0.cas on C₂⊕ℤ→C₄ with f(a,n)=2a+3n and g(a,n)=n. Use the native kernel of the difference with its actual ambient inclusion and lift; test both inverse maps with the selected free group and nonzero common image, and reject non-equalizing-abelian-factor.cas. Use the existing module presentation operations and actual equivalence; do not enumerate the infinite carrier or reconstruct either map from invariant factors. Establish the finite quotient and mediator at its formal and native owners using the selected GAP quotient or actual integral-module comparison; do not turn Unknown into False. With T020, execute the selected abelianization naturality and adjunction controls in the same fixture, including the two triangles, nonidentity transpose round trip and mutual factors between selected quotient occurrences. Construct and check the inverse comparisons of the free abelian group and the free-group abelianization on their selected generator units. The counit must invert the actual unit on the included abelian object, not an independently reconstructed isomorphism."
    acceptance = "The complete requirement in the description."

### Unit 53: T021

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/AdditiveMagmasV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T021 id = "T021"
    order = 61
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t021). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/AdditiveMagmasV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t021); requires T172. **Integration:** Deliver `cat.additive_magmas@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 54: T022

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/AdditiveSemigroupsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T022 id = "T022"
    order = 62
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t022). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/AdditiveSemigroupsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t022); requires T172. **Integration:** Deliver `cat.additive_semigroups@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 55: T023

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/AdditiveMonoidsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T023 id = "T023"
    order = 63
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t023). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/AdditiveMonoidsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t023); requires T172. **Integration:** Deliver `cat.additive_monoids@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 56: T024

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/AdditiveGroupsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T024 id = "T024"
    order = 64
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t024). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/AdditiveGroupsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t024); requires T172. **Integration:** Deliver `cat.additive_groups@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 57: T025

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/AdditiveCommutativeMonoidsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T025 id = "T025"
    order = 65
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t025). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/AdditiveCommutativeMonoidsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t025); requires T172. **Integration:** Deliver `cat.additive_commutative_monoids@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 58: T026

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SemiringsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T026 id = "T026"
    order = 66
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t026). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SemiringsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t026); requires T172. **Integration:** Deliver `cat.semirings@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 59: T027

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/RingsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T027 id = "T027"
    order = 67
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t027). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/RingsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t027); requires T172. **Integration:** Deliver `cat.rings@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 60: T028

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CommutativeMonoidsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T028 id = "T028"
    order = 68
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t028). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CommutativeMonoidsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t028); requires T172. **Integration:** Deliver `cat.commutative_monoids@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 61: T029

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CommutativeRingsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T029 id = "T029"
    order = 69
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t029). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CommutativeRingsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t029); requires T172. **Integration:** Deliver `cat.commutative_rings@0` at its mathematical and computational owners; execute its specified independent acceptance including localization-maps-v0.cas and nonunit-localization-factor.cas. Co-develop the exact localized point and map operations of T027/T019/T032 (only their needed scalar domains). Use native selected localization/zero quotient and actual unit-checked factor; no fraction-field coercion for residue targets (FR-003, FR-004, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 62: T030

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FieldsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T030 id = "T030"
    order = 70
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t030). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FieldsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t030); requires T172. **Integration:** Deliver `cat.fields@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 63: T043

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/RingsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T043 id = "T043"
    order = 71
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t043). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/RingsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t043); requires T172. **Integration:** Deliver `cat.rings@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 64: T044

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CommutativeRingsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T044 id = "T044"
    order = 72
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t044). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CommutativeRingsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t044); requires T172. **Integration:** Deliver `cat.commutative_rings@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 65: T032

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SetsV3.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T032 id = "T032"
    order = 73
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t032). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SetsV3.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t032); requires T172. **Integration:** Deliver `cat.sets@3` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 66: T045

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/AlgebrasV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T045 id = "T045"
    order = 74
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t045). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/AlgebrasV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t045); requires T172. **Integration:** Deliver `cat.algebras@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 67: T071

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FieldsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T071 id = "T071"
    order = 75
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t071). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FieldsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t071); requires T172. **Integration:** Deliver `cat.fields@1` at its mathematical and computational owners; execute its specified independent acceptance. Execute the quadratic generator and involutive conjugation controls in ordinary-structured-algebra-v0.cas independently of the later bimodule cells; supply the actual map to T145."
    acceptance = "The complete requirement in the description."

### Unit 68: T033

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ModulesRV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T033 id = "T033"
    order = 76
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t033). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ModulesRV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t033); requires T172. **Integration:** Deliver `cat.modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 69: T034

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ModulesTotalV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T034 id = "T034"
    order = 77
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t034). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ModulesTotalV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t034); requires T172. **Integration:** Deliver `cat.modules_total@0` at its mathematical and computational owners; execute its specified independent acceptance, including scalar-change-v0.cas as soon as finite-free map extension is available. Use the actual selected coefficient map and typed map actions; do not infer extension from carrier equality, preserve injectivity by default, or wait for general presented-module/coextension support."
    acceptance = "The complete requirement in the description."

### Unit 70: T065

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ModulePointsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T065 id = "T065"
    order = 78
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t065). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ModulePointsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t065); requires T172. **Integration:** Deliver `cat.module_points@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 71: T038

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreModulesRV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T038 id = "T038"
    order = 79
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t038). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreModulesRV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t038); requires T172. **Integration:** Deliver `cat.core_modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 72: T063

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/IdealsRV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T063 id = "T063"
    order = 80
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009","FR-013"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t063). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/IdealsRV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t063); requires T172. **Integration:** Deliver `cat.ideals_r@0` at its mathematical and computational owners, including the actual ideal poset/core comparison, finite-family free-cover image construction, generator fibre and normalized section; execute ideal-generators-v0.cas and the residue-module annihilator acceptance."
    acceptance = "The complete requirement in the description."

### Unit 73: T097

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FreeCoverIndexedV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T097 id = "T097"
    order = 81
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009","FR-013"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t097). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FreeCoverIndexedV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t097); requires T172. **Integration:** Deliver `cat.free_cover_indexed@0` with its actual finite index and selected image/cover maps; execute the ideal generation and selected-cover continuations, including ideal-cover-v0.cas: for the original family a:S→R, the selected epi R^(S)↠I of the image factorization of its free-module extension, the ideal inclusion I↪R, the free source on the original index S and their composite, distinct from a separately selected generator family of I."
    acceptance = "The complete requirement in the description."

### Unit 74: T098

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FreeCoverV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T098 id = "T098"
    order = 82
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t098). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FreeCoverV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t098); requires T172. **Integration:** Deliver `cat.free_cover@0` by the actual comparison with indexed FreeCover(R,Fin(n)); exercise the same finite-coordinate generation and actual covers, including that comparison ℤ^(Fin 3)≅ℤ³ (Mathlib `Finsupp.linearEquivFunOnFinite`) applied to the selected cover of ideal-cover-v0.cas."
    acceptance = "The complete requirement in the description."

### Unit 75: T035

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ArrowsModulesRV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T035 id = "T035"
    order = 83
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t035). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ArrowsModulesRV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t035); requires T172. **Integration:** Deliver `cat.arrows_modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 76: T036

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubobjectsModulesRV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T036 id = "T036"
    order = 84
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t036). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubobjectsModulesRV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t036); requires T172. **Integration:** Deliver `cat.subobjects_modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 77: T037

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreSubobjectsModulesRV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T037 id = "T037"
    order = 85
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t037). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreSubobjectsModulesRV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t037); requires T172. **Integration:** Deliver `cat.core_subobjects_modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 78: T064

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/QuotientsModulesRV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T064 id = "T064"
    order = 86
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t064). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/QuotientsModulesRV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t064); requires T172. **Integration:** Deliver `cat.quotients_modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 79: T154

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CyclicModulesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T154 id = "T154"
    order = 87
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t154). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CyclicModulesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t154); requires T172. **Integration:** Deliver `CyclicModules(R)@0` using the actual rank-one-cover property and full inclusion into Modules(R). Co-develop the named residue-map domain of T033/T034/T063/T097/T098 and T035/T064 (no general integral presentation at @1 required). Execute all of tests/spike/modules.cas, including the noncanonical generator and both noninvertible map compositions; reject non-generating-cyclic-point.cas and non-descending-cyclic-map.cas as invalid mathematical admissions. Reuse native quotient/linear-map construction and the public module map interface through the declared inclusion, not a cyclic-only arithmetic or receiver dispatch (FR-003, FR-004, FR-005)."
    acceptance = "The complete requirement in the description."

### Unit 80: T031

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreGroupsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T031 id = "T031"
    order = 88
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t031). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreGroupsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t031); requires T172. **Integration:** Deliver `cat.core_groups@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 81: T067

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ArrowsGroupsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T067 id = "T067"
    order = 89
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t067). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ArrowsGroupsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t067); requires T172. **Integration:** Deliver `cat.arrows_groups@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 82: T068

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubobjectsGroupsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T068 id = "T068"
    order = 90
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t068). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubobjectsGroupsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t068); requires T172. **Integration:** Deliver `cat.subobjects_groups@0` at its mathematical and computational owners; co-develop T020, T067, the finite set quotient and T142 action interfaces. Execute finite-cosets-v0.cas with actual ambient inclusions, distinct left/right projections, double-coset descents and product-action stabilizer; reject nonnormal-group-quotient.cas and noninvariant-coset-factor.cas. Reuse native GAP coset objects and generic quotient factors, without a second orbit evaluator. Replace the retained-subobject endpoint reconstruction/rejection in backends/gap_groups.py at the leaf owner with the actual native subgroup and inclusion; the symmetric-group encoding and map actions use the same declared permutation comparison, checked on the noncommuting product (FR-004, FR-005, FR-006)."
    acceptance = "The complete requirement in the description."

### Unit 83: T079

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreSetsV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T079 id = "T079"
    order = 91
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t079). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreSetsV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t079); requires T172. **Integration:** Deliver `cat.core_sets@2` at its mathematical and computational owners; establish the named carrier/cardinal action with T010/T008 before the End/Aut and polynomial continuations, and execute its entire specified independent acceptance. No ranking selection or full End/Aut implementation is a prerequisite for the mixed-product cardinal regression."
    acceptance = "The complete requirement in the description."

### Unit 84: T088

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/PartialOrdersV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T088 id = "T088"
    order = 92
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t088). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/PartialOrdersV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t088); requires T172. **Integration:** Deliver `cat.partial_orders@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 85: T085

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/LinearOrdersV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T085 id = "T085"
    order = 93
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t085). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/LinearOrdersV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t085); requires T172. **Integration:** Deliver `cat.linear_orders@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 86: T073

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ArrowsModulesRV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T073 id = "T073"
    order = 94
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t073). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ArrowsModulesRV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t073); requires T172. **Integration:** Deliver `cat.arrows_modules_r@1` at its mathematical and computational owners against its specified interface. Actual ordinary finite integral kernel/image/cokernel/coimage, compatible lift and short-complex maps; supply the selected inclusion and lift for T157’s mixed abelian equalizer and the corresponding quotient/descent. Actual ℚ-linear derivative kernel on its admitted domain."
    acceptance = "The complete requirement in the description."

### Unit 87: T100

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/BasedModuleV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T100 id = "T100"
    order = 95
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t100). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/BasedModuleV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t100); requires T172. **Integration:** Deliver `cat.based_module@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 88: T099

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/BasedModuleIndexedV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T099 id = "T099"
    order = 96
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t099). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/BasedModuleIndexedV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t099); requires T172. **Integration:** Deliver `cat.based_module_indexed@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 89: T102

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoordV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T102 id = "T102"
    order = 97
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t102). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoordV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t102); requires T172. **Integration:** Deliver `cat.coord@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 90: T101

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoordIndexedV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T101 id = "T101"
    order = 98
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t101). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoordIndexedV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t101); requires T172. **Integration:** Deliver `cat.coord_indexed@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 91: T078

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreModulesRV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T078 id = "T078"
    order = 99
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009","FR-013"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t078). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreModulesRV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t078); requires T172. **Integration:** Deliver `cat.core_modules_r@1` at its mathematical and computational owners against its specified interface. The [intrinsic invariant-factor decomposition and the separate Smith transforms](contracts/execution.md#category-versions-and-mathematical-interface-composition): the decomposition of the admitted module with its selected direct-sum object, comparison isomorphism and inverse; Smith diagonalization PdQ=D of a selected presentation map d with its invertible transforms P and Q and the induced cokernel comparison; rank/cardinality, torsion, annihilator and Fitting ideals of finite integral presentations; retain the selected isomorphism and all maps. Run invariant-factors-v1.cas and fitting-ideal-transport-v1.cas, including Smith diagonalization of diag(1,6,0) and intrinsic decomposition of its cokernel (free rank one, sole invariant ideal (6), actual forward and inverse cokernel comparisons), the existing rectangular and mixed torsion controls, the intrinsic free rank-two Fitting boundary (indices 0, 1, 2 and 3), the residue-module Fitting query, intrinsic decomposition of the actual residue-module product without a presentation argument, and both inverse equations and ideal continuations on the selected targets (FR-004, FR-005, FR-006)."
    acceptance = "The complete requirement in the description."

### Unit 92: T104

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FinitelyGeneratedModulesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T104 id = "T104"
    order = 100
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t104). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FinitelyGeneratedModulesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t104); requires T172. **Integration:** Deliver `cat.finitelygeneratedmodules@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 93: T105

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FiniteRankModulesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T105 id = "T105"
    order = 101
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009","FR-013"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t105). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FiniteRankModulesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t105); requires T172. **Integration:** Deliver `cat.finiterankmodules@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 94: T111

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FreeCoverV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T111 id = "T111"
    order = 102
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t111). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FreeCoverV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t111); requires T172. **Integration:** Deliver `cat.free_cover@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 95: T110

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FreeCoverIndexedV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T110 id = "T110"
    order = 103
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t110). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FreeCoverIndexedV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t110); requires T172. **Integration:** Deliver `cat.free_cover_indexed@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 96: T103

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FreeModulesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T103 id = "T103"
    order = 104
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t103). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FreeModulesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t103); requires T172. **Integration:** Deliver `cat.freemodules@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 97: T087

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ModulesRV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T087 id = "T087"
    order = 105
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t087). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ModulesRV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t087); requires T172. **Integration:** Deliver `cat.modules_r@1` at its mathematical and computational owners against its specified interface. Ordinary finite integral presentations, tensor/Hom/dual, actual torsion and free quotient, point annihilator, solutions and finite group actions. Execute internal-hom-v1.cas and reject wrong-internal-hom-endpoint.cas: bind the native selected relation-kernel Hom, point/arrow evaluation and pre/postcomposition on the actual endpoints; retain the distinction between algebraic and rigid duals; coevaluation is only admitted on the specified finite projective domain; co-develop T143 with the selected symmetric-algebra cover and divided/symmetric degree-map controls of module-powers-v1.cas on integral cyclic presentations. The separately admitted ℚ-linear polynomial module retains its original derivative continuation."
    acceptance = "The complete requirement in the description."

### Unit 98: T118

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ModulesTotalV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T118 id = "T118"
    order = 106
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t118). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ModulesTotalV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t118); requires T172. **Integration:** Deliver `cat.modules_total@1` at its mathematical and computational owners against its specified interface. Actual ordinary finite presented scalar-change adjunction along named coefficient maps, including ℤ→ℤ/2 and ℤ→ℚ, with both transposes and unit/counit for extension/restriction and restriction/coextension. Execute scalar-change-v1.cas, including the non-flat presented transpose and reverse triangle, the opposite zero/nonzero actions on inclusion and reduction, coextension counit naturality and composition. Bind native tensor of relation maps and Hom postcomposition, not a shared map action inferred from equal cardinalities; retain the actual selected adjunction data and use the generic compositions rather than separate transpose engines."
    acceptance = "The complete requirement in the description."

### Unit 99: T089

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/QuotientsModulesRV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T089 id = "T089"
    order = 107
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t089). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/QuotientsModulesRV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t089); requires T172. **Integration:** Deliver `cat.quotients_modules_r@1` at its mathematical and computational owners against its specified interface. Actual finite integral quotient, relation, representative lift and torsion-free/coinvariant projection; free quotient section and comparison only when selected."
    acceptance = "The complete requirement in the description."

### Unit 100: T093

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubobjectsModulesRV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T093 id = "T093"
    order = 108
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t093). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubobjectsModulesRV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t093); requires T172. **Integration:** Deliver `cat.subobjects_modules_r@1` at its mathematical and computational owners against its specified interface. Actual finite integral subobjects, sums/intersections, saturation, torsion/invariant relations and selected free splitting; polynomial constants on the admitted ℚ-linear domain."
    acceptance = "The complete requirement in the description."

### Unit 101: T137

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CorePointedSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T137 id = "T137"
    order = 109
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t137). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CorePointedSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t137); requires T172. **Integration:** Deliver `cat.core_pointed_sets@0` through its actual formal construction and specified native interface. Co-develop T012/T020/T068/T067/T129 and the finite core maps. Execute pointed-stabilizers-v0.cas, nonpointed-identity.cas, nonstabilizer-point.cas and missing-stabilizer-functor.cas. Retain the actual inclusion, both induced group maps, inverse and formal ambient natural comparison; use native GAP stabilizers and generator-image homomorphisms through the same selected permutation comparison. Do not reconstruct the marked object, derive conjugation from subgroup order, or require End or Core(Sets)@2."
    acceptance = "The complete requirement in the description."

### Unit 102: T138

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/MagmasWithTwoOperationsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T138 id = "T138"
    order = 110
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t138). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/MagmasWithTwoOperationsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t138); requires T172. **Integration:** Deliver `cat.magmaswithtwooperations@0` through its actual formal construction and specified native interface; Two actual binary operations, operation-specific laws, maps and generated/quotient structures."
    acceptance = "The complete requirement in the description."

### Unit 103: T139

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/DivisionRingsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T139 id = "T139"
    order = 111
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t139). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/DivisionRingsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t139); requires T172. **Integration:** Deliver `cat.division_rings@0` through its actual formal construction and specified native interface; Actual division-ring refinement and unit maps, distinct ordered left/right divisions."
    acceptance = "The complete requirement in the description."

### Unit 104: T140

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ModulesOverRingsExtV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T140 id = "T140"
    order = 112
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t140). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ModulesOverRingsExtV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t140); requires T172. **Integration:** Deliver `cat.modules_over_rings_ext@0` through its actual formal construction and specified native interface; Cocartesian scalar extension and its actual comparison with restriction, adjunction maps and regular section."
    acceptance = "The complete requirement in the description."

### Unit 105: T141

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/TorsionFreeModulesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T141 id = "T141"
    order = 113
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t141). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/TorsionFreeModulesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t141); requires T172. **Integration:** Deliver `cat.torsion_free_modules@0` through its actual formal construction and specified native interface; Actual torsion-free property, torsion quotient projection and unique descent."
    acceptance = "The complete requirement in the description."

### Unit 106: T142

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/GroupActionsSetsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T142 id = "T142"
    order = 114
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t142). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/GroupActionsSetsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t142); requires T172. **Integration:** Deliver `Fun(BG,Sets)@0` through its actual formal construction and specified native interface; actual finite group actions, equivariant maps, orbit/fixed and free/cofree adjunctions, stabilizers. Co-develop Groups@0, Arrows(Groups)@0, Subobjects(Groups)@0 and the finite diagram interfaces. Execute finite-action-restriction-v0.cas: use the same restriction functor on distinct action objects and their actual arrows, retain source-group stabilizer and full transporter pullback, including empty fibre. Execute group-actions-v0.cas with the selected free/cofree unit, counit, transposes and induced arrows (noncommuting S₃), and the orbit/fixed induced maps. Use the actual native adjunction components and generic transposes; retain the selected functor values rather than recover actions from forgotten carriers. First reproduce and repair both native `finite_ordered_set(G)` failures in FreeGSetFunctor._apply_object and CofreeGSetFunctor.__init__ (see research.md and leaf spec); use the existing explicit finite point layout and its actual comparison to U(G), not public enumeration admission or a new action implementation. Exercise the S₃ control on an unenumerated group, including the actual evaluation after a changed private coordinate order. Execute finite-action-diagrams-v0.cas through T007/T135 using the actual set diagrams and native finite action constructor, with a nontransitive diagonal product and its retained image set cone (T003/T007), selected equalizer, nonfaithful coequalizer (not an orbit quotient) with retained image set cocone and inverse comparisons, four-cycle generated relation, pullback, actual Pushout and its comparison to the coproduct/coequalizer, both limit and colimit restriction comparisons and nullary factors; reject non-coequalizing-action-factor.cas. No action-specific limit/quotient engine. Reject non-equivariant-restricted-map.cas; no orbit-relation parameter on restriction, image-only stabilizer or witness-only general transporter (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 107: T155

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/TorsorsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T155 id = "T155"
    order = 115
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t155). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/TorsorsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t155); requires T172. **Integration:** Deliver `Torsors(G)@0` through actual nonempty free transitive action, mapping objects, transporter and selected regular comparison, using group-actions-v0.cas and the actual restricted-action control at T142. Reject nonfree-transitive-action.cas and empty-action-torsor.cas at mathematical admission; a unique transporter requires both freeness and transitivity on a nonempty carrier."
    acceptance = "The complete requirement in the description."

### Unit 108: T143

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/AssociativeUnitalAlgebrasV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T143 id = "T143"
    order = 116
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t143). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/AssociativeUnitalAlgebrasV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t143); requires T172. **Integration:** Deliver `AlgAss(R)@0` through its actual formal construction and specified native interface; Actual free associative algebra, tensor algebra, symmetric/exterior/divided powers, degree maps and integral polarization. Run the finite-free module-powers-v1.cas controls with Modules@0, then the cyclic integral continuation with T087/T073 and the ordinary quotient maps. Bind native symmetric-algebra quotient, actual selected cover and linear unit; use native map extension and degree action, not a separate torsion-polynomial evaluator. Use the native divided relation quotient, homogeneous point/product and actual degree maps for the cyclic integral continuation; bind the actual native cokernel presentations and comparison maps; consume sage-extensions feature001 T010 at the public owner `src/sage_extensions/categories/modules/pure/modules.py:ModulesWithChosenFinitePresentation.ParentMethods.is_zero`, for every admitted quotient-ring module parent used by `powers.py:_presented_degree_power`. Its own implementer obtains the zero decision by conjunction of the selected public finite module generators’ equality to zero, preserves an undecided proposition where the public equalities do not decide it, and preserves stronger existing refinements; the consumer retains the original carrier. Fix any native map/quotient endpoint mismatch at its owner rather than computing a second formula in the kernel. Reject nonlinear-divided-square.cas and nonannihilating-symmetric-extension.cas at linear-map admission (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 109: T144

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/BialgebrasAndHopfAlgebrasV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T144 id = "T144"
    order = 117
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t144). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/BialgebrasAndHopfAlgebrasV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t144); requires T172. **Integration:** Deliver `Bialg(R)@0` through its actual formal construction and specified native interface; Actual monoid/group algebra bialgebra/Hopf operations, augmentation and group-like adjunction. Co-develop finite Monoids@0 and the ordinary finite free module/tensor maps of Modules@0. Run group-algebra-v0.cas and monoid-algebra-v0.cas: preserve coefficient inclusion, linear extension with colliding basis images, actual group-like unit/counit, transpose round trips and selected coalgebra maps. Reject nonunital-monoid-map.cas and monoid-algebra-antipode.cas at admission. Use the native monoid algebra and basis-linear map, not a group-only adapter, overwritten coefficients or an implicit Hopf refinement (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 110: T145

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/BimodulesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T145 id = "T145"
    order = 118
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t145). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/BimodulesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t145); requires T172. **Integration:** Deliver `Bimod(R,S)@0` through its actual formal construction and specified native interface; Handed modules, independent commuting scalar actions, relative tensor and regular/companion/conjoint comparisons. First run the matrix balancing, inverse and induced-map controls in ordinary-structured-algebra-v0.cas through the actual native tensor quotient and selected maps; execute the twisted quadratic action and its self-relative tensor with the selected finite exact field from Fields@1, without requiring Fields@2. Exercise the distinct signed balancing relation, nonzero class, both descended outer actions, actual factor/inverse equations and both invalid controls (unbalanced-twisted-tensor.cas and non-bimodule-identity.cas). Co-develop the finite rational tensor, relation quotient, and selected mediator at Modules@0 and Quotients(Modules)@0 (T064); reject carrier-based identification of the two scalar actions or a duplicate relative tensor evaluator (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 111: T146

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/GradedModulesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T146 id = "T146"
    order = 119
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t146). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/GradedModulesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t146); requires T172. **Integration:** Deliver `Graded(Mod_R)@0` through its actual formal construction and specified native interface; Actual graded modules and degree maps, tensor convolution and graded multiplication. Co-develop Modules@1 for torsion pieces; use the native unframed sum and actual degree evaluation. Preserve finite point support in the unbounded native word grading. For supplied underlying maps establish degree preservation, never infer it from the host class; exercise its graded and induced-component assertions in graded-filtered-v0.cas; reject non-degree-preserving-map.cas at mathematical admission (FR-003, FR-004)."
    acceptance = "The complete requirement in the description."

### Unit 112: T147

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FilteredModulesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T147 id = "T147"
    order = 120
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t147). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FilteredModulesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t147); requires T172. **Integration:** Deliver `Filtered(Mod_R)@0` through its actual formal construction and specified native interface; Selected filtration, associated graded quotient and induced maps; split-frame comparison only with actual splitting. Exercise the filtered assertions in graded-filtered-v0.cas on 2ℤ⊂ℤ and 4ℤ⊂ℤ, including selected quotient maps, distinct composites and their component actions; reject nonfiltered-identity.cas at mathematical admission. Use the actual term restrictions, quotient descent and Graded(Mod_R)@0, not a free-basis conversion on nonsplit flags. Form the filtered tensor by native tensor-map images and sums; run the nonflat tensor comparison controls in graded-filtered-v0.cas, including the nonzero source class killed in degree zero and the nonzero degree-one comparison; never identify the two graded constructions by default (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 113: T148

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SuperModulesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T148 id = "T148"
    order = 121
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t148). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SuperModulesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t148); requires T172. **Integration:** Deliver `Super(Mod_R)@0` through its actual formal construction and specified native interface; Actual parity grading, signed tensor multiplication, even map action and symmetry. Co-develop Graded(Mod_R)@0, the ordinary module tensor and AlgAss(R)@0. Run the parity-module convolution, signed multiplication, selected swapped-tensor arrow, inverse, naturality and characteristic-two assertions in graded-filtered-v0.cas. Use native exterior extensions with endpoint comparisons and the selected parity decomposition; reject non-even-map.cas via the same graded admission, and do not dispatch an unsigned fallback (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 114: T149

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ComplexesModulesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T149 id = "T149"
    order = 122
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009","FR-012"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t149). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ComplexesModulesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t149); requires T172. **Higher comparison prerequisite:** formal009 T159/T160 first supplies the ordinary complex inputs/actions; [formal005 T208](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/005-catalogue-foundation-and-release/tasks.md) then supplies the exact stable/derived comparison before formal009 T161 and this complete integration. It requires no new native port. **Integration:** Deliver `Ch(Mod_R)@0` through its actual formal construction and specified native interface. Co-develop the finite grading, Modules@0–1, actual module arrow/subobject/quotient calculus and finite-free scalar extension at ModulesTotal@0. Exercise complexes-v0.cas on free and presented integral terms: admit differential and map laws, retain selected cycles/boundaries and quotient descent, distinguish induced maps, verify composition and the supplied homotopy, then extend terms and differential along ℤ→ℤ/2. Reject invalid-cochain-differential.cas, noncommuting-cochain-map.cas and noncycle-class.cas at admission. Reuse actual native module maps, not a group-invariant-only homology or free-coordinate reconstruction. Complete the specified tensor/cofiber model and selected free resolution with its actual augmentation and adequacy comparison. Execute complex-cones-v0.cas: form the cone with the native signed shift and biproduct maps, distinguish its two summand actions, retain the free model and augmentation, and extend the model degreewise; reject nonfree-resolution.cas, non-quasi-isomorphic-resolution.cas and noncontractible-acyclic-complex.cas at their respective admissions. Do not identify an acyclic presented cone with a contractible complex or reconstruct its maps from its homology. Use the actual formal cofiber comparison and existing module maps; no new cone engine or general derived-category equality procedure (FR-003, FR-004, FR-005, FR-007, FR-012)."
    acceptance = "The complete requirement in the description."

### Unit 115: T150

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/GroupModulesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T150 id = "T150"
    order = 123
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t150). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/GroupModulesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t150); requires T172. **Integration:** Deliver `Fun(BG,Mod_R)@0` through its actual formal construction and specified native interface. Co-develop finite Groups@0 and ordinary Modules@0–1 arrow/subobject/quotient calculus; execute group-modules-v0.cas on the integral permutation action and presented sign/trivial modules, with selected invariant/coinvariant mediators, opposite induced maps, composition and the actual adjunctions. Reject invalid-module-action.cas and non-equivariant-module-map.cas at admission. Use native coefficient-linear arrows and actual quotient projection on representatives from the selected source presentation, not matching labels, rational coordinates, or an unchecked action helper. Complete the group algebra equivalence, restriction and diagonal tensor continuation with T144 and the corresponding ordinary native interfaces. Run the sign tensor and coefficient-change continuation of group-modules-v0.cas: use the actual tensor_product_map on the chosen tensor endpoints and the native pointwise lift of ordinary extension⊣restriction (ModulesTotal@0 finite free, @1 presented as needed); compare the extended fixed inclusion through the actual new invariant factor, not an assumed isomorphism. Retain the nonzero characteristic-two action point and the reduced doubling map. Do not introduce a second group-module tensor/scalar-change engine or make full group-like recognition a prerequisite for invariants (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

## M6: Algebraic and symbolic spike recovery

### Unit 116: T046

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SchemesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T046 id = "T046"
    order = 124
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t046). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SchemesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t046); requires T172. **Integration:** Deliver `cat.schemes@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 117: T047

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SchemesOverRingV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T047 id = "T047"
    order = 125
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t047). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SchemesOverRingV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t047); requires T172. **Integration:** Deliver `cat.schemes_over_ring@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 118: T048

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SetsV4.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T048 id = "T048"
    order = 126
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009","FR-010"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t048). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SetsV4.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t048); requires T172. **Integration:** Deliver `cat.sets@4` at its mathematical and computational owners; execute its specified independent acceptance, including affine-integer-images-v4.cas jointly with T081/T094–T096: exact affine integer map equality, extent predicates and selected power-object actions, using native integer congruence decisions. Never enumerate an infinite image, compare printed forms, or turn unknown into false (FR-003–005, FR-007, FR-010)."
    acceptance = "The complete requirement in the description."

### Unit 119: T049

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/HausdorffTopologicalCommutativeMonoidsV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T049 id = "T049"
    order = 127
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t049). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/HausdorffTopologicalCommutativeMonoidsV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t049); requires T172. **Integration:** Deliver `cat.hausdorff_topological_commutative_monoids@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 120: T090

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/RingsV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T090 id = "T090"
    order = 128
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t090). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/RingsV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t090); requires T172. **Integration:** Deliver `cat.rings@2` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 121: T091

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SetsV5.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T091 id = "T091"
    order = 129
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t091). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SetsV5.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t091); requires T172. **Integration:** Deliver `cat.sets@5` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 122: T076

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/BooleanAlgebrasV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T076 id = "T076"
    order = 130
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t076). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/BooleanAlgebrasV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t076); requires T172. **Integration:** Extend `cat.boolean_algebras@1` to the original named-ambient and admitted symbolic workloads; co-develop the explicit named subset cases with Sets@2/Subobjects(Sets)@1, and the symbolic cases with Sets@4/Subobjects(Sets)@2. Execute the unchanged original finite_sets.cas, spike/finite-sets.cas, spike/functions.cas and ellipses.cas obligations at their actual dependency closure. Use exact admitted predicates; a finite subset of an infinite ambient does not give a finite Boolean algebra. The formal inputs of the restored inclusion, progression and scalar-multiple readings of these files are [§12–§14 of the catalogue-decision addendum](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9944-L10016) of the formal owner; their formal declarations belong to [lean-categories#262](https://github.com/dzackgarza/lean-categories/issues/262)."
    acceptance = "The complete requirement in the description."

### Unit 123: T077

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CommutativeRingsV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T077 id = "T077"
    order = 131
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t077). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CommutativeRingsV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t077); requires T172. **Integration:** Deliver `cat.commutative_rings@2` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 124: T080

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreSubobjectsModulesRV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T080 id = "T080"
    order = 132
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t080). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreSubobjectsModulesRV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t080); requires T172. **Integration:** Deliver `cat.core_subobjects_modules_r@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 125: T081

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreSubobjectsSetsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T081 id = "T081"
    order = 133
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t081). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreSubobjectsSetsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t081); requires T172. **Integration:** Deliver `cat.core_subobjects_sets@1` at its mathematical and computational owners; execute its specified independent acceptance and the actual fixed-ambient comparison in affine-integer-images-v4.cas with T048."
    acceptance = "The complete requirement in the description."

### Unit 126: T082

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/EnumeratedSetsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T082 id = "T082"
    order = 134
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t082). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/EnumeratedSetsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t082); requires T172. **Integration:** Deliver `cat.enumerated_sets@1` at its mathematical and computational owners; execute its specified independent acceptance. Co-develop the selected Vec carrier portion of T032 for RankedProduct and the selected BasedModule carrier comparison for RankedTransport in object-discovery.cas; the singleton/progression domain does not wait for module discovery. Preserve the chosen factor ranking and inverse, not merely a product cardinal."
    acceptance = "The complete requirement in the description."

### Unit 127: T083

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/FieldsV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T083 id = "T083"
    order = 135
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t083). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/FieldsV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t083); requires T172. **Integration:** Deliver `cat.fields@2` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 128: T086

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ModulePointsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T086 id = "T086"
    order = 136
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t086). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ModulePointsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t086); requires T172. **Integration:** Deliver `cat.module_points@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 129: T050

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/RingsV3.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T050 id = "T050"
    order = 137
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t050). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/RingsV3.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t050); requires T172. **Integration:** Deliver `cat.rings@3` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 130: T051

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SetsV6.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T051 id = "T051"
    order = 138
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t051). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SetsV6.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t051); requires T172. **Integration:** Deliver `cat.sets@6` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 131: T094

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubobjectsSetsV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T094 id = "T094"
    order = 139
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t094). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubobjectsSetsV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t094); requires T172. **Integration:** Deliver `cat.subobjects_sets@2` at its mathematical and computational owners; execute its specified independent acceptance, including the exact integer extent/predicate control and selected power-object actions with T048."
    acceptance = "The complete requirement in the description."

### Unit 132: T095

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubsetsPointPredicatesV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T095 id = "T095"
    order = 140
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t095). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubsetsPointPredicatesV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t095); requires T172. **Integration:** Deliver `cat.subsets.point_predicates@1` at its mathematical and computational owners; execute its specified independent acceptance, including the exact integer extent/predicate control and selected power-object actions with T048."
    acceptance = "The complete requirement in the description."

### Unit 133: T096

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubsetsSubsetPredicatesV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T096 id = "T096"
    order = 141
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t096). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubsetsSubsetPredicatesV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t096); requires T172. **Integration:** Deliver `cat.subsets.subset_predicates@1` at its mathematical and computational owners; execute its specified independent acceptance, including the exact integer extent/predicate control and selected power-object actions with T048."
    acceptance = "The complete requirement in the description."

### Unit 134: T151

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/MetricSpacesV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T151 id = "T151"
    order = 142
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t151). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/MetricSpacesV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t151); requires T172. **Integration:** Deliver `MetricSpaces@0` through its actual formal construction and specified native interface. Co-develop the needed exact real points of T083/T085 with T136, T007 and the finite map/subset interfaces, without waiting for unrelated complex or symbolic cases. Bind the supplied exact distance, native max and finite predicates; admit all metric axioms and nonexpansive arrows on actual selected endpoints. Use the existing selected product and Top@0 action; no separate metric engine, topology-derived distance or unchecked map admission. Execute finite-topology-v0.cas and finite-metric-maps-v0.cas, including the selected relabeled subspace, nonidentity factor, induced-topology comparison, nullary factor, and exact embedding/isometry distinctions. Use the existing set mono and factor, precompose the actual distance with both coordinates, and retain the inclusion. For the empty product use the singleton and constant zero distance, not native max on an empty family. In the same fixture lift the actual Sets@1 equalizer and pullback to the induced metric, check the relabeled equalizer comparison, the two pullback projections and the empty equalizer, and reject the non-equalizing factor before dispatch. Execute the full metric leaf contract; reject invalid-metric-triangle.cas, expansive-metric-map.cas, noninjective-metric-subspace.cas, metric-factor-outside-subspace.cas and non-equalizing-metric-factor.cas through the checked admission path (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

## M7: Formed and lattice mathematics

### Unit 135: T039

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/BilWformV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T039 id = "T039"
    order = 143
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t039). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/BilWformV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t039); requires T172. **Integration:** Deliver `cat.bil_wform@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 136: T040

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/BilinModuleV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T040 id = "T040"
    order = 144
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t040). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/BilinModuleV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t040); requires T172. **Integration:** Deliver `cat.bilin_module@0` at its mathematical and computational owners against its specified interface. Actual finite free field pairings, restrictions, adjoints, radicals, orthogonal sum/complement, quotient descent and original first formed source questions. Run fixed-formed-quotients-v0.cas with T041 and ordinary field module quotients; both radical inclusions and actual factors must be retained, and reject one-sided-formed-quotient.cas without changing the fixed value module (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 137: T041

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ArrowsBilinModuleV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T041 id = "T041"
    order = 145
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t041). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ArrowsBilinModuleV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t041); requires T172. **Integration:** Deliver `cat.arrows_bilin_module@0` at its mathematical and computational owners against its specified interface. Actual first formed restrictions, kernel and image/coimage comparison, with all defining maps and mediators in the admitted field domain. Replace the finite graph-only rational restriction in backends/sage_bilinear_lift.py with the selected native linear restriction and inclusion/coordinate comparisons; retain the actual maps, not an enumerated rational carrier. Co-develop the fixed-value quotient controls of T040."
    acceptance = "The complete requirement in the description."

### Unit 138: T066

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubobjectsBilinModuleV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T066 id = "T066"
    order = 146
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t066). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubobjectsBilinModuleV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t066); requires T172. **Integration:** Deliver `cat.subobjects_bilin_module@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 139: T042

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/IntegralLatticeV0.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T042 id = "T042"
    order = 147
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t042). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/IntegralLatticeV0.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t042); requires T172. **Integration:** Deliver `cat.integral_lattice@0` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 140: T074

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/BilWformV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T074 id = "T074"
    order = 148
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t074). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/BilWformV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t074); requires T172. **Integration:** Deliver `cat.bil_wform@1` with the ordinary integral module quotient interfaces. Run formed-cokernel-v1.cas through the public session: retain both quotient maps, kill both mixed relation families, compare the selected negative A₂ pairing and two different descents. Replace the name/Smith-order-only cokernel and cardinality shortcut in backends/sage_discriminant.py with the native dual, quotient and map bindings; no separate root-specific evaluator (FR-003, FR-004, FR-005, FR-007). Execute the full specified acceptance."
    acceptance = "The complete requirement in the description."

### Unit 141: T075

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/BilinModuleV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T075 id = "T075"
    order = 149
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t075). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/BilinModuleV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t075); requires T172. **Integration:** Deliver `cat.bilin_module@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 142: T072

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ArrowsBilinModuleV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T072 id = "T072"
    order = 150
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t072). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ArrowsBilinModuleV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t072); requires T172. **Integration:** Deliver `cat.arrows_bilin_module@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 143: T092

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubobjectsBilinModuleV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T092 id = "T092"
    order = 151
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t092). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubobjectsBilinModuleV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t092); requires T172. **Integration:** Deliver `cat.subobjects_bilin_module@1` at its mathematical and computational owners; execute its specified independent acceptance."
    acceptance = "The complete requirement in the description."

### Unit 144: T084

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/IntegralLatticeV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T084 id = "T084"
    order = 152
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t084). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/IntegralLatticeV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t084); requires T172. **Integration:** Deliver `cat.integral_lattice@1` with T074 and the ordinary integral module maps. Execute the actual selected negative A₂ dual/projection/pairing and distinct descents in formed-cokernel-v1.cas before the full lattices.cas and B0 continuations. Keep ambient and native basis comparison; no determinant-only result."
    acceptance = "The complete requirement in the description."

## M8: Research-consumer dependencies

Use the exact source workloads linked in category-versions.md; selected domain closure, not a new catalogue of all operations. Preserve the full later #7–#9 and V3 parity scope.

### Unit 145: T106

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/GroupsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T106 id = "T106"
    order = 153
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t106). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/GroupsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t106); requires T172. **Integration:** Deliver `cat.groups@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 146: T107

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreGroupsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T107 id = "T107"
    order = 154
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t107). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreGroupsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t107); requires T172. **Integration:** Deliver `cat.core_groups@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 147: T108

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubobjectsGroupsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T108 id = "T108"
    order = 155
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t108). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubobjectsGroupsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t108); requires T172. **Integration:** Deliver `cat.subobjects_groups@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance; extend the T068 finite coset interface to actual supported research actions and verify the hypotheses of each finite-image orbit reduction."
    acceptance = "The complete requirement in the description."

### Unit 148: T109

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/IdealsRV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T109 id = "T109"
    order = 156
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t109). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/IdealsRV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t109); requires T172. **Integration:** Deliver `cat.ideals_r@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance."
    acceptance = "The complete requirement in the description."

### Unit 149: T112

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/AlgebrasV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T112 id = "T112"
    order = 157
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t112). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/AlgebrasV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t112); requires T172. **Integration:** Deliver `cat.algebras@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance. Co-develop actual polynomial relation ideals and Modules@2 for polynomial differential outputs; use selected native quotient/hom pushout, not reduced point sets. First execute the algebra maps of affine-fibre-maps-v1.cas, including the nilpotent and both distinct factors (FR-003, FR-004, FR-005)."
    acceptance = "The complete requirement in the description."

### Unit 150: T113

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SchemesV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T113 id = "T113"
    order = 158
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t113). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SchemesV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t113); requires T172. **Integration:** Deliver `cat.schemes@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance. Reuse T112 and the actual contravariant Spec/Γ comparisons; run affine-fibre-maps-v1.cas with the selected pullback legs, factor and induced map. Do not reconstruct schemes from point sets or silently reduce fibres. The later Jacobian/Fitting smoothness consumer co-develops the needed differential and invariant operations of T117/T121 under its stated dimension hypotheses; do not gate the elementary affine pullback on them (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 151: T114

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SchemesOverRingV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T114 id = "T114"
    order = 159
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t114). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SchemesOverRingV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t114); requires T172. **Integration:** Deliver `cat.schemes_over_ring@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance. Co-develop T112/T113 with the existing generic slice construction and adjunction; run the relative controls in affine-fibre-maps-v1.cas, reject noncommuting-affine-triangle.cas at mathematical admission, and retain actual relative map action (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 152: T115

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/IntegralLatticeV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T115 id = "T115"
    order = 160
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009","FR-010"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t115). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/IntegralLatticeV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t115); requires T172. **Integration:** Deliver `cat.integral_lattice@2` against its complete versioned API and independent mathematical acceptance. First realize the actual finite discriminant subgroup, pullback, orthogonal and quotient maps using integral Modules@1 and the selected formed/subgroup interfaces; run the U(2) positive and diagonal(2,2) invalid-even-glue controls specified at the leaf owner, and the nonmaximal-glue control in contracts/dsl.md: construct the actual restricted class map, descend through the selected quotient, exercise the nonzero pairing, and compare the induced action on both surviving classes. Establish the quotient isomorphism from Overlattice.discMap, ker_glueClassMap and range_glueClassMap at the formal owner; reject a supplied isometry moving H as an endomorphism of the selected overlattice. Reuse native dual/inclusion and ordinary subgroup/subquotient operations, not an index-only or Smith-coordinate comparison. Co-develop the primitive reduction part of isotropic-quotient-v2.cas with T122/T123/T126: admit the actual primitive isotropic embedding, retain the perpendicular and quotient maps, and reject nonprimitive-isotropic-reduction.cas before lattice refinement. Do not require divisibility one for reduction (only for the indicated integral hyperbolic splitting). Then execute the full #8 isometry, embedding, action and cusp scope; no polynomial-module or all-group-completion prerequisite (FR-003, FR-004, FR-005, FR-007, FR-010)."
    acceptance = "The complete requirement in the description."

### Unit 153: T116

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CommutativeRingsV3.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T116 id = "T116"
    order = 161
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t116). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CommutativeRingsV3.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t116); requires T172. **Integration:** Deliver `cat.commutative_rings@3` at its owners against the linked selected research workload and actual dependent maps. Reuse T029 and the ordinary polynomial quotient construction, co-develop the needed polynomial ideal and quotient parts of T109/T112, then supply the selected maps to T113; execute localization-maps-v3.cas before the advanced geometry continuation. Select the native quotient presentation (or the existing map-returning Oscar localization) for zero-divisor inputs, not the integral-domain-only Sage Localization. Retain the actual coefficient composite and selected localization arrows in prime contraction/stalk factorization. Co-develop the actual polynomial ideal comap at T109; exercise the noncoordinate prime, localized denominator and nonzero nonunits in localization-maps-v3.cas. In nonunit-prime-localization-factor.cas admit both selected primes, projections and preceding assertions, then reject the factor as mathematically invalid (x−1 maps to a nonunit), not unknown or a backend failure. Bind the existing native prime-complement localization and Oscar hom on the selected endpoints only after mathematical admission; no reconstruction from a second local parent or separate stalk evaluator (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 154: T117

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ModulesRV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T117 id = "T117"
    order = 162
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t117). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ModulesRV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t117); requires T172. **Integration:** Deliver `cat.modules_r@2` at its mathematical and computational owners against its specified interface. Original #7 derived Tor/Ext observations and later exact polynomial-coefficient presentation calculus of #9; use the ordinary finite integral operations already at @1."
    acceptance = "The complete requirement in the description."

### Unit 155: T119

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ArrowsModulesRV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T119 id = "T119"
    order = 163
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t119). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ArrowsModulesRV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t119); requires T172. **Integration:** Deliver `cat.arrows_modules_r@2` at its mathematical and computational owners against its specified interface. Exact polynomial-coefficient arrow and relation maps, and original #7/#9 derived and resolution continuations; ordinary integral short complexes are @1."
    acceptance = "The complete requirement in the description."

### Unit 156: T120

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubobjectsModulesRV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T120 id = "T120"
    order = 164
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t120). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubobjectsModulesRV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t120); requires T172. **Integration:** Deliver `cat.subobjects_modules_r@2` at its mathematical and computational owners against its specified interface. Actual polynomial-coefficient relation and subobject extensions and original research continuations; ordinary integral torsion/invariant subobjects and splittings are @1."
    acceptance = "The complete requirement in the description."

### Unit 157: T121

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/CoreModulesRV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T121 id = "T121"
    order = 165
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t121). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/CoreModulesRV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t121); requires T172. **Integration:** Deliver `cat.core_modules_r@2` at its mathematical and computational owners against its specified interface. Actual polynomial-presentation Fitting ideals, arbitrary selected scalar-map transport and the distinct fibre-dimension and locally free loci. Co-develop needed ideal and relation maps of T109/T117/T119 and localization/residue maps of T116, not complete geometry. Run fitting-ideal-transport-v2.cas using the selected presentation and ideal extension, including the nonreduced control, membership of the generic point in the rank-zero fibre-dimension stratum, and actual local trivialization; reject nonfree-local-trivialization.cas at mathematical admission; no non-PID Smith classification or fraction-field substitution (FR-003, FR-004, FR-005, FR-006, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 158: T122

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/BilinModuleV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T122 id = "T122"
    order = 166
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-003","FR-004","FR-005","FR-006","FR-007","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t122). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/BilinModuleV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t122); requires T172. **Integration:** Deliver `cat.bilin_module@2` at its mathematical and computational owners against its specified interface. Integral extensions of the ordinary formed-module calculus and the original #8 isotropic-reduction and other selected research continuations. Use Modules@1 and Quotients(Modules)@1, T123/T126; execute the nonsaturated quotient in isotropic-quotient-v2.cas with its nonzero order-two radical class and actual descended pairing and factor. Do not route it through the primitive-only lattice constructor or silently saturate the relation (FR-003, FR-004, FR-005, FR-007)."
    acceptance = "The complete requirement in the description."

### Unit 159: T123

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ArrowsBilinModuleV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T123 id = "T123"
    order = 167
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t123). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ArrowsBilinModuleV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t123); requires T172. **Integration:** Deliver `cat.arrows_bilin_module@2` at its mathematical and computational owners against its specified interface. Integral extension of actual formed image and quotient/restriction maps, with original #8 research continuations. For T122/T115 retain the fixed-value inclusion into the perpendicular, actual quotient projection and both compatible-map factors; no change to the selected value module."
    acceptance = "The complete requirement in the description."

### Unit 160: T124

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/ArrowsGroupsV1.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T124 id = "T124"
    order = 168
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t124). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/ArrowsGroupsV1.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t124); requires T172. **Integration:** Deliver `cat.arrows_groups@1` at its owners against the linked selected research workload and actual dependent maps."
    acceptance = "The complete requirement in the description."

### Unit 161: T125

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/QuotientsModulesRV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T125 id = "T125"
    order = 169
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t125). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/QuotientsModulesRV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t125); requires T172. **Integration:** Deliver `cat.quotients_modules_r@2` at its mathematical and computational owners against its specified interface. Polynomial-coefficient quotient/descent and selected later homology quotient comparisons; ordinary integral quotient, free section and coinvariants are @1."
    acceptance = "The complete requirement in the description."

### Unit 162: T126

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CategoryVersions/SubobjectsBilinModuleV2.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T126 id = "T126"
    order = 170
    prerequisites = ["T172"]
    requirements = ["FR-001","FR-004","FR-005","FR-006","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Fixed formal acceptance:** [Complete pinned formal version, exact row obligations, and checked release](owner-tasks.md#t126). The local checked file consumes those exact propositions and the actual publication; a compiling name, unrelated theorem or arbitrary group cannot satisfy them. **Workflow-owned focused semantic check:** `lake env lean tests/checked/CategoryVersions/SubobjectsBilinModuleV2.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Receiving work:** [formal and native children](owner-tasks.md#t126); requires T172. **Integration:** Deliver `cat.subobjects_bilin_module@2` at its owners against the linked selected research workload and actual dependent maps. Co-develop the actual orthogonal kernel and mono factors of isotropic-quotient-v2.cas with T122/T123; keep the selected input relation distinct from its saturation."
    acceptance = "The complete requirement in the description."

## Complete product acceptance

Every task below requires T172. Each runs only once the integration tasks whose actual selected interfaces its sources exercise are complete; "early" in T053 means as soon as those post-T172 interfaces exist, never before the core gate. No product acceptance file substitutes for the C01–C17 core acceptance or reorders M0–M3.

### Unit 163: T052

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T052 id = "T052"
    order = 171
    prerequisites = ["T172"]
    requirements = ["SC-001"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `just test-file tests/acceptance/sets.cas`; the fixed validation requirements and the complete acceptance below are cumulative. Run the original first set/cardinal/ring source and session acceptance: genuine ambiguity before any leaf call, empty registration, retained bindings, rollback and inert discovery. Both required real arithmetic/cardinality computations and the original warm <2s feedback hold (SC-001)."
    acceptance = "The complete requirement in the description."

### Unit 164: T053

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T053 id = "T053"
    order = 172
    prerequisites = ["T172"]
    requirements = ["SC-002"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `just test-file tests/acceptance/lattices.cas`; the fixed validation requirements and the complete acceptance below are cumulative. Run the seven unchanged files sets.cas, finite_sets.cas, numbers.cas, fractions.cas, functions.cas, inverses.cas and linear_algebra.cas in full, and lattices.cas, RX01–08 and both full RX-LIFT files when their actual selected interfaces exist; run closed algebraic workloads early, not in this textual order. Preserve every selected occurrence, full dependent data, actual comparison, positive/negative control and complete continuation (SC-002). Through the actual property/classifier route, a valid classifier query whose formal evidence is not dischargeable in the checked context displays unknown, distinct from false and from a missing realization: in the closing context of algebra-v0.cas, P.is_commutative() on the magma P whose table has the arbitrary entry t displays unknown; after `assume hP : P.is_commutative()` it displays true, and `inspect P` reports the same occurrence of P with its carrier and table unchanged. A successful classifier refinement keeps the binding's original occurrence and every other selected structure (US3 scenario 1; `Binding` and `Selected structure` in [data-model.md](data-model.md)). No CAS classifier table."
    acceptance = "The complete requirement in the description."

### Unit 165: T054

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T054 id = "T054"
    order = 173
    prerequisites = ["T172"]
    requirements = ["SC-003"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `just test-file tests/acceptance/extensions/rx10-fixed-execution-question.cas`; the fixed validation requirements and the complete acceptance below are cumulative. Run all 153 permanent assertions and 134 positive extension assertions in 14 files, with all prescribed negative/control outcomes across all 15 RX files. Recover the full mathematically valid spike inventory and required language features using the supplemental tests/spike source files and their prescribed outcomes. Keep every original statement, expected relation and same-question condition (SC-003). **Binders:** the `∑`, `∏`, `∫` and `lim` assertions use the generic binder route that the T003 row of [owner-tasks.md](owner-tasks.md#complete-interface-and-delivery-obligations) states; a completed T003 is not a prerequisite. The route consumes the binder operations `ComputationRef.binder` of formal001 T027 and the finite and analytic binder requests of contracts001 T029/T030, each delivered by its own implementer, and retains the selected bound map, its domain and the formal admission. A missing generic mechanism of that route is repaired in cas-dsl before this unit completes; the binder mathematics and computations stay at their owners. **Formal inputs of the restored readings:** the [catalogue-decision addendum](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9942-L10042) of the formal owner states them (selected inclusions, progressions with one written leading term, a scalar before a set, subobject ascription, polynomial maps of affine space) with the [cardinal of a power-series ring](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9898-L9902); their formal declarations belong to [lean-categories#262](https://github.com/dzackgarza/lean-categories/issues/262), and the [concordance](research.md#formal-catalogue-decisions-stated-at-the-formal-owner) gives the place of each."
    acceptance = "The complete requirement in the description."

### Unit 166: T153

Paths: CasElaborator/Inspection.lean, CasElaborator/Session.lean, tests/checked/Inspection.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T153 id = "T153"
    order = 174
    prerequisites = ["T172"]
    requirements = ["FR-014"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/Inspection.lean`; the fixed validation requirements and the complete acceptance below are cumulative. Recover object-directed mathematical obligation and construction discovery (FR-014, [#10](https://github.com/dzackgarza/cas-dsl/issues/10)). Use the independent [public source cases](../../tests/category-versions/object-discovery.cas), [inert normal/empty-manifest inspection](../../tests/session/object-discovery-inert.cas) and [missing-evidence control](../../tests/session/object-discovery-missing-evidence.cas), with their exact [source contract](contracts/dsl.md#object-directed-discovery-and-selected-carrier-comparisons). Derive available constructions, hypotheses, composed public routes, selected comparisons and realization status from the actual checked object and catalogue; inspection is inert. Execute the selected-basis GF(5)^3 and ℤ^2 cases, the admitted uncountable-field and rank-zero controls, and missing-realization versus missing-applicability evidence through the actual comparison with the carrier power. Execute their retained-value, second-frame and inspection-evidence cases: inspecting the GF(5)^3 module reports no cardinality value before its ordinary computation, and afterwards the retained value 125 with its result occurrence and selected realization; in the frame (e₂,e₁,e₃) of the same module e₁ has coordinates (0,1,0) and transported rank 5, against (1,0,0) and 25 in the standard frame; inspecting the arbitrary rational point a reports the unsupplied nonzero hypothesis of the inverse before `assume ha : a ≠ 0` and its discharge by ha afterwards, under the normal and the empty manifest. No inspection dispatches a computation or changes the committed context. Preserve the original post-baseline scope; do not introduce a separate report ontology."
    acceptance = "The complete requirement in the description."

### Unit 167: T176

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/NotebookWorkflows.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T176 id = "T176"
    order = 175
    prerequisites = ["T172"]
    requirements = ["FR-007","FR-008","SC-004"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/NotebookWorkflows.lean v1.additional.arithmetic.integer` evaluates the fixed original public statement `let arithmetic_integer := 17 - 29 in ℤ` and checks `assert arithmetic_integer = -12 in ℤ`. The complete acceptance remains all 17 statements and their connected continuations. **Receiving work:** separately assigned formal and native implementers deliver the four exact [workflow producer tuples](owner-tasks.md#original-notebook-workflow-producers): formal009 T021–T023 / leaves020 T001–T003 with contract001 T034 for selected arithmetic; formal009 T045–T047 / leaves023 T001–T003 with contract001 T023 for the rational division; formal001 T434–T436 / leaves001 T022–T024 after the formal005 T192–T194 / leaves006 T010–T012 selected inputs, followed by formal001 T395–T397 / leaves005 T001–T003 for the finite graph/refinement/created-cone interface; formal009 T174–T176 / leaves025 T010–T012 with contract001 T023/T027/T032/T033 for rational matrix application; formal009 T036–T038 / leaves022 T004–T006, with their existing leaves021 T007 and leaves022 T001/T002 phases and contract001 T034, for F9 presentations and their actual comparison. Each constructor, action and release phase retains its complete stated scope and transitive inputs. In particular, contract001 T027 retains formal001 T374–T376's complete matrix/row/companion requirement. These native publications precede this CAS consumer and never wait for its assessment. **Local delivery:** the independent acceptance author transcribes the exact original four source files and all named assertions from [the immutable original inventory](quickstart.md#original-connected-notebook-sources) before affected implementation. Execute those same statements through the checked runtime and public persistent session, using the real native providers. Preserve the eight selected ℤ, ℚ and ℤ/5 arithmetic assertions, finite pullback and later product, three rational-matrix applications, and the four nonidentity F9 comparison/multiplication/inverse-comparison assertions. Every named result occurs exactly once, holds with its original reading, and every workflow contains an actual completed backend dispatch; later cells consume the actual retained intermediate values and maps. Implement any missing generic composition/reader/session behavior at its existing owner, and publish the compatible source/implementation tuple and run-only source inputs for the separately assigned notebook002 T006 implementer. **After:** T172 and all named actual producer releases; related CAS integrations T027/T030, T175/T011, the selected inputs used at T032, and T044 retain their own complete acceptance. Their broader aggregate versions are not extra prerequisites solely because they own a needed operation. The F9 inverse is the selected comparison's inverse, so no Fields@1/T071 gate is added. This complete delivery precedes notebook002 T006; it does not gate the generic notebook002 T008 or CAS T173 adapter."
    acceptance = "The complete requirement in the description."

### Unit 168: T173

Paths: CasElaborator/Notebook.lean, lakefile.lean, lake-manifest.json, README.md, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T173 id = "T173"
    order = 176
    prerequisites = ["T172","T153"]
    requirements = ["FR-007","FR-008","FR-014"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean CasElaborator/Notebook.lean`; the fixed validation requirements and the complete acceptance below are cumulative. Implement and publish the CAS adapter for the notebook's actual public plugin interface. **External work:** lean-jupyter-kernel feature001 T003, T008 and T013 supply the generic `Worker.Cell.Plugin`/`Worker.Cell.register` interface, its accepted drain-report contract and corrected plugin documentation. Its separate notebook implementer then completes [feature002 T008](https://github.com/dzackgarza/lean-jupyter-kernel/blob/fc7f146ecd6ee30bae5ae60c669bdb4e51457e7d/specs/002-cas-public-session/tasks.md): build and publish that actual `Worker.Cell`/`Worker.Output` library and its complete generic worker/session prerequisite closure on T172's exact Lean/profile tuple, with freshly compiled consumer-import and native-plugin lifecycle acceptance. That producer requires no CAS adapter. **Local work:** add the CAS prelude module in `CasElaborator/Notebook.lean`, importing this compatible published library, register the real CAS session's startup, begin and close operations, and implement its active-cell prepare/commit/cancel/force/drain operations against T170's session. Use the accepted interface after notebook001 T008, not the historical `draining` field or replay-based plugin. Supply T153's actual committed observations through the generic `Worker.Cell.Observation` / `setObservations` interface retained from [fb033258](https://github.com/dzackgarza/lean-jupyter-kernel/blob/fb033258b3d5b7ec6b0772857a2941c410e1f811/worker/Worker/Cell.lean): `details` retains the selected mathematical context and comparisons, applicable constructions, required/discharged/missing hypotheses and actual realization availability; `members` supplies the applicable operation names. Missing mathematical evidence remains distinct from a missing computational realization. CAS prepares these observations during authorized session execution; the notebook's retained completion/inspection lookup reads the committed observations without reconstructing mathematics or invoking computations. **Acceptance:** freshly compile the adapter against the actual notebook002 T008 publication; the documented `--prelude-module` / `NBDSL_PRELUDE` selection loads it, executes a genuine CAS cell, commits its returned live value and permits later use; failure, cancellation, drain and close obey the published session contract. Preserve T162's complete executable-plus-ordered-argv invocation and exclusive engine selection through the actual plugin/session; independently qualify modular/classic Sage handshake plus a registered operation, invalid explicit selection despite ambient availability, preserved dependency errors and no-serving rejection using the completed notebook002 T008 generic worker and native089 T006's final tuple. Run these complete adapter-launch controls before publishing the compatible adapter/API revision. Notebook002 T001 then repeats the controls through the actual installed kernel/plugin path; its later completion is not an input to this adapter publication. **After:** T172, T153 and the completed notebook002 T008 producer. These adapter controls consume the actual core C13 session and committed observations; the four later workflows are delivered by T176 to notebook002 T006, not an additional prerequisite of this adapter. **Consumer:** notebook002 T001–T007, then T055 verifies the complete integration."
    acceptance = "The complete requirement in the description."

### Unit 169: T178

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/FullExtensionAcceptance.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T178 id = "T178"
    order = 177
    prerequisites = ["T172","T052","T053","T054","T176"]
    requirements = ["FR-002","FR-015","SC-005"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/FullExtensionAcceptance.lean baseline v1.additional.arithmetic.integer` executes T176's fixed 17−29=−12 statement through the actual published baseline consumer, with its real selected ℤ operations and native result. The entire original applicable baseline must pass before publication; this single feedback check is not that acceptance. **Prerequisites:** completed T052/T053/T054 fixed-corpus, source-reading, set/session, lattice/RX and full RX-LIFT acceptance; T176's four direct-session workflows; and separately completed notebook002 T006's installed 17 assertions plus complete lifecycle/cancellation/inspection/stale-owner controls. Consume the actual built and published compatible formal, contract, native, CAS and notebook revisions used for those results. **Delivery:** implement and independently qualify all original pre-extension generic reading, structural lookup, admission, execution and retention obligations on this entire applicable V1 baseline, using T003's unchanged semantic contract and the existing common evaluator. T003's broader aggregate closure remains due; its completion and all 149 category versions are not prerequisites. Resolve and test the required current compatible inputs before freezing, preserve all prescribed positive/negative/provider/environment controls and original budgets, and repair any missing behavior at its real owner before publication. Source authority is [the original specification and tasks at db211fb](https://github.com/dzackgarza/lean-cas-dsl/tree/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/specs/001-categorical-research-language), especially FR-015/023/024/031/032, SC-005/008 and T105–T107's baseline delivery conditions, and [the clarified baseline and extension rules](https://github.com/dzackgarza/lean-cas-dsl/issues/24#issuecomment-6586827500). This is the original applicable V1 baseline, not the separately deferred stronger full-B0 or research/parity catalogue. **Complete acceptance/publication:** `lake env lean --run tests/checked/FullExtensionAcceptance.lean baseline` qualifies the complete applicable B; its single-case focused mode cannot close this task. The same published tuple actually passes every applicable fixed question, reading, continuation and control, including all 153 permanent and 134 positive extension assertions with the original negative/control inventory, full required RX-LIFT and same-tuple installed notebook. Freeze the actual kernel, released contract/API, accepted mathematical inputs, registrations/profile, old objects/leaves/consumer, source/runtime configuration, and unchanged questions/expected relations as B. Supply those exact immutable sources and actual results to the separately assigned full-trial formal and native authors. Their new choices and additive contributions E begin only after this completed publication. A historical build-record script, an unexecuted inventory, or a freeze without the actual full qualification cannot close T178. T177 separately owns the original T076/T078–T082 independent growth, old-meaning and replacement trials, and T055/T056 retain T108's final assessment; none is asserted complete merely by qualifying B. The frozen B remains unchanged during T177 and notebook002 T007; an affected baseline repair requires actual requalification and a fresh independent choice under the original rules."
    acceptance = "The complete requirement in the description."

### Unit 170: T181

Paths: tests/checked/FullExtensionAcceptance.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T181 id = "T181"
    order = 178
    prerequisites = ["T172","T178"]
    requirements = ["FR-009","FR-010","SC-004"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/FullExtensionAcceptance.lean source-check new-construction` checks the one independently fixed new-construction question, its exact dependent input and mathematically justified expected relation against the actual selected definition source, without executing an affected native primitive. The complete source-fixation acceptance below remains mandatory. **Independent owner and inputs:** assign the protected CAS source author separately from the kernel/current-consumer, formal-contribution and native-provider implementers. After completed T178, consume the exact immutable B and all nine completed formal005 definition/statement children T373/T375/T377/T379/T381/T383/T385/T387/T389, including their actual independently chosen declarations, complete dependent telescopes and source-defined propositions. These are existing typed mathematical inputs; their separate proof/publication children and full T391 remain due, but are not prerequisites for fixing questions from the already complete definitions. No candidate native implementation, result, protected baseline answer or T177 outcome supplies the new expectations. **Complete source delivery:** materialize the single authoritative protected trial inventory at the existing `tests/checked/FullExtensionAcceptance.lean` owner. Fix every original prescribed question, literal public-session source, admitted dependent input, exact expected mathematical value/relation or failure stratum, and required subsequent map/result/lift observation for all nine mechanisms, both growth directions and every original replacement/removal/ambiguity and negative control. Use the independently selected mathematical sources and their explicit equations/derivations; the source author must justify each expectation independently of the implementation under test. Select and fix the replacement trial's complete existing B interface and its public comparison criteria under the original independent-author rules; supply that permitted public interface to the replacement author, without supplying the protected question, input or expected answer. Do not preselect future mathematics in this plan, weaken an admitted domain, replace a complete continuation by a terminal invariant, copy an exposed finite-core/RX fixture, or maintain a second oracle inventory."
    acceptance = "The complete requirement in the description."

  **Complete fixation check:** `lake env lean --run tests/checked/FullExtensionAcceptance.lean source-check` checks the entire fixed inventory through the existing check owner. It must reject a missing original mechanism/control/continuation, an unresolved or mismatched declaration/source identity, an ill-typed dependent input or endpoint, an expectation that differs from its independently fixed mathematical relation, or a question lacking its required source justification. Bind each literal question to the actual typed declarations and selected inputs from B and the completed definition children; preserve the entire stated operation and its later observations. This mode checks and fixes no answers from native output, does not run the candidate provider or the later trial, and cannot substitute for the full formal proofs or T177 execution. Check the actual source identities and author/exposure restrictions, including that E was chosen only after B and that no affected native contribution has been used to establish the expectations. Freeze the protected source bytes and mathematical input identities through the existing immutable source/evidence boundary. The handoff to affected implementation authors contains only the completed T181 identity, exact B/public mathematical/interface identities, and confirmation that the complete protected source was fixed before their work; it does not disclose protected questions, dependent inputs, expected relations, old acceptance outcomes or a query endpoint for them. Native090 T001 and T002 consume this completed non-oracle handoff plus their own existing complete public API prerequisites before affected implementation or qualification. T002 remains independent of T001. Any other affected contribution consumes the same completed fixation rather than choosing a later convenient question. T177 subsequently executes these exact sources unchanged after the actual formal/native publications; Notebook007 follows its complete result. Invalidating B, a selected mathematical interface or fixed expectation requires the original requalification/fresh-choice/refixation rule and does not authorize editing an answer to fit a candidate. This task closes complete source fixation only, not any formal proof, native provider, trial execution or final assessment.

### Unit 171: T177

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/FullExtensionAcceptance.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T177 id = "T177"
    order = 179
    prerequisites = ["T172","T178","T181"]
    requirements = ["FR-002","FR-009","SC-004"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/FullExtensionAcceptance.lean new-construction` executes the single independently fixed composed old operation on the independently chosen new construction supplied by formal005 T373/T374 and native090 T001/T003. Completed T181 fixes that exact complete question, dependent input and expected mathematical judgement after B and the independent mathematical choices, before affected contribution implementation; execute its immutable protected source unchanged, and the old kernel/consumer implementer cannot choose it. Full acceptance remains every prescribed original trial and control. **After:** completed T178's actual full applicable baseline freeze and T181's complete independent source fixation, [formal005 T373–T391](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/005-catalogue-foundation-and-release/tasks.md), and [native090 T001–T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/090-independent-extension-trials/tasks.md). Assign separate receiving implementers: fresh construction and generic-operation authors at the formal owner, actual new-primitive and independently selected replacement-provider authors at the native owner, and an independent CAS acceptance author/assessor. **Formal delivery:** T373/T374 supplies the new construction and old-operation interface/laws; T375/T376 the independently chosen generic operation on old eligible objects; T377/T378 group-valued results; T379/T380 classifier/refinement; T381/T382 competing routes and selected comparisons; T383/T384 reindexing; T385/T386 nonidentity presentations; T387/T388 binders/admission; T389/T390 complete structured results/lifts. Each pair has its own definitions/action-interface child and complete proof/publication child; T391 publishes their full checked conjunction. Actual definitions stay at their mathematical generating owners, with universally quantified declared domains, dependent public inputs and real action/continuation laws. **Native delivery:** native090 T001 implements only the new category's actual primitive obligations against that released interface; T002 independently implements an existing frozen B interface in a replacement provider; T003 completes native conformance and publication, explicit replacement selection and the two-provider ambiguity controls. Derived-operation/classifier/reindexing/binder/lift cases gain no new native ports or special-case registrations. Neither receiving owner waits for this consumer or notebook002 T007."
    acceptance = "The complete requirement in the description."

  **Complete original acceptance:** `lake env lean --run tests/checked/FullExtensionAcceptance.lean trials` runs the entire original trial inventory below, including all nine mechanisms and provider replacement/removal/ambiguity controls. Implement this explicit complete mode at the existing `tests/checked/FullExtensionAcceptance.lean` check owner, using the original db211fb FR-012/014/015/023/024/031/032, SC-005/008 and T076/T078–T082/T108 rules and [the independent-author clarification](https://github.com/dzackgarza/lean-cas-dsl/issues/24#issuecomment-6574992901). Execute every original mechanism above, both directions of growth, complete selected questions and old-meaning/reading invariance, actual provider replacement/removal/ambiguity controls, protected negatives and full returned-map/structured-result/lift continuations through the genuine checked/public session. A terminal value or protocol peer cannot substitute for the complete mathematical operation. Preserve all original source identities/selection rules, domains, expected relations, admission/failure strata and applicable budgets; finite C10–C12 do not close this task.

  Compare the exact frozen B sources and runtime inputs before and after the trials. Permit only the separately identified additive E at the public extension boundary; any accommodating kernel, old object/leaf/consumer, contract/schema/decoder/helper, generic mechanism or dependency change invalidates the affected trial. New structural categories acquire old operations by actual public composition, while a newly checked generic definition executes on old eligible values with unchanged primitive registrations. If the general mechanism needs repair, keep this task open, perform the actual owner repair, requalify T178 and make the genuinely fresh independent choices/reruns required for affected mechanisms. Do not preselect convenient replacements, relabel a finite witness as the full trial, or add an unconditional duplicate oracle inventory. Original T108 permits reuse only when every relevant source and hypothesis remains unchanged.

  **Publication and consumer:** publish the exact independently authored trial sources and fixed expectations, formal/native compatible revisions, full actual harness invocation/results, B-versus-E source comparison and independent assessor outcome for notebook002 T007. That separate notebook implementer executes these actual supplied trials through the installed CAS plugin, without substituting a local harness or reconstructing source. T055/T056 retain final installed/whole-product assessment and the complete original scope. The existing no-argument FullExtensionAcceptance command at T056 retains its broader whole-product/FR-012 obligations; neither the baseline nor trials mode waits for completed T056. These named modes are required implementation outputs, not claims of an already implemented harness.

### Unit 172: T055

Paths: CasElaborator/Notebook.lean, lakefile.lean, lake-manifest.json, README.md, tests/checked/NotebookPublicSession.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T055 id = "T055"
    order = 180
    prerequisites = ["T172","T176","T173","T178","T177"]
    requirements = ["FR-008","FR-009","SC-004"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/NotebookPublicSession.lean`; the fixed validation requirements and the complete acceptance below are cumulative. Covers FR-008. **Receiving work:** [lean-jupyter-kernel feature002 T001–T007](https://github.com/dzackgarza/lean-jupyter-kernel/blob/fc7f146ecd6ee30bae5ae60c669bdb4e51457e7d/specs/002-cas-public-session/tasks.md), by a separate notebook implementer; requires T173, T176, completed T178/T177 and notebook002 T007 with the complete session/workload prerequisites below. **Integration:** Integrate the actual Lean session with lean-jupyter-kernel at its owner. Run the live multi-cell notebook, at least four connected real-engine workflows across three areas with [all 17 original connected assertions](quickstart.md#original-connected-notebook-sources) at their pinned source revision, complete actual lifecycle/cancellation/inspection and stale-owner controls. Consume T178's independently qualified full applicable frozen baseline and T177's complete original independently chosen extension and replacement trials, then assess them through the actual installed notebook with zero accommodating edits. Reuse earlier evidence only when every relevant source and hypothesis is unchanged; affected changes require the prescribed fresh choice, refreeze and rerun. In the frozen extension trials exercise both directions of FR-009: a new structural category reaches an unchanged old consumer, and a newly checked derived definition runs on old eligible values with unchanged primitive registrations. Fix the general mechanism when a trial exposes a gap; no weakening of the trial (SC-004)."
    acceptance = "The complete requirement in the description."

### Unit 173: T056

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/FullExtensionAcceptance.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T056 id = "T056"
    order = 181
    prerequisites = ["T172","T055"]
    requirements = ["FR-001","FR-002","FR-012","SC-005","SC-006"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/FullExtensionAcceptance.lean`; the fixed validation requirements and the complete acceptance below are cumulative. Covers FR-001 and FR-002. **Additional receiving work:** [leaves000 T002–T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/000-feedback-loop/tasks.md) delivers the specified hook and CI/timing integration using its named shared owners. Engineering starts when its actual prerequisites permit, alongside core work; the full T056 mathematical trial and product closure remain after T172. [contract001 T035](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/c3b1dfce5795f34a017f38fa40c5f62904389f60/specs/001-released-contract-v2/tasks.md) separately adopts that shared normalized durable timing history for the actual protocol harness after its T003 and the AI/QC releases; raw local diagnostics are not its retained history. This contract child does not block T172. Complete T056 requires the actual completed leaves000 T003 and contract001 T035 integration results after AI000 T003 independently qualifies and publishes their complete prerequisite tuple. **Higher receiving work:** A separate lean-categories implementer completes [formal005 T204–T209 and T213–T372](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/005-catalogue-foundation-and-release/tasks.md) under [the fixed higher statements](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/005-catalogue-foundation-and-release/higher-obligations.md) after T172; consume T209 and check `CasCatalogue.HigherChecks.fullFR012Publication` through the local checked client. T217 proves the generic comparison independently; T220–T368 prove every exact version-specific reduction, and T209 consumes the complete conjunction. These later comparisons do not block the ordinary version releases. The exact model, classifier, ordinary-realization, compositional-adequacy and derived-comparison requirements remain cumulative. **Original acceptance:** Establish the original independent complete-reading/meaning invariance, the FR-012 higher-universe realization/adequacy requirements, primitive correctness assessment, generic composition/continuation preservation and actual whole-product delivery obligations separately (SC-005). Run the complete original 99-root 3×3 kernel workload within 60s and the full RX-LIFT 22-binding workload within the original shared 200000 heartbeats budget. Publish one reproducible compatible tuple and run full baseline acceptance and normal tests at the owners; maintain the original focused-feedback budget (SC-006). All original later full-B0/parity/client/deployment and recovered research-consumer obligations remain due as stated in spec.md and [#7](https://github.com/dzackgarza/cas-dsl/issues/7), [#8](https://github.com/dzackgarza/cas-dsl/issues/8), [#9](https://github.com/dzackgarza/cas-dsl/issues/9) and [#10](https://github.com/dzackgarza/cas-dsl/issues/10)."
    acceptance = "The complete requirement in the description."

  **Implementation-linked proof and parity closure:** Check the actual safety/evaluator/session-preservation theorems at their implemented definitions and complete coverage of the demanded checked expressions, dependent intermediates and grounded derivations across every required version under the execution contract. Run the checked core proof imports on the full compatible tuple and the complete FullExtensionAcceptance; the conditional theorem is independent of formal T217 and of native correctness evidence. Complete the existing full-B0/Sage parity source inventory and classification under #19 and its receiving obligations as specified in category-versions.md, preserving all actual original parity questions and downstream scope.


Use native Spec Kit implement/converge and the existing Frontier Simplify
extension. Continue actual category and kernel work; do not build administrative
milestone machinery or evidence ledgers.

## Closure of the complete original interface and kernel obligations

### Unit 174: T001

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CompleteCatalogue.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T001 id = "T001"
    order = 182
    prerequisites = ["T172"]
    requirements = ["FR-012","FR-013","FR-005"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean tests/checked/CompleteCatalogue.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Higher receiving work:** A separate lean-categories implementer completes [formal005 T204–T209 and T213–T372](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/005-catalogue-foundation-and-release/tasks.md) under [the fixed higher statements](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/005-catalogue-foundation-and-release/higher-obligations.md) after T172; consume T209 and check `CasCatalogue.HigherChecks.fullFR012Publication` through the local checked client. T217 proves the generic comparison independently; T220–T368 prove every exact version-specific reduction, and T209 consumes the complete conjunction. These later comparisons do not block the ordinary version releases. The exact model, classifier, ordinary-realization, compositional-adequacy and derived-comparison requirements remain cumulative. **Closure:** T160–T161 establish the initial core declarations; the exact formal children linked for each later category establish its full remaining domain. Verify their completion and the independent acceptance contract for the whole original obligation below. Fix the literal DSL and independent acceptance inputs before implementation. Use contracts/dsl.md, the unchanged 32 original files, the retained session cases and the category-version source cases. Check the syntax and mathematical meaning against all originals; preserve the expected relations and negative strata. Establish one shared compatible Lean/Mathlib tuple. Complete the exact initial formal prerequisites of the finite interface in frontier A at lean-categories (including the selected subobject/predicate routes and actual finite graph maps). Use tests/spike and its independent mathematical requirements; complete their formal declarations and actual admissions before implementing the affected ports. Preserve all original questions and the actual selected continuations. Correct false or ambiguous historical expectations mathematically, not by adapting the oracle to the implementation. Establish the actual higher interface and scoped ordinary realization of FR-012 at the formal owner; retain the original higher-mathematics adequacy obligations. Establish FR-013's ideal/presentation, finite-family arity and rank comparisons before the corresponding algebraic workloads use them. Establish derived constructions, structural routes, chosen-data classifiers and their dependent signatures at lean-categories; do not turn derived mathematical definitions into leaf obligations (FR-005/009). The formal declarations of the restored readings and of the thirteen catalogue decisions in the [concordance](research.md#formal-catalogue-decisions-stated-at-the-formal-owner) belong to [lean-categories#262](https://github.com/dzackgarza/lean-categories/issues/262)."
    acceptance = "The complete requirement in the description."

### Unit 175: T002

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CompleteInvocation.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T002 id = "T002"
    order = 183
    prerequisites = ["T172"]
    requirements = ["FR-002","FR-005","FR-009"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CompleteInvocation.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Closure:** contracts002 T001–T009 and leaves089 T001–T008, in the [release order](plan.md#repository-ownership-and-handoff), and T162/T172 establish the initial usable release; contracts001 retains its later full-domain tasks. Consume the complete released interface required by all original workloads. Complete, test and release the actual typed kernel–leaf contract at lean-cas-dsl-leaf-contracts, including the binding used by the first real engine, then pin the released compatible revision. Use the existing Lean connection and framed stdio, no second host runtime. Establish the real Lean client ↔ first real category call, including the finite computation and actual Core(Sets) cardinal transport specified in frontier A, retained result use, exact input/output shapes, failure strata, malformed reply and lifecycle. Use the selected initial finite category interfaces in the finite core witness and T163–T168; candidate interfaces are co-developed before the ordered publication at T172. No protocol freeze is claimed until those executable checks pass."
    acceptance = "The complete requirement in the description."

The high-priority development-feedback obligation is owned by
[#16](https://github.com/dzackgarza/cas-dsl/issues/16) and co-developed
with the first real category slice and [lean-categories#248](https://github.com/dzackgarza/lean-categories/issues/248);
see FR-011 and the quickstart. T171 makes the actual agent edit/check/consumer
loop work before substantial dependency growth; do not wait for the final
acceptance corpus or count an installed tool as delivery.

## Complete common kernel obligation

### Unit 176: T003

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, tests/checked/CompleteKernel.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T003 id = "T003"
    order = 184
    prerequisites = ["T172"]
    requirements = ["FR-004","FR-007"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/CompleteKernel.lean`; the fixed validation requirements and the complete acceptance below are cumulative. **Closure:** T163–T170 implement the generic core before broad mathematics. The later integration tasks exercise every remaining original typed form and continuation through that same mechanism. Verify the complete original requirement below; this is not permission to defer the core until those consumers. Implement the common Lean kernel in CasElaborator/ using the actual typed upstream declarations. Co-develop the first persistent checked Lean invocation/session API with T002 and the first finite category leaf, run their real computations, and freeze and pin the jointly tested contract before extending this same API to subsequent category versions. Implement complete generic reading, typed catalogue loading and source-dependent admission/registered proof discharge, exact first-binding structural resolution and whole-family comparison or permitted designation, generic execution of upstream checked derived definitions (no mandatory additional registration or name-specific execution case), constructor-functor object/map actions, numeral/literal maps, selected occurrence/refinement/choice context (data-model.md: Binding.Occurrence ID is unique within the session generation; Selected structure retains references to the actual occurrences), dependent endpoints, limits/colimits with actual legs and mediators, including the source/image diagram and apex/leg transport of a created limit in T007/T011, natural cells and fibration maps, prescribed lift sequences with all earlier outputs, parameterized constructors and binders (the binder operations `ComputationRef.binder` of [formal feature001 T027](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/001-catalogue-inputs-for-the-cas/tasks.md) and the finite and analytic binder requests of [contracts001 T029/T030](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/c3b1dfce5795f34a017f38fa40c5f62904389f60/specs/001-released-contract-v2/tasks.md), retaining the selected bound map, its domain and the formal admission), lazy/callable/indexed values, exact realization selection and typed reply admission. Keep contexts and live handles atomic, handle failure, cancellation, close/restart, capture ownership and deferred use without replay. Provide inert discovery/inspection and mathematical rendering. After the direct runtime path works, implement generic elaboration of the fixed DSL over that API and the selective public .cas acceptance driver and normal test recipes. Test the actual reading/dispatch/continuation mechanism separately from numerical correctness. Consume the contract's shared InterfacePort and Manifest.admit over the actual resolved typed port data. The contract's declaration-only reference already exports accepted formal signatures and structural owners without a kernel. Co-develop the concrete typed port descriptions and their publication probe with T002; export that very admission relation through InterfacePort.publication. The probe may live in the contract workspace or the direct Lean client; it does not depend on the surface kernel. Check exact category/version/pair mismatch, two competing registrations, domain restriction, preferred-route validation and atomic rejection before freezing the first real interface (T002). At the first finite core/diagram workload, exercise independent selections of the same checked construction, an alias and repeated projections with a controlled peer returning distinct handles; assert exact subsequent selected inputs and reuse for aliases/projections (FR-004, FR-007). Do not use expression equality or endpoints as occurrence keys. Use the real finite core regression in T005 for the mathematical composition and admission. No imported archived kernel. No mathematical category, port implementation, engine dependency, name table or duplicate contract belongs in the kernel. Establish their generic operation in T163–T170 before T172; every later category-version workload must use that same mechanism. Complete the additional original typed domains and continuations through their named downstream integration tasks."
    acceptance = "The complete requirement in the description."

## Full B0 and Sage parity

[#19](https://github.com/dzackgarza/cas-dsl/issues/19) keeps the full-B0 and Sage-parity scope that the [spec Assumptions](spec.md#assumptions) retain. Its programme runs inventory → classification → execution. The inventory (T190) consolidates the existing Sage enumerations by static analysis of the pinned source, docstrings and stubs, launches no Sage, and depends on no earlier task; the classifications (T191, T192) take only its snapshot and the lean-categories catalogue and follow it alone; the execution (T193) follows the baseline qualification T178. The programme gates no earlier task.

### Unit sage-functionality-inventory: T190

Paths: scripts/sage_inventory_consolidate.py, scripts/sage_functionality_inventory.py, scripts/sage_functionality_inventory.pyi, scripts/README.md, justfile, :(glob)data/sage-functionality/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T190 id = "T190"
    order = 185
    prerequisites = []
    requirements = ["spec.md#assumptions"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Owning issue: [#20](https://github.com/dzackgarza/cas-dsl/issues/20); its Requirements and Acceptance sections are the complete requirement, under the parent [#19](https://github.com/dzackgarza/cas-dsl/issues/19). **Focused check:** `uv run --script scripts/sage_inventory_consolidate.py check` (the #20 fixtures over the committed snapshot), and the regeneration of `data/sage-functionality/README.md` reproduces the committed snapshot byte for byte from the source revisions in `sources.json`. **Order:** #19 orders its programme inventory → classification → execution, so this inventory precedes T191, T192 and T193. It depends on no earlier task: it starts from the existing enumerations, not from the engine baseline. **Local work:** consolidate the existing enumerations with the thin adapter `scripts/sage_inventory_consolidate.py`: the lean-sage-port `sage-inventory index` output (base rows from the `.py`/`.pyx` source), the sage-stubs stubs (signatures), the research `sage.categories` 10.9 census (categories, axioms, aliases, functorial constructions), the research lattice method checklist, and the source pass (`source_observations`) of the vendored raw observer `scripts/sage_functionality_inventory.py` on the same Sage checkout as the index, for the file manifest with its exclusions and diagnostics, `.pxd`/`.pxi` declarations, lazy imports, alias, import, value and attribute bindings, receivers, dispatch owners, every overload and the construction candidates. Each source keeps its Sage version as provenance; rows from different versions are joined by `<module>:<qualified name>`. Commit the snapshot and its documented schema and ID rules under `data/sage-functionality/`. The inventory is static analysis: a member that its class only inherits is resolved through the class's source bases (`inherited-from`), and no running Sage is launched. Record source facts only. Mathematical meaning, routes and category correspondence belong to T191 and T192."
    acceptance = "Each box of the Acceptance section of #20 is met, with its evidence linked on #20."

### Unit sage-operation-classification: T191

Paths: scripts/sage_classification_consolidate.py, scripts/README.md, justfile, :(glob)data/sage-functionality/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T191 id = "T191"
    order = 186
    prerequisites = ["T190"]
    requirements = ["FR-001","FR-009","spec.md#assumptions"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Owning issue: [#21](https://github.com/dzackgarza/cas-dsl/issues/21); its Requirements and Acceptance sections are the complete requirement, under the parent [#19](https://github.com/dzackgarza/cas-dsl/issues/19). **Input:** the committed T190 snapshot. **Work:** for each inventory row, state the operation under its hypotheses against the lean-categories catalogue, or give that owner the precise missing input. Then relate the callables to it many-to-many, recording the supported input fragment of each correspondence, under the rulings of #21. A missing declaration or derived definition is completed at lean-categories by its separate implementer ([category-versions.md](category-versions.md#recovery-and-completion-target)). The classification is recorded beside the T190 snapshot; it is not a parallel registry."
    acceptance = "Each box of the Acceptance section of #21 is met, with its evidence linked on #21."

### Unit sage-construction-classification: T192

Paths: scripts/sage_classification_consolidate.py, scripts/README.md, justfile, :(glob)data/sage-functionality/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T192 id = "T192"
    order = 187
    prerequisites = ["T190"]
    requirements = ["FR-001","FR-004","FR-009","spec.md#assumptions"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Owning issue: [#23](https://github.com/dzackgarza/cas-dsl/issues/23); its Requirements and Acceptance sections are the complete requirement, under the parent [#19](https://github.com/dzackgarza/cas-dsl/issues/19). **Input:** the committed T190 snapshot. **Work:** for every construction class and attachment or receiver variant, state it under its hypotheses, state its result and next use (defining maps, lifts, universal data, coherent comparisons), cite the accepted declarations or file the precise missing input with its owner, and relate the implementations, under the rulings of #23. The classification is recorded beside the T190 snapshot; it is not a parallel registry."
    acceptance = "Each box of the Acceptance section of #23 is met, with its evidence linked on #23."

### Unit b0-and-sage-execution: T193

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**, :(glob)data/sage-functionality/**, tests/category-versions/b0-remaining.cas, :(glob)tests/category-versions/sage-parity/**, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T193 id = "T193"
    order = 188
    prerequisites = ["T172","T178","T191","T192"]
    requirements = ["FR-001","FR-002","FR-005","FR-006","spec.md#assumptions"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Owning issue: [#22](https://github.com/dzackgarza/cas-dsl/issues/22); its Requirements and Acceptance sections are the complete requirement, under the parent [#19](https://github.com/dzackgarza/cas-dsl/issues/19). It executes both outcomes of #19: every K1–K14 question and later use of the [historical B0 denominator](category-versions.md#exact-historical-b0-denominator-and-disposition), including the 26 K13 IDs, and the classified Sage computations of T191 and T192 with their source accounting. **Inputs:** the T190 snapshot, the T191 and T192 classifications, the released contract and registrations, and the unchanged execution reports. The independent acceptance owner brings the remaining B0 questions, diagnostics and protected negatives over unchanged into `tests/category-versions/b0-remaining.cas`, beside the recovered positives, and fixes each classified Sage question and its expected result under `tests/category-versions/sage-parity/`, before the runtime work on them begins. Leaf authors receive only the public contract and operation identities."
    acceptance = "Each box of the Acceptance sections of #22 and #19 is met, with its evidence linked on #22 and #19."

## Retained logging, client and research-session scope

T185, T186 and T187 deliver the original issues lean-cas-dsl#8, #68 and #13, which the [specification](spec.md#assumptions) keeps outside the first slices. They follow the complete product acceptance. T187 is last because it waits for a research session.

### Unit execution-trace: T185

Paths: lakefile.lean, lake-manifest.json, :(glob)CasElaborator/**, README.md, tests/checked/NotebookExecutionTrace.lean, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T185 id = "T185"
    order = 189
    prerequisites = ["T172","T055","T056"]
    requirements = ["FR-008","spec.md#assumptions"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `lake env lean --run tests/checked/NotebookExecutionTrace.lean summary` evaluates T176's fixed statement `let arithmetic_integer := 17 - 29 in ℤ` with the summary trace option enabled for that one command. It checks the unchanged result −12 in ℤ, one summary record with the request and occurrence identity of that statement, and no detail record. The complete acceptance below is cumulative. Owning issue: [#24](https://github.com/dzackgarza/cas-dsl/issues/24); its Requirements section is the complete requirement. **Local work:** register the two trace classes in the kernel's command layer with Lean's `registerTraceClass`, with inheritance disabled. Emit each record from the actual completed request and execution occurrence, at the stage where its fact becomes known. Scope with `set_option` and `set_option … in`. Display through the `execute` diagnostics of lean-jupyter-kernel. Document the four option states and the cell and notebook scope controls in README.md. **After:** T055's delivered live notebook and T056. The trace classes are kernel source: T177 compares the frozen sources of T178 before and after its trials, and T055 reuses that evidence only while the relevant source is unchanged. **Acceptance:** each box of the Acceptance section of #24 through a real notebook: all four option combinations, a lexical per-cell override, a persistent setting followed by disable, a failing or cancelled cell that changes a persistent option, the unchanged retained binding and dispatch count with logging enabled, and zero CAS dispatch and zero recovery from native inspect and completion."
    acceptance = "Each box of the Acceptance section of #24 is met through a real notebook, with its evidence linked on #24."

### Unit typed-python-client: T186

Paths: :(glob)python/cas_client/**, pyproject.toml, uv.lock, README.md, :(glob)records/timing/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T186 id = "T186"
    order = 190
    prerequisites = ["T172","T055"]
    requirements = ["FR-007","spec.md#assumptions"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "**Workflow-owned focused semantic check:** `just test-file python/cas_client/tests/test_direct_image.py`: one finite-subset direct image f[S] through the real worker and engine, with a later use of the returned reference. The independent acceptance author fixes f, S and the expected image from the accepted construction before implementation. The complete acceptance below is cumulative. Owning issue: [#26](https://github.com/dzackgarza/cas-dsl/issues/26); its Requirements section is the complete requirement. **First:** record on #26 which research consumers still need the client, as its caveat requires: research#606 is closed as not planned, and the named current consumer is `_FinitePowerSetFunctor` in sage-extensions `set_constructions.py`. **Local work:** a thin typed client in python/cas_client/ over the `WorkerClient` of lean-jupyter-kernel (`start`, non-ledgered `execute_at`, `restart_fresh`, `shutdown`) and the released public contract. Requests use the operation, argument and reference records of the contract, and the codecs come from the contract. The kernel is the one state owner; the client holds transport IDs, the snapshot and opaque references. Snapshot-mutating calls are serialized through the live worker session. **After:** T055's delivered public session; the live notebook and the client consume the same session. **Acceptance:** each box of the Acceptance section of #26, on the delivered worker and a real engine."
    acceptance = "Each box of the Acceptance section of #26 is met on the delivered worker and a real engine, with its evidence linked on #26."

### Unit research-session-harvest: T187

Paths: specs/001-categorical-research-language/research.md, :(glob)docs/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T187 id = "T187"
    order = 191
    prerequisites = ["T172","T055"]
    requirements = ["spec.md#assumptions"]
    evidence = {"pending":"Workflow-owned result of this task's focused check and complete stated acceptance at its commit."}
    goals = []
    description = "Owning issue: [#25](https://github.com/dzackgarza/cas-dsl/issues/25); its Requirements section is the complete requirement. **Input:** the first completed genuine researcher-led session through the delivered research-facing path. **First:** record on #25 which delivered path counts, the live notebook of T055 or the typed client of T186: the archived issue named the consumer path of lean-cas-dsl#68, and its driver research#606 is closed as not planned. With no such session, record that one time on #25 and wait. A repeated empty harvest, a synthetic harness, a transcription of the specification and an implementation-authored demonstration do not supply the session. **Record,** for each demand of the session, with refusals and failures: the verbatim question or cell locator, the selected inputs and structures, the intended next use, the actual result or refusal, its mathematical statement (diagram, morphisms, selected structures and the universal or higher-coherent construction that it needs), and a disposition that names its existing owner: absent accepted mathematics to lean-categories, a failure to express or compose a declared construction to the kernel, an unavailable computation on the supplied presentation to the leaves, a transport defect to lean-jupyter-kernel. The record is on #25 and in [research.md](research.md). **After:** T055. This unit is last in the list: it waits for a session and comes before no other unit."
    acceptance = "Each box of the Acceptance section of #25 is met: the session artifact is identified by revision, origin, runtime tuple and complete cell or question order; each demand has its mathematical statement, its observed result or refusal and its owner-assigned disposition; each gap that needs implementation is filed or linked at its owner."
<!-- itree-task-document:v1:end -->
