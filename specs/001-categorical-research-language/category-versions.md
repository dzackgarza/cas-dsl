# Category versions

A leaf is an implementation of **one category**, possibly a parameterized
category family. The mathematical interface belongs to lean-categories; the
computational implementation belongs to lean-cas-dsl-leaves. Each version
extends the preceding version's admitted input domain and required ports.
Every version reuses existing suitable CAS/library implementations first.
The leaf is minimal glue to existing mathematical code, not a new engine;
its implementation language is unconstrained by the public contract.
Different leaves can use the same engine, connection or executable. A category
whose present use is entirely formal does not need a fabricated computational
implementation.

The common kernel is developed concurrently with the leaves. There is one
kernel implementation, not a different implementation for each row.
Complete the first row group directly through the typed runtime as soon as
the public contract is usable. Independent category versions can proceed
in parallel with the kernel once their actual formal interfaces exist.
The first group is Sets, Core(Sets) where needed by the registered cardinality
functor, and finite Cardinals; do not wait for the other rows.

## Version 0: the first actual computation

Use the tested Sage-family set and finite-map APIs, with installed SageMath
and the existing adapters as the first deployment. The equivalent modular
passagemath APIs have been exercised; use direct module imports so the
same adapter can use either distribution. The adapter decodes the declared
input, calls the CAS, and encodes its actual result and required retained maps.
For unordered extents use `sage.all.Set`, not `FiniteEnumeratedSet` on arbitrary
lists: the latter is order-sensitive and admits repetitions. Use enumerated
sets only where their selected enumeration is part of the formal data.
See [engine selection and actual API checks](research.md#sets-engine).

| Category version | Formal prerequisite in lean-categories | Computational implementation |
|---|---|---|
| `cat.sets@0` | The existing `LeanCategories.Foundation.Mathlib.Sets` declaration; add/verify the registered object Symbols with carrier Lean `String`, its quoted-atom literal and decidable equality, `pow.sets` and `lit.sets.finite_subsets` on that domain, the extent of the selected finite subset as an actual set object with inclusion, membership, equality and `meth.cardinality`. The literal's denotation is a finite subset, not an ordered list. | SageMath `Set` on decoded exact symbol atoms; use its membership, extensional equality and `cardinality()`. Marshal the selected extent/inclusion and actual element data; no separate Rust set engine. |
| `cat.core_sets@0` | `Core(Sets)`, its inclusion, actual isomorphism maps and the source of `fun.sets.cardinality` in `Foundation/Cardinality.lean`. | Use native Sage `FiniteSetMaps` on the actual labeled domains; retain the selected bijection and inverse. |
| `cat.cardinals@0` | `Cardinals`, `lit.cardinals`, finite cardinal values and their declared equality; the actual `fun.sets.cardinality : Core(Sets) ⥤ Cardinals` and `meth.cardinality` interpretation. | Sage exact integer cardinalities encoded in the declared finite-cardinal representation; reuse exact comparison/equality, not machine-width truncation. |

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
An implementation of only finite symbolic sets is not an implementation of
all Sets.

## Remaining baseline category versions

Entry names and module suffixes below refer to the actual catalogue under
`LeanCategories/Catalogue/Semantics/`. Existing entries must be checked in the
selected Lean environment; the named new domains/ports are mathematical
requirements to implement upstream where absent, not proposed core shortcuts.
Use the actual typed structural functors/classifiers, their dependent
parameters, map actions and declared comparisons, including the prerequisites
of the selected routes. When a prerequisite requires more than an earlier
version's domain, extend that same category version at its owner. Each row
names an independent category version, not a new kernel phase. The listed
literal source cases are acceptance consumers; each must run through its
complete selected categorical route, including its required component leaves.
A row is not complete merely because another leaf bypasses its port.

| Category version | Required mathematical interface before implementing the leaf | Realization and mathematical acceptance |
|---|---|---|
| `cat.sets@1` | Sets@0; actual products/coproducts with defining maps, power objects, finite-subset union/intersection/difference, membership, finite cardinality. `lim.sets.product`, `colim.sets.coproduct`, `pow.sets`, `Foundation/PowerSets`, `Foundation/FiniteSubsetLiterals` and the registered finite extents. | Sage `cartesian_product`, `DisjointUnionEnumeratedSets(..., keepkey=True)`, `Subsets` and `Set` operations, retaining the actual pair/tagged values and defining maps; all of `sets-v1.cas`: in particular `assert |X × Y| = 6`, `assert |X ⊔ Y| = 5`, `assert |𝒫(X)| = 4`. |
| `cat.cardinals@1` | Cardinals@0; actual countable and infinite cardinal values, `lit.cardinals`, required comparison/equality. | Exact finite/aleph-zero representation; `assert |ℤ| = ℵ₀` and `assert |ℕ| = ℵ₀` in sets.cas, without enumerating an infinite carrier. |
| `cat.cardinalities@0` | Cardinals@1, `fun.cardinals.to_cardinalities` and declared comparison morphisms (Foundation/Cardinality). | Exact comparisons on the required cardinal domain; consume actual cardinal results in the original cardinal/rank/comparison cases whenever that route is selected. |
| `cat.sets@2` | Sets@1, Cardinals@1; `obj.sets.fin`, naturals, integers, rationals, residues and residue powers with actual named constructors and presentations; `prop.is_finite`, `graph.sets`, `num.sets.fin`, `mor.sets.fin_rev`, equality/application/composition, terminal, product and pullback cone data. | Reuse Sage set/limit/map backends, `FiniteSetMaps`, product/filter pullbacks with both native projection maps, exact named parents, and existing GAP residue-domain computations; sets.cas: `assert |(ℤ/4)^3| = 64`, `assert |(ℤ/5)^0| = 1`, `assert |pullback(f, g)| = 3`, all original session controls. |
| `cat.finite_sets@0` | Sets@2; `clf.sets.finite`, finite witnesses and actual forgetful functor, `obj.finite_sets.fin`, `graph.finite_sets`, created limits with maps. Foundation/FiniteObjects, Finiteness and limits registrations. | Reuse Sage finite sets/maps and their actual declared witnesses; sets.cas finite-set placement and pullback assertions; RX04 finite square bound, extent and actual forgetting. |
| `cat.core_sets@1` | CoreSets@0, Sets@2; actual isomorphism arrows, inverses, core functor actions and direct image on selected finite subsets. Foundation/CoreIsomorphisms and TwoSubsets. | Reuse Sage map and permutation implementations and retain actual inverse maps; both RX02 files, whole direct image and composition, not just cardinal samples. |
| `cat.subobjects_sets@0` | Sets@2; registered subobjects, actual inclusion, extent, map action and equality with fixed ambient object. Foundation/Subsets, FiniteSubsets, TwoSubsets. | Sage subsets with actual ambient identity and inclusion; finite_sets.cas and RX02 complete extent cases. |
| `cat.boolean_algebras@0` | Sets@1; registered Boolean algebra of a power object and its meet/join/complement and structural action. Foundation/PowerSets. | Sage set operations on the actual power object; finite_sets.cas union, intersection, difference and symmetric difference. |
| `cat.partial_orders@0` | Sets@2; registered ordered carriers, relation and morphisms preserving it; actual forgetful action. Foundation/PowerSets, FiniteOrders. | Sage finite posets with selected relation and ordering; RX01 relation and reversed-order cases. |
| `cat.linear_orders@0` | PartialOrders@0; linear-order hypotheses and registered forgetful action, actual ordinary and reverse finite orders. Foundation/FiniteOrders. | Sage finite ordered domains with their actual selected order; all RX01 assertions, including the two distinct selected presentations. |
| `cat.magmas@0` | Sets@2; `clf.sets.binary_operation`, actual binary operation and morphism preservation, carrier-forgetting action. Algebra/Catalogue/Magmas and CatalogueRegistration. | Reuse existing Sage/GAP integer and residue multiplication; RX05 complete multiplicative and additive carrier paths and map actions. |
| `cat.semigroups@0` | Magmas@0; `clf.magmas.associative`, associativity and actual forgetful map/object action. | Same selected associative operation; RX05 semigroup-to-magma paths and maps. |
| `cat.monoids@0` | Semigroups@0; unit, multiplication, `fun.monoids.semigroup`, `op.monoids.mul`, `op.monoids.one`, actual morphism actions. | Existing Sage/GAP multiplication and unit; ring arithmetic session and RX05 monoid path, with complete selected operands. |
| `cat.groups@0` | Monoids@0; inverse and group law, `fun.groups.monoid`, `op.groups.inverse`, named cyclic/residue group constructors and actual quotient maps. Algebra/GroupMaps, CyclicQuotients, MonoidOperations. | Native residues and existing GAP group operations via typed leaf adapters; RX03 both files including actual inverse and quotient maps. |
| `cat.additive_magmas@0` | Sets@2; additive operation as a separately selected structure, additive carrier and morphism action. Algebra/Catalogue/Magmas and CatalogueRegistration. | Exact integer/residue addition; complete ring arithmetic session and RX05 additive path. |
| `cat.additive_semigroups@0` | AdditiveMagmas@0; associative addition and its actual forgetful action. | Existing engine addition, not multiplication; RX05 and ring arithmetic session. |
| `cat.additive_monoids@0` | AdditiveSemigroups@0; zero, `op.additive_monoids.add`, `fun.additive_monoids.underlying`, selected additive operation and maps. | Existing Sage exact addition and zero; numbers.cas and RX05 actual additive operations. |
| `cat.additive_groups@0` | AdditiveMonoids@0, Groups@0; inverse, `fun.additive_groups.additive_monoid`, `fun.additive_groups.to_groups` with actual action. | Existing Sage exact additive inverses; numbers.cas negation/difference and RX05 complete additive path. |
| `cat.additive_commutative_monoids@0` | AdditiveMonoids@0; commutativity and `fun.additive_commutative_monoids.additive_monoid`; actual selected addition. | Reuse addition and zero; numbers.cas and finite sums in composed.cas through their selected routes. |
| `cat.semirings@0` | Actual multiplicative monoid and additive commutative monoid with distributivity, `fun.semirings.forget`, `fun.semirings.monoid`, `num.semirings` and declared add/mul/pow operations. Algebra/Semirings. | Native exact arithmetic, not machine-width overflow; numeric and series assertions at the actual selected semiring route. |
| `cat.rings@0` | Actual named integer/residue/rational ring constructors, their numeral maps (`num.rings`), additive group, multiplicative monoid, semiring and additive commutative monoid functors, declared arithmetic and `cmp.rings.carrier`. Algebra/NamedRings, NumberSystems, CatalogueRegistration, MonoidOperationAgreement. | Existing Sage exact integer, residue and rational ring APIs; ring-arithmetic.cas and numbers.cas exact arithmetic; RX05 all selected carrier and comparison maps. In particular `assert 2 · 3 = 6 in ℤ`, `assert 2 · 3 = 1 in ℤ/5`. |
| `cat.commutative_monoids@0` | Monoids@0; commutative structure and `fun.commutative_monoids.monoid`. Algebra/CommutativeMonoids. | Existing exact multiplication and selected commutative structure; finite products and commutative-ring structural paths. |
| `cat.commutative_rings@0` | Rings@0, CommutativeMonoids@0; named commutative rings, `fun.commutative_rings.ring`, multiplicative commutative monoid, coefficient morphisms and action. Algebra/NamedCommutativeRings, NumberSystems. | Exact integer/residue/rational arithmetic, selected coefficient maps; numbers.cas, RX05 and RX06 actual maps. |
| `cat.fields@0` | CommutativeRings@0; `clf.commutative_rings.field`, actual prime-residue proof and division/inversion domains; Fields, PrimeResidueFields and nonidentity F9 presentations. | Exact rational/finite field engines; fractions.cas, RX05 and RX07 complete nonidentity transports (not merely equal cardinalities). |
| `cat.core_groups@0` | Groups@0; actual group isomorphisms, inverse, automorphism object, conjugation and whole map action. Algebra/Automorphisms and AutomorphismArrows. | Existing GAP automorphism algorithms and exact residue maps; all RX03 actual inverse, conjugation and later-use cases. |
| `cat.sets@3` | Sets@2; actual function domains and graph/lambda maps; powers, comprehensions, named infinite extents, finite subset predicates and registered arithmetic/progression/literal maps. Formalized maps and binder entries, including application and extensionality. | Use SymPy native `ImageSet`, `ConditionSet`, `Interval` and symbolic set algebra for the declared symbolic domains, alongside existing Sage map/limit/symbolic implementations; retain the actual maps and lazy exact descriptions; complete finite_sets.cas, functions.cas, ellipses.cas; no eager infinite enumeration. |
| `cat.modules_r@0` | Rings@0, AdditiveGroups@0; `fam.modules`, actual fixed-ring module objects, vector/matrix maps, scalar action, zero, products and map domains. Algebra/LinearAlgebra, Modules/CatalogueRegistration. | Existing Sage/FLINT exact module and matrix routines via typed adapters; linear_algebra.cas, inverses.cas, and RX06 action (not an independently guessed carrier). |
| `cat.modules_total@0` | Modules@0, actual base-ring morphisms, `fun.modules.fibre_inclusion`, `fun.modules.reindex`, `fun.modules.underlying`, projection, cartesian map and its base. | Preserve actual selected base and reindexed maps; complete RX06 and RX10. `assert restrictedMap(3) = 1 in M` uses the actual restricted map. |
| `cat.arrows_modules_r@0` | Modules@0; arrow construction, actual endpoints, commutative squares and the registered kernel construction. | Exact matrix maps/commutative squares; RX08 ordinary kernel and defining map. |
| `cat.subobjects_modules_r@0` | Modules@0, Arrows(Modules) where selected; actual kernel/image subobjects and inclusions, factorization with its defining maps, rank. | Existing exact kernel/image operations, retaining inclusions and mediators; RX08, linear_algebra.cas. |
| `cat.core_subobjects_modules_r@0` | Subobjects(Modules)@0; actual isomorphism and invariant rank map, not equality of ranks as identity. | Reuse exact module isomorphisms and rank; RX08 selected kernel and rank cases. |
| `cat.core_modules_r@0` | Modules@0; actual core maps and `fun.modules.rank`. | Existing exact rank and isomorphism routines; linear_algebra.cas and lattices.cas ranks through the required selected routes. |
| `cat.bil_wform@0` | Modules@0; `fam.bil_wform`, actual pairing/value module, metric dual, discriminant, maps, `colim.bil_w_form.cokernel` and projections/mediators. Modules/Bilinear/Valued and Algebra/Ports. | Existing Sage integral/rational formed-module and lattice routines, including actual maps; lattices.cas cokernels, ranks and cardinalities, both RX-LIFT files where selected. |
| `cat.bilin_module@0` | Modules@0, BilWForm@0 where selected; `fam.bilin_module`, actual carrier/value module, change-value/base-change/forget actions, `lift.bilin_module.restrict` with its four declared output ports and factorization. | Existing formed-module routines and actual dependent maps; both complete RX-LIFT files, all 22 bindings and nonzero factors. |
| `cat.arrows_bilin_module@0` | BilinModule@0; actual formed-module arrow endpoints, pairing compatibility and induced squares. | Reuse actual formed-module maps, not just ambient matrix data; full prescribed RX-LIFT continuations. |
| `cat.integral_lattice@0` | BilWForm@0, Core(Modules)@0; registered integral lattice object, actual form and forgetful structure, root/dual/discriminant constructions and actual comparisons. Lattices/Valued. | Existing Sage/GAP lattice algorithms; lattices.cas and original lattice consumers. |
| `cat.rings@1` | Rings@0; actual polynomial, multivariate polynomial and matrix ring constructors, variable/constant maps, coefficient embeddings and operations at their actual domains. Algebra/Polynomials, MvPolynomials, LinearAlgebra, PolynomialPresentations. | Existing polynomial/matrix engine via typed adapters; polynomials.cas, several_variables.cas, linear_algebra.cas, factorization.cas, composed.cas. |
| `cat.commutative_rings@1` | CommutativeRings@0, Rings@1; actual commutative polynomial constructors, coefficient maps, admitted nonzero/monic domains and the registered factorization interfaces. | Reuse existing Sage/Singular/FLINT routines and exact domains; complete polynomial and factorization assertions, including selected coefficient changes. |
| `cat.algebras@0` | CommutativeRings@1; actual parameterized algebra over a base ring, constants morphism and forgetful action. Algebra/Algebras. | When the required placement is formally settled, no leaf call; for declared computations reuse actual algebra structures. algebras_schemes.cas algebra placements and later computations. |
| `cat.schemes@0` | CommutativeRings@1; Spec functor, actual contravariant map/domain, scheme object and relative construction. Algebra/Schemes. | Formal admission when supplied; real declared affine computations use existing algebraic-geometry engines. algebras_schemes.cas exact Spec placements. |
| `cat.schemes_over_ring@0` | Schemes@0, Algebras@0; `family.schemes_over_ring`, actual base map over Spec of the base ring. | Preserve the selected base map; algebras_schemes.cas relative placements, not equality of ambient varieties. |
| `cat.sets@4` | Sets@3, Rings@1 and actual selected domains for polynomial degree/evaluation/roots/factorization, prime factors, Kähler coordinates, differentiation/primitives and analytic maps/binders; use registered `mor.sets.*` declarations, actual coefficients and dependent hypotheses. Algebra/Polynomials, Differentials, Calculus, RealLimits. | Existing exact/symbolic engines, with no approximation of exact assertions; factorization.cas, differentials.cas, calculus.cas, composed.cas and all remaining numeric/functional assertions. |
| `cat.hausdorff_topological_commutative_monoids@0` | CommutativeMonoids@0; actual topology, summability evidence, registered series/binder/coefficient maps and structural transport. Algebra/Series, SuccessorSeries. | Existing symbolic/formal series machinery; series.cas, RX09 positive successor-series and prescribed rejection before execution. |
| `cat.rings@2` | Rings@1 and the registered power-series ring, actual variable, coefficient/series construction and operation interfaces. Algebra/Series and SuccessorSeries. | Lazy coefficient operations from existing engine; series.cas and RX09, with no construction-time enumeration. |
| `cat.sets@5` | Sets@4 and all previously required typed domains; registered callable/indexed families, full deferred/series/analytic input and output forms, exact/approximate relations and applicable comparison maps. | Existing engines and lazy exact values; all remaining fixed statements in the 32-file corpus, no weakened assertion or hidden unimplemented route. |

For each category, its formal prerequisite includes the precise declarations,
the admitted data types and dependent hypotheses for **every port demanded by
the listed fixed consumers**. The first execution must actually resolve their
selected routes in the current typed catalogue. Historical exported route
lists are not proof of that selection. The table is the planned minimum
baseline, not a claim that this checkout's catalogue or existing providers are
already complete. A missing declaration is completed at lean-categories; a
missing port at the leaf owner. It does not become a new kernel subsystem.

Run the full original corpus, not only the representative statements in this
table. Preserve all original independent extension/replacement controls, the
connected notebook workflows, same-question trials, and performance budgets.
The broader full-B0, parity and later research consumer requirements remain
as specified in spec.md; do not conflate these initial bounded versions with
complete implementations of their mathematical categories.
