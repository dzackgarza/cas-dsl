# Tasks: Categorical Mathematical Research Language

**Input:** [spec](spec.md), [plan](plan.md), [transport contract](contracts/functorial-transport.md), [literal DSL](contracts/dsl.md), [public contract](contracts/execution.md), [complete category domains](category-versions.md), and [receiving task map](owner-tasks.md).

Task IDs are stable. Work in the list order below, subject to the explicitly named prerequisites; task numbers are identifiers, not a numeric sort. **T172 is mandatory before substantive downstream mathematics and whole-product acceptance.** Engineering prerequisites for the core, including focused checks, staged/outgoing hooks and current-core CI, are co-developed from M0 at their actual owners. Independent shared timing work follows its own prerequisites and does not become a new T172 dependency. Within a milestone, independent owner work may proceed concurrently only when its actual prerequisites and file ownership permit it. The small leaves used by T160–T172 have an exact declared witness domain and do not complete the later broad category versions.

A task requiring another repository is assigned to a separate implementer there, against the linked local spec and child tasks. The cas-dsl worker implements its own public integration and consumes the resulting accepted revision. The parent remains incomplete until those children and the local acceptance all succeed. [owner-tasks.md](owner-tasks.md) identifies the complete correspondence; it is a link map, not another queue.

The [checked dependency graph](core-dependencies.dot) ([rendering](core-dependencies.svg)) models the core prerequisites and release order. It adds no completion state. The task checkboxes remain authoritative.

Each unit's private commit and milestone-push recipes are the existing `just test-commit` and `just test-push`. The task's complete stated mathematical/public acceptance is required in addition; a syntax/source-cap gate cannot replace it. Original acceptance sources are run-only for implementing workers. Missing generic behavior is repaired in the kernel; mathematical declarations and native algorithms stay at their named owners.

## Core transport gate

T160–T172 implement FR-003, FR-005, FR-009 and FR-015 under SC-007; the exact observable requirements are C01–C14 in the transport contract. Their initial finite cardinality regression also preserves the applicable original SC-001 obligation.

## M0: public source APIs and target constructors

