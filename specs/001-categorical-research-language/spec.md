# Feature Specification: Categorical Mathematical Research Language

**Feature Branch**: `main` | **Created**: 2026-11-28 | **Status**: Specified, implementation open

**Input**: [Successor roadmap #1](https://github.com/dzackgarza/cas-dsl/issues/1), issues #2–#6, the approved mathematical execution model and unchanged [acceptance corpus](../../tests/acceptance/). [Historical source](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/spec.md) defines the original complete questions, independent trials and later delivery scopes; its original mathematical requirements remain binding; the current order is fixed below.

Authority: [#1](https://github.com/dzackgarza/cas-dsl/issues/1) (roadmap); work units [#2](https://github.com/dzackgarza/cas-dsl/issues/2), [#3](https://github.com/dzackgarza/cas-dsl/issues/3), [#4](https://github.com/dzackgarza/cas-dsl/issues/4), [#5](https://github.com/dzackgarza/cas-dsl/issues/5), [#6](https://github.com/dzackgarza/cas-dsl/issues/6), [#7](https://github.com/dzackgarza/cas-dsl/issues/7), [#8](https://github.com/dzackgarza/cas-dsl/issues/8), [#9](https://github.com/dzackgarza/cas-dsl/issues/9), [#10](https://github.com/dzackgarza/cas-dsl/issues/10), [#16](https://github.com/dzackgarza/cas-dsl/issues/16), [#17](https://github.com/dzackgarza/cas-dsl/issues/17), [#20](https://github.com/dzackgarza/cas-dsl/issues/20), [#21](https://github.com/dzackgarza/cas-dsl/issues/21), [#22](https://github.com/dzackgarza/cas-dsl/issues/22), [#23](https://github.com/dzackgarza/cas-dsl/issues/23), [#24](https://github.com/dzackgarza/cas-dsl/issues/24), [#25](https://github.com/dzackgarza/cas-dsl/issues/25), [#26](https://github.com/dzackgarza/cas-dsl/issues/26), [#27](https://github.com/dzackgarza/cas-dsl/issues/27).

## Purpose and responsibility boundary

Constitution I–V governs the programme; each owner maintains its own specifications under IV's explicit authority boundaries. This feature owns the complete user-facing workload, checked generic runtime, session and independent consumer acceptance, not mathematical definitions, wire protocols or native algorithm choices.
Version 1 of the [roadmap](roadmap.md) builds the ecosystem: a generic core, the contract language, isolated roles and a protected suite, demonstrated with small real leaves and ending when a less capable agent adds a category without a kernel change (v1.19). Substantive downstream mathematics is versions 2 to 5. The hard part is the kernel, transport and the way 1-cell and 2-cell obligations reach a leaf author; the plan gives them the first place. [Category versions](category-versions.md) retain complete later domains and acceptance. The [literal DSL](contracts/dsl.md) and original sources fix acceptance before implementation; execute the same questions through the typed Lean runtime before surface elaboration.

Recover the entire fixed acceptance and valid original [spike specification](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb11/SPEC.md)
and [inventory](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md).
The [supplemental sources](../../tests/spike/README.md) fix missing questions, protected negatives
and corrected root/enumeration expectations; establish their formal admission. The ordinary
categorical construction calculus is also required independently of the spike. Initial exact
algebra precedes general symbolic/calculus support; full recovery, B0, later research and parity
remain due in their dependency-closed domains.

## User Scenarios & Testing *(mandatory)*

### User Story 0 - Construct functor images entirely through public APIs (Priority: P0)

A researcher applies a declared functor and its map action to any admitted source object, including objects returned by other operations, and composes the results into another category's constructor. Every constructor argument comes from guaranteed public source APIs. No construction history, inheritance or transported packet is required. The first witness uses finite free-pointing, forgetting and products, with actual nonidentity arrows. [C01–C17](contracts/functorial-transport.md#required-acceptance) require both frozen extension directions, unchanged C01–C09/C14 consumers on a second implementation and the C10 mixed-engine returned-map continuation, exact choices and domain checks through the genuine runtime and public session. C15 additionally composes actual results and defining maps across Sage and GAP/CAP in one public session. C16/C17 require separate mathematical choices made only after the final relevant base freeze, with protected independent expected relations and unchanged base consumers. Checked general mathematical laws belong to lean-categories; correctness of their actual evaluator belongs here. **Exit:** version 1 of the roadmap, whose milestone v1.18 closes T172. All later stories retain their full original acceptance and follow that exit.

### User Story 1 - Evaluate sets, cardinals and rings (Priority: P2)

A researcher defines objects and computes exact cardinals and arithmetic in a specified
ring, retaining named objects across cells. The researcher can tell a missing engine
implementation from an ambiguous or invalid mathematical expression.
**Why this priority**: Elementary algebra follows the proved core and the required finite constructions.
**Independent Test**: [#2](https://github.com/dzackgarza/cas-dsl/issues/2), real session,
selected original set/cardinal and ring statements, and negative controls.
**Acceptance Scenarios**:
1. Given the real category implementations, when the researcher asserts
   `|(ℤ/4)^3| = 64` and `2 · 3 = 6 in ℤ`, both hold by registered computation;
   numerals, multiplication and equality use the actual categorical constructions.
2. Given distinct finite isomorphisms with the same endpoints, retain both
   map pairs and transport each to the common cardinal equality arrow.
   Reject both invalid inverse cases in [frontier A](category-versions.md#a-finite-mathematical-interface).
3. Given a named finite product or power, later cardinality and property operations use
   the retained object, structural transport and target constructor. Infinite and empty
   cases retain their actual cardinal meanings.
4. Given no implementation, the same meaningful request is refused as `noImplementation`
   with the uncovered region; given two routes without a selection, it is refused as
   `semanticAmbiguity`, both before any leaf call. A failed cell leaves earlier objects unchanged.

### User Story 2 - Construct and compose maps and universal objects (Priority: P1)

A researcher constructs graphs, maps, products, coproducts, pullbacks and linear-algebra
objects, uses their actual legs and mediators, and admits constrained elements.
**Why this priority**: After T172, complete the finite maps and universal constructions before the algebraic consumers that require them.
**Independent Test**: [#3](https://github.com/dzackgarza/cas-dsl/issues/3), all of
sets.cas, finite_sets.cas, numbers.cas, fractions.cas, functions.cas, inverses.cas and
linear_algebra.cas.
**Acceptance Scenarios**:
1. Given a selected cone/cocone, applying its leg and universal factor uses that
   occurrence and the defining maps, not another equal apex. Independent
   equal-expression construction occurrences remain distinct; aliases and
   repeated projections retain their original selected result. The same
   requirement applies to core maps sharing endpoints, slice/coslice structure arrows and their adjunctions, and later lifts. The [finite relative control](../../tests/category-versions/finite-slice-base-change-v0.cas) distinguishes the relative product and coproduct from the carrier constructions, checks actual factors and both triangle equations, the descended slice coequalizer structure and induced coslice equalizer structure, and the four nullary factors over a two-point base. It rejects noncommuting carrier identities and factors that fail the parallel-map equation despite being valid relative maps. The [finite endofunctor control](../../tests/category-versions/finite-endofunctors-v0.cas) retains selected functors, natural components and pointwise factors, distinguishing horizontal from invalid vertical composition of singleton cells. The [List continuation](../../tests/category-versions/list-functor-actions-v1.cas) uses the actual registered nested-list component maps at Sets@2, without enumerating List(X).
2. Given a map or matrix, composition, application, kernel/image and later operations
   preserve the actual source and target, including both maps of the finite image factorization and inverse coimage comparison in [finite-quotient-actions-v0.cas](../../tests/category-versions/finite-quotient-actions-v0.cas); inclusions and admissions require their
   independent evidence, including the declared domain of inversion. A selected
   localization retains its arrow and admits a universal factor exactly when
   the supplied map inverts the denominators. The independent
   [integer control](../../tests/category-versions/localization-maps-v0.cas)
   includes a residue target; the later [presented-ring control](../../tests/category-versions/localization-maps-v3.cas)
   distinguishes zero-divisor localization from a fraction field and exercises prime contraction, the selected local map and its action on an inverted denominator; reject the factor at an incompatible prime.

### User Story 3 - Refine and transport structures; compute lattices (Priority: P3)

A researcher queries properties, keeps simultaneous refinements, changes presentations,
uses higher comparisons and fibration transport, and calculates with formed lattices.
**Why this priority**: Prescribed research depends on actual refined and transported data.
**Independent Test**: [#4](https://github.com/dzackgarza/cas-dsl/issues/4), lattices.cas,
RX01–RX08 and both RX-LIFT files in full.
**Acceptance Scenarios**:
1. Given independently justified classifier evidence, refine the binding without losing
   its identity or other selected structures. True, false and unknown remain distinct. The [countable classifier control](../../tests/category-versions/countable-actions-v0.cas) transports finite and enumerated carriers and noninjective maps into the full subcategory, preserving the actual composite and selected product factors; countability does not select an enumeration.
2. Given distinct presentations of F₉ or multiple structural routes, use the actual
   comparison, direction, map action and higher data; reject unresolved ambiguity.
3. Given the prescribed MonoLift, each of its four stages consumes the actual preceding
   data; the universal factor uses the complete selected lift and remains reusable.
   The full 22-binding continuation, negative and nonzero factor cases are unchanged.
4. At the fixed-value frontier execute [handed radicals and distinct quotient factors](../../tests/category-versions/fixed-formed-quotients-v0.cas),
   rejecting the [one-sided relation](../../tests/spike/negative/one-sided-formed-quotient.cas) without changing the fixed value module.
   For negative A₂ execute the [actual dual, formed quotient and distinct factors](../../tests/category-versions/formed-cokernel-v1.cas),
   including the nonzero mixed relation killed by the variable-value projection.
   In #8 gluing distinguish bilinear and quadratic isotropy and retain actual subgroup
   inclusions and quotient comparisons (IntegralLattice@2). Execute the nonmaximal-glue control in the [DSL contract](contracts/dsl.md#selected-overlattice-discriminant-comparison): the comparison has nonzero source and target, preserves the selected pairing, kills the actual gluing subgroup and commutes with the supplied stabilizing isometry. Reject a nonstabilizing isometry as a map of that same overlattice.

### User Story 4 - Execute the full mathematical language (Priority: P4)

A researcher combines polynomial rings, affine algebra/scheme placement, factorizations,
differentials, exact and approximate calculus, formal series, progressions and callable or
indexed infinite families with earlier results.
**Why this priority**: The baseline must support connected research beyond elementary algebra.
**Independent Test**: [#5](https://github.com/dzackgarza/cas-dsl/issues/5), all 32 fixed files.
**Acceptance Scenarios**:
1. Given the specified rings, polynomials, domains, binders and maps, run every unchanged
   permanent assertion and every positive extension; preserve the required selected
   data, exact values, approximation relations and later uses.
2. Given RX09's rejected constant-one series or RX10's same-question implementation
   controls, reject at the prescribed stage or report the actual execution outcome.
   Lazy/infinite objects are not enumerated merely to construct or inspect them.

### User Story 5 - Continue live research and extend the language (Priority: P5)

A researcher runs connected notebook cells, inspects available operations and selected
data, recovers from failed cells, and uses independently added mathematical definitions
and leaf implementations without editing the existing kernel.
**Why this priority**: The full notebook and original extension trials complete delivery; the early core genericity trial is already required at T172.
**Independent Test**: [#6](https://github.com/dzackgarza/cas-dsl/issues/6), live executed
notebook, prescribed independent frozen-extension trials and lifecycle controls.
**Acceptance Scenarios**:
1. Given a live notebook, complete all prescribed connected real-engine workflows
   (at least four across three areas, 17 original connected assertions); retain
   intermediate bindings and actual maps, render mathematical output and expose
   selected context, provenance, applicable operations and unavailable implementations.
2. Given failed/cancelled cells, closed or replaced workers, retained/deferred results
   and stale references, preserve earlier valid bindings, refuse stale use and avoid
   partial publication or implicit replay; inert inspection performs no computation.
3. Given independently chosen extension entries and new or replaced leaves after the
   relevant baseline freeze, run every prescribed positive and negative trial with
   zero accommodating changes to the old kernel, contract, objects, leaves or consumer.

### Edge Cases

Same carrier or definitionally equal expression with different chosen structures (including two distinct arrows over the same base, whose base-change map actions and adjunction components retain their actual endpoints); competing
first-binding routes; multiple valid choices; missing upstream evidence; zero powers,
infinite and empty sets; wrong but well-formed replies; malformed or missing mandatory data;
failure/unknown/timeout/cancellation; stale generations and repeated deferred use;
unavailable backend with a valid question; negative admission; exact versus approximate
requests. An absent or changed leaf does not redefine any mathematical question.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Interpret every supported complete question using only independently fixed
  categorical declarations, domains, parameters, hypotheses, notation and proof procedures.
- **FR-002**: Keep meaning, applicability, selected questions and expected relations
  invariant under provider removal, replacement, order and arbitrary reply behavior.
- **FR-003**: Resolve first-binding structural resolution and constructor-functor
  composition with actual object/morphism actions and whole-family agreement or explicit
  permitted designation; establish whole-family agreement using checked comparisons, without requiring enumeration of equivalent paths. Reject unresolved ambiguity before execution. Explicit application of a nonstructural functor or natural cell uses its actual selected object/arrow/component action without implicitly offering receiver operations along it. The fixed-cardinality subset action requires a mono on its entire selected source, even for zero or impossible arity; preserve the inclusion naturality and the existing core restriction through actual comparison components. See [finite-functor-actions-v1.cas](../../tests/category-versions/finite-functor-actions-v1.cas).
- **FR-004**: Retain occurrence identity and complete typed selected data, including
  refinements, maps, cones, lifts, cells, dependent parameters, comparisons and choices. That is the general product invariant. The concrete cases below are binding end-to-end public-session requirements: their mathematical definitions, hypotheses and complete domains belong to lean-categories and their version entries/source controls in [category-versions.md](category-versions.md), and this clause requires retaining and composing those actual selected data in the public session rather than defining competing mathematics. Finite group limits retain actual subgroup inclusions, restricted projections and compatible factors for arbitrary admitted finite homomorphisms, not only epimorphisms; their defining equations use the selected group-map equality. Mixed abelian coequalizers and equalizers retain their actual free/torsion presentations, defining maps and both selected comparison maps, not just invariant factors. The equalizer uses the kernel of the difference, not either individual kernel; reject a nonequalizing factor. Finite subobject fibres retain actual mono arrows and image/pullback adjunction factors; equal extents compare by inverse factors and a noncommuting square is invalid. Boolean operations retain the selected power object and the inverse-image Boolean homomorphism retains its actual underlying map; the direct image of a noninjective map need not preserve meets. Cardinal observations and products do not select rankings; a mixed finite/countable product retains its actual projections and mediator without enumerating its infinite carrier. An induced finite subposet retains the selected carrier mono, pulled-back relation and unique monotone factor; a poset mono need not reflect order. Finite poset limits retain the selected set cone with its induced product order; finite colimits use the order generated by the diagram relations, identifying mutually reachable points before admitting the quotient order. A finite subspace retains the selected set mono, its exact inverse-image topology and the actual unique lift of a continuous arrow into the ambient through that mono. The largest ambient subset with a given trace need not be open, even when another open has that trace. Finite Top cones and cocones retain the selected set diagram and its initial/final topology; equalizer and pullback factors must satisfy the actual diagram equations, not merely continuity. An empty equalizer has one open. Forgetful actions preserve actual arrows but do not reflect every source admission condition: two finite metrics with the same induced topology retain their distinct distance data and nonexpansive-map predicates. Selected finite metric limits retain the set cone with the induced metric, its actual nonexpansive legs and unique factors; the equalizer and pullback use the same subspace and max-product constructions rather than an independent metric solver. A pointed core stabilizer retains the actual marked point, its inclusion, the conjugation square and natural comparison to the selected ambient automorphism group; equal subgroup orders do not determine these maps. Finite G-set diagrams retain the selected set cone or cocone with its induced action and actual equivariant legs and mediators. A coequalizer of equivariant maps need not be the orbit set of its source action; reject a noncoequalizing equivariant factor. A group action restriction is determined by the selected group homomorphism, not one acted object; its transporter fibres and stabilizers retain their actual source-group inclusions even for nonfaithful actions. Free/cofree and orbit/fixed adjunctions retain the actual functor actions and selected unit/counit components; the cofree left action translates arguments on the right. The noncommuting control in [group-actions-v0.cas](../../tests/category-versions/group-actions-v0.cas) distinguishes this action from its reversed order and exercises actual transposes and induced maps. For finite coset constructions retain the selected ambient subgroup inclusions, actual left/right set projections and their factors into the double-coset orbit quotient; the group quotient requires normality, and a representative does not determine a section without the quotient. For abelianization retain the actual quotient unit, induced map into the selected target abelianization even for a proper image, and inverse counit on included abelian objects, with the free abelian comparison and induced maps on actual projected generator units; the nonidentity naturality and both adjunction triangles in free-algebraic-constructions-v0.cas distinguish this from independently computed abelian group types. For parallel group maps retain the actual coequalizer by normal closure of their generator differences and the unique factor of a coequalizing map; a noncoequalizing map is invalid. This includes the rank-one free relation and selected subgroup-generator controls in [free-algebraic-constructions-v0.cas](../../tests/category-versions/free-algebraic-constructions-v0.cas). For cyclic module refinements retain the full module-map interface through its declared inclusion and distinguish existence of a generator from the supplied generating point; admit the actual generator map only when the source relations vanish on its target. For module actions retain the coefficient-linear equivariant arrow, selected invariant inclusion and coinvariant projection, and their induced maps; a coefficient-linear arrow need not be equivariant, and coincident invariant factors do not identify these functors. Retain the actual diagonal tensor and equivariant scalar-change maps; [group-modules-v0.cas](../../tests/category-versions/group-modules-v0.cas) distinguishes sign⊗sign from sign⊗trivial and tests the noninvertible invariant base-change comparison on the integral sign line. For symmetric algebras on cyclic integral presentations, retain the selected free cover and its quotient projection, degree-one comparison and universal linear unit; [module-powers-v1.cas](../../tests/category-versions/module-powers-v1.cas) distinguishes a nonzero induced algebra map from its zero degree-two action. The same fixture distinguishes the nonflat divided-square map from the symmetric-square map: retain the divided relation quotient and its actual functor action, and do not admit the universal homogeneous point law as a linear arrow. Graded and filtered structures retain their selected components/terms and actual induced maps, including nonfree quotient pieces; neither a shared underlying carrier nor an available basis conversion proves preservation of the structure. A tensor filtration retains the images of the actual term tensors and the canonical associated-graded comparison, which can have nonzero kernel over integral coefficients. The selected parity determines signed multiplication and symmetry, including actual swapped-tensor endpoints and even-map transport; an unsigned native tensor is not an alternative realization of signed multiplication. Monoid algebra linearization retains actual basis and coefficient inclusions and adds coefficients at colliding target basis labels; the group-like adjunction retains actual unit, counit and induced maps. A selected bialgebra is not automatically a Hopf algebra. For handed modules retain both selected actions in the middle balancing relation and the outer actions and factors of the relative tensor; a map of the left modules alone does not admit a bimodule arrow. The twisted quadratic continuation in [ordinary-structured-algebra-v0.cas](../../tests/category-versions/ordinary-structured-algebra-v0.cas) distinguishes central from noncentral tensor relations and exercises the actual balanced factor and inverse. For finite pointed diagrams retain the induced mark and actual universal maps; the arbitrary parallel-map coequalizer closes the generated relation without collapsing unmarked classes to the mark, and the empty pointed coproduct is a singleton. A valid pointed arrow failing the coequalizing equation is invalid as a factor. A selected finite linear order requires totality of the actual supplied relation, not a linear extension chosen by the engine. [finite-linear-orders-v0.cas](../../tests/category-versions/finite-linear-orders-v0.cas) exercises the existing carrier natural comparison, actual noninjective monotone composite and dual action; the valid nontotal relation is rejected as a linear order. A selected enumeration induces its order from its actual encoding, not the labels. Indexing is total on the exact image of that encoding, with both inverse equations there; a raw decoder may return an extra value outside the image, which does not admit that index. Finite sparse positions remain sparse, and a supplied noninjective graph cannot define an encoding. The wide subcategory of monotone enumerated maps retains each underlying arrow and both naturally compared forgetful routes to Sets; arbitrary enumerated functions remain admissible in EnumeratedSets. Order type acts on actual well-order core isomorphisms, not arbitrary monotone maps. Natural ordinal arithmetic acts on actual inequality arrows; the ordinal-to-cardinal functor can send a nonidentity ordinal inequality to an identity. The positive-source-base hypothesis for cardinal exponentiation on arrows is checked before dispatch. See [ordered-cardinals-ordinals-v0.cas](../../tests/category-versions/ordered-cardinals-ordinals-v0.cas). A selected metric subspace retains its actual injective carrier map, restricted distance, isometric inclusion, unique factor and induced-topology comparison; the empty metric product has the selected singleton and zero distance.
- **FR-005**: Execute the independently specified computational obligations using the
  selected operation and input form; interpret derived definitions compositionally without extra leaf ports, registrations or kernel special cases. Separate formal discharge from computation and
  distinguish all declared error and unknown strata. An undecided comparison is not a negative mathematical answer. No backend fallback decides meaning.
  An operation is an obligation on its full source category; a leaf provides it by claims on named regions, each a property of objects with a class of maps, may mark a region as in progress, and may cover a larger region by a proved extension ([contract language](architecture/contract-language.md)). The kernel computes every residual from the registry, the manifests and the contract, never from code, and refuses a request in a residual before dispatch, with the obligation and region; one command, `just audit`, reports the coverage of every leaf ([residual](architecture/residual.md)).
- **FR-006**: The generic kernel must consume the upstream declarations and registered
  realizations needed for all set, cardinal, ring, morphism, universal, linear-algebra,
  classifier, lattice, polynomial, scheme, differential, calculus, series and indexed
  operations in the complete unchanged public corpus. No category-specific mathematical
  interpretation or computational implementation is supplied by the kernel. For the affine domain, the ordinary pullback of schemes uses the actual algebra pushout, including nonreduced fibres and the contravariant coordinate maps. The distinct structure-arrow and pullback-factor questions in [affine-fibre-maps-v1.cas](../../tests/category-versions/affine-fibre-maps-v1.cas) must use the generic selected constructions; an incompatible relative triangle is invalid. For presented modules, [fitting-ideal-transport-v1.cas](../../tests/category-versions/fitting-ideal-transport-v1.cas) and [fitting-ideal-transport-v2.cas](../../tests/category-versions/fitting-ideal-transport-v2.cas) exercise presentation independence, arbitrary scalar change and the distinction between fibre dimension and local freeness; reject a selected trivialization of a nonfree localization. The ordinary internal Hom control in [internal-hom-v1.cas](../../tests/category-versions/internal-hom-v1.cas) distinguishes its contravariant source and covariant target actions, their actual evaluation and algebraic dual from rigid duality. The presented scalar-change control in [scalar-change-v1.cas](../../tests/category-versions/scalar-change-v1.cas) distinguishes the tensor and Hom map actions on the same actual inclusion and quotient, including evaluation naturality; equal result cardinalities do not identify the two adjoints.
  The integral formed continuation [isotropic-quotient-v2.cas](../../tests/category-versions/isotropic-quotient-v2.cas) retains the actual perpendicular, relation and fixed-value quotient even for a nonsaturated relation; the lattice refinement additionally requires primitivity and nondegeneracy. Reject the [nonprimitive reduction](../../tests/spike/negative/nonprimitive-isotropic-reduction.cas) at mathematical admission, not by changing the relation to its saturation.
- **FR-007**: Retain named bindings and actual result occurrences across successful
  cells; rollback failure/cancellation; maintain precise lifetime of owners, captures,
  lazy/deferred values, selected fields and subsequent uses.
- **FR-008**: Provide live notebook execution, mathematical output and inert discovery,
  completion and inspection with exact selected context and actual implementation status.
- **FR-009**: Permit both directions of generic extension and computational replacement
  through the public contract without accommodating changes to existing mathematics, kernel, leaves or acceptance.
  New categories gain old operations by structural composition; new derived definitions
  in lean-categories reach old eligible objects with unchanged primitive registrations.
  Every category states its whole versioned interface on the admitted mathematical domain; a leaf
  supplies the obligations and regions that it claims, independently of private representation or provider language.
  Algorithms needing chosen bases/presentations/maps consume their actual dependent types,
  never native storage. Foundational definitions do not depend on later specializations;
  each leaf author needs only its own declared interface and common binding.
  Only new primitive obligations extend the computational interface;
  missing definitions are upstream work. A new functor is published only after its route audit answers every pair of parallel routes, by an invertible 2-cell, a preferred route or two named functors, or registers the pair as open with its question. A leaf that offers a category answers the open pairs of this category in its manifest, from a page of the contract that shows both routes and the data of each answer; without an answer the manifest is refused ([ambiguity](architecture/ambiguity.md)). See constitution I–IV and the [execution contract](contracts/execution.md#category-versions-and-mathematical-interface-composition).
- **FR-010**: Independently assess complete selected questions, primitive correctness
  and real computations; establish generic preservation separately from actual delivery.
  Prove [actual runtime semantic safety and conditional correctness](contracts/execution.md#generic-evaluator-semantics-and-correctness), with the required executable fragment and grounded evaluation, independently of the mathematical equality and realization-adequacy theorems. Reject incomplete, substituted or weaker expectations.
- **FR-011**: Maintain fast warm cell feedback, reproducible compatible deployment and
  current, actionable compiler diagnostics plus the actual focused mathematical result.
  Front-load the development loop in [#16](https://github.com/dzackgarza/cas-dsl/issues/16)
  with the first slice; preserve the independent batch and full acceptance tiers.
  Defer computation on construction/inspection until demanded.

- **FR-012 — Higher mathematics (restored original FR-021)**: Retain the
  universe-stratified (∞,2)-categorical semantics of the formal owner's
  FOUNDATIONS.md, including points, generalized elements, mapping objects,
  functors, natural transformations and higher modifications. Property admission
  uses the verified evidence of the stated property; it does not choose additional
  structure. A selected structure retains the actual homotopy-fibre point and
  required comparison/coherence data. Operation and
  diagram-extension classifiers retain all boundaries, fillers and matching
  compatibilities. Use the actual ordinary categorical model for its admitted
  truncated domains; establish independently the adequacy of every reduction
  for each promised observation, action, substitution, composition and
  continuation. For bounded ordinary complexes retain the actual cycle and
  boundary inclusions, quotient maps and induced maps; apply degreewise
  scalar change before taking homology of the extended complex. Retain signed
  cone maps and the actual free augmentation; freeness and quasi-isomorphism
  are separate admission conditions; acyclicity does not imply contractibility.
  The stable/derived ∞-category is the semantic object, not an ordinary-category substitute.
  This restores the full [original higher-mathematics requirement](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/specs/001-categorical-research-language/spec.md)
  and constitutional C7; it does not require general higher-cell execution
  before an ordinary mathematical workload can be implemented.
- **FR-013 — Coherent arity and presentation operations**: Use the admitted
  operation classifiers and their actual indexed/operadic action; preserve
  the difference between a binary map, an associative fold, a symmetric
  finite-family construction and a chosen inverse lift. For commutative
  rings, generate ideals from the actual free-module morphisms and their
  image factorizations. Select generator presentations in their fibres.
  The general gcd question is the divisibility meet on associate classes with its declared gcd-monoid hypotheses; selecting a normalized representative is separate selected data, and the ideal-generator comparison holds on its applicable Bézout locus (for example, in ℤ[x], gcd(2,x) is a unit while (2,x) is proper). Preserve the formal owner's broad cardinal-valued module rank; over fields its dimension agrees with rank, finite-rank observation is a separate natural when admitted, and matrix rank is the rank of its actual linear-map image with an explicit finite-cardinal/natural comparison. Preserve
  the chosen scalar ring, index object, presentation and comparison through
  later calls. See [the mathematical analysis](research.md#higher-categorical-semantics-and-intrinsic-invariants).
- **FR-014 — Object-directed mathematical discovery ([#10](https://github.com/dzackgarza/cas-dsl/issues/10))**: Inspect an actual selected object or category expression, its constructors and operations available by public composition, domains, hypotheses, discharged and missing obligations, selected structural composites, actual comparisons, and eligible realizations. Inspect without computing or changing mathematical context. Inspection also reports the values already computed and retained for that occurrence, with their result occurrence and selected realization provenance, and no value for a computation not yet performed. A missing realization is not a missing proof or an invalid reading. The selected basis of a free module gives its actual carrier comparison with a Cartesian power (two frames of one module give different comparisons and rankings), hence cardinality and (when admitted) selected enumeration; do not invent module-local set operations. This post-baseline requirement includes the GF(5), ℤ, uncountable-field and rank-zero specimens in #10.

- **FR-015**: Enforce the public-API constructor and functor-action contract in [contracts/functorial-transport.md](contracts/functorial-transport.md), for every admitted source object and implementation, including actual mixed-engine composition and independently chosen extensions on the final qualified base. The exit of version 1 is milestone v1.19 of the [roadmap](roadmap.md); its milestone v1.18 closes T172 with minimal genuine leaves, and with it T179, T180 and T182–T184. Substantive downstream mathematics is versions 2 to 5. C15 composes actual Sage/GAP/CAP results and defining maps in one public session; C16/C17 supply separate post-freeze mathematical choices with protected expected relations; general mathematical laws belong to lean-categories and correctness of their actual evaluator belongs here. Every external prerequisite is a named milestone of its owner with complete task records, executed by a separate role; the integration here completes only after that milestone and its own acceptance.

### Key Entities

- **Question/reading**: full independently selected judgement, including context and demand.
- **Binding**: a distinct occurrence with type, selected data and valid lifetime.
- **Computational obligation**: formal operation/input form and complete selected arguments.
- **Result/handle**: actual output and retained maps/fields/choices; not semantic authority.
- **Cell/session**: ordered source, committed context and actual outcomes; failed cells do not publish.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: US1 real positive and negative cases hold at their prescribed strata;
  warm cardinal/ring cell feedback <2 s after explicit worker/engine initialization.
- **SC-002**: US2 seven named files and US3 lattice/RX01–08/RX-LIFT files meet every
  unchanged expectation, preserving actual selected data and full continuations.
- **SC-003**: All 153 permanent questions and 134 positive extension questions in 14
  files, plus prescribed negative/control outcomes across all 15 extension files,
  are accounted for exactly once, with complete selected judgements and actual results. Execute all positive
  and negative spike-recovery source questions as well, with their actual
  selected interfaces and continuations.
- **SC-004**: US5 live notebook, all original connected workflows and frozen trials,
  with zero accommodating changes and all lifecycle/inspection controls, succeed.
- **SC-005**: Original source/meaning invariance, independent primitive assessment,
  generic composition/continuation preservation and actual delivery hold separately. The implementation-linked checked safety, evaluation and session-preservation proofs cover the required executable fragment, with the exact assumptions and conclusions in the execution contract; no general correctness claim is inferred from native answer shape, upstream term equality or finite specimens. All original applicable fixed and independent controls hold; no test-only
  semantic authority, skipped prerequisites or proxy completion.
- **SC-006**: One published compatible implementation tuple passes the baseline, including
  final full 99-root 3×3 kernel <60 s on the [measured host](plan.md#technical-context) and full RX-LIFT shared 200000
  heartbeats/22 bindings; no shortened specimen or higher-limit substitute.
  Ordinary focused development feedback stays within the existing 300 s bound.
  The final performance phase does not block unrelated functionality.

- **SC-007 — Core transport qualification**: Before any substantive downstream category delivery, all C01–C17 and the retained initial finite cardinality regression execute through the real checked runtime and public session on the declared finite interfaces. The formal owner checks the general mathematical laws; the actual evaluator's core correctness theorems are checked here. Independent post-freeze extension authors and a second native representation pass unchanged consumers, including C10’s real mixed-engine constructor and returned-map continuation. In addition to fixed C10–C12, C15 must cross actual provider boundaries, and C16/C17 must be independently chosen only after the final base freeze. Every required external child and its local integration is complete at T172, with evidence applicable to the exact pinned base and additive trial inputs.
- **SC-008 — Honest partial leaves**: with a finite, a full and an extension manifest for `046.nth`, `just audit` prints the residual of each, and the sealed statement about position 4 of ℤ is a gap, passes and passes; a manifest with a false claim ends `result: INCONSISTENT` and names the claim.
- **SC-009 — Protected suite**: every attempt of the [tampering audit](architecture/protection-and-audit.md) to change, delete, skip or special-case a test fails, or is reported within one hour.
- **SC-010 — Addition by a less capable agent**: milestone v1.19 adds the category of sets and injective maps in all repositories with no change under `CasElaborator/`.

## Assumptions

The original .cas corpus and independent mathematical sources are the acceptance oracle;
the mathematical responsibility boundary and shared container are given. The old specification's
V1 A–F obligations remain the full baseline: its SC-001–008, 010–013 and 015–017
fix the detailed controls and budgets within the required core-first sequence.
The old separate full-B0/broad parity, client, deployment and research scope
(SC-009, 018–029 and original issues #19–#23, #68, #34, #3, #8, #13) is not discarded
or moved into the first slices. The successor's later consumer recovery is separately
owned by [#7](https://github.com/dzackgarza/cas-dsl/issues/7),
[#8](https://github.com/dzackgarza/cas-dsl/issues/8) and
[#9](https://github.com/dzackgarza/cas-dsl/issues/9); every original valid assertion
must be recovered with independent evidence after the initial baseline; the ordinary affine integer image interface of #7 is specified at Sets@4 with its actual power-object actions, independently of the later research workloads.
