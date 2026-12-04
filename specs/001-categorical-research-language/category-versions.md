# Category-version integration milestones

The [individual category specifications and research](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs) live at the computational owner. Each specifies its formal prerequisites, supported interface and native implementation decisions. This file owns the independent integration order and mathematical acceptance.
Each linked specification's version-tagged mathematical API is a delivery
requirement in full at its stated domain; the original literal cases below
remain the independent recovery targets. Establish each version from actual
source demands and their dependent results or source-backed ordinary CAS
construction interfaces, not from a category name or a wishlist.
A roadmap row is not evidence that its API or backend research is complete. The domains and selected parameter
categories determine dependencies (including later supported coefficient
domains), not the ordering of rows. Verify the mathematical comparison,
actual mediating maps, and choice fibre of every demanded result, not only
an invariant or one representative. The category specifications and their
mathematical research establish the defining properties of those results.

Use the [scaffolding decision](research.md#mathematical-scaffolding).
**The first mathematical product is the ordinary categorical construction
calculus**, broadly available on concrete domains. Its required operations
are the generic constructors and actual map actions, free/forget and
base-change adjunctions, limits/colimits, subquotients, chosen presentations,
tensor/dual, actions and degree/filtration structures, not just computations
mentioned by a particular source example. The
[category-local construction research](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs#native-categorical-construction-evidence)
uses the actual basic Sage construction surface and existing native
implementations as evidence; it is not a new ontology. Start with A,
co-develop B when its needed domains exist, then extend C and the
elementary formed/lattice part of D. Domain-specific dependencies can
overlap; there is no requirement to finish every version of a category
before starting its neighbors. In particular finite PID presentations,
basis choices, tensor and actual quotient maps belong in the ordinary
module frontier, not a research-consumer phase. The elementary polynomial
and matrix domains supply these interfaces; the exact symbolic and analytic
extensions do not gate them. A version with additional
polynomial coefficient cases still owes those cases when that coefficient
domain arrives. Prioritize specification and implementation of the ordinary categorical
machinery over specialized consumer/backend research in E. This is a
development priority, not a new global gate: a closed spike or ordinary
workload may proceed as soon as its own interfaces are available.
Preserve every original later requirement. Family names in
the table without a registered category ID denote actual mathematical
category expressions to establish at lean-categories, not proposed IDs.
Purely formal constructions require no fabricated provider registration.

## A. Finite mathematical interface

Start with finite labeled extents, actual maps and their graphs, composition, chosen inclusions, membership, equality and cardinality. Co-develop the closed finite part of Sets and its subobject/predicate routes with the first common contract. Extend it to products, coproducts, power objects and finite algebra of subsets, keeping the defining maps.

The finite API also includes mapping-object evaluation/currying, image
factorization and fibres, the required finite diagram limits and colimits of finite
sets, quotient descent, finite Boolean algebra structure and fixed-ambient
subobject operations. A choice of bijection or ranking must supply both
maps. Direct and inverse images satisfy the actual subset adjunction;
the kernel and coequalizer comparison retains the quotient map.

The basic finite construction calculus includes generic functor/diagram
objects, actual natural transformations, all finite diagram limits and
colimits, slice/coslice and pointed constructions, quotients and effective
relations, ordered/selected enumeration structures, and the ordinary
finite topology. Each operation preserves its universal data. Use the
existing finite-set and native diagram computations. These are required
before any specialized consumer needs them.

| Category version | Owner specification | Independent mathematical acceptance |
| --- | --- | --- |
| `cat.sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-0) | sets-v0.cas and sets-maps-v0.cas: exact finite extents, membership, graph application, equality, identity and both inverse compositions. |
| `cat.arrows_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/041-arrows-sets/spec.md#version-0) | sets-maps-v0.cas and RX02 actual map objects and selected map actions. |
| `cat.subobjects_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/006-subobjects-sets/spec.md#version-0) | Initial finite membership and extensional equality in sets-v0.cas; [finite-subobject-actions-v0.cas](../../tests/category-versions/finite-subobject-actions-v0.cas) at Sets@1/Arrows(Sets)@0/Slice(Sets)@0 checks the selected image/pullback adjunction (unit/counit, inverse transposes, triangles, naturality) and classified extent adjunction, with relabeled monos. Reject [noncommuting-subobject-square.cas](../../tests/spike/negative/noncommuting-subobject-square.cas). Original named extent/image cases remain due at version 1. |
| `cat.core_subobjects_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/042-core-subobjects-sets/spec.md#version-0) | Selected subobject membership/equality routes; actual inclusion and inverse comparison data. |
| `cat.subsets.point_predicates@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/043-subsets-point-predicates/spec.md#version-0) | Finite point membership and nonmembership in sets-v0.cas. |
| `cat.subsets.subset_predicates@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/044-subsets-subset-predicates/spec.md#version-0) | Finite extensional equality in sets-v0.cas; actual fixed ambient and inclusions. |
| `cat.core_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/002-core-sets/spec.md#version-0) | Joint initial Sets/Core(Sets)/Cardinals acceptance below; noncommuting core maps in finite-structured-maps-v0.cas and the protected core-inverse-endpoints.cas. |
| `cat.cardinals@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/003-cardinals/spec.md#version-0) | sets-v0.cas, sets-v1.cas and finite cardinal power in spike/finite-sets.cas; ideal-generators-v0.cas rank comparison and finite-cardinal observation. |
| `cat.sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-1) | sets-v1.cas: finite products, coproducts, power objects, actual defining maps, including zero-factor products in sets.cas; both ordinary and created pullback cardinal assertions in sets.cas and selected cospan legs/mediator in finite-diagrams-v1.cas; [finite-functor-actions-v1.cas](../../tests/category-versions/finite-functor-actions-v1.cas) with its actual defining-map equations. |
| `cat.finite_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/005-finite-sets/spec.md#version-0) | Initial actual finite classification, forgetting, selected finite products/coproducts and created pullbacks with maps; execute both original pullback controls and the created-cone continuation. |
| `cat.boolean_algebras@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/007-boolean-algebras/spec.md#version-0) | [finite-boolean-algebra-v0.cas](../../tests/category-versions/finite-boolean-algebra-v0.cas): actual fixed finite ambient, all four binary operations, order, bounds and relative complement; inverse-image preservation and the direct-image nonexample. The explicit finite subset operations of sets-v1.cas over Symbols also belong here; no infinite complement is claimed. |
| `cat.slice_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/060-slice-sets/spec.md#version-0) | Slice object, actual commuting triangle, pullback base change and its postcomposition adjoint; finite slice limits and colimits. [finite-slice-base-change-v0.cas](../../tests/category-versions/finite-slice-base-change-v0.cas) exercises distinct structures on one carrier, the base-change map action, both adjunction triangles, actual transpose and slice product, coequalizer with descended nonconstant structure, and both nullary factors; reject [non-coequalizing slice factor](../../tests/spike/negative/non-coequalizing-slice-factor.cas) and [the noncommuting identity triangle](../../tests/spike/negative/noncommuting-slice-triangle.cas). |
| `cat.coslice_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/061-coslice-sets/spec.md#version-0) | Coslice object, actual commuting triangle, pushout and precomposition adjunction; finite coslice limits and colimits. [finite-slice-base-change-v0.cas](../../tests/category-versions/finite-slice-base-change-v0.cas) exercises actual quotient injections, inverse transpose, both adjunction triangles and coslice coproduct, equalizer with induced nonconstant structure, and both nullary factors; reject [non-equalizing coslice factor](../../tests/spike/negative/non-equalizing-coslice-factor.cas) and [the dual noncommuting identity triangle](../../tests/spike/negative/noncommuting-coslice-triangle.cas). |
| `cat.pointed_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/062-pointed-sets/spec.md#version-0) | [finite-structured-maps-v0.cas](../../tests/category-versions/finite-structured-maps-v0.cas): distinct selected marks, pointed product/wedge with both factors, kernel and cokernel with actual nonidentity factors; also arbitrary parallel pointed maps with a transitive unmarked quotient relation, its two inverse comparison maps, pullback and pushout with their actual induced mark and mediators, and both nullary factors with the zero-map composite. Reject [nonpointed-identity.cas](../../tests/spike/negative/nonpointed-identity.cas) and [non-coequalizing-pointed-factor.cas](../../tests/spike/negative/non-coequalizing-pointed-factor.cas). |
| `cat.endofunctors_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/064-endofunctors-sets/spec.md#version-0) | Finite-valued actions with Sets@0/1, actual natural transformations and pointwise universal constructions. [finite-endofunctors-v0.cas](../../tests/category-versions/finite-endofunctors-v0.cas) and [finite-functor-actions-v1.cas](../../tests/category-versions/finite-functor-actions-v1.cas) check retained actions, components, mediators and the product/exponential adjunction; reject [noncomposable singleton cells](../../tests/spike/negative/noncomposable-singleton-cells.cas). List belongs to @1. |
| `MonoSets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/087-mono-sets/spec.md#version-0) | [finite-functor-actions-v1.cas](../../tests/category-versions/finite-functor-actions-v1.cas) fixed-size subset action on two successive non-surjective injections, actual inclusion naturality, identity, composition, zero and impossible arity, and core restriction. Reject noninjective-fixed-subset-action.cas and [noninjective-zero-subset-action.cas](../../tests/spike/negative/noninjective-zero-subset-action.cas) even though the induced empty-subset function alone would be well-defined. |
| `cat.well_ordered_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/065-well-ordered-sets/spec.md#version-0) | Actual finite well-order and ℕ order, monotone maps and forgetful comparisons; co-develop finite LinearOrders@0 and the named ℕ domain of Sets@2/LinearOrders@1; [ordered-cardinals-ordinals-v0.cas](../../tests/category-versions/ordered-cardinals-ordinals-v0.cas) with its actual defining-map equations. |
| `cat.core_well_ordered_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/066-core-well-ordered-sets/spec.md#version-0) | Actual order isomorphism and ordinal-valued order-type action; both comparison maps, their composites and the actual core arrow action, not a map on all monotone arrows; [ordered-cardinals-ordinals-v0.cas](../../tests/category-versions/ordered-cardinals-ordinals-v0.cas) with its actual defining-map equations. |
| `cat.enumerated_monotone_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/067-enumerated-monotone-sets/spec.md#version-0) | Selected finite enumeration and monotone-map refinement with EnumeratedSets@0 (finite domain), including different rankings on one carrier, a noninjective monotone map, both forgetful routes and composition; reject [nonmonotone-enumerated-map.cas](../../tests/spike/negative/nonmonotone-enumerated-map.cas); [ordered-cardinals-ordinals-v0.cas](../../tests/category-versions/ordered-cardinals-ordinals-v0.cas) with its actual defining-map equations. |
| `cat.ordinals@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/068-ordinals/spec.md#version-0) | Finite ordinal/ω comparisons and actual cardinal object/arrow action with Cardinals@0/@1 and Cardinalities@0; ordinary versus natural arithmetic, actual natural sum/product arrow composition and empty-family identities; [ordered-cardinals-ordinals-v0.cas](../../tests/category-versions/ordered-cardinals-ordinals-v0.cas) with its actual defining-map equations. |
| `Quotients(Sets)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/073-quotients-sets/spec.md#version-0) | Effective relation quotients and actual epi-arrow maps; subquotient presentations and defining maps. [finite-quotient-actions-v0.cas](../../tests/category-versions/finite-quotient-actions-v0.cas) checks transitive closure, both kernel-pair quotient comparison maps, distinct induced squares, both coimage/image comparison maps on a noninjective nonsurjective map, and the selected subquotient span transformation and both squares; reject [nonconstant descent](../../tests/spike/negative/nonconstant-quotient-descent.cas), [nonimage mono factor](../../tests/spike/negative/nonimage-mono-factor.cas) and [noncommuting subquotient span](../../tests/spike/negative/noncommuting-subquotient-span.cas). |
| `Top@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/082-topological-spaces/spec.md#version-0) | Finite topology, continuous maps, selected finite limits and colimits by initial/final topology, and discrete/indiscrete adjunctions; [finite-topology-maps-v0.cas](../../tests/category-versions/finite-topology-maps-v0.cas) checks exact selected opens, actual product, coproduct and quotient maps, the relabeled subspace of the three-point chain (including both initial-topology factors and exact opens), and both discrete/indiscrete adjunctions on a nonidentity map, plus a relabeled equalizer with nondiscrete topology, empty equalizer and a nontrivial pullback with both actual legs and mediator, the pushout via the coproduct/coequalizer, and both nullary factors. Reject the [non-equalizing continuous factor](../../tests/spike/negative/non-equalizing-topology-factor.cas), [invalid topology](../../tests/spike/negative/invalid-finite-topology.cas) and [noncontinuous identity](../../tests/spike/negative/noncontinuous-identity.cas). No metric or scalar dependency. |

**Acceptance:** every assertion in [sets-v0.cas](../../tests/category-versions/sets-v0.cas)
succeeds. In particular:

```cas
assert |{"a", "b"}| = 2
assert |{"a", "a", "b"}| = 2
assert |({} in 𝒫(Symbols))| = 0
```

For every finite collection of quoted symbols the extent is the set of
distinct decoded atoms. Exercise arbitrary sizes, repetitions, ordering and
the empty case; never implement the displayed examples as special cases.
The cardinality is the cardinal of that extent, not the length of the source
list. The same checked construction and cardinality requests must succeed
through the direct Lean runtime before the surface reader is written, and
then through the literal source above. Independently check the genuine
missing-implementation, ambiguity, failure and retained-value controls.
For the initial joint release, use the actual mutually inverse graphs f and g
in [sets-maps-v0.cas](../../tests/category-versions/sets-maps-v0.cas) on the
two distinct labeled extents A and B. Through the checked Lean API, admit
the selected isomorphism e with those two arrows, compute card(A) and
card(B) through the retained extent objects, and apply the declared
cardinality functor Core(Sets) → Disc(Cardinal) to e. Check the actual
source and target and the equality arrow between the two cardinal objects
of value 2. The arrow is formal, obtained from e, not an additional CAS
port or a route chosen from matching counts. Execute the same literal
transport continuation through the public session. The fixture includes
two different isomorphisms with the same endpoints and identical cardinal
images; retain and inspect both supplied pairs and their actual typed
functor applications. Reject [core-inverse-endpoints.cas](../../tests/spike/negative/core-inverse-endpoints.cas)
and [core-noninverse-maps.cas](../../tests/spike/negative/core-noninverse-maps.cas)
at core admission. The latter has correctly typed, individually bijective
arrows that fail both inverse equations. Reuse the finite graph operations
for these checks. This needs only the initial finite domains of
T004/T005/T006 and their subobject/predicate interfaces; the @1 diagram
and named-carrier work is not a release prerequisite. Full version
acceptance remains due, including later continuations in the table.
An implementation of only finite symbolic sets is not an implementation of
all Sets.

Also execute [sets-maps-v0.cas](../../tests/category-versions/sets-maps-v0.cas), with the actual selected finite maps, including application, identity and composition, and the unchanged sets-v1.cas. The membership and equality obligations must use their declared subobject/predicate paths; counts alone are not a finite-sets implementation.

Execute [finite-structured-maps-v0.cas](../../tests/category-versions/finite-structured-maps-v0.cas), derived from the actual maintained arrow/slice/core/coslice tests, and [finite-diagrams-v1.cas](../../tests/category-versions/finite-diagrams-v1.cas) for actual (co)equalizing legs and factors. At Sets@1, also execute [finite-slice-base-change-v0.cas](../../tests/category-versions/finite-slice-base-change-v0.cas) through T127/T128, co-developing the needed Arrows(Sets)@0 triangles and Core(Sets)@0 selected comparisons. The category-local specifications give the full domains and adjunctions, including unit/counit and actual transposes; these cases require the same native construction/mediator APIs rather than separate host wrappers.

## B. Broad elementary algebra and named carriers

The [labeled operation tables](../../tests/category-versions/algebra-v0.cas) distinguish magmas, semigroups, monoids and groups and their additive analogues without requiring a ring first. As soon as the selected carrier and scalar interfaces exist, build the additive and multiplicative branches, exact rings and fields, and the ordinary module graph. In parallel extend Sets to named finite/countable domains, selected enumerations, orders and subobject maps. Reuse native operations across category implementations. Do not complete every possible set comprehension before implementing integer arithmetic or modules.

The elementary algebra interfaces include the actual operation classifiers,
finite folds and their laws, free-word/tree evaluations, generated
subobjects, homomorphism objects, congruence quotients, unit lifts, scalar
maps and field refinements. Ordinary modules require free extensions,
linear-map images/kernels and quotient maps, solution fibres, finite
biproducts, tensor and dual comparisons, and intrinsic rank, determinant
and trace. In particular solve a linear equation through its actual
solution fibre, not a single coordinate vector; compare two different
generating covers and two basis frames by the actual descent/equivalence.
The selected coordinate and property categories above use the same
abstract module operations, not a separate matrix semantics.

Develop the ordinary group and ring structures and the actual morphism
and free/quotient calculus, followed by the complete admitted module
construction interfaces: Hom, End, Aut, images, kernel/cokernel,
solution fibres, chosen free and based presentations, finite integral
presentations, tensors, duals, scalar changes in both variances, group
actions, handed modules, free associative/commutative and monoid/group
algebras, graded/filtered/super objects and bounded complexes. These are
foundational operation families evidenced by ordinary CAS functionality.
They are not a request for general infinite presentation classification
or advanced algebraic geometry. Preserve actual map domains, laws and
comparison arrows in all versions.

| Category version | Owner specification | Independent mathematical acceptance |
| --- | --- | --- |
| `cat.sets@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-2) | sets.cas: `assert \|(ℤ/4)^3\| = 64`, `assert \|(ℤ/5)^0\| = 1`, all original session controls; [mixed-products-v2.cas](../../tests/category-versions/mixed-products-v2.cas) retains the actual mixed product and both legs without enumeration, including an empty factor. |
| `cat.endofunctors_sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/064-endofunctors-sets/spec.md#version-1) | With Sets@2, [list-functor-actions-v1.cas](../../tests/category-versions/list-functor-actions-v1.cas) checks the selected List action, unit, join, reversal, naturality and monad laws on supplied sequences; no enumeration of List(X). |
| `cat.cardinals@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/003-cardinals/spec.md#version-1) | `assert \|ℤ\| = ℵ₀` and `assert \|ℕ\| = ℵ₀` in sets.cas, without enumerating an infinite carrier. Named continuum and prime cardinal comparisons from X06/X07 through their actual formal theorems. |
| `cat.cardinalities@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/004-cardinalities/spec.md#version-0) | Consume actual cardinal results in the original cardinal/rank/comparison cases whenever that route is selected; reject [zero-source-base-power-map.cas](../../tests/spike/negative/zero-source-base-power-map.cas) before dispatch; [ordered-cardinals-ordinals-v0.cas](../../tests/category-versions/ordered-cardinals-ordinals-v0.cas) with its actual defining-map equations. |
| `cat.countable_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/045-countable-sets/spec.md#version-0) | First [countable-actions-v0.cas](../../tests/category-versions/countable-actions-v0.cas): finite and enumerated source functors on noninjective maps, actual forgetting and the selected product with both mediator equations. Then named countable carriers and finite powers/products in Sets@2/Cardinals@1; sets.cas, mixed-products-v2.cas and N26 named-power observations. |
| `cat.countable_sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/045-countable-sets/spec.md#version-1) | N26 polynomial and actual finite-dimensional module carrier cases and formed.card.* B0, at Sets@3 and the relevant module interfaces; keep the later #10 real/zero-rank controls and reject [uncountable refinement](../../tests/spike/negative/uncountable-refinement.cas) at the real-carrier frontier. |
| `cat.enumerated_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/046-enumerated-sets/spec.md#version-0) | spike/enumeration.cas N25, chosen integer/rational ranking and inverse, realized positions. Co-develop the finite sparse encoding and exact-image inverse with Sets@0/1 and natural points/maps at Sets@2; execute [finite-encoded-positions-v0.cas](../../tests/category-versions/finite-encoded-positions-v0.cas) and reject [unrealized-encoded-position.cas](../../tests/spike/negative/unrealized-encoded-position.cas), [noninjective-encoding.cas](../../tests/spike/negative/noninjective-encoding.cas) and unselected-enumeration.cas. The formal regression must also exercise a raw decoder with extra successful positions. |
| `cat.partial_orders@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/008-partial-orders/spec.md#version-0) | RX01 relation and reversed-order cases; [finite-partial-orders-v0.cas](../../tests/category-versions/finite-partial-orders-v0.cas) exercises a genuine non-chain order, noninjective monotone map, dual action, actual bounds, the product projections/mediator, and the relabeled induced subposet with its unique factor. The bijective discrete-to-chain map is a mono but not an order isomorphism. The same fixture checks a two-point equalizer with its relabeling comparison and a coequalizer of the endpoints of a length-two interval in a four-point chain, which must identify the middle point as well, retain the two-element chain order and descend the actual monotone map with its inverse comparison; also check the four-point pullback and both nullary factors. Reject the [non-coequalizing factor](../../tests/spike/negative/non-coequalizing-order-factor.cas), [non-equalizing factor](../../tests/spike/negative/non-equalizing-order-factor.cas), [non-reflecting inverse](../../tests/spike/negative/order-isomorphism-not-reflecting.cas) and [factor outside the image](../../tests/spike/negative/order-factor-outside-image.cas), in addition to the exact relation and monotonicity controls. Use finite Sets@1 and its selected quotient maps; no scalar dependency. |
| `cat.linear_orders@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/009-linear-orders/spec.md#version-0) | all RX01 assertions, including the two distinct selected presentations. Co-develop PartialOrders@0; [finite-linear-orders-v0.cas](../../tests/category-versions/finite-linear-orders-v0.cas) checks the relabeled chain and empty order, noninjective monotone map, actual composite and both carrier-comparison inverses and naturality, and the covariant dual action with the selected double-dual unit and inverse. Reject [non-total-linear-order.cas](../../tests/spike/negative/non-total-linear-order.cas) without totalizing the relation. Exercise the declared entire-family weak-relation restriction in the checked runtime, not a synthesized strict-relation equality. No general product of linear orders is implied. |
| `cat.finite_sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/005-finite-sets/spec.md#version-1) | RX04 finite square bound, extent and actual forgetting; named finite carriers extend @0. |
| `cat.core_sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/002-core-sets/spec.md#version-1) | both RX02 files, whole direct image and composition, not just cardinal samples. Co-develop the finite Aut object and conjugation action with Groups@0 for [pointed-stabilizers-v0.cas](../../tests/category-versions/pointed-stabilizers-v0.cas); no later End or named countable domain is required. |
| `cat.subobjects_sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/006-subobjects-sets/spec.md#version-1) | Original finite_sets.cas and RX02 complete extent and image cases, on actual named and admitted symbolic carriers. |
| `cat.magmas@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/010-magmas/spec.md#version-0) | algebra-v0.cas actual labeled table operations and selected structure maps; RX05 complete multiplicative and additive carrier paths and map actions.; [free-algebraic-constructions-v0.cas](../../tests/category-versions/free-algebraic-constructions-v0.cas), actual generator and universal maps. |
| `cat.semigroups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/011-semigroups/spec.md#version-0) | algebra-v0.cas actual labeled table operations and selected structure maps; RX05 semigroup-to-magma paths and maps. Protected nonassociative-semigroup.cas rejection.; [free-algebraic-constructions-v0.cas](../../tests/category-versions/free-algebraic-constructions-v0.cas), actual generator and universal maps. |
| `cat.monoids@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/012-monoids/spec.md#version-0) | algebra-v0.cas actual labeled table operations and selected structure maps; ring arithmetic session and RX05 monoid path, with complete selected operands.; [free-algebraic-constructions-v0.cas](../../tests/category-versions/free-algebraic-constructions-v0.cas), actual generator and universal maps. |
| `cat.groups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/013-groups/spec.md#version-0) | algebra-v0.cas actual labeled table operations and selected structure maps; RX03 both files including actual inverse and quotient maps; [free-algebraic-constructions-v0.cas](../../tests/category-versions/free-algebraic-constructions-v0.cas), actual generator unit, distinct free-map actions, transpose naturality, selected abelianization action (sign, nonsurjective inclusion, zero map and distinct free-generator relabelings), finite and rank-one free group coequalizers with actual quotient factors; [finite-group-limits-v0.cas](../../tests/category-versions/finite-group-limits-v0.cas) checks the actual finite group equalizer, both epi and non-epi pullbacks, selected product comparison, and nullary factors. Reject [noncoequalizing-group-factor.cas](../../tests/spike/negative/noncoequalizing-group-factor.cas), [non-equalizing-group-factor.cas](../../tests/spike/negative/non-equalizing-group-factor.cas) and [noncompatible-group-pullback-factor.cas](../../tests/spike/negative/noncompatible-group-pullback-factor.cas). |
| `AbelianGroups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/088-abelian-groups/spec.md#version-0) | [free-algebraic-constructions-v0.cas](../../tests/category-versions/free-algebraic-constructions-v0.cas): selected abelian coproduct, actual factor equations, abelianization quotient comparison, actual unit/counit and both triangles with nonidentity naturality and transpose, free abelian comparison on the actual generator units and both inverse maps, and finite coequalizers with actual descent and equal and unequal map controls. [mixed-abelian-coequalizer-v0.cas](../../tests/category-versions/mixed-abelian-coequalizer-v0.cas) uses two nonzero parallel maps with nonzero common quotient value and inverse comparison to the selected C₂⊕ℤ. [mixed-abelian-equalizer-v0.cas](../../tests/category-versions/mixed-abelian-equalizer-v0.cas) checks the mixed graph-of-reduction equalizer, its actual factor, nonzero common value and inverse projection. Co-develop both mixed cases with Modules@1 and Arrows(Modules)@1 (T087/T073); reject [noncoequalizing-abelian-factor.cas](../../tests/spike/negative/noncoequalizing-abelian-factor.cas) and [non-equalizing-abelian-factor.cas](../../tests/spike/negative/non-equalizing-abelian-factor.cas). |
| `cat.additive_magmas@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/014-additive-magmas/spec.md#version-0) | algebra-v0.cas actual labeled table operations and selected structure maps; complete ring arithmetic session and RX05 additive path. |
| `cat.additive_semigroups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/015-additive-semigroups/spec.md#version-0) | algebra-v0.cas actual labeled table operations and selected structure maps; RX05 and ring arithmetic session. |
| `cat.additive_monoids@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/016-additive-monoids/spec.md#version-0) | algebra-v0.cas actual labeled table operations and selected structure maps; numbers.cas and RX05 actual additive operations. |
| `cat.additive_groups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/017-additive-groups/spec.md#version-0) | algebra-v0.cas actual labeled table operations and selected structure maps; numbers.cas negation/difference and RX05 complete additive path. |
| `cat.additive_commutative_monoids@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/018-additive-commutative-monoids/spec.md#version-0) | numbers.cas and finite sums in composed.cas through their selected routes. |
| `cat.semirings@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/019-semirings/spec.md#version-0) | numeric and series assertions at the actual selected semiring route. |
| `cat.rings@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/spec.md#version-0) | ring-arithmetic.cas and numbers.cas exact arithmetic; RX05 all selected carrier and comparison maps. In particular `assert 2 · 3 = 6 in ℤ`, `assert 2 · 3 = 1 in ℤ/5`. |
| `cat.commutative_monoids@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/021-commutative-monoids/spec.md#version-0) | finite products and commutative-ring structural paths. |
| `cat.commutative_rings@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/022-commutative-rings/spec.md#version-0) | numbers.cas, RX05 and RX06 actual maps; [localization-maps-v0.cas](../../tests/category-versions/localization-maps-v0.cas) for the selected integer localization and two universal factors, including the noninjective residue map and zero localization. Reject [nonunit-localization-factor.cas](../../tests/spike/negative/nonunit-localization-factor.cas). |
| `cat.fields@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/023-fields/spec.md#version-0) | Rational and prime-residue field computations, exact fractions and the field-to-ring part of full RX05. |
| `cat.rings@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/spec.md#version-1) | polynomials.cas, linear_algebra.cas and spike/polynomials.cas, spike/linear-algebra.cas on exact rational/integer/residue coefficient domains; actual ring maps. |
| `cat.commutative_rings@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/022-commutative-rings/spec.md#version-1) | polynomials.cas and spike/polynomials.cas integer/rational factorization and actual coefficient maps. |
| `cat.sets@3` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-3) | numbers.cas, polynomials.cas, linear_algebra.cas, inverses.cas and spike/arithmetic.cas, spike/polynomials.cas, spike/linear-algebra.cas, spike/finite-sets.cas: exact integer/rational polynomial, matrix, arithmetic, map and finite-fold cases in this version’s domains; retain factorization unit and multiplicities; ideal-generators-v0.cas rank comparison and finite-cardinal observation. The original X10/X11 polynomial irreducibility and divisibility-gcd readings at their selected coefficient domains. |
| `cat.algebras@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/035-algebras/spec.md#version-0) | algebras_schemes.cas algebra placements and later computations. |
| `cat.fields@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/023-fields/spec.md#version-1) | Full RX07 nonidentity F9 presentations, comparison maps and their inverse compositions; the selected quadratic rational field ℚ(i) and conjugation for Bimod(R,S)@0, independent of the later real/complex embedding domain. |
| `cat.modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/025-modules-r/spec.md#version-0) | linear_algebra.cas, inverses.cas, RX06/RX10 and spike/modules.cas, spike/linear-algebra.cas: ordinary scalar actions, linear maps, spans and finite residue module; no formed-module prerequisite. |
| `cat.modules_total@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/026-modules-total/spec.md#version-0) | complete RX06 and RX10. `assert restrictedMap(3) = 1 in M` uses the actual restricted map. [scalar-change-v0.cas](../../tests/category-versions/scalar-change-v0.cas): finite-free extension sends integral doubling to zero modulo two, preserves the identity and intertwines the actual unit. No presented-module or coextension prerequisite for this regression. |
| `cat.module_points@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/049-module-points/spec.md#version-0) | Actual module, point and projection where demanded by selected module applications, not a new scalar-operation owner. |
| `cat.core_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/030-core-modules-r/spec.md#version-0) | linear_algebra.cas and spike/modules.cas actual ordinary rank/annihilator through the selected module and ideal-valued result interfaces; ideal-generators-v0.cas rank comparison and finite-cardinal observation. |
| `cat.ideals_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/047-ideals-r/spec.md#version-0) | spike/modules.cas R01, actual principal ideals and scalar quotient action; tests/category-versions/ideal-generators-v0.cas: arbitrary finite-family generation, selected generators and image roundtrip, inclusion and normalized variadic gcd. |
| `cat.free_cover_indexed@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/051-free-cover-indexed/spec.md#version-0) | ideal-generators-v0.cas, actual finite index and free-cover choice; recovering its actual generating family and image. |
| `cat.free_cover@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/052-free-cover/spec.md#version-0) | The finite-coordinate instance of the actual free cover, with its finite-support comparison and the same ideal-generator acceptance. |
| `cat.arrows_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/027-arrows-modules-r/spec.md#version-0) | linear_algebra.cas and spike/linear-algebra.cas actual rational kernel/image maps, composition and selected subobjects; ordinary part of RX08. |
| `cat.subobjects_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/028-subobjects-modules-r/spec.md#version-0) | linear_algebra.cas and spike/linear-algebra.cas actual span/kernel equality, inclusions and membership; ordinary part of RX08. |
| `cat.core_subobjects_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/029-core-subobjects-modules-r/spec.md#version-0) | RX08 selected kernel and rank cases. |
| `cat.quotients_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/048-quotients-modules-r/spec.md#version-0) | spike/linear-algebra.cas and RX08 ordinary subobject/factor maps where quotient outputs are demanded; actual defining projections. |
| `CyclicModules(R)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/085-cyclic-modules/spec.md#version-0) | [modules.cas](../../tests/spike/modules.cas): selected rank-one cover, noncanonical generator, both actual noninvertible map compositions, annihilator and carrier comparison. Reject [nongenerator](../../tests/spike/negative/non-generating-cyclic-point.cas) and [incompatible relation](../../tests/spike/negative/non-descending-cyclic-map.cas). Co-develop the named residue-map domain of Modules/Arrows/Quotients@0, not arbitrary integral presentations@1. |
| `cat.core_groups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/024-core-groups/spec.md#version-0) | all RX03 actual inverse, conjugation and later-use cases. |
| `cat.arrows_groups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/039-arrows-groups/spec.md#version-0) | Actual group arrow kernel and defining map; preserve original group/subgroup acceptance. |
| `cat.subobjects_groups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/040-subobjects-groups/spec.md#version-0) | Actual subgroup and inclusion on the selected group-kernel routes; [finite-cosets-v0.cas](../../tests/category-versions/finite-cosets-v0.cas) uses the selected nonnormal left/right and double-coset projections, two factors and product-action stabilizer. Co-develop Groups@0, finite sets/quotients and Fun(BG,Sets)@0; reject [nonnormal-group-quotient.cas](../../tests/spike/negative/nonnormal-group-quotient.cas) and [noninvariant-coset-factor.cas](../../tests/spike/negative/noninvariant-coset-factor.cas). |
| `cat.core_sets@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/002-core-sets/spec.md#version-2) | sets.cas named-domain cardinalities, mixed-products-v2.cas, and spike/enumeration.cas N26, including countable polynomial and vector domains. Co-develop the elementary named cardinal action with Sets@2/Cardinals@1; the End/Aut and polynomial continuations use their own actual prerequisites. |
| `cat.partial_orders@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/008-partial-orders/spec.md#version-1) | numbers.cas and spike/exact-algebraic.cas actual exact comparison and ordered-scalar views. |
| `cat.linear_orders@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/009-linear-orders/spec.md#version-1) | numbers.cas, spike/exact-algebraic.cas and factorization.cas exact inequalities including achieved approximation bounds. |
| `cat.arrows_modules_r@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/027-arrows-modules-r/spec.md#version-1) | Actual ordinary finite integral kernel/image/cokernel/coimage, compatible lift and short-complex maps; actual ℚ-linear derivative kernel on its admitted domain. |
| `cat.based_module@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/054-based-module/spec.md#version-0) | #7 actual chosen free/based/presentation properties and coordinate comparisons; reuse selected formal and native module interfaces. |
| `cat.based_module_indexed@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/053-based-module-indexed/spec.md#version-0) | #7 actual chosen free/based/presentation properties and coordinate comparisons; reuse selected formal and native module interfaces. |
| `cat.coord@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/056-coord/spec.md#version-0) | #7 actual chosen free/based/presentation properties and coordinate comparisons; reuse selected formal and native module interfaces. |
| `cat.coord_indexed@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/055-coord-indexed/spec.md#version-0) | #7 actual chosen free/based/presentation properties and coordinate comparisons; reuse selected formal and native module interfaces. |
| `cat.core_modules_r@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/030-core-modules-r/spec.md#version-1) | Actual normalized Smith comparisons, rank/cardinality, torsion, annihilator and Fitting ideals of finite integral presentations; retain the selected isomorphism and all maps. Execute the integral control in [fitting-ideal-transport-v1.cas](../../tests/category-versions/fitting-ideal-transport-v1.cas). |
| `cat.finitelygeneratedmodules@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/058-finitely-generated-modules/spec.md#version-0) | #7 actual chosen free/based/presentation properties and coordinate comparisons; reuse selected formal and native module interfaces. |
| `cat.finiterankmodules@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/059-finite-rank-modules/spec.md#version-0) | #7 actual chosen free/based/presentation properties and coordinate comparisons; reuse selected formal and native module interfaces. |
| `cat.free_cover@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/052-free-cover/spec.md#version-1) | #7 finite specialization of the actual selected free-cover and relation maps. |
| `cat.free_cover_indexed@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/051-free-cover-indexed/spec.md#version-1) | #7 selected integral free covers and later polynomial relation maps on the admitted domains. |
| `cat.freemodules@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/057-free-modules/spec.md#version-0) | #7 actual chosen free/based/presentation properties and coordinate comparisons; reuse selected formal and native module interfaces. |
| `cat.modules_r@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/025-modules-r/spec.md#version-1) | Ordinary finite integral presentations, tensor/Hom/dual, actual torsion and free quotient, point annihilator, solutions and finite group actions; [internal-hom-v1.cas](../../tests/category-versions/internal-hom-v1.cas) checks distinct selected pre/postcomposition maps, their zero composite and evaluation on cyclic torsion modules; the algebraic dual can be zero without the module being zero; reject [wrong internal Hom endpoints](../../tests/spike/negative/wrong-internal-hom-endpoint.cas); the separately admitted ℚ-linear polynomial module retains its original derivative continuation.; [module-powers-v1.cas](../../tests/category-versions/module-powers-v1.cas) with its actual defining-map equations. |
| `cat.modules_total@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/026-modules-total/spec.md#version-1) | Actual ordinary finite presented scalar-change adjunction along named coefficient maps, including ℤ→ℤ/2 and ℤ→ℚ, with both transposes and unit/counit; [scalar-change-v1.cas](../../tests/category-versions/scalar-change-v1.cas) includes the nonzero ℤ/4→Res(ℤ/2) transpose, its reverse, both extension triangles and the coextension round trip. On the same inclusion and reduction maps, extension kills the inclusion while coextension kills the reduction; check the surviving maps and counit naturality. The ℚ restriction uses actual unbounded denominators, not a finite integral presentation. |
| `cat.quotients_modules_r@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/048-quotients-modules-r/spec.md#version-1) | Actual finite integral quotient, relation, representative lift and torsion-free/coinvariant projection; free quotient section and comparison only when selected. |
| `cat.subobjects_modules_r@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/028-subobjects-modules-r/spec.md#version-1) | Actual finite integral subobjects, sums/intersections, saturation, torsion/invariant relations and selected free splitting; polynomial constants on the admitted ℚ-linear domain. |
| `cat.core_pointed_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/063-core-pointed-sets/spec.md#version-0) | [pointed-stabilizers-v0.cas](../../tests/category-versions/pointed-stabilizers-v0.cas): actual pointed isomorphism, stabilizer inclusion, conjugation square and inverse, and natural ambient comparison with the finite Aut action of Core(Sets)@1. Reject [nonpointed-identity.cas](../../tests/spike/negative/nonpointed-identity.cas) and [nonstabilizer-point.cas](../../tests/spike/negative/nonstabilizer-point.cas), and [missing-stabilizer-functor.cas](../../tests/spike/negative/missing-stabilizer-functor.cas). |
| `cat.magmaswithtwooperations@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/069-magmas-with-two-operations/spec.md#version-0) | Two actual binary operations, operation-specific laws, maps and generated/quotient structures.; [ordinary-structured-algebra-v0.cas](../../tests/category-versions/ordinary-structured-algebra-v0.cas) with its actual defining-map equations. |
| `cat.division_rings@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/070-division-rings/spec.md#version-0) | Actual division-ring refinement and unit maps, distinct ordered left/right divisions.; [ordinary-structured-algebra-v0.cas](../../tests/category-versions/ordinary-structured-algebra-v0.cas) with its actual defining-map equations. |
| `cat.modules_over_rings_ext@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/071-modules-over-rings-ext/spec.md#version-0) | Cocartesian scalar extension and its actual comparison with restriction, adjunction maps and regular section. |
| `cat.torsion_free_modules@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/072-torsion-free-modules/spec.md#version-0) | Actual torsion-free property, torsion quotient projection and unique descent. |
| `Fun(BG,Sets)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/074-group-actions-sets/spec.md#version-0) | Actual finite group actions, equivariant maps, orbit/fixed and free/cofree adjunctions, stabilizers; [group-actions-v0.cas](../../tests/category-versions/group-actions-v0.cas) (actual free/cofree transposes and triangles, noncommuting S₃ action, orbit/fixed induced arrows) and [finite-action-restriction-v0.cas](../../tests/category-versions/finite-action-restriction-v0.cas). Co-develop Groups@0, Arrows(Groups)@0, Subobjects(Groups)@0 and Sets@1; verify the same restriction functor on distinct objects/maps, source-group stabilizer and complete transporter fibres. [finite-action-diagrams-v0.cas](../../tests/category-versions/finite-action-diagrams-v0.cas) checks the diagonal product and retained image set cone, invariant equalizer, coequalizer that retains a nontrivial nonfaithful action, its image set cocone and inverse comparison, and a four-cycle generated relation, pullback, actual pushout with inverse comparison to the coproduct quotient, restriction comparisons for both limits and colimits, and nullary factors via actual set diagrams. Reject [non-coequalizing-action-factor.cas](../../tests/spike/negative/non-coequalizing-action-factor.cas) and non-equivariant-restricted-map.cas. |
| `Torsors(G)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/086-torsors/spec.md#version-0) | [group-actions-v0.cas](../../tests/category-versions/group-actions-v0.cas) selected comparison and actual unique transporter, not simply counting points. Reject the transitive nonfree restriction and the empty action in the protected negatives. |
| `AlgAss(R)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/075-associative-unital-algebras/spec.md#version-0) | Actual free associative algebra, tensor algebra and symmetric/exterior quotient constructions and degree maps. Execute the finite-free part of [module-powers-v1.cas](../../tests/category-versions/module-powers-v1.cas) with Modules@0, then its cyclic integral symmetric-algebra projection/degree-map continuation with Modules@1; retain the selected cover and generator unit, not a private polynomial engine. The same cyclic continuation requires the actual divided-square maps and homogeneous multiplication (orders four and eight), not the symmetric-square or invariant-tensor substitutes. Reject [nonlinear divided-square admission](../../tests/spike/negative/nonlinear-divided-square.cas). |
| `Bialg(R)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/076-bialgebras-and-hopf-algebras/spec.md#version-0) | Actual monoid/group algebra bialgebra/Hopf operations, augmentation and group-like adjunction. Run [group-algebra-v0.cas](../../tests/category-versions/group-algebra-v0.cas) and [monoid-algebra-v0.cas](../../tests/category-versions/monoid-algebra-v0.cas): a non-group monoid, a noninjective monoid map, actual group-like unit/counit and both transposes; reject [nonunital monoid map](../../tests/spike/negative/nonunital-monoid-map.cas) and [antipode on a non-Hopf monoid algebra](../../tests/spike/negative/monoid-algebra-antipode.cas). Co-develop finite Monoids@0 and finite free module/tensor maps; no arbitrary group-like solver or general Hopf recognition prerequisite. |
| `Bimod(R,S)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/077-bimodules/spec.md#version-0) | Handed modules, independent commuting scalar actions, relative tensor and regular/companion/conjoint comparisons. [ordinary-structured-algebra-v0.cas](../../tests/category-versions/ordinary-structured-algebra-v0.cas) checks actual defining maps, including the noncentral twisted tensor, its outer actions and its balanced comparison with inverse. Reject [ordinary multiplication on the twisted tensor](../../tests/spike/negative/unbalanced-twisted-tensor.cas) and [the left-linear-only identity](../../tests/spike/negative/non-bimodule-identity.cas). |
| `Graded(Mod_R)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/078-graded-modules/spec.md#version-0) | Actual graded modules (including presented integral quotient pieces), degree evaluation and maps, tensor convolution and graded multiplication on the selected word grading; distinguish finite point support from bounded family support; reject [non-degree-preserving-map.cas](../../tests/spike/negative/non-degree-preserving-map.cas); [graded-filtered-v0.cas](../../tests/category-versions/graded-filtered-v0.cas) with its actual defining-map equations. |
| `Filtered(Mod_R)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/079-filtered-modules/spec.md#version-0) | Selected filtration, associated graded quotient and induced maps; nonsplit integral flags, distinct component maps and their composites; image-sum tensor filtration and canonical graded comparison (not always invertible over ℤ); split-frame comparison only when admitted; reject [nonfiltered-identity.cas](../../tests/spike/negative/nonfiltered-identity.cas); [graded-filtered-v0.cas](../../tests/category-versions/graded-filtered-v0.cas) with its actual defining-map equations. |
| `Super(Mod_R)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/080-super-modules/spec.md#version-0) | Actual parity grading, signed multiplication and selected symmetry between distinct ordered tensors; [graded-filtered-v0.cas](../../tests/category-versions/graded-filtered-v0.cas) checks its two inverse composites, even tensor-map naturality, odd/even signs, characteristic-two exterior relations and actual parity-module convolution; reject [non-even-map.cas](../../tests/spike/negative/non-even-map.cas). Reuse the selected graded/module tensors and exterior-map action; no unsigned fallback. |
| `Ch(Mod_R)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/081-complexes-modules/spec.md#version-0) | Bounded finite-free and finitely presented integral complexes, chain maps/homotopies, actual homology quotients, tensor/cofiber model and selected resolutions. [complexes-v0.cas](../../tests/category-versions/complexes-v0.cas) exercises distinct induced maps between actual selected integral quotients and a non-flat degreewise extension; [complex-cones-v0.cas](../../tests/category-versions/complex-cones-v0.cas) exercises the signed cone differential on actual summand maps, the selected free augmentation, its acyclic cone and its non-flat derived extension. Reject the three invalid complex/map/cycle controls plus [nonfree-resolution.cas](../../tests/spike/negative/nonfree-resolution.cas) [non-quasi-isomorphic-resolution.cas](../../tests/spike/negative/non-quasi-isomorphic-resolution.cas) and [noncontractible-acyclic-complex.cas](../../tests/spike/negative/noncontractible-acyclic-complex.cas). |
| `Fun(BG,Mod_R)@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/084-group-modules/spec.md#version-0) | Actual finite group-module actions, invariants/coinvariants with defining maps and adjunctions. [group-modules-v0.cas](../../tests/category-versions/group-modules-v0.cas) distinguishes the integral permutation action and the two induced maps on presented sign/trivial modules, with actual inclusion, projection and adjunction equations. Reject invalid-module-action.cas and non-equivariant-module-map.cas. Co-develop Groups@0 and Modules@0–1 ordinary map/subquotient interfaces before the group-algebra/diagonal tensor continuation; use the finite-free part of ModulesTotal@0 for the sign line coefficient change, @1 for presented extensions. The same fixture checks actual diagonal tensor action, tensor map, transported coefficient map and the nonsurjective invariant comparison over ℤ→𝔽₂; no full Hopf recognition prerequisite. |

**Early algebra integration.** The first scalar domain is integers, rationals and finite residue parents. The multiplicative branch provides selected binary operations, semigroup and monoid actions, inverses and the necessary commutative restrictions; the additive branch provides the corresponding additive structures. Co-develop the two branches at these concrete parents with semirings, rings and commutative rings. The field refinement uses the actual prime-residue evidence, not an assumed field structure on every residue ring. Implement the actual coefficient maps as soon as the base parents exist.

Execute [module-universal-v1.cas](../../tests/category-versions/module-universal-v1.cas) from the actual ordinary module universal-construction tests, with the actual equalizer, quotient, relation, inclusion/projection and universal factors.

The early module workload needs only the selected scalar interfaces, regular/free modules and the actual reindexing along a residue quotient. Work on rank, annihilator, ordinary kernels and images with their targets (Cardinals, Ideals, Subobjects and Quotients). Develop the rational matrix and integer/rational polynomial interfaces within the same elementary frontier; they do not depend on the later symbolic, F9 or formed-module cases.

Execute ring-arithmetic.cas and the full carrier-diamond RX05. The actual prime field, both selected ring carrier paths, their agreement cell and the coefficient map must survive composition. Execute RX06/RX10 with the actual restricted module and base morphism. For the early spike recovery also execute the independently admitted principal-ideal equality for the integer residue module, and the ordinary rational matrix inverse/determinant and map-kernel cases. These require their declared output categories, not general symbolic Sets or bilinear-form machinery.

The following ordinary construction continuations are independent
mathematical acceptance requirements in A/B, not advanced research
consumers or new engine-specific APIs. They use the same category-local
interfaces and selected native maps:

- Execute [finite-diagrams-v1.cas](../../tests/category-versions/finite-diagrams-v1.cas). A finite-set diagram with two parallel maps from {0,1} to {a,b,c},
  one sending 0→a,1→b and the other 0→b,1→b, has equalizer {1}
  with its inclusion and coequalizer whose two classes are {a,b} and
  {c}. Compute both mediators for supplied compatible maps. With
  additional parallel maps, the equalizer is the common coincidence
  subset and coequalizer the generated equivalence relation.
- For the action of C₂ on two points by transposition, use the actual
  equivariant map to the trivial singleton, its orbit projection and
  the fixed-point inclusion from the empty set. Its orbit stabilizer
  is trivial. Compute the actual free/trivial/fixed adjunction maps,
  not just orbit cardinalities.
- For a finite integral module M=ℤ⊕ℤ/2, retain the relation map
  ℤ→ℤ², 1↦(0,2), and the actual quotient projection. The torsion
  submodule is the second summand, the torsion-free quotient is ℤ,
  and a selected section identifies the direct sum. Its tensor square
  is ℤ⊕(ℤ/2)^3, by tensor distributivity and
  (ℤ/2)⊗_ℤ(ℤ/2)≅ℤ/2. Its algebraic dual is ℤ (a hom
  from ℤ/2 to ℤ vanishes), with actual evaluation. Extension along
  ℤ→𝔽₂ gives 𝔽₂², preserving the two generator images.
- For a free ℚ-module on x,y, use the actual degree-two tensor,
  symmetric and exterior constructions and induced map of
  x↦x+y, y↦y. Their cardinal ranks are 4,3,1, by their word,
  monomial and alternating bases. Observe x∧y↦x∧y and
  x²↦x²+2xy+y² using the appropriate quotient maps.
- For the chain complex ℤ —2→ ℤ concentrated in degrees 1,0,
  retain the differential and the actual cycle/boundary inclusions
  and quotient projection. Its degree-zero homology is ℤ/2 and
  degree-one homology is zero. Tensor along ℤ→ℤ/2 yields a zero
  differential; both homology objects are ℤ/2. This is the chosen
  free-complex model of derived tensor after retaining its augmentation
  to ℤ/2 in degree zero, not an identification of ordinary tensor with
  derived tensor on all modules. The cochain fixture uses degrees 0,1
  (the corresponding shifted model) and explicitly checks its selected
  extended differential and both resulting cohomology objects.
- For the regular Mat₂(ℚ) bimodule, evaluate both actions on the
  matrix units; their products are noncommutative but the actions
  commute by associativity. Retain the balanced tensor map and the
  actual regular-unit comparison in both directions, a balancing
  equation and the action on two composable pairs of nonidentity
  central endomorphisms, using the same selected tensor occurrence.
  Execute ordinary-structured-algebra-v0.cas. For the conjugate-twisted
  ℚ(i) bimodule (Fields@1), left multiplication by i sends 1 to i while right
  multiplication by i sends 1 to −i. These are different selected
  actions on the same additive carrier. Tensor the twisted object with
  itself: j⊗1=−(1⊗j)≠1⊗j, the balanced factor x⊗y↦xσ(y)
  and inverse z↦z⊗1 compare with the regular bimodule, and both
  outer actions on 1⊗1 yield j⊗1. The two-sided identity between
  the twisted and regular carriers is inadmissible.

These cases exercise actual maps, choices, and mathematical
compositions on the earliest concrete domains. The complete original
acceptance and later requirements remain in force.

## C. Algebraic and symbolic spike recovery

Extend the selected parents to polynomials and matrices over actual coefficient rings. Wire their elementary exact operations early, together with ordinary module maps, kernels, images and spans; do not wait for all symbolic/analytic cases in Sets@3/4. Continue through the admitted algebraic real/complex values, nonidentity coefficient maps, symbolic sets and functions, differential and primitive data, exact calculus and formal series. The fixed source workloads and the archived spike inventory determine the required supported domains and additional acceptance.

The deeper algebraic versions include actual polynomial and field extension
presentations, normalized ideal and relation choices, maps between
presented modules, Smith comparisons on PID domains and polynomial
syzygies on their exact coefficient domains. Distinguish the ideal from
its Gröbner presentation, the quotient class from a chosen representative,
and a module isomorphism from equality of invariant factors. The
algebra/affine scheme computations retain their coefficient homomorphisms,
quotient and localization maps, and actual pullback/pushout comparisons.
Formal constructions and computational choices use the same signatures.

| Category version | Owner specification | Independent mathematical acceptance |
| --- | --- | --- |
| `cat.schemes@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/036-schemes/spec.md#version-0) | algebras_schemes.cas exact Spec placements. |
| `cat.schemes_over_ring@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/037-schemes-over-ring/spec.md#version-0) | algebras_schemes.cas relative placements, not equality of ambient varieties. |
| `cat.sets@4` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-4) | finite_sets.cas, functions.cas, ellipses.cas, factorization.cas, composed.cas and spike/functions.cas, spike/exact-algebraic.cas, spike/polynomials.cas on actual algebraic/symbolic domains, root multiplicities and rational approximation. Exact original FR-078 complex approximation, X01/X02 algebraic operations, X12/X13 exact square predicates and X16 actual scaling-image comparison. Execute [affine-integer-images-v4.cas](../../tests/category-versions/affine-integer-images-v4.cas): #7 exact integer affine map/image distinctions, selected direct/preimage actions and constant/empty controls; co-develop these interfaces without requiring later calculus. |
| `cat.hausdorff_topological_commutative_monoids@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/038-hausdorff-topological-commutative-monoids/spec.md#version-0) | series.cas, RX09 and spike/calculus-series.cas: actual additive monoid of series, selected summability and lazy coefficient maps, negative constant-one rejection. |
| `cat.rings@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/spec.md#version-2) | numbers.cas, several_variables.cas, factorization.cas and spike/exact-algebraic.cas, spike/polynomials.cas on supported exact real/complex algebraic coefficients and actual coefficient maps. |
| `cat.sets@5` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-5) | differentials.cas, calculus.cas, spike/calculus-series.cas I01/I03/I04/I06/I09/I10 and L03/L07/L09 at their actual polynomial/module and analytic domains; retain the actual derivative kernel, primitive coset and selected primitive, and co-develop series outputs with Sets@6. The original X08/X17 actual symbolic-function application and inverse-tangent limit reading. |
| `cat.boolean_algebras@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/007-boolean-algebras/spec.md#version-1) | Original finite_sets.cas and spike/finite-sets.cas on explicit subsets of named ambient sets (Sets@2, Subobjects(Sets)@1); spike/functions.cas and ellipses.cas on admitted symbolic domains (Sets@4, Subobjects(Sets)@2). Preserve the original files unchanged. |
| `cat.commutative_rings@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/022-commutative-rings/spec.md#version-2) | several_variables.cas, factorization.cas, spike/exact-algebraic.cas and spike/polynomials.cas exact selected real/complex polynomial coefficients; spike/calculus-series.cas coefficientwise series inclusion. |
| `cat.core_subobjects_modules_r@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/029-core-subobjects-modules-r/spec.md#version-1) | lattices.cas and spike/calculus-series.cas actual selected subobject invariants and comparisons, not equality of rank. |
| `cat.core_subobjects_sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/042-core-subobjects-sets/spec.md#version-1) | finite_sets.cas, RX02 and spike/functions.cas actual core action and selected subset comparison on named/symbolic domains. Include the common-ambient comparison of affine-integer-images-v4.cas with Sets@4. |
| `cat.enumerated_sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/046-enumerated-sets/spec.md#version-1) | spike/finite-sets.cas bounded progressions, spike/calculus-series.cas I06/I10 singleton rankings and actual selected primitives. |
| `cat.fields@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/023-fields/spec.md#version-2) | fractions.cas, factorization.cas, spike/exact-algebraic.cas and spike/polynomials.cas exact algebraic field points and actual inclusion maps. |
| `cat.module_points@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/049-module-points/spec.md#version-1) | differentials.cas, spike/calculus-series.cas and formed/lattice continuations using actual scalar parent, module, point and projection. |
| `cat.rings@3` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/spec.md#version-3) | series.cas, RX09 and spike/calculus-series.cas E10/Q02 exact lazy coefficients, quotient truncation and coefficient inclusions; no eager enumeration. |
| `cat.sets@6` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-6) | series.cas, RX09 and spike/calculus-series.cas L07/L09/E10/Q02 exact lazy coefficient families, actual truncation quotient and inclusion maps; protected nonsummability rejection. Original X18 arbitrary admitted finite-degree coefficient observation (no display-prefix cap). |
| `cat.subobjects_sets@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/006-subobjects-sets/spec.md#version-2) | spike/functions.cas and calculus-series.cas selected images, bounded predicates, root supports and primitive-coset membership/equality; actual ambient inclusions. Include affine-integer-images-v4.cas with Sets@4. |
| `cat.subsets.point_predicates@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/043-subsets-point-predicates/spec.md#version-1) | finite_sets.cas, ellipses.cas, spike/functions.cas, spike/exact-algebraic.cas and spike/calculus-series.cas actual point membership/nonmembership at admitted domains. Include affine-integer-images-v4.cas with Sets@4. |
| `cat.subsets.subset_predicates@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/044-subsets-subset-predicates/spec.md#version-1) | finite_sets.cas, spike/functions.cas and spike/calculus-series.cas actual extensional comparisons with selected ambient/inclusion. Include affine-integer-images-v4.cas with Sets@4. |
| `MetricSpaces@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/083-metric-spaces/spec.md#version-0) | Exact finite metric and nonexpansive maps, max-product, selected subspaces, equalizers/pullbacks and induced topology; uses Top@0, Sets@1, the finite subset interfaces and exact real-point operations of Fields@2/LinearOrders@1. Execute the unchanged combined [finite-topology-v0.cas](../../tests/category-versions/finite-topology-v0.cas) here, plus [finite-metric-maps-v0.cas](../../tests/category-versions/finite-metric-maps-v0.cas) for distinct distances, the actual contraction, product mediator, relabeled isometric subspace and nonidentity factor, isometry versus proper embedding and bijective contraction, nullary product, topology action and selected equalizer/pullback cones and factors. Reject [non-equalizing factor](../../tests/spike/negative/non-equalizing-metric-factor.cas), [noninjective subspace](../../tests/spike/negative/noninjective-metric-subspace.cas), [factor outside subspace](../../tests/spike/negative/metric-factor-outside-subspace.cas), [invalid triangle](../../tests/spike/negative/invalid-metric-triangle.cas) and [expansive map](../../tests/spike/negative/expansive-metric-map.cas). |

## D. Formed and lattice mathematics

After the particular ordinary module, map and subobject interfaces needed by each question exist, extend the corresponding category implementations to actual scalar/value modules, pairings, restrictions, lattice invariants and defining maps. Ordinary linear algebra is not blocked on this work. RX08 is a joint ordinary/formed-module workload; complete both full RX-LIFT chains with their selected maps and compositions.

The formed-module interfaces include actual tensor-valued pairings, curried
adjoints, left/right radical and defect maps, restriction and image
comparisons, and the specified base/value-change lifts. The integral
lattice refinement retains its nondegenerate rational form and actual
basis comparison. Discriminant modules and forms, primitive embeddings,
orthogonal complements, and the later even-lattice gluing operations
use actual inclusions and quotient maps; an invariant alone does not
supply an embedding or isometry. The finite definite isometry domain
and the supplied-map indefinite domain are distinct.

| Category version | Owner specification | Independent mathematical acceptance |
| --- | --- | --- |
| `cat.bil_wform@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/031-bil-wform/spec.md#version-0) | RX08 actual formed carrier/pairing and selected restriction; RX-LIFT initial formed input and maps. |
| `cat.bilin_module@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/032-bilin-module/spec.md#version-0) | Actual finite free field pairings, restrictions, adjoints, radicals, orthogonal sum/complement, quotient descent and original first formed source questions. Execute [fixed-formed-quotients-v0.cas](../../tests/category-versions/fixed-formed-quotients-v0.cas) using ordinary field module kernels/quotients; reject the [one-sided relation](../../tests/spike/negative/one-sided-formed-quotient.cas) without changing the fixed value. |
| `cat.arrows_bilin_module@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/033-arrows-bilin-module/spec.md#version-0) | Actual first formed restrictions, kernel and image/coimage comparison, with all defining maps and mediators in the admitted field domain. |
| `cat.subobjects_bilin_module@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/050-subobjects-bilin-module/spec.md#version-0) | Actual restricted formed-module subobjects and inclusions in RX08 and the full RX-LIFT continuations. |
| `cat.integral_lattice@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/034-integral-lattice/spec.md#version-0) | lattices.cas actual A_n and E8 selected root-lattice objects, ranks, form and underlying module maps. |
| `cat.bil_wform@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/031-bil-wform/spec.md#version-1) | lattices.cas actual dual, discriminant, cokernel and defining maps; [formed-cokernel-v1.cas](../../tests/category-versions/formed-cokernel-v1.cas) exercises nonzero classes, value relations and two descents; corresponding RX-LIFT continuations. |
| `cat.bilin_module@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/032-bilin-module/spec.md#version-1) | Both complete RX-LIFT files, all 22 bindings and nonzero factors with actual selected output maps. |
| `cat.arrows_bilin_module@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/033-arrows-bilin-module/spec.md#version-1) | Both complete RX-LIFT files, prescribed staged/composed formed maps and their source comparison. |
| `cat.subobjects_bilin_module@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/050-subobjects-bilin-module/spec.md#version-1) | Both complete RX-LIFT files, actual successive inclusions and pairing maps, full continuations. |
| `cat.integral_lattice@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/034-integral-lattice/spec.md#version-1) | lattices.cas actual integral dual/discriminant/cokernel and defining maps; use the selected negative A₂ in formed-cokernel-v1.cas, not an unsigned invariant or a reconstructed apex; original lattice consumers. |

## E. Research-consumer dependencies beyond the recovery versions

These are selected continuations of the same categories, not mandatory
native ports for every mathematically defined operation. The requirements
are the actual [#7 module and set](https://github.com/dzackgarza/cas-dsl/issues/7),
[#8 lattice](https://github.com/dzackgarza/cas-dsl/issues/8) and
[#9 geometry](https://github.com/dzackgarza/cas-dsl/issues/9) sources.
The formal and native choices live in each linked specification and research
document. Co-develop actual mutually dependent operations; in particular
presentation → relation → quotient and lift, tensor/dual/base change,
lattice pairing → dual/discriminant → actual group action → gluing, and
coordinate algebra → ideal/quotient/localization → affine map/fibre.
The formal parts of these interfaces can already be used wherever a
baseline workload requires them. There is no extra provider registration
for a construction already realized by selected maps.

The full later source scope, including the higher geometric,
cohomological, indefinite cusp and broad Sage-parity requirements, is
unchanged. Work on those specialized computational versions after the
ordinary construction interfaces they consume are established. Complete
the source-level classification and comparative native research at their
actual mathematical owners; the elementary versions above do not claim
to realize those specialized domains.

| Category version | Owner specification | Independent mathematical demand |
| --- | --- | --- |
| `cat.groups@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/013-groups/spec.md#version-1) | #8 supplied concrete isometry subgroup presentations, actual generator-image homs, selected orbits, stabilizers and cosets. |
| `cat.core_groups@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/024-core-groups/spec.md#version-1) | #8 actual orthogonal/discriminant action group maps and selected isomorphisms. |
| `cat.subobjects_groups@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/040-subobjects-groups/spec.md#version-1) | #8 finite discriminant isotropic-subgroup locus and actual stabilizers/transporter/cosets on the admitted actions; extend the finite coset calculus already at @0 to the supported research group domains, with the actual reduction hypotheses. |
| `cat.ideals_r@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/047-ideals-r/spec.md#version-1) | #9 specified affine polynomial ideal membership, quotient, relation maps, Jacobian/saturation and selected reduction. |
| `cat.algebras@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/035-algebras/spec.md#version-1) | #9 affine presented algebra quotient, tensor/pushout and universal derivation with actual maps. First execute the actual rational squaring and identity base-map fibres in [affine-fibre-maps-v1.cas](../../tests/category-versions/affine-fibre-maps-v1.cas); preserve nilpotents and the two distinct pushout factors. |
| `cat.schemes@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/036-schemes/spec.md#version-1) | #9 selected affine loci, localization and fibre-product maps; affine-fibre-maps-v1.cas checks the contravariant projections, mediator and induced map, with the nonreduced coordinate algebra. Distinguish underlying primes, residue-field points and valued points. |
| `cat.schemes_over_ring@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/037-schemes-over-ring/spec.md#version-1) | #9 selected relative affine fibre/base-change maps. Execute affine-fibre-maps-v1.cas and reject [noncommuting-affine-triangle.cas](../../tests/spike/negative/noncommuting-affine-triangle.cas); reuse the generic slice action and retain both selected structure arrows. |
| `cat.integral_lattice@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/034-integral-lattice/spec.md#version-2) | #8 full original research lattice domain, including supported indefinite isometries and cusp/gluing consumers, not only definite isometries. First co-develop ordinary integral quotient/formed maps and selected finite discriminant subgroups, not polynomial modules@2; execute the U(2) and diagonal(2,2) gluing controls in the linked category spec, the [nonmaximal glue and selected action comparison](contracts/dsl.md#selected-overlattice-discriminant-comparison), and the primitive-reduction part of [isotropic-quotient-v2.cas](../../tests/category-versions/isotropic-quotient-v2.cas), rejecting the [nonprimitive lattice refinement](../../tests/spike/negative/nonprimitive-isotropic-reduction.cas). |
| `cat.commutative_rings@3` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/022-commutative-rings/spec.md#version-3) | Research #7 and #9 extend the integer localization of @0 to exact polynomial and quotient principal opens and supplied prime/stalk maps. Execute [localization-maps-v3.cas](../../tests/category-versions/localization-maps-v3.cas) with the actual quotient and factor maps; preserve the nilpotent/zero-divisor cases. Co-develop the polynomial ideal comap at Ideals@1: check the noncoordinate contracted prime, selected stalk square, denominator image and nonzero nonunits; reject [nonunit-prime-localization-factor.cas](../../tests/spike/negative/nonunit-prime-localization-factor.cas). |
| `cat.modules_r@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/025-modules-r/spec.md#version-2) | Original #7 derived Tor/Ext observations and later exact polynomial-coefficient presentation calculus of #9; use the ordinary finite integral operations already at @1. |
| `cat.arrows_modules_r@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/027-arrows-modules-r/spec.md#version-2) | Exact polynomial-coefficient arrow and relation maps, and original #7/#9 derived and resolution continuations; ordinary integral short complexes are @1. |
| `cat.subobjects_modules_r@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/028-subobjects-modules-r/spec.md#version-2) | Actual polynomial-coefficient relation and subobject extensions and original research continuations; ordinary integral torsion/invariant subobjects and splittings are @1. |
| `cat.core_modules_r@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/030-core-modules-r/spec.md#version-2) | Actual selected polynomial-presentation invariants, Fitting ideal transport, fibre-dimension strata and the distinct locally free locus; [fitting-ideal-transport-v2.cas](../../tests/category-versions/fitting-ideal-transport-v2.cas) exercises a stabilized presentation, nonflat quotient and nonreduced base; reject [nonfree-local-trivialization.cas](../../tests/spike/negative/nonfree-local-trivialization.cas). Mixed integral invariants and Fitting ideals are @1. |
| `cat.bilin_module@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/032-bilin-module/spec.md#version-2) | Integral extensions of the ordinary formed-module calculus and the original #8 isotropic-reduction and other selected research continuations. First execute the literal nonsaturated formed quotient in isotropic-quotient-v2.cas with ordinary integral quotient maps; do not require a lattice classifier for its degenerate carrier. |
| `cat.arrows_bilin_module@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/033-arrows-bilin-module/spec.md#version-2) | Integral extension of actual formed image and quotient/restriction maps, with original #8 research continuations. |
| `cat.arrows_groups@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/039-arrows-groups/spec.md#version-1) | Research #8 actual discriminant action kernel/image and selected preimage maps. |
| `cat.quotients_modules_r@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/048-quotients-modules-r/spec.md#version-2) | Polynomial-coefficient quotient/descent and selected later homology quotient comparisons; ordinary integral quotient, free section and coinvariants are @1. |
| `cat.subobjects_bilin_module@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/050-subobjects-bilin-module/spec.md#version-2) | Research #8 actual restricted formed subobjects, degenerate isotropic line and orthogonal-complement/quotient maps. |

## Recovery and completion target

The [archived spike inventory](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md) and [original specification](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb11/SPEC.md) are independent acceptance inputs. Recover all mathematically valid computations and required language features, not just the assertions already in the 32 fixed files. The independently specified [recovery corpus](../../tests/spike/README.md) supplies the missing literal cases. Admit those cases against the actual formal declarations before implementing their selected ports. Correct mathematically false or ambiguous historical expectations against the actual declarations; e.g. root support versus multiplicity and a chosen enumeration versus bare countability. Keep the original extended workloads, full B0, later parity and consumer requirements.

For each category, its formal prerequisite includes the precise declarations,
the admitted data types and dependent hypotheses for **every port demanded by
the listed fixed consumers**. The first execution must actually resolve their
selected routes in the current typed catalogue. Historical exported route
lists are not proof of that selection. The table covers the current supported version specifications; it is the planned minimum
baseline, not a claim that this checkout's catalogue or existing providers are
already complete. A missing declaration or derived definition is completed
at lean-categories; only a missing implementation of a declared primitive
is leaf work. Neither becomes a new kernel subsystem (FR-005/009).

Run the full original corpus, not only the representative statements in this
table. Preserve all original independent extension/replacement controls, the
connected notebook workflows, same-question trials, and performance budgets.
The fixed [13 B0 positives](../../tests/category-versions/b0-required-positives.cas)
and [5 formed B0 positives](../../tests/category-versions/b0-formed-positives.cas)
are recovered verbatim as literal acceptance, with the actual full objects and maps.
The [X01–X18 recovery questions](../../tests/spike/ceiling-recovery.cas) fix the
mathematically valid former spike ceiling computations at their admitted domains,
including complex approximation and the large finite power/cardinality and series
observations. They are not a promise of arbitrary computation outside those domains. The broader Sage
functionality/parity scope of the original V3 plan still requires the
source-based classification; the archived analysis does not establish
that inventory. The later research consumer requirements remain
as specified in spec.md; do not conflate these initial bounded versions with
complete implementations of their mathematical categories.