### Unit 1: T160

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, CasElaborator/Catalogue.lean

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T160 Consume the initial checked public finite and pointed interfaces in the kernel's existing typed catalogue dependency. **External work:** lean-categories feature010 T001–T003 and T011, by its own formal implementer; contracts002 T001 consumes the same declarations. **Local work:** establish the compatible Lean/Mathlib tuple, consume the existing ComputationRef with formal010's exact ObjectId extension, and load the actual category/object/map/constructor declarations and their finite-domain hypotheses (including C14's fixed two-point coslice), including finite Core(Sets) isomorphisms with inverse laws and finite cardinal action for the retained regression, and expose them to the direct checked client. **Acceptance:** the client checks the exact source/target types and every constructor argument against its public producer, including the empty-source case. The initial publication also exposes the existing generic Arrow constructor and source/target/defining-map/square-component APIs, or checked derived bodies grounded in the initial primitives; T010 cannot add a hidden post-freeze primitive. The FinPointed-specific new source publication remains separate until the trial. No hand-authored category/port signature table or native representation is semantic input. **Paths:** lakefile.lean, lake-manifest.json, lean-toolchain, CasElaborator/Catalogue.lean and the focused checked-interface acceptance. **After:** the named formal declarations.

### Unit 2: T161

Paths: CasElaborator/Catalogue.lean, CasElaborator/Checked.lean, :(glob)tests/core-transport/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T161 Admit constructor and functor definitions solely from guaranteed public source APIs. **External work:** formal010 T004–T008/T011. **Local work:** consume `checkedComputationDerivations` and its actual whole-family Lean `Expr` templates, typed prerequisites and equality proofs at the registered chosen-sum/product family. The comparison to Mathlib's Option model is a natural isomorphism, not equality of the different carrier types. Check source-domain and computational closure from the ordered slots and public computational heads resolved to exact checked references in that same body, expanding transparent helpers and rejecting any remaining unregistered/private computational leaf before a native call. A method and functor can share a Lean declaration Name. Require a unique authoritative tagged ComputationRef from the typed publication or an applicable upstream identity/comparison preserving the complete operation; otherwise use the existing exact-reference typed slots, never name/type/order/provider inference or counting currently loaded matching Names. Adding an alias must not reinterpret an addressed call. The current slot-use check alone does not establish closure. Preserve law-bearing functor/cone definitions and erase proof/type computations only after checking; no second recipe table or expression language. **Acceptance:** the free-pointing and forgetting actions type-check for the whole admitted finite category, including source objects created by other public operations; a derivation needing an undeclared point-selection method fails on FinSet and succeeds on the correctly pointed source. The initial formal010 T008/T011 and contract002 T002 alias controls use the existing `meth.cardinality` / `fun.sets.cardinality` shared declaration and must show explicitly addressed success and reject an unresolved method/functor head alias before native invocation. Fixed parameters and per-object selected structures remain distinct. **Independent source author:** materialize C01–C09/C13–C14 in tests/core-transport/ using the fixed DSL before their affected runtime/native implementation begins; extension cases C10–C12 keep their independently authored post-freeze entries. **Paths:** CasElaborator/Catalogue.lean, CasElaborator/Checked.lean and fixed acceptance. **After:** T160.

### Unit 3: T162

Paths: lakefile.lean, CasElaborator/Invocation.lean, :(glob)tests/core-transport/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T162 Connect the direct Lean client to the actual candidate public invocation interface. **External work:** contracts002 T001–T003 with its exact named finite clauses of contracts001. **Local work:** use the candidate `cas-computation/3` CasContract admission relation, selected primitive operation/input form, connection and codecs, with no duplicate schema or exported-JSON interpreter. **Acceptance:** real constructor calls accept typed public outputs, reject wrong dependent endpoints, distinguish missing/competing implementations, and return a map usable in another call. This checks candidate interfaces; final release pinning is T172. **Paths:** lakefile.lean, CasElaborator/Invocation.lean, direct public boundary cases. **After:** T160 and those candidate contract tasks.

## M1: generic evaluation and genuine minimal leaves

### Unit 4: T163

Paths: CasElaborator/Runtime.lean, CasElaborator/Checked.lean

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T163 Implement generic evaluation of the actual checked definitions in CasElaborator/Runtime.lean. Interpret that existing checked Lean template using application, substitution, projection, composition and the existing primitive invocation boundary; instantiate the whole dependent family and retain exact tagged slot/call references through every application; apply T161's identity/comparison rule to each expanded public head, rejecting an unresolved alias before dispatch. Find finite grounded prerequisite derivations using the proved alternatives; unsupported expressions or cycles without available leaves are computational gaps, never a change of mathematical meaning. Publish a new derived composite upstream and execute it with this unchanged consumer; support the declared parameterized and deferred callable forms without enumerating their domain. **External work:** the usable declarations and candidate binding consumed by T160–T162. **Acceptance:** a composed definition consumes an actual earlier object and returned map; aliases and declared projections retain the exact mathematical occurrence. Every required witness body must be admitted and run; reporting its syntax as unsupported fails this task. No derived-name registration, category-specific branch, constructor-history replay or transport packet is used. Implement the `Checked invocation/plan`, `Binding.Occurrence ID` and dependent `Selected structure` constraints in [data-model.md](data-model.md). **After:** T161–T162.

### Unit 5: T164

Paths: lakefile.lean, lake-manifest.json, CasElaborator/Invocation.lean, :(glob)tests/core-transport/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T164 Integrate the real finite/pointed skeleton. **External work:** leaves089 T001–T003, each performed by the separate native implementer through the published candidate binding; formal010 T001–T008 supplies its mathematics. **Local work:** select those actual primitive implementations and execute their constructors, evaluation, singleton/coproduct/product maps, public pointed projections and the initial finite Core(Sets)/cardinal regression through T163. **Acceptance:** native-produced objects with no DSL initialization history support the whole declared witness interface; actual returned arrows remain callable. Protocol peers and declaration-only exports cannot satisfy this task. **Paths:** the public CasElaborator client and tests/core-transport/. **After:** T163 and the named native tasks.

## M2: actual functorial transport and public composition

### Unit 6: T165

Paths: CasElaborator/Runtime.lean

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T165 Execute the formal free-pointing and forgetting object/arrow actions and their composite through the same evaluator. **External work:** formal010 T004–T008 and leaves089 T001–T003. **Acceptance:** C01–C04 check disjoint added points, actual nonidentity and noninjective maps, identities, composition and distinct maps with equal endpoints; use the owner-proved laws. All target constructor arguments come from public API calls. The actual public parameterized sum S, its injections and S.map(f,id) satisfy both injection equations on the previously selected endpoints; a plain pointed carrier never supplies a recovered injection. The composite has no new primitive registration or forwarding implementation. **Paths:** CasElaborator/Runtime.lean and the fixed public transport cases. **After:** T164.

### Unit 7: T166

Paths: CasElaborator/Selection.lean, CasElaborator/Checked.lean

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T166 Implement exact source-domain and structural selection with mathematical equality. Consume the declared route/comparison calculus and source hypotheses; stop at the first explicit binding along each structural path, without searching farther when its arity is incompatible; preserve actual selected marks, map endpoints and the dependent references of `Selected structure` in [data-model.md](data-model.md). **External work:** formal010's action/comparison declarations and existing formal route calculus; the mapping names its exact tasks. **Acceptance:** C06–C09/C14 distinguish different marks on one carrier, reject a non-pointed identity, reject a missing source operation, distinguish absent provider from invalid mathematics, and use C14's fixed two-point coslice and exact H/E0/E1/U diagram: compare all three FinSet first-binding routes by their actual identity components, and reject the distinct Pointed first bindings without a licensed designation. Construct its controls through the same public singleton and sum APIs: K=S(1,1), X=S(K,1), q=inl, and e=[q,q∘i0], where i0:1→K is the first injection; no precomputed private native fixture supplies them. This three-element endomorphism proves that no whole-source natural isomorphism can identify the pointed routes. Handles and native equality never settle mathematical equality. **Paths:** CasElaborator/Selection.lean, CasElaborator/Checked.lean and fixed negative cases. **After:** T165.

### Unit 8: T167

Paths: CasElaborator/Runtime.lean

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T167 Execute the selected pointed product and its universal continuation as an ordinary composition of public operations. **External work:** formal010 T006–T008 and leaves089 T002–T003. **Acceptance:** C04–C05 construct the actual paired mark and map, use the public parameterized product projections or actual typed product cone, verify both equations and the uniqueness criterion, and continue through forgetting. Use the generic evaluator and native primitive maps; no product-of-pointed-objects special case is permitted in the kernel. **Paths:** CasElaborator/Runtime.lean and the fixed public product case. **After:** T165–T166.

### Unit 9: T168

Paths: CasElaborator/Main.lean, CasElaborator/Elaboration.lean, CasElaborator/Session.lean, justfile, :(glob)tests/core-transport/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T168 Expose exactly these checked operations through the public DSL/session and its selective acceptance driver. Consume the independently fixed literal source from T161; implement generic elaboration into the existing checked API, including declared parameters, maps, binding and method application. **Acceptance:** the same C01–C09/C14 statements and selected results pass through the genuine public session, with no test-only endpoint or altered expected relation. Inert inspection discovers declared applicable operations without computing. **Paths:** CasElaborator/Main.lean, CasElaborator/Elaboration.lean, public session API and tests/core-transport/. **After:** T166–T167.

## M3: independent extension, replacement and complete core exit

### Unit 10: T169

Paths: lakefile.lean, lake-manifest.json, :(glob)tests/core-transport/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T169 Conduct the two independent extension trials and representation substitution against the frozen T168 baseline. **External work:** formal010 T009 (derived diagonal), T010 (Arrow(FinPointed) and domain functor), leaves089 T004–T005 and contracts002 T004–T005. Commission the extension authors separately from the kernel/consumer author. Isolated mathematical preparation may precede the baseline freeze while remaining unexposed to that author and the old kernel/leaves; the actual added-publication and unchanged-consumer trials run against the recorded frozen baseline. **Acceptance:** C10–C12 run unchanged consumers with a genuinely different native implementation; add the diagonal without a new leaf port; add the source category and make existing operations available by composition. The old kernel, contract, objects, leaves and consumers need zero accommodating changes. Any required repair invalidates that trial and requires a new genuinely independent extension against the corrected baseline. The original full T056 trial remains due. **Paths:** independently authored extension sources at their owners and public tests/core-transport/. **After:** T168 and the candidate receiving tasks.

### Unit 11: T170

Paths: CasElaborator/Session.lean, :(glob)tests/core-transport/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T170 Complete the core's atomic context and resource behavior through the same public operations. **External work:** contracts002 T003/T005 and leaves089 T005. **Local work:** implement `Checked context`, `Cell result` and `Computational value` ownership/generation constraints in [data-model.md](data-model.md). **Acceptance:** C13 checks later use, aliases, repeated declared projections, deferred public functions, failure/cancellation, close/restart and stale references; complete success publishes both checked context and live results, failure preserves earlier state, and loss never triggers replay. Retention owns actual values/resources, never a mathematical transport packet. **Paths:** CasElaborator/Session.lean and the actual lifecycle cases. **After:** T168.

### Unit 12: T171

Paths: justfile, :(glob)tests/core-transport/**, CasElaborator/Invocation.lean, :(glob).github/workflows/**, :(glob).ai-review-ci/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T171 Deliver the core edit/diagnostic/current-consumer loop required by [#16](https://github.com/dzackgarza/cas-dsl/issues/16). **External work:** lean-categories feature010 T013 delivers the actual resident producer, current diagnostics and source-edit/current-consumer loop on the finite core tuple; leaves000 T001 provides the actual focused native invocation, T002 the staged/outgoing hooks, and T004 current-core CI. The full T003 timing/CI obligation retains its separate AI/QC prerequisites and does not block this core slice. Assign separate implementers in both repositories. The complete formal feature001 T088/issue248 remains due on its full stated domain; this scoped core consumer does not close it. **Local work:** provide the existing focused public test recipe selecting one transport case and current dependent Lean diagnostics; wire the actual current-core staged/outgoing hook and CI checks at their required task/milestone boundaries, using the existing shared owner mechanisms. Independent engineering work may start from M0; the full timing-history programme is not an added T172 prerequisite. **Acceptance:** an actual edit changes diagnostics and then the current public consumer result on the same shared tuple, within the existing warm budget; an installed tool, cached stale result or source-only check is insufficient. **Paths:** justfile and the existing focused driver/binding integration. **After:** T163–T168; coordinate owner environment work from M0 without waiting for downstream mathematics.

### Unit 13: T172

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, specs/001-categorical-research-language/quickstart.md

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T172 Complete the mandatory core transport gate. **External work:** formal010 T012, contracts002 T006, then leaves089 T006, in that release order after successful candidate execution. **Local work:** pin their exact compatible `cas-computation/3` revisions and execute all C01–C14 and the existing initial Core(Sets) cardinal transport through the direct runtime and public session. Review the actual constructor dependencies for public-only inputs and the actual runtime for forbidden inheritance/packets/replay. **Acceptance:** T160–T171 and their receiving implementation tasks are complete, general laws are kernel checked at the formal owner, both independent extension trials and native substitution are valid, and all required real behavior passes. Source caps, empty implementations, unexecuted files, handles-only checks or a list of future owner work cannot close this task. Record the tested release tuple and independent evidence at the existing feature owner. **After:** every preceding core task. **Effect:** only this completed exit unlocks the downstream frontiers below.

## Downstream category versions

Every task below requires T172 plus its named mathematical and native prerequisites. Each task is a cas-dsl integration obligation: its linked formal and leaf children are implemented by separate receiving workers first. Its exact original domain, operations, maps, choices, negative cases and continuations remain due. A version is complete only when its entire specified interface works. [owner-tasks.md](owner-tasks.md) gives the precise receiving decomposition for every row.

## M4: Finite mathematical interface

### Unit 14: T004

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T004 **Receiving work:** [formal and native children](owner-tasks.md#t004); requires T172. **Integration:** Deliver `cat.sets@0` at its mathematical and computational owners; execute its specified independent acceptance. At the leaf owner replace the serialized-member keys and the local arithmetic decoder in `backends/sage_set_limits.py` (`literal_set`, `member_key`, `integer_point`) with native finite extents of decoded typed points and existing arithmetic ports; do not create another graph algebra. Delete the generic `carrier(functorAction(...)) → carrier(source)` shortcut: use the actual selected result or its declared comparison through the common binding, not an edge descriptor treated as carrier equality. Exercise the existing initial extensionality, inverse-pair and retained-selection controls, followed by the selected diagram continuation in T007.
### Unit 15: T057

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T057 **Receiving work:** [formal and native children](owner-tasks.md#t057); requires T172. **Integration:** Deliver `cat.arrows_sets@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 16: T013

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T013 **Receiving work:** [formal and native children](owner-tasks.md#t013); requires T172. **Integration:** Deliver `cat.subobjects_sets@0` at its mathematical and computational owners; execute its specified independent acceptance. With T007 (Sets@1), T057 (Arrows(Sets)@0), T127 (the mono slice interface) and the image/mono-factor portion of T135, execute finite-subobject-actions-v0.cas and reject noncommuting-subobject-square.cas. Establish the actual fixed-ambient fibre adjunction and comparisons at lean-categories; reuse the selected image, pullback and mono-factor machinery and generic arrow squares for its actual unit/counit, inverse transposes, both triangles and naturality, rather than a separate subset or adjunction evaluator (FR-003, FR-004, FR-007).
### Unit 17: T058

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T058 **Receiving work:** [formal and native children](owner-tasks.md#t058); requires T172. **Integration:** Deliver `cat.core_subobjects_sets@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 18: T059

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T059 **Receiving work:** [formal and native children](owner-tasks.md#t059); requires T172. **Integration:** Deliver `cat.subsets.point_predicates@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 19: T060

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T060 **Receiving work:** [formal and native children](owner-tasks.md#t060); requires T172. **Integration:** Deliver `cat.subsets.subset_predicates@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 20: T005

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T005 **Receiving work:** [formal and native children](owner-tasks.md#t005); requires T172. **Integration:** Deliver `cat.core_sets@0` at its mathematical and computational owners; execute its specified independent acceptance, including the initial selected isomorphisms/cardinal action in sets-maps-v0.cas, the noncommuting finite core maps in finite-structured-maps-v0.cas and both independent inverse controls in frontier A. Use actual maps and inverse laws, not a cardinal-only or endpoint-keyed selection or separate checks that each supplied map is bijective.
### Unit 21: T006

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T006 **Receiving work:** [formal and native children](owner-tasks.md#t006); requires T172. **Integration:** Deliver `cat.cardinals@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 22: T007

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T007 **Receiving work:** [formal and native children](owner-tasks.md#t007); requires T172. **Integration:** Deliver `cat.sets@1` at its mathematical and computational owners; execute its specified independent acceptance, including the original sets.limit.pullback.card and finite-diagrams-v1.cas. Reuse the selected native pullback and factorizer; replace the legacy serialized/indexed cone path rather than adding a form-specific cardinality port.
### Unit 23: T011

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T011 **Receiving work:** [formal and native children](owner-tasks.md#t011); requires T172. **Integration:** Deliver `cat.finite_sets@0` at its mathematical and computational owners; execute its specified independent acceptance, including the original finite_sets.limit.pullback.card and the created cone continuation in finite-diagrams-v1.cas together with T007 and T003. Preserve actual image and source diagrams and leg endpoints; reuse the ordinary cardinal action on the retained apex, not a new computational port.
### Unit 24: T014

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T014 **Receiving work:** [formal and native children](owner-tasks.md#t014); requires T172. **Integration:** Deliver `cat.boolean_algebras@0` with T007/T013/T003: execute finite-boolean-algebra-v0.cas and the finite-supported operations in sets-v1.cas. Retain the selected common power object, use native set operations and the actual top/bottom, derive relative complement from difference, and reuse the typed inverse-image action; do not admit the noninjective direct-image action as a Boolean homomorphism. No infinite ambient enumeration or separate Boolean evaluator (FR-003, FR-004, FR-007).
### Unit 25: T127

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T127 **Receiving work:** [formal and native children](owner-tasks.md#t127); requires T172. **Integration:** Deliver `cat.slice_sets@0` through its actual formal construction and specified native interface; slice triangles, pullback base change and its postcomposition adjoint, finite limits and colimits. Co-develop with T007/T057/T005/T003 (finite diagrams, arrow triangles, selected isomorphisms for comparisons and the common kernel; not complete independent category layers); execute the slice part of finite-slice-base-change-v0.cas (both triangle equations, unit and counit naturality, actual transposes, relative product covering the five compatible pairs, descended coequalizer, both nullary constructions and their factors) and the protected noncommuting-slice-triangle.cas and non-coequalizing-slice-factor.cas. Keep the defining arrow on each selected occurrence, not in a carrier/base keyed table; reuse the selected cone and the generic functor and adjunction actions (FR-003, FR-004, FR-007).
### Unit 26: T128

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T128 **Receiving work:** [formal and native children](owner-tasks.md#t128); requires T172. **Integration:** Deliver `cat.coslice_sets@0` through its actual formal construction and specified native interface; coslice triangles, pushout and precomposition adjunction, finite limits and colimits. Co-develop with T007/T057/T005/T003 (the same finite diagram, arrow and comparison interfaces); execute the coslice part of finite-slice-base-change-v0.cas (both triangle equations, unit and counit naturality, actual transposes, relative coproduct with four distinct tagged injection classes and required identifications, induced equalizer, both nullary constructions and their factors) through the actual selected pushout and generic adjunction; reject noncommuting-coslice-triangle.cas and non-equalizing-coslice-factor.cas. Do not introduce a second quotient engine (FR-003, FR-004, FR-007).
### Unit 27: T129

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T129 **Receiving work:** [formal and native children](owner-tasks.md#t129); requires T172. **Integration:** Deliver `cat.pointed_sets@0` through its actual formal construction and specified native interface; Co-develop with T007/T128 and T003; execute the pointed portion of finite-structured-maps-v0.cas and nonpointed-identity.cas. Retain distinct marks on the same carrier; use the actual terminal coslice equivalence and selected generic diagram legs/mediators for all finite diagrams, including the arbitrary nonzero parallel-map coequalizer with its transitive unmarked classes and both inverse comparisons, pullback, pushout, and both nullary factors. Reject non-coequalizing-pointed-factor.cas. Use the induced marks and the zero-map factorization; no pointed-specific evaluator, additive quotient, or unaugmented disconnected carrier colimit (FR-003, FR-004, FR-007).
### Unit 28: T130

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T130 **Receiving work:** [formal and native children](owner-tasks.md#t130); requires T172. **Integration:** Deliver `cat.endofunctors_sets@0` through its actual formal construction and specified native interface; Co-develop with Sets@0/1; reuse the verified native finite parent, power and tagged coproduct constructors from Sets research (not raw unordered Set factors for native point construction); execute finite-endofunctors-v0.cas and finite-functor-actions-v1.cas through the actual functor objects, natural components, composition and pointwise mediators; register the singleton cell and product/exponential adjunction at the formal owner; reject noncomposable-singleton-cells.cas during checked reading. No List or named-carrier requirement at this finite frontier (FR-003, FR-004, FR-005, FR-010).
### Unit 29: T156

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T156 **Receiving work:** [formal and native children](owner-tasks.md#t156); requires T172. **Integration:** Deliver `MonoSets@0` with Sets@0/1: at the formal owner register the wide mono subcategory, the parameterized Mathlib powersetCard embedding action, its inclusion into the direct-image power functor restricted to monos, and the n=2 comparison with the existing core action. Bind the existing native fixed-cardinality subset and map operations, retain the actual inclusion and injection, and execute finite-functor-actions-v1.cas (identity, non-surjective composition, naturality, zero/impossible arity, core restriction). Reject both noninjective-fixed-subset-action.cas and noninjective-zero-subset-action.cas at admission; no named infinite carrier or separate subset evaluator (FR-003, FR-004, FR-005, FR-007).
### Unit 30: T131

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T131 **Receiving work:** [formal and native children](owner-tasks.md#t131); requires T172. **Integration:** Deliver `cat.well_ordered_sets@0` through its actual formal construction and specified native interface; Actual finite well-order and ℕ order, monotone maps and forgetful comparisons. Co-develop the finite linear order interface T016 and named ℕ order domain of T085 with T007/T010; execute ordered-cardinals-ordinals-v0.cas, retaining the actual underlying maps, not a label sort (FR-003, FR-004, FR-007).
### Unit 31: T132

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T132 **Receiving work:** [formal and native children](owner-tasks.md#t132); requires T172. **Integration:** Deliver `cat.core_well_ordered_sets@0` through its actual formal construction and specified native interface; Actual order isomorphism and ordinal-valued order-type action. Co-develop T131/T134/T003; execute both selected comparison arrows and the actual order-type functor on their core isomorphism in ordered-cardinals-ordinals-v0.cas. Do not infer an ordinal inequality from an arbitrary monotone map (FR-003, FR-004, FR-007).
### Unit 32: T133

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T133 **Receiving work:** [formal and native children](owner-tasks.md#t133); requires T172. **Integration:** Deliver `cat.enumerated_monotone_sets@0` through its actual formal construction and specified native interface; Selected enumeration and monotone-map refinement, order and carrier comparison. Co-develop the finite ranking portion of T062 with T131 and the finite set core/arrow interface; no dependency on later product or transported rankings. Use the formal wide subcategory and its natural comparison to Sets; execute the nonidentity relabeling and noninjective map, both forgetful paths and composition in ordered-cardinals-ordinals-v0.cas; reject nonmonotone-enumerated-map.cas while admitting the same graph in EnumeratedSets. Reuse the selected native rank/unrank and Sage order-morphism predicate; no second enumeration or ordinal solver (FR-003, FR-004, FR-007).
### Unit 33: T134

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T134 **Receiving work:** [formal and native children](owner-tasks.md#t134); requires T172. **Integration:** Deliver `cat.ordinals@0` through its actual formal construction and specified native interface; Finite ordinal/ω comparisons and actual cardinal observation; ordinary versus natural arithmetic. Co-develop the finite/named countable cardinal interface with T006/T008/T009 and T131/T132; execute ordered-cardinals-ordinals-v0.cas including natural sum/product map composition, nullary identities and the nonidentity ordinal arrow sent to a cardinal identity; preserve the actual ordinal and cardinal arrow endpoints (FR-003, FR-004, FR-007).
### Unit 34: T135

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T135 **Receiving work:** [formal and native children](owner-tasks.md#t135); requires T172. **Integration:** Deliver `Quotients(Sets)@0` through its actual formal construction and specified native interface; Effective relation quotients and actual epi-arrow maps; subquotient presentations and defining maps. Co-develop with T007/T057/T013/T003 (finite supplied mono arrows of Subobjects(Sets)@0, not the later named-ambient @1 transport); execute finite-quotient-actions-v0.cas and reject nonconstant-quotient-descent.cas, nonimage-mono-factor.cas and noncommuting-subquotient-span.cas. Establish the typed image/mono-factor and generic span/natural-transformation declarations at lean-categories. With T007 use the native image predicate and finite ambient condition_set with its actual inclusion, corestriction, selected mono factors, kernel-pair coequalizer and inverse comparison. The raw native image leaves ordinary factor admission undecided; do not require a public enumeration or replace undecided predicates by False; retain the selected span diagrams and their natural transformation, preserving both squares and all three actual components. Use the full epi-arrow subcategory and the generic diagram interface, not a quotient-representative identity, a reverse projection registry or a second descent engine (FR-003, FR-004, FR-007).
### Unit 35: T136

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T136 **Receiving work:** [formal and native children](owner-tasks.md#t136); requires T172. **Integration:** Deliver `Top@0` through its actual formal construction and specified native interface: exact finite topology, continuous maps, subspace and finite limits/colimits via initial/final topology, and discrete/indiscrete adjunctions. Co-develop with T007/T135/T003 and the finite subset interfaces; execute finite-topology-maps-v0.cas, invalid-finite-topology.cas, noncontinuous-identity.cas and non-equalizing-topology-factor.cas. In the same fixture lift the actual Sets@1 equalizer and pullback via the existing subspace/product operations; check the relabeled comparison, empty equalizer with its unique open, both pullback projections, unique factor and actual inverse comparison to the selected product of S with itself. For finite colimits use the existing set cocone and final topology; check the pushout via the coproduct/coequalizer composition and both nullary factors, with no metric dependency. First repair the finite open-family path in sage-extensions categories/topological_spaces.py: _FiniteTopologyData.open_subsets must return the actual stored opens using their native subset/carrier maps, without demanding a ranking of the whole power object. Replace subspace's open_witness/combinations loop with the distinct inverse images of the actual ambient opens under the selected set mono; do not require a preexisting topology on its source. Retain the actual inclusion and use the generic initial-topology factor. Commit focused failing native regressions for the three-point-chain restriction and checked continuity before the corresponding fixes at the native owner. The same fixture checks coproduct injections/factor and both adjunctions' actual components, nonidentity transpose round trips and naturality. Use the selected finite set cones/cocones and label comparisons; arbitrary caller arrows need a proved continuity condition, not unchecked native `_from_continuous_set_map` or default `check=False`. No second Mor owner or topology-specific dispatcher (FR-003, FR-004, FR-005, FR-006, FR-007).

## M5: Broad elementary algebra and named carriers

### Unit 36: T010

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T010 **Receiving work:** [formal and native children](owner-tasks.md#t010); requires T172. **Integration:** Deliver `cat.sets@2` at its mathematical and computational owners; execute its specified independent acceptance, including mixed-products-v2.cas with both actual projection/mediator equations. Develop its named cardinal action together with T008/T079. Replace the legacy `backends/sage_set_limits.py` descriptor-only infinite `carrier`/`op_product` and `PROJECTIONS` token-index table at the leaf owner with the actual native product and its projections/mediator through the released handles; remove any implicit enumeration fallback. Preserve the legitimate finite graph restriction.
### Unit 37: T159

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T159 **Receiving work:** [formal and native children](owner-tasks.md#t159); requires T172. **Integration:** Deliver `cat.endofunctors_sets@1` with T010: consume the registered List functor and cells, bind actual supplied sequence computations at the Sets owner and execute list-functor-actions-v1.cas including noninjective map actions, join, reversal, both unit laws and associativity. Reuse selected functor composition and component dispatch; no enumeration of List(X), duplicate monad interpreter or equality oracle for arbitrary infinite maps (FR-003, FR-004, FR-005, FR-010).
### Unit 38: T008

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T008 **Receiving work:** [formal and native children](owner-tasks.md#t008); requires T172. **Integration:** Deliver `cat.cardinals@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 39: T009

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T009 **Receiving work:** [formal and native children](owner-tasks.md#t009); requires T172. **Integration:** Deliver `cat.cardinalities@0` at its mathematical and computational owners; execute its specified independent acceptance, including the actual arithmetic maps in ordered-cardinals-ordinals-v0.cas and reject zero-source-base-power-map.cas before dispatch (FR-004, FR-005).
### Unit 40: T061

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T061 **Receiving work:** [formal and native children](owner-tasks.md#t061); requires T172. **Integration:** Deliver `cat.countable_sets@0` through the existing formal full-subcategory classifier and FiniteToCountable/EnumeratedToCountable functors. Co-develop the finite part with T011/T062 and Sets@0/Cardinals@0: execute countable-actions-v0.cas using the actual noninjective graph and its composite, and the selected finite product with both forgotten mediator equations (Sets@1), without an enumeration or synthetic leaf. Extend the same actions to the named domain with T010 and Cardinals@1; execute the actual countable product and both defining equations in mixed-products-v2.cas and the finite/named-power N26 observations. (FR-003, FR-004, FR-007)
### Unit 41: T158

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T158 **Receiving work:** [formal and native children](owner-tasks.md#t158); requires T172. **Integration:** Deliver `cat.countable_sets@1` with T032 and the corresponding ordinary module carrier comparisons: execute N26 polynomial and actual finite-dimensional module cases and formed.card.* B0, including rank zero; retain the full later #10 uncountable and rank-zero controls. At the admitted real-carrier frontier reject uncountable-refinement.cas before dispatch, without gating the countable polynomial/module work on the real domain. Reuse the formal countability theorem and native parent, not an Infinity-to-countability conversion.
### Unit 42: T062

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T062 **Receiving work:** [formal and native children](owner-tasks.md#t062); requires T172. **Integration:** Deliver `cat.enumerated_sets@0` at its mathematical and computational owners; execute its specified independent acceptance. First repair lean-categories Foundation/Sets.lean realizedPositions/nthMap: use decode₂ and prove the two inverses between the carrier and image, then update Catalogue/Semantics/Foundation/Rankings.lean specializations and the existing nthMap_indexMap proof. Add the singleton-at-2 raw constant-decoder formal regression; neither the old raw-decoder domain nor replacing an encoding by a contiguous rank satisfies it. Register the finite supplied encoding using the existing finite image/mono-factor interfaces (T007/T057/T013) and natural points/maps (T010); execute finite-encoded-positions-v0.cas, unrealized-encoded-position.cas and noninjective-encoding.cas. No module or later ranking dependency. Use the actual finite graph and its image inverse; no second enumeration backend. (FR-003, FR-004, FR-007)
### Unit 43: T015

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T015 **Receiving work:** [formal and native children](owner-tasks.md#t015); requires T172. **Integration:** Deliver `cat.partial_orders@0` at its mathematical and computational owners; execute RX01, finite-partial-orders-v0.cas and the invalid-partial-order-table.cas / nonmonotone-order-map.cas controls. Admit exact relation tables before native construction, use the selected native relation and shared graph action for noninjective monotone maps, dual, relabeled induced subposet and product maps; exercise the actual nonidentity subposet factor and reject monotone admission of the inverse of the bijective discrete-to-chain map and factorization outside the image (order-isomorphism-not-reflecting.cas / order-factor-outside-image.cas). Preserve the actual bounds result and proved nonexistence. Lift the selected finite set limit with the induced componentwise order; for the colimit compose its actual set projection with the native graph mutual-reachability quotient. Exercise the relabeled equalizer and the four-chain coequalizer and its actual descent and inverse comparison, the four-point pullback and nullary factors in the same fixture; reject non-equalizing-order-factor.cas and non-coequalizing-order-factor.cas (FR-003, FR-004, FR-007). Co-develop with T007/T003 and the finite set quotient interface, without a dependency on total orders.
### Unit 44: T016

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T016 **Receiving work:** [formal and native children](owner-tasks.md#t016); requires T172. **Integration:** Deliver `cat.linear_orders@0` at its mathematical and computational owners; execute its specified independent acceptance. With T015/T003 recover the archived actual whole-family restriction regression (research.md, finite order admission): check the first binding, original generic scope and declared weak-relation comparison; do not infer a strict-relation comparison without a declaration. Execute finite-linear-orders-v0.cas and reject non-total-linear-order.cas. Reuse T015 exact table admission and native is_chain, with the existing LinOrd monotone maps, dual and registered carrier comparison; register the selected finite total-order constructor, dual action and actual double-dual equivalence unit at the mathematical owner. The actual composite and naturality square must retain the maps even when two strictly ordered points collapse. Do not introduce a linear-extension chooser or inherit a PartialOrders product as a LinearOrders product (FR-003, FR-004, FR-007).
### Unit 45: T070

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T070 **Receiving work:** [formal and native children](owner-tasks.md#t070); requires T172. **Integration:** Deliver `cat.finite_sets@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 46: T012

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T012 **Receiving work:** [formal and native children](owner-tasks.md#t012); requires T172. **Integration:** Deliver `cat.core_sets@1` at its mathematical and computational owners; execute its specified independent acceptance. Co-develop finite Aut, conjugation and the group-valued pre/postcomposition actions on Iso(X,Y) with T020/T137 using the actual selected label comparisons; recover the displacement group points from the ordinary core composites of T005 and exercise both displacement equations in pointed-stabilizers-v0.cas; do not wait for T079. Replace the Fin(n)-only descriptor/encoder branches for permutation groups in backends/gap_groups.py at the leaf owner by the retained native group and its selected label bijection; reuse the same point comparison for the subgroup.
### Unit 47: T069

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T069 **Receiving work:** [formal and native children](owner-tasks.md#t069); requires T172. **Integration:** Deliver `cat.subobjects_sets@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 48: T017

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T017 **Receiving work:** [formal and native children](owner-tasks.md#t017); requires T172. **Integration:** Deliver `cat.magmas@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 49: T018

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T018 **Receiving work:** [formal and native children](owner-tasks.md#t018); requires T172. **Integration:** Deliver `cat.semigroups@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 50: T019

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T019 **Receiving work:** [formal and native children](owner-tasks.md#t019); requires T172. **Integration:** Deliver `cat.monoids@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 51: T020

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T020 **Receiving work:** [formal and native children](owner-tasks.md#t020); requires T172. **Integration:** Deliver `cat.groups@0` at its mathematical and computational owners; execute its specified independent acceptance. In free-algebraic-constructions-v0.cas exercise the actual free-map action and transpose naturality on distinct overlapping finite generator indices with a finite cyclic target. Bind the selected unit to native generators and construct the actual map from their images; compare free-source homomorphisms on the whole selected generator family, not by enumerating the free group or reconstructing a map from its endpoints. Co-develop with the ordinary Sets graph action and T003. Restore the Groups coequalizer controls in the same fixture: selected subgroup generator input with a finite quotient, nonnormal transposition normal closure, and the rank-one free presentation with actual reduction factor. Co-develop T068 and T067; bind native normal closure, quotient and descended map rather than a coset cardinality or reconstructed group. Reject noncoequalizing-group-factor.cas. Execute finite-group-limits-v0.cas with T067/T068 and the selected finite Sets@1 diagram interfaces: retain the general equalizer subgroup and the product pullback subgroup with actual restricted projections, factor compatible maps using their generator images and compare the non-epi pullback to the actual kernel product. Reuse the native product map and subgroup preimage of the diagonal intersected with its actual image, for both general pullbacks and equalizers (see leaf research); do not call GAP PreImage on the full diagonal unless its containment in the image is established. Exercise the nonnormal S₃ equalizer as well as the C₄ control. Reject non-equalizing-group-factor.cas and noncompatible-group-pullback-factor.cas before dispatch. Check actual nullary factors and their composite; no separate group-diagram evaluator or requirement of a public group ranking. Co-develop T157: the same fixture exercises the actual abelianization functor on sign and two parallel maps C₂→C₄, one with proper image; retain both selected quotient endpoints, corestrict finite native quotient units to their actual images, bind the native descent on quotient generators and test its composition. For free groups use the native maximal abelian quotient on the selected free generators; test its distinct induced relabelings without infinite enumeration. Do not replace the codomain by the image of the induced map or publicly reinterpret an already constructed native arrow as generator data (FR-003, FR-004, FR-005, FR-007).
### Unit 52: T157

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T157 **Receiving work:** [formal and native children](owner-tasks.md#t157); requires T172. **Integration:** Deliver `AbelianGroups@0` and its inclusion/abelianization, free and biproduct maps at the actual owners; execute free-algebraic-constructions-v0.cas, including the finite coequalizer equality/descent regression; run mixed-abelian-coequalizer-v0.cas independently, using two nonzero parallel arrows with nonzero common projected value. Co-develop its integral presentation image, quotient and lift with T087/T073; compare the quotient of the selected rank-two free group by the relation (2,2) to the selected C₂⊕ℤ using both actual inverse maps, and reject noncoequalizing-abelian-factor.cas. Execute mixed-abelian-equalizer-v0.cas on C₂⊕ℤ→C₄ with f(a,n)=2a+3n and g(a,n)=n. Use the native kernel of the difference with its actual ambient inclusion and lift; test both inverse maps with the selected free group and nonzero common image, and reject non-equalizing-abelian-factor.cas. Use the existing module presentation operations and actual equivalence; do not enumerate the infinite carrier or reconstruct either map from invariant factors. Establish the finite quotient and mediator at its formal and native owners using the selected GAP quotient or actual integral-module comparison; do not turn Unknown into False. With T020, execute the selected abelianization naturality and adjunction controls in the same fixture, including the two triangles, nonidentity transpose round trip and mutual factors between selected quotient occurrences. Construct and check the inverse comparisons of the free abelian group and the free-group abelianization on their selected generator units. The counit must invert the actual unit on the included abelian object, not an independently reconstructed isomorphism.
### Unit 53: T021

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T021 **Receiving work:** [formal and native children](owner-tasks.md#t021); requires T172. **Integration:** Deliver `cat.additive_magmas@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 54: T022

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T022 **Receiving work:** [formal and native children](owner-tasks.md#t022); requires T172. **Integration:** Deliver `cat.additive_semigroups@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 55: T023

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T023 **Receiving work:** [formal and native children](owner-tasks.md#t023); requires T172. **Integration:** Deliver `cat.additive_monoids@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 56: T024

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T024 **Receiving work:** [formal and native children](owner-tasks.md#t024); requires T172. **Integration:** Deliver `cat.additive_groups@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 57: T025

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T025 **Receiving work:** [formal and native children](owner-tasks.md#t025); requires T172. **Integration:** Deliver `cat.additive_commutative_monoids@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 58: T026

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T026 **Receiving work:** [formal and native children](owner-tasks.md#t026); requires T172. **Integration:** Deliver `cat.semirings@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 59: T027

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T027 **Receiving work:** [formal and native children](owner-tasks.md#t027); requires T172. **Integration:** Deliver `cat.rings@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 60: T028

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T028 **Receiving work:** [formal and native children](owner-tasks.md#t028); requires T172. **Integration:** Deliver `cat.commutative_monoids@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 61: T029

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T029 **Receiving work:** [formal and native children](owner-tasks.md#t029); requires T172. **Integration:** Deliver `cat.commutative_rings@0` at its mathematical and computational owners; execute its specified independent acceptance including localization-maps-v0.cas and nonunit-localization-factor.cas. Co-develop the exact localized point and map operations of T027/T019/T032 (only their needed scalar domains). Use native selected localization/zero quotient and actual unit-checked factor; no fraction-field coercion for residue targets (FR-003, FR-004, FR-007).
### Unit 62: T030

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T030 **Receiving work:** [formal and native children](owner-tasks.md#t030); requires T172. **Integration:** Deliver `cat.fields@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 63: T043

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T043 **Receiving work:** [formal and native children](owner-tasks.md#t043); requires T172. **Integration:** Deliver `cat.rings@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 64: T044

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T044 **Receiving work:** [formal and native children](owner-tasks.md#t044); requires T172. **Integration:** Deliver `cat.commutative_rings@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 65: T032

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T032 **Receiving work:** [formal and native children](owner-tasks.md#t032); requires T172. **Integration:** Deliver `cat.sets@3` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 66: T045

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T045 **Receiving work:** [formal and native children](owner-tasks.md#t045); requires T172. **Integration:** Deliver `cat.algebras@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 67: T071

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T071 **Receiving work:** [formal and native children](owner-tasks.md#t071); requires T172. **Integration:** Deliver `cat.fields@1` at its mathematical and computational owners; execute its specified independent acceptance. Execute the quadratic generator and involutive conjugation controls in ordinary-structured-algebra-v0.cas independently of the later bimodule cells; supply the actual map to T145.
### Unit 68: T033

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T033 **Receiving work:** [formal and native children](owner-tasks.md#t033); requires T172. **Integration:** Deliver `cat.modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 69: T034

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T034 **Receiving work:** [formal and native children](owner-tasks.md#t034); requires T172. **Integration:** Deliver `cat.modules_total@0` at its mathematical and computational owners; execute its specified independent acceptance, including scalar-change-v0.cas as soon as finite-free map extension is available. Use the actual selected coefficient map and typed map actions; do not infer extension from carrier equality, preserve injectivity by default, or wait for general presented-module/coextension support.
### Unit 70: T065

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T065 **Receiving work:** [formal and native children](owner-tasks.md#t065); requires T172. **Integration:** Deliver `cat.module_points@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 71: T038

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T038 **Receiving work:** [formal and native children](owner-tasks.md#t038); requires T172. **Integration:** Deliver `cat.core_modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 72: T063

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T063 **Receiving work:** [formal and native children](owner-tasks.md#t063); requires T172. **Integration:** Deliver `cat.ideals_r@0` at its mathematical and computational owners, including the actual ideal poset/core comparison, finite-family free-cover image construction, generator fibre and normalized section; execute ideal-generators-v0.cas and the residue-module annihilator acceptance.
### Unit 73: T097

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T097 **Receiving work:** [formal and native children](owner-tasks.md#t097); requires T172. **Integration:** Deliver `cat.free_cover_indexed@0` with its actual finite index and selected image/cover maps; execute the ideal generation and selected-cover continuations.
### Unit 74: T098

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T098 **Receiving work:** [formal and native children](owner-tasks.md#t098); requires T172. **Integration:** Deliver `cat.free_cover@0` by the actual comparison with indexed FreeCover(R,Fin(n)); exercise the same finite-coordinate generation and actual covers.
### Unit 75: T035

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T035 **Receiving work:** [formal and native children](owner-tasks.md#t035); requires T172. **Integration:** Deliver `cat.arrows_modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 76: T036

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T036 **Receiving work:** [formal and native children](owner-tasks.md#t036); requires T172. **Integration:** Deliver `cat.subobjects_modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 77: T037

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T037 **Receiving work:** [formal and native children](owner-tasks.md#t037); requires T172. **Integration:** Deliver `cat.core_subobjects_modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 78: T064

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T064 **Receiving work:** [formal and native children](owner-tasks.md#t064); requires T172. **Integration:** Deliver `cat.quotients_modules_r@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 79: T154

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T154 **Receiving work:** [formal and native children](owner-tasks.md#t154); requires T172. **Integration:** Deliver `CyclicModules(R)@0` using the actual rank-one-cover property and full inclusion into Modules(R). Co-develop the named residue-map domain of T033/T034/T063/T097/T098 and T035/T064 (no general integral presentation at @1 required). Execute all of tests/spike/modules.cas, including the noncanonical generator and both noninvertible map compositions; reject non-generating-cyclic-point.cas and non-descending-cyclic-map.cas as invalid mathematical admissions. Reuse native quotient/linear-map construction and the public module map interface through the declared inclusion, not a cyclic-only arithmetic or receiver dispatch (FR-003, FR-004, FR-005).
### Unit 80: T031

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T031 **Receiving work:** [formal and native children](owner-tasks.md#t031); requires T172. **Integration:** Deliver `cat.core_groups@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 81: T067

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T067 **Receiving work:** [formal and native children](owner-tasks.md#t067); requires T172. **Integration:** Deliver `cat.arrows_groups@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 82: T068

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T068 **Receiving work:** [formal and native children](owner-tasks.md#t068); requires T172. **Integration:** Deliver `cat.subobjects_groups@0` at its mathematical and computational owners; co-develop T020, T067, the finite set quotient and T142 action interfaces. Execute finite-cosets-v0.cas with actual ambient inclusions, distinct left/right projections, double-coset descents and product-action stabilizer; reject nonnormal-group-quotient.cas and noninvariant-coset-factor.cas. Reuse native GAP coset objects and generic quotient factors, without a second orbit evaluator. Replace the retained-subobject endpoint reconstruction/rejection in backends/gap_groups.py at the leaf owner with the actual native subgroup and inclusion; the symmetric-group encoding and map actions use the same declared permutation comparison, checked on the noncommuting product (FR-004, FR-005, FR-006).
### Unit 83: T079

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T079 **Receiving work:** [formal and native children](owner-tasks.md#t079); requires T172. **Integration:** Deliver `cat.core_sets@2` at its mathematical and computational owners; establish the named carrier/cardinal action with T010/T008 before the End/Aut and polynomial continuations, and execute its entire specified independent acceptance. No ranking selection or full End/Aut implementation is a prerequisite for the mixed-product cardinal regression.
### Unit 84: T088

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T088 **Receiving work:** [formal and native children](owner-tasks.md#t088); requires T172. **Integration:** Deliver `cat.partial_orders@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 85: T085

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T085 **Receiving work:** [formal and native children](owner-tasks.md#t085); requires T172. **Integration:** Deliver `cat.linear_orders@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 86: T073

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T073 **Receiving work:** [formal and native children](owner-tasks.md#t073); requires T172. **Integration:** Deliver `cat.arrows_modules_r@1` at its mathematical and computational owners against its specified interface. Actual ordinary finite integral kernel/image/cokernel/coimage, compatible lift and short-complex maps; supply the selected inclusion and lift for T157’s mixed abelian equalizer and the corresponding quotient/descent. Actual ℚ-linear derivative kernel on its admitted domain.
### Unit 87: T100

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T100 **Receiving work:** [formal and native children](owner-tasks.md#t100); requires T172. **Integration:** Deliver `cat.based_module@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 88: T099

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T099 **Receiving work:** [formal and native children](owner-tasks.md#t099); requires T172. **Integration:** Deliver `cat.based_module_indexed@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 89: T102

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T102 **Receiving work:** [formal and native children](owner-tasks.md#t102); requires T172. **Integration:** Deliver `cat.coord@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 90: T101

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T101 **Receiving work:** [formal and native children](owner-tasks.md#t101); requires T172. **Integration:** Deliver `cat.coord_indexed@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 91: T078

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T078 **Receiving work:** [formal and native children](owner-tasks.md#t078); requires T172. **Integration:** Deliver `cat.core_modules_r@1` at its mathematical and computational owners against its specified interface. Actual normalized Smith comparisons, rank/cardinality, torsion, annihilator and Fitting ideals of finite integral presentations; retain the selected isomorphism and all maps. Run fitting-ideal-transport-v1.cas using the existing relation and ideal operations (FR-004, FR-005, FR-006).
### Unit 92: T104

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T104 **Receiving work:** [formal and native children](owner-tasks.md#t104); requires T172. **Integration:** Deliver `cat.finitelygeneratedmodules@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 93: T105

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T105 **Receiving work:** [formal and native children](owner-tasks.md#t105); requires T172. **Integration:** Deliver `cat.finiterankmodules@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 94: T111

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T111 **Receiving work:** [formal and native children](owner-tasks.md#t111); requires T172. **Integration:** Deliver `cat.free_cover@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 95: T110

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T110 **Receiving work:** [formal and native children](owner-tasks.md#t110); requires T172. **Integration:** Deliver `cat.free_cover_indexed@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 96: T103

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T103 **Receiving work:** [formal and native children](owner-tasks.md#t103); requires T172. **Integration:** Deliver `cat.freemodules@0` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 97: T087

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T087 **Receiving work:** [formal and native children](owner-tasks.md#t087); requires T172. **Integration:** Deliver `cat.modules_r@1` at its mathematical and computational owners against its specified interface. Ordinary finite integral presentations, tensor/Hom/dual, actual torsion and free quotient, point annihilator, solutions and finite group actions. Execute internal-hom-v1.cas and reject wrong-internal-hom-endpoint.cas: bind the native selected relation-kernel Hom, point/arrow evaluation and pre/postcomposition on the actual endpoints; retain the distinction between algebraic and rigid duals; coevaluation is only admitted on the specified finite projective domain; co-develop T143 with the selected symmetric-algebra cover and divided/symmetric degree-map controls of module-powers-v1.cas on integral cyclic presentations. The separately admitted ℚ-linear polynomial module retains its original derivative continuation.
### Unit 98: T118

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T118 **Receiving work:** [formal and native children](owner-tasks.md#t118); requires T172. **Integration:** Deliver `cat.modules_total@1` at its mathematical and computational owners against its specified interface. Actual ordinary finite presented scalar-change adjunction along named coefficient maps, including ℤ→ℤ/2 and ℤ→ℚ, with both transposes and unit/counit for extension/restriction and restriction/coextension. Execute scalar-change-v1.cas, including the non-flat presented transpose and reverse triangle, the opposite zero/nonzero actions on inclusion and reduction, coextension counit naturality and composition. Bind native tensor of relation maps and Hom postcomposition, not a shared map action inferred from equal cardinalities; retain the actual selected adjunction data and use the generic compositions rather than separate transpose engines.
### Unit 99: T089

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T089 **Receiving work:** [formal and native children](owner-tasks.md#t089); requires T172. **Integration:** Deliver `cat.quotients_modules_r@1` at its mathematical and computational owners against its specified interface. Actual finite integral quotient, relation, representative lift and torsion-free/coinvariant projection; free quotient section and comparison only when selected.
### Unit 100: T093

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T093 **Receiving work:** [formal and native children](owner-tasks.md#t093); requires T172. **Integration:** Deliver `cat.subobjects_modules_r@1` at its mathematical and computational owners against its specified interface. Actual finite integral subobjects, sums/intersections, saturation, torsion/invariant relations and selected free splitting; polynomial constants on the admitted ℚ-linear domain.
### Unit 101: T137

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T137 **Receiving work:** [formal and native children](owner-tasks.md#t137); requires T172. **Integration:** Deliver `cat.core_pointed_sets@0` through its actual formal construction and specified native interface. Co-develop T012/T020/T068/T067/T129 and the finite core maps. Execute pointed-stabilizers-v0.cas, nonpointed-identity.cas, nonstabilizer-point.cas and missing-stabilizer-functor.cas. Retain the actual inclusion, both induced group maps, inverse and formal ambient natural comparison; use native GAP stabilizers and generator-image homomorphisms through the same selected permutation comparison. Do not reconstruct the marked object, derive conjugation from subgroup order, or require End or Core(Sets)@2.
### Unit 102: T138

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T138 **Receiving work:** [formal and native children](owner-tasks.md#t138); requires T172. **Integration:** Deliver `cat.magmaswithtwooperations@0` through its actual formal construction and specified native interface; Two actual binary operations, operation-specific laws, maps and generated/quotient structures.
### Unit 103: T139

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T139 **Receiving work:** [formal and native children](owner-tasks.md#t139); requires T172. **Integration:** Deliver `cat.division_rings@0` through its actual formal construction and specified native interface; Actual division-ring refinement and unit maps, distinct ordered left/right divisions.
### Unit 104: T140

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T140 **Receiving work:** [formal and native children](owner-tasks.md#t140); requires T172. **Integration:** Deliver `cat.modules_over_rings_ext@0` through its actual formal construction and specified native interface; Cocartesian scalar extension and its actual comparison with restriction, adjunction maps and regular section.
### Unit 105: T141

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T141 **Receiving work:** [formal and native children](owner-tasks.md#t141); requires T172. **Integration:** Deliver `cat.torsion_free_modules@0` through its actual formal construction and specified native interface; Actual torsion-free property, torsion quotient projection and unique descent.
### Unit 106: T142

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T142 **Receiving work:** [formal and native children](owner-tasks.md#t142); requires T172. **Integration:** Deliver `Fun(BG,Sets)@0` through its actual formal construction and specified native interface; actual finite group actions, equivariant maps, orbit/fixed and free/cofree adjunctions, stabilizers. Co-develop Groups@0, Arrows(Groups)@0, Subobjects(Groups)@0 and the finite diagram interfaces. Execute finite-action-restriction-v0.cas: use the same restriction functor on distinct action objects and their actual arrows, retain source-group stabilizer and full transporter pullback, including empty fibre. Execute group-actions-v0.cas with the selected free/cofree unit, counit, transposes and induced arrows (noncommuting S₃), and the orbit/fixed induced maps. Use the actual native adjunction components and generic transposes; retain the selected functor values rather than recover actions from forgotten carriers. First reproduce and repair both native `finite_ordered_set(G)` failures in FreeGSetFunctor._apply_object and CofreeGSetFunctor.__init__ (see research.md and leaf spec); use the existing explicit finite point layout and its actual comparison to U(G), not public enumeration admission or a new action implementation. Exercise the S₃ control on an unenumerated group, including the actual evaluation after a changed private coordinate order. Execute finite-action-diagrams-v0.cas through T007/T135 using the actual set diagrams and native finite action constructor, with a nontransitive diagonal product and its retained image set cone (T003/T007), selected equalizer, nonfaithful coequalizer (not an orbit quotient) with retained image set cocone and inverse comparisons, four-cycle generated relation, pullback, actual Pushout and its comparison to the coproduct/coequalizer, both limit and colimit restriction comparisons and nullary factors; reject non-coequalizing-action-factor.cas. No action-specific limit/quotient engine. Reject non-equivariant-restricted-map.cas; no orbit-relation parameter on restriction, image-only stabilizer or witness-only general transporter (FR-003, FR-004, FR-005, FR-007).
### Unit 107: T155

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T155 **Receiving work:** [formal and native children](owner-tasks.md#t155); requires T172. **Integration:** Deliver `Torsors(G)@0` through actual nonempty free transitive action, mapping objects, transporter and selected regular comparison, using group-actions-v0.cas and the actual restricted-action control at T142. Reject nonfree-transitive-action.cas and empty-action-torsor.cas at mathematical admission; a unique transporter requires both freeness and transitivity on a nonempty carrier.
### Unit 108: T143

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T143 **Receiving work:** [formal and native children](owner-tasks.md#t143); requires T172. **Integration:** Deliver `AlgAss(R)@0` through its actual formal construction and specified native interface; Actual free associative algebra, tensor algebra, symmetric/exterior/divided powers, degree maps and integral polarization. Run the finite-free module-powers-v1.cas controls with Modules@0, then the cyclic integral continuation with T087/T073 and the ordinary quotient maps. Bind native symmetric-algebra quotient, actual selected cover and linear unit; use native map extension and degree action, not a separate torsion-polynomial evaluator. Use the native divided relation quotient, homogeneous point/product and actual degree maps for the cyclic integral continuation; bind the actual native cokernel presentations and comparison maps; repair the missing native zero predicate in sage-extensions powers.py:_presented_degree_power for any admitted quotient-ring module parent instead of silently switching carriers. Fix any native map/quotient endpoint mismatch at its owner rather than computing a second formula in the kernel. Reject nonlinear-divided-square.cas and nonannihilating-symmetric-extension.cas at linear-map admission (FR-003, FR-004, FR-005, FR-007).
### Unit 109: T144

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T144 **Receiving work:** [formal and native children](owner-tasks.md#t144); requires T172. **Integration:** Deliver `Bialg(R)@0` through its actual formal construction and specified native interface; Actual monoid/group algebra bialgebra/Hopf operations, augmentation and group-like adjunction. Co-develop finite Monoids@0 and the ordinary finite free module/tensor maps of Modules@0. Run group-algebra-v0.cas and monoid-algebra-v0.cas: preserve coefficient inclusion, linear extension with colliding basis images, actual group-like unit/counit, transpose round trips and selected coalgebra maps. Reject nonunital-monoid-map.cas and monoid-algebra-antipode.cas at admission. Use the native monoid algebra and basis-linear map, not a group-only adapter, overwritten coefficients or an implicit Hopf refinement (FR-003, FR-004, FR-005, FR-007).
### Unit 110: T145

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T145 **Receiving work:** [formal and native children](owner-tasks.md#t145); requires T172. **Integration:** Deliver `Bimod(R,S)@0` through its actual formal construction and specified native interface; Handed modules, independent commuting scalar actions, relative tensor and regular/companion/conjoint comparisons. First run the matrix balancing, inverse and induced-map controls in ordinary-structured-algebra-v0.cas through the actual native tensor quotient and selected maps; execute the twisted quadratic action and its self-relative tensor with the selected finite exact field from Fields@1, without requiring Fields@2. Exercise the distinct signed balancing relation, nonzero class, both descended outer actions, actual factor/inverse equations and both invalid controls (unbalanced-twisted-tensor.cas and non-bimodule-identity.cas). Co-develop the finite rational tensor, relation quotient, and selected mediator at Modules@0 and Quotients(Modules)@0 (T064); reject carrier-based identification of the two scalar actions or a duplicate relative tensor evaluator (FR-003, FR-004, FR-005, FR-007).
### Unit 111: T146

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T146 **Receiving work:** [formal and native children](owner-tasks.md#t146); requires T172. **Integration:** Deliver `Graded(Mod_R)@0` through its actual formal construction and specified native interface; Actual graded modules and degree maps, tensor convolution and graded multiplication. Co-develop Modules@1 for torsion pieces; use the native unframed sum and actual degree evaluation. Preserve finite point support in the unbounded native word grading. For supplied underlying maps establish degree preservation, never infer it from the host class; exercise its graded and induced-component assertions in graded-filtered-v0.cas; reject non-degree-preserving-map.cas at mathematical admission (FR-003, FR-004).
### Unit 112: T147

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T147 **Receiving work:** [formal and native children](owner-tasks.md#t147); requires T172. **Integration:** Deliver `Filtered(Mod_R)@0` through its actual formal construction and specified native interface; Selected filtration, associated graded quotient and induced maps; split-frame comparison only with actual splitting. Exercise the filtered assertions in graded-filtered-v0.cas on 2ℤ⊂ℤ and 4ℤ⊂ℤ, including selected quotient maps, distinct composites and their component actions; reject nonfiltered-identity.cas at mathematical admission. Use the actual term restrictions, quotient descent and Graded(Mod_R)@0, not a free-basis conversion on nonsplit flags. Form the filtered tensor by native tensor-map images and sums; run the nonflat tensor comparison controls in graded-filtered-v0.cas, including the nonzero source class killed in degree zero and the nonzero degree-one comparison; never identify the two graded constructions by default (FR-003, FR-004, FR-005, FR-007).
### Unit 113: T148

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T148 **Receiving work:** [formal and native children](owner-tasks.md#t148); requires T172. **Integration:** Deliver `Super(Mod_R)@0` through its actual formal construction and specified native interface; Actual parity grading, signed tensor multiplication, even map action and symmetry. Co-develop Graded(Mod_R)@0, the ordinary module tensor and AlgAss(R)@0. Run the parity-module convolution, signed multiplication, selected swapped-tensor arrow, inverse, naturality and characteristic-two assertions in graded-filtered-v0.cas. Use native exterior extensions with endpoint comparisons and the selected parity decomposition; reject non-even-map.cas via the same graded admission, and do not dispatch an unsigned fallback (FR-003, FR-004, FR-005, FR-007).
### Unit 114: T149

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T149 **Receiving work:** [formal and native children](owner-tasks.md#t149); requires T172. **Integration:** Deliver `Ch(Mod_R)@0` through its actual formal construction and specified native interface. Co-develop the finite grading, Modules@0–1, actual module arrow/subobject/quotient calculus and finite-free scalar extension at ModulesTotal@0. Exercise complexes-v0.cas on free and presented integral terms: admit differential and map laws, retain selected cycles/boundaries and quotient descent, distinguish induced maps, verify composition and the supplied homotopy, then extend terms and differential along ℤ→ℤ/2. Reject invalid-cochain-differential.cas, noncommuting-cochain-map.cas and noncycle-class.cas at admission. Reuse actual native module maps, not a group-invariant-only homology or free-coordinate reconstruction. Complete the specified tensor/cofiber model and selected free resolution with its actual augmentation and adequacy comparison. Execute complex-cones-v0.cas: form the cone with the native signed shift and biproduct maps, distinguish its two summand actions, retain the free model and augmentation, and extend the model degreewise; reject nonfree-resolution.cas, non-quasi-isomorphic-resolution.cas and noncontractible-acyclic-complex.cas at their respective admissions. Do not identify an acyclic presented cone with a contractible complex or reconstruct its maps from its homology. Use the actual formal cofiber comparison and existing module maps; no new cone engine or general derived-category equality procedure (FR-003, FR-004, FR-005, FR-007, FR-012).
### Unit 115: T150

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T150 **Receiving work:** [formal and native children](owner-tasks.md#t150); requires T172. **Integration:** Deliver `Fun(BG,Mod_R)@0` through its actual formal construction and specified native interface. Co-develop finite Groups@0 and ordinary Modules@0–1 arrow/subobject/quotient calculus; execute group-modules-v0.cas on the integral permutation action and presented sign/trivial modules, with selected invariant/coinvariant mediators, opposite induced maps, composition and the actual adjunctions. Reject invalid-module-action.cas and non-equivariant-module-map.cas at admission. Use native coefficient-linear arrows and actual quotient projection on representatives from the selected source presentation, not matching labels, rational coordinates, or an unchecked action helper. Complete the group algebra equivalence, restriction and diagonal tensor continuation with T144 and the corresponding ordinary native interfaces. Run the sign tensor and coefficient-change continuation of group-modules-v0.cas: use the actual tensor_product_map on the chosen tensor endpoints and the native pointwise lift of ordinary extension⊣restriction (ModulesTotal@0 finite free, @1 presented as needed); compare the extended fixed inclusion through the actual new invariant factor, not an assumed isomorphism. Retain the nonzero characteristic-two action point and the reduced doubling map. Do not introduce a second group-module tensor/scalar-change engine or make full group-like recognition a prerequisite for invariants (FR-003, FR-004, FR-005, FR-007).

## M6: Algebraic and symbolic spike recovery

### Unit 116: T046

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T046 **Receiving work:** [formal and native children](owner-tasks.md#t046); requires T172. **Integration:** Deliver `cat.schemes@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 117: T047

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T047 **Receiving work:** [formal and native children](owner-tasks.md#t047); requires T172. **Integration:** Deliver `cat.schemes_over_ring@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 118: T048

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T048 **Receiving work:** [formal and native children](owner-tasks.md#t048); requires T172. **Integration:** Deliver `cat.sets@4` at its mathematical and computational owners; execute its specified independent acceptance, including affine-integer-images-v4.cas jointly with T081/T094–T096: exact affine integer map equality, extent predicates and selected power-object actions, using native integer congruence decisions. Never enumerate an infinite image, compare printed forms, or turn unknown into false (FR-003–005, FR-007, FR-010).
### Unit 119: T049

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T049 **Receiving work:** [formal and native children](owner-tasks.md#t049); requires T172. **Integration:** Deliver `cat.hausdorff_topological_commutative_monoids@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 120: T090

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T090 **Receiving work:** [formal and native children](owner-tasks.md#t090); requires T172. **Integration:** Deliver `cat.rings@2` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 121: T091

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T091 **Receiving work:** [formal and native children](owner-tasks.md#t091); requires T172. **Integration:** Deliver `cat.sets@5` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 122: T076

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T076 **Receiving work:** [formal and native children](owner-tasks.md#t076); requires T172. **Integration:** Extend `cat.boolean_algebras@1` to the original named-ambient and admitted symbolic workloads; co-develop the explicit named subset cases with Sets@2/Subobjects(Sets)@1, and the symbolic cases with Sets@4/Subobjects(Sets)@2. Execute the unchanged original finite_sets.cas, spike/finite-sets.cas, spike/functions.cas and ellipses.cas obligations at their actual dependency closure. Use exact admitted predicates; a finite subset of an infinite ambient does not give a finite Boolean algebra.
### Unit 123: T077

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T077 **Receiving work:** [formal and native children](owner-tasks.md#t077); requires T172. **Integration:** Deliver `cat.commutative_rings@2` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 124: T080

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T080 **Receiving work:** [formal and native children](owner-tasks.md#t080); requires T172. **Integration:** Deliver `cat.core_subobjects_modules_r@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 125: T081

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T081 **Receiving work:** [formal and native children](owner-tasks.md#t081); requires T172. **Integration:** Deliver `cat.core_subobjects_sets@1` at its mathematical and computational owners; execute its specified independent acceptance and the actual fixed-ambient comparison in affine-integer-images-v4.cas with T048.
### Unit 126: T082

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T082 **Receiving work:** [formal and native children](owner-tasks.md#t082); requires T172. **Integration:** Deliver `cat.enumerated_sets@1` at its mathematical and computational owners; execute its specified independent acceptance. Co-develop the selected Vec carrier portion of T032 for RankedProduct and the selected BasedModule carrier comparison for RankedTransport in object-discovery.cas; the singleton/progression domain does not wait for module discovery. Preserve the chosen factor ranking and inverse, not merely a product cardinal.
### Unit 127: T083

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T083 **Receiving work:** [formal and native children](owner-tasks.md#t083); requires T172. **Integration:** Deliver `cat.fields@2` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 128: T086

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T086 **Receiving work:** [formal and native children](owner-tasks.md#t086); requires T172. **Integration:** Deliver `cat.module_points@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 129: T050

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T050 **Receiving work:** [formal and native children](owner-tasks.md#t050); requires T172. **Integration:** Deliver `cat.rings@3` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 130: T051

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T051 **Receiving work:** [formal and native children](owner-tasks.md#t051); requires T172. **Integration:** Deliver `cat.sets@6` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 131: T094

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T094 **Receiving work:** [formal and native children](owner-tasks.md#t094); requires T172. **Integration:** Deliver `cat.subobjects_sets@2` at its mathematical and computational owners; execute its specified independent acceptance, including the exact integer extent/predicate control and selected power-object actions with T048.
### Unit 132: T095

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T095 **Receiving work:** [formal and native children](owner-tasks.md#t095); requires T172. **Integration:** Deliver `cat.subsets.point_predicates@1` at its mathematical and computational owners; execute its specified independent acceptance, including the exact integer extent/predicate control and selected power-object actions with T048.
### Unit 133: T096

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T096 **Receiving work:** [formal and native children](owner-tasks.md#t096); requires T172. **Integration:** Deliver `cat.subsets.subset_predicates@1` at its mathematical and computational owners; execute its specified independent acceptance, including the exact integer extent/predicate control and selected power-object actions with T048.
### Unit 134: T151

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T151 **Receiving work:** [formal and native children](owner-tasks.md#t151); requires T172. **Integration:** Deliver `MetricSpaces@0` through its actual formal construction and specified native interface. Co-develop the needed exact real points of T083/T085 with T136, T007 and the finite map/subset interfaces, without waiting for unrelated complex or symbolic cases. Bind the supplied exact distance, native max and finite predicates; admit all metric axioms and nonexpansive arrows on actual selected endpoints. Use the existing selected product and Top@0 action; no separate metric engine, topology-derived distance or unchecked map admission. Execute finite-topology-v0.cas and finite-metric-maps-v0.cas, including the selected relabeled subspace, nonidentity factor, induced-topology comparison, nullary factor, and exact embedding/isometry distinctions. Use the existing set mono and factor, precompose the actual distance with both coordinates, and retain the inclusion. For the empty product use the singleton and constant zero distance, not native max on an empty family. In the same fixture lift the actual Sets@1 equalizer and pullback to the induced metric, check the relabeled equalizer comparison, the two pullback projections and the empty equalizer, and reject the non-equalizing factor before dispatch. Execute the full metric leaf contract; reject invalid-metric-triangle.cas, expansive-metric-map.cas, noninjective-metric-subspace.cas, metric-factor-outside-subspace.cas and non-equalizing-metric-factor.cas through the checked admission path (FR-003, FR-004, FR-005, FR-007).

## M7: Formed and lattice mathematics

### Unit 135: T039

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T039 **Receiving work:** [formal and native children](owner-tasks.md#t039); requires T172. **Integration:** Deliver `cat.bil_wform@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 136: T040

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T040 **Receiving work:** [formal and native children](owner-tasks.md#t040); requires T172. **Integration:** Deliver `cat.bilin_module@0` at its mathematical and computational owners against its specified interface. Actual finite free field pairings, restrictions, adjoints, radicals, orthogonal sum/complement, quotient descent and original first formed source questions. Run fixed-formed-quotients-v0.cas with T041 and ordinary field module quotients; both radical inclusions and actual factors must be retained, and reject one-sided-formed-quotient.cas without changing the fixed value module (FR-003, FR-004, FR-005, FR-007).
### Unit 137: T041

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T041 **Receiving work:** [formal and native children](owner-tasks.md#t041); requires T172. **Integration:** Deliver `cat.arrows_bilin_module@0` at its mathematical and computational owners against its specified interface. Actual first formed restrictions, kernel and image/coimage comparison, with all defining maps and mediators in the admitted field domain. Replace the finite graph-only rational restriction in backends/sage_bilinear_lift.py with the selected native linear restriction and inclusion/coordinate comparisons; retain the actual maps, not an enumerated rational carrier. Co-develop the fixed-value quotient controls of T040.
### Unit 138: T066

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T066 **Receiving work:** [formal and native children](owner-tasks.md#t066); requires T172. **Integration:** Deliver `cat.subobjects_bilin_module@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 139: T042

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T042 **Receiving work:** [formal and native children](owner-tasks.md#t042); requires T172. **Integration:** Deliver `cat.integral_lattice@0` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 140: T074

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T074 **Receiving work:** [formal and native children](owner-tasks.md#t074); requires T172. **Integration:** Deliver `cat.bil_wform@1` with the ordinary integral module quotient interfaces. Run formed-cokernel-v1.cas through the public session: retain both quotient maps, kill both mixed relation families, compare the selected negative A₂ pairing and two different descents. Replace the name/Smith-order-only cokernel and cardinality shortcut in backends/sage_discriminant.py with the native dual, quotient and map bindings; no separate root-specific evaluator (FR-003, FR-004, FR-005, FR-007). Execute the full specified acceptance.
### Unit 141: T075

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T075 **Receiving work:** [formal and native children](owner-tasks.md#t075); requires T172. **Integration:** Deliver `cat.bilin_module@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 142: T072

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T072 **Receiving work:** [formal and native children](owner-tasks.md#t072); requires T172. **Integration:** Deliver `cat.arrows_bilin_module@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 143: T092

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T092 **Receiving work:** [formal and native children](owner-tasks.md#t092); requires T172. **Integration:** Deliver `cat.subobjects_bilin_module@1` at its mathematical and computational owners; execute its specified independent acceptance.
### Unit 144: T084

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T084 **Receiving work:** [formal and native children](owner-tasks.md#t084); requires T172. **Integration:** Deliver `cat.integral_lattice@1` with T074 and the ordinary integral module maps. Execute the actual selected negative A₂ dual/projection/pairing and distinct descents in formed-cokernel-v1.cas before the full lattices.cas and B0 continuations. Keep ambient and native basis comparison; no determinant-only result.

## M8: Research-consumer dependencies

Use the exact source workloads linked in category-versions.md; selected domain closure, not a new catalogue of all operations. Preserve the full later #7–#9 and V3 parity scope.

### Unit 145: T106

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T106 **Receiving work:** [formal and native children](owner-tasks.md#t106); requires T172. **Integration:** Deliver `cat.groups@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 146: T107

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T107 **Receiving work:** [formal and native children](owner-tasks.md#t107); requires T172. **Integration:** Deliver `cat.core_groups@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 147: T108

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T108 **Receiving work:** [formal and native children](owner-tasks.md#t108); requires T172. **Integration:** Deliver `cat.subobjects_groups@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance; extend the T068 finite coset interface to actual supported research actions and verify the hypotheses of each finite-image orbit reduction.
### Unit 148: T109

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T109 **Receiving work:** [formal and native children](owner-tasks.md#t109); requires T172. **Integration:** Deliver `cat.ideals_r@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance.
### Unit 149: T112

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T112 **Receiving work:** [formal and native children](owner-tasks.md#t112); requires T172. **Integration:** Deliver `cat.algebras@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance. Co-develop actual polynomial relation ideals and Modules@2 for polynomial differential outputs; use selected native quotient/hom pushout, not reduced point sets. First execute the algebra maps of affine-fibre-maps-v1.cas, including the nilpotent and both distinct factors (FR-003, FR-004, FR-005).
### Unit 150: T113

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T113 **Receiving work:** [formal and native children](owner-tasks.md#t113); requires T172. **Integration:** Deliver `cat.schemes@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance. Reuse T112 and the actual contravariant Spec/Γ comparisons; run affine-fibre-maps-v1.cas with the selected pullback legs, factor and induced map. Do not reconstruct schemes from point sets or silently reduce fibres. The later Jacobian/Fitting smoothness consumer co-develops the needed differential and invariant operations of T117/T121 under its stated dimension hypotheses; do not gate the elementary affine pullback on them (FR-003, FR-004, FR-005, FR-007).
### Unit 151: T114

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T114 **Receiving work:** [formal and native children](owner-tasks.md#t114); requires T172. **Integration:** Deliver `cat.schemes_over_ring@1` at its mathematical and computational owners against its complete versioned API and independent mathematical acceptance. Co-develop T112/T113 with the existing generic slice construction and adjunction; run the relative controls in affine-fibre-maps-v1.cas, reject noncommuting-affine-triangle.cas at mathematical admission, and retain actual relative map action (FR-003, FR-004, FR-005, FR-007).
### Unit 152: T115

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T115 **Receiving work:** [formal and native children](owner-tasks.md#t115); requires T172. **Integration:** Deliver `cat.integral_lattice@2` against its complete versioned API and independent mathematical acceptance. First realize the actual finite discriminant subgroup, pullback, orthogonal and quotient maps using integral Modules@1 and the selected formed/subgroup interfaces; run the U(2) positive and diagonal(2,2) invalid-even-glue controls specified at the leaf owner, and the nonmaximal-glue control in contracts/dsl.md: construct the actual restricted class map, descend through the selected quotient, exercise the nonzero pairing, and compare the induced action on both surviving classes. Establish the quotient isomorphism from Overlattice.discMap, ker_glueClassMap and range_glueClassMap at the formal owner; reject a supplied isometry moving H as an endomorphism of the selected overlattice. Reuse native dual/inclusion and ordinary subgroup/subquotient operations, not an index-only or Smith-coordinate comparison. Co-develop the primitive reduction part of isotropic-quotient-v2.cas with T122/T123/T126: admit the actual primitive isotropic embedding, retain the perpendicular and quotient maps, and reject nonprimitive-isotropic-reduction.cas before lattice refinement. Do not require divisibility one for reduction (only for the indicated integral hyperbolic splitting). Then execute the full #8 isometry, embedding, action and cusp scope; no polynomial-module or all-group-completion prerequisite (FR-003, FR-004, FR-005, FR-007, FR-010).
### Unit 153: T116

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T116 **Receiving work:** [formal and native children](owner-tasks.md#t116); requires T172. **Integration:** Deliver `cat.commutative_rings@3` at its owners against the linked selected research workload and actual dependent maps. Reuse T029 and the ordinary polynomial quotient construction, co-develop the needed polynomial ideal and quotient parts of T109/T112, then supply the selected maps to T113; execute localization-maps-v3.cas before the advanced geometry continuation. Select the native quotient presentation (or the existing map-returning Oscar localization) for zero-divisor inputs, not the integral-domain-only Sage Localization. Retain the actual coefficient composite and selected localization arrows in prime contraction/stalk factorization. Co-develop the actual polynomial ideal comap at T109; exercise the noncoordinate prime, localized denominator and nonzero nonunits in localization-maps-v3.cas. In nonunit-prime-localization-factor.cas admit both selected primes, projections and preceding assertions, then reject the factor as mathematically invalid (x−1 maps to a nonunit), not unknown or a backend failure. Bind the existing native prime-complement localization and Oscar hom on the selected endpoints only after mathematical admission; no reconstruction from a second local parent or separate stalk evaluator (FR-003, FR-004, FR-005, FR-007).
### Unit 154: T117

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T117 **Receiving work:** [formal and native children](owner-tasks.md#t117); requires T172. **Integration:** Deliver `cat.modules_r@2` at its mathematical and computational owners against its specified interface. Original #7 derived Tor/Ext observations and later exact polynomial-coefficient presentation calculus of #9; use the ordinary finite integral operations already at @1.
### Unit 155: T119

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T119 **Receiving work:** [formal and native children](owner-tasks.md#t119); requires T172. **Integration:** Deliver `cat.arrows_modules_r@2` at its mathematical and computational owners against its specified interface. Exact polynomial-coefficient arrow and relation maps, and original #7/#9 derived and resolution continuations; ordinary integral short complexes are @1.
### Unit 156: T120

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T120 **Receiving work:** [formal and native children](owner-tasks.md#t120); requires T172. **Integration:** Deliver `cat.subobjects_modules_r@2` at its mathematical and computational owners against its specified interface. Actual polynomial-coefficient relation and subobject extensions and original research continuations; ordinary integral torsion/invariant subobjects and splittings are @1.
### Unit 157: T121

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T121 **Receiving work:** [formal and native children](owner-tasks.md#t121); requires T172. **Integration:** Deliver `cat.core_modules_r@2` at its mathematical and computational owners against its specified interface. Actual polynomial-presentation Fitting ideals, arbitrary selected scalar-map transport and the distinct fibre-dimension and locally free loci. Co-develop needed ideal and relation maps of T109/T117/T119 and localization/residue maps of T116, not complete geometry. Run fitting-ideal-transport-v2.cas using the selected presentation and ideal extension, including the nonreduced control and actual local trivialization; reject nonfree-local-trivialization.cas at mathematical admission; no non-PID Smith classification or fraction-field substitution (FR-003, FR-004, FR-005, FR-006, FR-007).
### Unit 158: T122

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T122 **Receiving work:** [formal and native children](owner-tasks.md#t122); requires T172. **Integration:** Deliver `cat.bilin_module@2` at its mathematical and computational owners against its specified interface. Integral extensions of the ordinary formed-module calculus and the original #8 isotropic-reduction and other selected research continuations. Use Modules@1 and Quotients(Modules)@1, T123/T126; execute the nonsaturated quotient in isotropic-quotient-v2.cas with its nonzero order-two radical class and actual descended pairing and factor. Do not route it through the primitive-only lattice constructor or silently saturate the relation (FR-003, FR-004, FR-005, FR-007).
### Unit 159: T123

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T123 **Receiving work:** [formal and native children](owner-tasks.md#t123); requires T172. **Integration:** Deliver `cat.arrows_bilin_module@2` at its mathematical and computational owners against its specified interface. Integral extension of actual formed image and quotient/restriction maps, with original #8 research continuations. For T122/T115 retain the fixed-value inclusion into the perpendicular, actual quotient projection and both compatible-map factors; no change to the selected value module.
### Unit 160: T124

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T124 **Receiving work:** [formal and native children](owner-tasks.md#t124); requires T172. **Integration:** Deliver `cat.arrows_groups@1` at its owners against the linked selected research workload and actual dependent maps.
### Unit 161: T125

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T125 **Receiving work:** [formal and native children](owner-tasks.md#t125); requires T172. **Integration:** Deliver `cat.quotients_modules_r@2` at its mathematical and computational owners against its specified interface. Polynomial-coefficient quotient/descent and selected later homology quotient comparisons; ordinary integral quotient, free section and coinvariants are @1.
### Unit 162: T126

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T126 **Receiving work:** [formal and native children](owner-tasks.md#t126); requires T172. **Integration:** Deliver `cat.subobjects_bilin_module@2` at its owners against the linked selected research workload and actual dependent maps. Co-develop the actual orthogonal kernel and mono factors of isotropic-quotient-v2.cas with T122/T123; keep the selected input relation distinct from its saturation.

## Complete product acceptance

### Unit 163: T052

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T052 Run the original first set/cardinal/ring source and session acceptance:
  genuine ambiguity before any leaf call, empty registration, retained bindings,
  rollback and inert discovery. Both required real arithmetic/cardinality
  computations and the original warm <2s feedback hold (SC-001).
### Unit 164: T053

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T053 Run the seven unchanged files sets.cas, finite_sets.cas, numbers.cas,
  fractions.cas, functions.cas, inverses.cas and linear_algebra.cas in full,
  and lattices.cas, RX01–08 and both full RX-LIFT files when their actual selected interfaces exist; run closed algebraic workloads early, not in this textual order. Preserve every selected
  occurrence, full dependent data, actual comparison, positive/negative control
  and complete continuation (SC-002).
### Unit 165: T054

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T054 Run all 153 permanent assertions and 134 positive extension assertions
  in 14 files, with all prescribed negative/control outcomes across all 15 RX
  files. Recover the full mathematically valid spike inventory and required language
  features using the supplemental tests/spike source files and their prescribed outcomes. Keep every original
  statement, expected relation and same-question condition (SC-003).
### Unit 166: T153

Paths: CasElaborator/Inspection.lean, CasElaborator/Session.lean

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T153 Recover object-directed mathematical obligation and construction
  discovery (FR-014, [#10](https://github.com/dzackgarza/cas-dsl/issues/10)).
  Use the independent [public source cases](../../tests/category-versions/object-discovery.cas),
  [inert normal/empty-manifest inspection](../../tests/session/object-discovery-inert.cas)
  and [missing-evidence control](../../tests/session/object-discovery-missing-evidence.cas),
  with their exact [source contract](contracts/dsl.md#object-directed-discovery-and-selected-carrier-comparisons).
  Derive available constructions, hypotheses, composed public routes, selected
  comparisons and realization status from the actual checked object and
  catalogue; inspection is inert. Execute the selected-basis GF(5)^3 and
  ℤ^2 cases, the admitted uncountable-field and rank-zero controls, and
  missing-realization versus missing-applicability evidence through the
  actual comparison with the carrier power. Preserve the original
  post-baseline scope; do not introduce a separate report ontology.

### Unit 167: T173

Paths: CasElaborator/Notebook.lean, lakefile.lean, lake-manifest.json, README.md

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T173 Implement and publish the CAS adapter for the notebook's actual public plugin interface. **External work:** lean-jupyter-kernel feature001 T003, T008 and T013 publish the generic `Worker.Cell.Plugin`/`Worker.Cell.register` interface, its accepted drain-report contract and corrected plugin documentation, by a separate notebook implementer; these generic prerequisites do not wait for CAS integration. **Local work:** add the CAS prelude module in `CasElaborator/Notebook.lean`, importing the published `Worker.Cell` and `Worker.Output` interfaces, register the real CAS session's startup, begin and close operations, and implement its active-cell prepare/commit/cancel/force/drain operations against T170's session. Use the accepted interface after notebook T008, not the historical `draining` field or replay-based plugin. **Acceptance:** the documented `--prelude-module` / `NBDSL_PRELUDE` selection loads the adapter, executes a genuine CAS cell, commits its returned live value and permits later use; failure, cancellation, drain and close obey the published session contract. Publish the compatible adapter/API revision for notebook feature002 T001. **After:** T172, T153 and the named generic notebook prerequisites; use the same checked session and full workload prerequisites as T055. **Consumer:** notebook002 T001–T007, then T055 verifies the complete integration.

### Unit 168: T055

Paths: CasElaborator/Notebook.lean, lakefile.lean, lake-manifest.json, README.md

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T055 **Receiving work:** [lean-jupyter-kernel feature002 T001–T007](https://github.com/dzackgarza/lean-jupyter-kernel/blob/main/specs/002-cas-public-session/tasks.md), by a separate notebook implementer; requires T173, T172 and the complete session/workload prerequisites below. **Integration:** Integrate the actual Lean session with lean-jupyter-kernel at its owner.
  Run the live multi-cell notebook, at least four connected real-engine workflows
  across three areas with [all 17 original connected assertions](quickstart.md#original-connected-notebook-sources) at their pinned source revision, complete actual
  lifecycle/cancellation/inspection and stale-owner controls. Freeze the actual
  applicable implementation tuple and run all original independent extension
  and replacement trials with zero accommodating edits. In the frozen extension
  trials exercise both directions of FR-009: a new structural category reaches an
  unchanged old consumer, and a newly checked derived definition runs on old
  eligible values with unchanged primitive registrations. Fix the general mechanism
  when a trial exposes a gap; no weakening of the trial (SC-004).
### Unit 169: T056

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T056 **Additional receiving work:** [leaves000 T002–T003](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/000-feedback-loop/tasks.md) delivers the specified hook and CI/timing integration using its named shared owners. Engineering starts when its actual prerequisites permit, alongside core work; the full T056 mathematical trial and product closure remain after T172. [contract001 T035](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/specs/001-released-contract-v2/tasks.md) separately adopts that shared normalized durable timing history for the actual protocol harness after its T003 and the AI/QC releases; raw local diagnostics are not its retained history. This contract child does not block T172. **Original acceptance:** Establish the original independent complete-reading/meaning invariance, the FR-012 higher-universe realization/adequacy requirements,
  primitive correctness assessment, generic composition/continuation preservation
  and actual whole-product delivery obligations separately (SC-005). Run the
  complete original 99-root 3×3 kernel workload within 60s and the full RX-LIFT
  22-binding workload within the original shared 200000 heartbeats budget.
  Publish one reproducible compatible tuple and run full baseline acceptance and
  normal tests at the owners; maintain the original focused-feedback budget
  (SC-006). All original later full-B0/parity/client/deployment and recovered
  research-consumer obligations remain due as stated in spec.md and #7–#10.


Use native Spec Kit implement/converge and the existing Frontier Simplify
extension. Continue actual category and kernel work; do not build administrative
milestone machinery or evidence ledgers.

## Closure of the complete original interface and kernel obligations

### Unit 170: T001

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T001 **Closure:** T160–T161 establish the initial core declarations; the exact formal children linked for each later category establish its full remaining domain. Verify their completion and the independent acceptance contract for the whole original obligation below. Fix the literal DSL and independent acceptance inputs before
  implementation. Use contracts/dsl.md, the unchanged 32 original files, the
  retained session cases and the category-version source cases. Check the syntax
  and mathematical meaning against all originals; preserve the expected relations
  and negative strata. Establish one shared compatible Lean/Mathlib tuple.
  Complete the exact initial formal prerequisites of the finite interface in
  frontier A at lean-categories (including the selected subobject/predicate
  routes and actual finite graph maps). Use tests/spike and its independent mathematical requirements; complete their
  formal declarations and actual admissions before implementing the affected
  ports. Preserve all original questions and the actual selected continuations.
  Correct false or ambiguous historical expectations mathematically, not by
  adapting the oracle to the implementation. Establish the actual higher
  interface and scoped ordinary realization of FR-012 at the formal owner;
  retain the original higher-mathematics adequacy obligations. Establish
  FR-013's ideal/presentation, finite-family arity and rank comparisons
  before the corresponding algebraic workloads use them. Establish derived constructions,
  structural routes, chosen-data classifiers and their dependent signatures at lean-categories;
  do not turn derived mathematical definitions into leaf obligations (FR-005/009).
### Unit 171: T002

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T002 **Closure:** contracts002 T001–T006 and T162/T172 establish the initial usable release; contracts001 retains its later full-domain tasks. Consume the complete released interface required by all original workloads. Complete, test and release the actual typed kernel–leaf contract at
  lean-cas-dsl-leaf-contracts, including the binding used by the first real engine, then
  pin the released compatible revision. Use the existing Lean connection and framed
  stdio, no second host runtime. Establish the real Lean client ↔ first real
  category call, including the finite computation and actual Core(Sets) cardinal transport specified in frontier A, retained result use, exact input/output shapes,
  failure strata, malformed reply and lifecycle. Use the selected initial finite category interfaces in the finite core witness
  and T163–T168; candidate interfaces are co-developed before the ordered publication at T172. No protocol freeze is claimed until those
  executable checks pass.

The high-priority development-feedback obligation is owned by
[#16](https://github.com/dzackgarza/cas-dsl/issues/16) and co-developed
with the first real category slice and [lean-categories#248](https://github.com/dzackgarza/lean-categories/issues/248);
see FR-011 and the quickstart. T171 makes the actual agent edit/check/consumer
loop work before substantial dependency growth; do not wait for the final
acceptance corpus or count an installed tool as delivery.

## Complete common kernel obligation

### Unit 172: T003

Paths: lakefile.lean, lake-manifest.json, lean-toolchain, :(glob)CasElaborator/**

Commit check: `just test-commit`. Milestone push check: `just test-push`. Acceptance: the complete requirement below.

- [ ] T003 **Closure:** T163–T170 implement the generic core before broad mathematics. The later integration tasks exercise every remaining original typed form and continuation through that same mechanism. Verify the complete original requirement below; this is not permission to defer the core until those consumers. Implement the common Lean kernel in CasElaborator/ using the actual
  typed upstream declarations. Co-develop the first persistent checked Lean
  invocation/session API with T002 and the first finite category leaf, run their
  real computations, and freeze and pin the jointly tested contract before
  extending this same API to subsequent category versions. Implement complete generic reading, typed catalogue
  loading and source-dependent admission/registered proof discharge, exact
  first-binding structural resolution and whole-family comparison or permitted designation,
  generic execution of upstream checked derived definitions (no mandatory additional
  registration or name-specific execution case),
  constructor-functor object/map actions, numeral/literal maps, selected
  occurrence/refinement/choice context (data-model.md: Binding.Occurrence ID is unique within the session generation; Selected structure retains references to the actual occurrences), dependent endpoints, limits/colimits with
  actual legs and mediators, including the source/image diagram and apex/leg transport of a created limit in T007/T011, natural cells and fibration maps, prescribed lift
  sequences with all earlier outputs, parameterized constructors and binders,
  lazy/callable/indexed values, exact realization selection and typed reply
  admission. Keep contexts and live handles atomic, handle failure, cancellation,
  close/restart, capture ownership and deferred use without replay. Provide inert
  discovery/inspection and mathematical rendering. After the direct runtime path
  works, implement generic elaboration of the fixed DSL over that API and the
  selective public .cas acceptance driver and normal test recipes. Test the actual
  reading/dispatch/continuation mechanism separately from numerical correctness.
  Consume the contract's shared InterfacePort and Manifest.admit over the actual
  resolved typed port data. The contract's declaration-only reference already
  exports accepted formal signatures and structural owners without a kernel.
  Co-develop the concrete typed port descriptions and their publication probe
  with T002; export that very admission relation through InterfacePort.publication.
  The probe may live in the contract workspace or the direct Lean client;
  it does not depend on the surface kernel. Check exact
  category/version/pair mismatch, two competing registrations, domain
  restriction, preferred-route validation and atomic rejection before
  freezing the first real interface (T002).
  At the first finite core/diagram workload, exercise independent selections
  of the same checked construction, an alias and repeated projections with a
  controlled peer returning distinct handles; assert exact subsequent selected
  inputs and reuse for aliases/projections (FR-004, FR-007). Do not use
  expression equality or endpoints as occurrence keys. Use the real finite
  core regression in T005 for the mathematical composition and admission.
  No imported archived kernel.
  No mathematical category, port implementation, engine dependency, name table
  or duplicate contract belongs in the kernel. Establish their generic operation in T163–T170 before T172; every later category-version workload must use that same mechanism. Complete the additional original typed domains and continuations through their named downstream integration tasks.
