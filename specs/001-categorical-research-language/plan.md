# Implementation Plan: Categorical Mathematical Research Language

**Branch**: main | **Spec**: [spec.md](spec.md) | **Roadmap**: [#1](https://github.com/dzackgarza/cas-dsl/issues/1)

## Version selection

The initial product is the ordinary categorical construction calculus across a broad graph of concrete domains. Derive the required operations backwards from the actual fixed source, original spike and native common-CAS construction questions, including their subsequent map and object uses. Reuse the archived operation-level derivation rather than repeating a catalogue enumeration. Assign the earliest required concrete domain at the mathematical owner; unrelated native construction work does not gate an earlier spike computation. Use the actual basic Sage construction surface and the mathematical foundations to specify the generic constructions, mapping objects, functors, mediators, classifiers, presentations, tensors, actions and scalar changes. Close these under their mathematical dependencies at the category-local owners. Native research compares every credible existing implementation of these concrete interfaces before selection, including complete dependent outputs and subsequent uses; document decisions and superseded alternatives in the category-local research. No general new CAS is needed. Fixed acceptance and spike recovery are independent requirements. Advanced geometry, indefinite lattice and other specialized research algorithms and full parity accounting follow the basic interfaces they consume, with the original scope unchanged.

## Architecture and stack

**Kernel**: Lean, using the current shared Lean/Mathlib tuple and actual typed
`LeanCategories.Catalogue` declarations, not an export interpreter. Build a persistent
Lean session whose checked invocation API can be used directly from Lean.
Reuse `CasContract.Registration`, `CasContract.Port` and `CasContract.Failure` from
lean-cas-dsl-leaf-contracts; add the released contract as a direct Lake dependency.
Select the existing `Conn`, frame codecs and Lean `IO.Process.spawn` for
initial transport. Use ordinary typed Lean calls, not a second VM or host wire
protocol. The [runtime decision and alternatives](research.md#runtime-placement)
record why a separate Rust host is not selected, including lean-rs, lean-rs-host
and Telltale. If native hosting becomes necessary, use compatible existing
bindings to the same checked Lean API; no second mathematical runtime.

**Leaf implementation**: import the released category interface and an existing
CAS/library in the engine's natural language. Bind its constructors, maps,
operations and structural actions to native engine calls, using reusable
argument/result codecs, handle storage, registration and invocation from the
contract binding. Retain native objects and actual dependent results. One
engine process may implement multiple category interfaces.

Each category owns its [specification and implementation research](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs).
Use the actual native APIs chosen there. Begin with the [Sets](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md),
[Core(Sets)](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/002-core-sets/spec.md) and
[Cardinals](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/003-cardinals/spec.md) implementations.
The [execution contract](contracts/execution.md#implementing-a-category-through-the-public-interface)
describes the common author-facing interface.

**Notebook**: lean-jupyter-kernel consumes the same session; no separate
mathematical interpreter. Build/test in the existing shared research environment;
no archived checkout or separate Lean/Mathlib installation.

## First work: specify and freeze the public interfaces

1. Fix the [literal mathematical DSL](contracts/dsl.md), all 32 original .cas files,
   and the supplemental category-version and [spike-recovery source cases](../../tests/spike/README.md). These are independently true
   mathematical questions (plus explicitly designated negative controls). Define
   their meaning before building code; preserve their assertions.
2. Finish and release the kernel–leaf contract at its owning repository: one
   versioned typed category interface and wire protocol, actual data shapes,
   request/reply/error/handle/capture/lifetime semantics, exact input form and
   selected realization. Retain published cas-computation/2 if it suffices; do not
   invent a competing protocol. Fix the shared dependency tuple. Verify the real
   Lean client ↔ first actual category leaf handshake and complete request/reply/error/handle path
   using the actual first category. Pin the tested contract commit/version. This is
   the first implementation task, not a claimed existing freeze. The freeze is
   ordinary versioned API compatibility, not credential isolation or a seal.
   Subsequent new categories add mathematical interfaces through the same contract.
3. Use the checked Lean invocation API directly with the first real leaf. The
   unpretty interface is acceptable: give actual formal declarations, parameters,
   checked arguments and selected operations to the runtime. No .cas parser or
   pretty printer is a prerequisite. Observe the actual mathematical result, not a
   synthetic substitute. Then implement generic elaboration of the frozen source
   syntax. Run the same literal .cas cases through the public session; never change
   the questions to fit the implementation.

## Mathematical interpretation

Use the formal owner's higher-categorical foundations, not a new
ontology of the current Lean or CAS types. The first finite, scalar and
module interfaces use the actual ordinary categorical model and its
proved comparisons; the independent higher interface and adequacy
requirements are the existing lean-categories
[foundation work](https://github.com/dzackgarza/lean-categories/issues/30)
and original FR-021, restored as FR-012. Work on the relevant selected
interfaces with the category versions, without making a general
higher-category evaluator a prerequisite for finite arithmetic.

In the early algebra frontier, interpret finite-family gcd through
the regular-module image and principal-generator selection. Reuse
the existing free-cover, ideal/submodule, quotient, and cardinality
interfaces and their exact comparisons. Interpret the finite matrix
and span rank observations by the cardinal rank of the actual image
or span; the natural-number computation is a finite realization.
The [mathematical analysis](research.md#higher-categorical-semantics-and-intrinsic-invariants)
specifies the required comparisons and the common arity rule.

## Milestones: category versions, not kernel subsystems

At BilinModule@0 first use native exact curried kernels, their actual inclusions, and ordinary quotient descent with identity on the fixed value module. Execute fixed-formed-quotients-v0.cas and reject one-sided-formed-quotient.cas. Replace the finite JSON graph-only restriction on rational formed inputs in backends/sage_bilinear_lift.py with native module/pairing restriction and actual linear maps; retain selected basis comparisons and factors. Do not enumerate rational carriers, identify the two handed radicals or switch to a variable-value quotient when a fixed-value cocone does not exist. At the next formed frontier, bind native selected signed duals and both formed quotient maps through ordinary integral module interfaces; run formed-cokernel-v1.cas first. At the integral formed frontier compose the ordinary integral orthogonal kernel and fixed-value quotient maps (T122/T123/T126); isotropic-quotient-v2.cas distinguishes literal nonsaturated torsion quotients from primitive lattice reductions (T115), including divisibility two without unit hyperbolic splitting. Reuse the native projection and comparison, then the quadratic-isotropic subgroup pullbacks and discriminant comparisons at IntegralLattice@2. Use the native dual inclusion, restricted class map and ordinary presented quotient factor to construct the actual comparison; do not identify a native Smith-coordinate group with the selected orthogonal subquotient by order. Execute the nonmaximal-glue and stabilizing/nonstabilizing isometry controls in the DSL contract. Establish the formal quotient isomorphism and pairing comparison from the existing kernel/range theorems at lean-categories, rather than manufacturing a second lattice representation. No polynomial presentations, separate lattice quotient engine or arithmetic stabilizer prerequisite; retain the full #8 scope. The exact interfaces and controls are in the linked [category versions](category-versions.md).

At the affine frontier, use actual contravariant Spec/Γ and the generic selected pullback of the native algebra pushout. The earliest formal affine placements and polynomial free maps remain @0; the finite quotient/relative fibre map controls are @1. Co-develop the needed polynomial ideal and exact presented relation-module interfaces (Modules@2 for polynomial Kähler outputs); those differential computations do not gate the elementary rational fibre calculation. Reuse the native map-returning base-change implementation, checking base compatibility before factorization. Preserve nonreduced coordinate algebras and actual projections; reject carrier-identity slice lifts between distinct structure arrows. Exercise affine-fibre-maps-v1.cas and noncommuting-affine-triangle.cas before advanced geometry; no point-set geometry wrapper or private fibre evaluator.

Use the broad ordinary construction strategy in [category-versions.md](category-versions.md): finite sets, maps, diagram constructions, actual quotients, slices, points, functor and order structures first; then elementary algebra, ordinary module and presentation calculus, actions, scalar change, free algebras, tensor/dual, graded/filtered/super structures and complexes. Co-develop their closed domains with the common kernel. Extend coefficient and symbolic domains to recover the spike, then deepen the formed/lattice and later research interfaces. The frontiers may overlap by actual dependency; no global all-v0-before-v1 gate and no serial structural category traversal. Basic finite PID maps and presentations belong with ordinary modules, not with advanced research. At Fun(BG,Mod_R)@0 first co-develop the actual finite group action and ordinary integral module arrow/subquotient calculus; use native action admission, equalizers and coequalizers on the selected coefficient module, without waiting for the full Hopf/group-like recognition interface. Retain the actual invariant and coinvariant mediators and adjunction comparisons, including trivial actions; do not infer them from generator labels or switch to rational coordinates. The group algebra and diagonal tensor continuation uses its actual algebra/coalgebra maps and the selected ordinary tensor morphism on each group generator. Lift the existing coefficient extension/restriction adjunction pointwise along the supplied coefficient map (finite-free ModulesTotal@0 first, presented @1 as needed). Run the sign tensor and characteristic-two continuation in group-modules-v0.cas with actual tensor/extension arrows and the factor of the extended fixed inclusion; the latter is not an isomorphism in general. Reuse the maintained group_scalar_change transport and tensor_product_map with selected endpoints rather than separate action arithmetic or a rule that invariants commute with extension. At Bialg(R)@0 co-develop finite Monoids@0 and ordinary finite free module/tensor maps, then native basis linearization and group-like restriction on the selected monoid-algebra parents. Retain coefficient inclusions, the actual augmentation and coalgebra maps, and the generic adjunction components. A noninjective basis map must sum colliding coefficients by native linear extension; use no group-only adapter or inferred Hopf refinement. Keep the separate general group-like search outside this first domain. At AlgAss(R)@0 implement the free-domain algebra and degree maps with Modules@0, then co-develop its cyclic integral symmetric quotient with Modules@1. Use the actual native polynomial cover and quotient, allowing a private multivariate engine for nonmonic relations; preserve the degree-one comparison and induced algebra/degree maps. The same generator-map extension supplies the universal factor, not a separate torsion evaluator. For divided powers use the maintained native relation presentation and degree-map action on the actual source and target; exercise the order-two to order-four inclusion, its reduction and homogeneous multiplication before accepting the cyclic integral domain. Do not replace divided powers by symmetric tensors or use a linear-map constructor for the homogeneous point law. At Graded(Mod_R)@0 and Filtered(Mod_R)@0 co-develop the ordinary presented module quotient calculus of Modules@1, including torsion pieces. Reuse the unframed native direct sum, actual degree maps and quotient descent; distinguish finite point support from finite family support. Use the actual selected word grading for tensor algebras and do not use a compatible-basis conversion on nonsplit flags. Reject a supplied nonpreserving map before constructing its graded/filtered lift. At Super(Mod_R)@0 reuse the existing graded convolution and even map action, selecting native signed tensor multiplication only when its degree parity agrees with the selected parity. Construct the signed symmetry on the actual ordered tensors, including characteristic two, using native homogeneous summands and the existing tensor maps. Reuse the exterior algebra functor on supplied generator-module maps; keep its selected endpoint comparisons. At Ch(Mod_R)@0 co-develop the bounded grading and free/presented integral module maps; use actual cycle/boundary inclusions, selected quotient descent and degreewise finite-free extension. Do not compute a homology invariant and reconstruct a quotient from it. Form the signed cone using existing biproduct maps, retaining both triangle arrows and the selected shifted source. Validate the free augmentation by its actual induced maps before extending the model. Ordinary extension of a nonfree complex is not a derived model without its own comparison; an acyclic cone of presented terms need not contract. Use the native shift and finite module map/quotient calculus, not a cone invariant or a second homological runtime. At the named-carrier frontier, co-develop the existing product, cardinal and selected map interfaces (Sets@2, Core(Sets)@2, Cardinals@1) on mixed finite/countable factors before End/Aut or polynomial continuations need them. Do not derive a cardinal or projection by enumerating the carrier; the independent mixed-products-v2.cas check exercises the actual cone and empty-factor cardinal law. Reuse actual formal constructors and native computation choices at their generating owners. At the finite order frontier, admit the exact reflexive relation before invoking a native constructor that generates a partial order; do not let native transitive closure repair invalid input. Use the common finite graph, product and actual order-forgetful actions. Co-develop PartialOrders@0 with the linear specializations, but do not require a total order for a general partial order. At Top@0 retain the exact finite family of opens, admit continuous arrows on their actual selected endpoints, and use the generic finite diagrams and set quotient with initial/final topology. The native theorem-only map constructor must not admit unproved caller data. Establish the label/carrier comparisons and the two adjunctions independently of scalar domains. Repair the native finite open-family representation and replace the incorrect maximal-extension test in the native subspace constructor by distinct inverse images of the actual opens along the selected mono. Reuse the generic set factor and initial-topology theorem, not a second topology evaluator; the three-point-chain control in finite-topology-maps-v0.cas detects the old false rejection even when the original inclusion is continuous; the combined metric fixture belongs at MetricSpaces@0. At that frontier use the exact real-point subset of Fields@2/LinearOrders@1 with finite graphs and Top@0. Reuse the selected set cone and exact native max; retain both selected distances and the nonexpansive maps even when their induced topologies coincide. Admit the full metric axioms and contraction condition before the corresponding construction; do not substitute shortest-path closure or continuity for admission. At the ordinary finite group frontier, co-develop Subobjects(Groups)@0 with finite group action and set quotient interfaces. Use the native GAP left/right/double cosets in the selected ambient and retain actual projections and induced factors; a nonnormal subgroup gives coset sets, not a group quotient. Exercise finite-cosets-v0.cas and its two protected negatives before requiring arithmetic-group or lattice algorithms. At Groups@0 co-develop the actual finite subgroup and rank-one free group coequalizers with the generic diagram mediator; bind GAP normal closure and the selected quotient homomorphism, then its actual descended map. Run the free-algebraic-constructions-v0.cas continuation and noncoequalizing-group-factor.cas without a separate source resolution, coset-set substitution or general presented-group solver. For the later finite-image reduction of an arithmetic action retain its actual homomorphism, image subgroups and theorem hypotheses, not merely the resulting count.

At Filtered(Mod_R)@0 use native tensor-map images and sums, successive quotients and Graded(Mod_R)@0 on the integral presentation domain; the comparison is a descended map, not automatically invertible (nonflat continuation of graded-filtered-v0.cas). At the module invariant frontier, use the existing selected relation-matrix Fitting operation already for ordinary integral presentations. Extend it to polynomial and quotient coefficients with the same native presentation and ideal maps. The scalar-change comparison uses the image of the tensored ideal inclusion, not that possibly nonmonic map itself. Derive fibre-dimension strata and actual local-freeness admission from the Fitting ideals, with localized trivializations on the admitted locus; preserve nilpotents. Run the independent fitting-ideal-transport controls before the geometric Jacobian consumer, without requiring Smith decomposition off PIDs.

Integer localization, including the zero ring and a noninjective factor to a residue ring, belongs with CommutativeRings@0 and its concrete scalar domains. The later polynomial quotient principal opens and prime/stalk maps use that same universal factor; retain the selected coefficient composite and both localization maps. Use native Sage localization on integral domains and a native quotient presentation or existing Oscar localization on general admitted presented quotients. Do not pass through a fraction field to implement a noninjective or zero localization.

At Sets@4, reuse exact affine integer maps, native integer divisibility and modular solving for their image/preimage predicates; keep actual map and inclusion handles distinct from normalized coset descriptions. Co-develop Subobjects(Sets)@2 and predicate interfaces@1 before claiming the symbolic version.
Every category has its own version-tagged categorical mathematical API specification and research. Each version specifies its intrinsic mapping objects, operations, universal constructions, property and invariant functors, and chosen presentation fibres on its supported mathematical domains. The basis, coordinate, free-cover and module-property categories are distinct selected interfaces. Co-develop the actual parameter and result categories; use their comparison maps for derived operations, not duplicate ports. Implement the actual object, morphism, point and functor signatures; generate the released typed contract from the accepted mathematical declarations. In particular, implement relative tensor maps through their selected balanced quotient and admit independent handed actions; the quadratic rational field control belongs with finite field presentations, not later real/complex embedding support. Descend the twisted tensor's actual outer actions and its balanced comparison through the same native rational relation quotient used for the matrix control. Check the selected map laws before descent: a left-linear identity need not be a bimodule morphism, and ordinary multiplication on the two twisted carriers is not balanced. Use the generic selected quotient mediator, not a special conjugation evaluator or a central tensor over K. A native value is only the representation of the actual mathematical result. Each leaf can use
the same native CAS routines as other leaves. The common kernel develops
with these real consumers, not as successive subject-specific components.

Before implementing a category version, its actual Lean definitions, domains,
constructors, operation signatures, structural functor actions, laws and
computational obligations must exist at lean-categories, checked at the selected
dependency revision. Correct a missing formal declaration there, not in the
kernel or leaf. Use the published concrete contract to implement the category at
lean-cas-dsl-leaves (implementation issue [#8](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/8)).
For every version: perform the selected computations via the real leaf, then
execute the specified literal DSL cases through the same kernel. A version has concrete port domains and retained outputs, not falsely
complete Sets. Computation and formal interpretation remain independent. Missing operations
outside it remain missing implementations, not type errors.

The public DSL implementation follows the direct runtime path, rather than
blocking category work on parser completeness. Add the generic reader, dependent
selection, proof discharge, declared transport, and session mechanics as needed by
the already fixed source cases. The old five user stories remain full integration
requirements, not five sequential source-module tasks. The full mathematically valid original spike (including the added source
questions and protected negative cells), all 153 permanent and 134 positive extension assertions, all protected controls, live notebook, frozen
extension trials, 99-root and full RX-LIFT budgets remain due. Preserve the broader
B0/parity and research-consumer requirements in spec.md.

## Verification and limits

During development run the changed mechanism and exact public statements affected by the change, not every assertion in the containing workload. At a category-version milestone run its complete acceptance; retain whole-product acceptance at the original integration milestones. If a prerequisite is missing, establish it at its actual owner, or co-develop the mutually dependent interfaces; do not wait behind a publication cycle. Inspect the implementation diff for the prohibited substitutes below; remove a fundamentally invalid path and reconstruct from the typed declaration rather than add an adapter or exception. The [historical failures](research.md#earlier-ownership-and-feedback-failures) explain these choices.

At the first finite core/diagram interface, exercise the retained-selection
mechanism with two independent occurrences of the same construction,
an alias and a repeated projection. Use a controlled protocol peer to
distinguish returned handles and check exact selected inputs to subsequent
calls. Separately execute the real finite core composition and mismatched
inverse-endpoint cases. This recovers the archived occurrence and inverse
regressions without building a lift-specific evaluator or waiting for the
formed-mathematics frontier.

At the named residue-module frontier (Modules@0 and T154), compose the actual rank-one quotient maps with the supplied generator. Execute the noncanonical generator and noninvertible arrow cases in modules.cas; reject a nongenerator and a target point not killed by the source relation. Use existing native module hom and quotient descent rather than a second cyclic evaluator or a carrier-profile rule. This is the small residue presentation domain needed before the internal Hom construction, not a dependency on its general @1 relation solver. At Modules(R)@1 reuse the selected native relation-kernel internal Hom and its actual point/arrow comparison. Exercise precomposition and postcomposition independently on cyclic integral modules before their composite (internal-hom-v1.cas); derive dualization from the same action into the regular module. Do not build a second dual evaluator, infer dualizability from a represented Hom, or substitute a matrix transpose for the selected presented map. At ordinary finite-free scalar change, run the map reduction and unit naturality in scalar-change-v0.cas before presented/coextension algorithms. Non-flat extension need not preserve monomorphisms; the coefficient map determines the induced map. Reuse the same typed functor and adjunction mechanism for the later presented transpose equations. At ModulesTotal@1 the left and right adjoints have different map actions: apply the coefficient map to tensor presentations and use native Hom postcomposition for coextension. The inclusion and reduction between ℤ/2 and ℤ/4 in scalar-change-v1.cas distinguish them before any later group coinduction; retain actual endpoints and evaluation. Do not require a finite integral presentation for restriction of ℚ. At Groups@0, use the existing finite Sets graph interface and native generator-image homomorphisms for the relabeling and transpose checks in T020, before general presentations.

At Sets@1/FiniteSets@0, exercise both original pullback cardinal assertions and the selected cone continuation in finite-diagrams-v1.cas before named infinite carriers; transport the actual image cone and its maps through the declared creation lift and cardinal action, with no form-specific cardinality port. At the same frontier run finite-slice-base-change-v0.cas: preserve distinct structure arrows at equal carrier/base, their induced map actions and actual adjunction components through T007/T057/T005/T003 (finite diagram, arrow triangle, selected comparison and kernel interfaces), not a relative-object registry or a separate adjunction evaluator. The product in the slice is the selected pullback and the coproduct in the coslice the selected pushout; lift their actual legs and mediators through the same generic diagram interface, including the induced structure arrow. Use the coherent selected adjunction object values in every component and arrow action, not newly reconstructed endpoints. Check both adjunction triangles, the remaining unit/counit naturality equations, exact coverage of the five compatible pairs and four tagged-injection classes, and reject both noncommuting identity triangles. Do not create a second native product or quotient algorithm. At the same frontier, T129 exercises finite-structured-maps-v0.cas through the selected terminal coslice, including pointed kernel/cokernel factors and rejection of the carrier identity between distinct marks. Reuse the generic diagrams, not a separate pointed arithmetic implementation. T135 uses the same finite pullback/coequalizer and actual arrow squares for effective quotient comparisons and induced maps; finite-quotient-actions-v0.cas distinguishes generated relations, distinct induced maps, both effective quotient and image/coimage comparisons and the actual transformation of selected subquotient spans with both commuting squares. Establish the typed formal constructions at lean-categories and bind the native image and mono-factor routines at Sets@1 with T135 and supplied finite mono arrows from T013, not a private representative or span evaluator; reject the wrong-image mono and the noncommuting span map at admission. Co-develop T142 with Groups@0, its arrow/subgroup interfaces and these finite diagrams. First execute finite-action-restriction-v0.cas with the actual restriction functor and the finite pullback of its action evaluation, then group-actions-v0.cas through the same generic adjunction data, with actual orbit/fixed arrow transport and free/cofree transposes on the noncommuting S₃ action, followed by the complete specified domain. The native group action retains its source homomorphism and uses the existing source subgroup preimage; no object-specific restriction factory or duplicate transporter engine. Repair the existing free/cofree native call sites that incorrectly require a public group enumeration: bind the explicit internal point layout to the actual group carrier and use the existing product/function maps, including layout-independent evaluation. T155 uses the same action comparison and rejects the transitive nonfree and empty actions before its unique-transporter computation.

Separate typed kernel reading/dispatch evidence, correctness of the independently
specified category computation and whole-product delivery. A peer proves the
first only; real registered leaves prove actual execution, and independent
mathematics fixes the expected results. Keep the initial feedback under the
existing warm budget. No hand-authored mathematical ID tables, metadata parsing,
truncated agreement search, host equality, alternate input fallback, stale
context reconstruction or test-only endpoints. Reuse the typed upstream registry
and its route/comparison APIs. Keep kernel source ≤6000 lines, any necessary
mechanical bridge ≤2000, active spec+plan ≤400; no Expr.mdata side channels or
tracked raw runtime logs. These limits are engineering choices, not evidence
of correctness. Use existing Spec Kit implement/converge and Frontier Simplify
reviews; no additional administration.
