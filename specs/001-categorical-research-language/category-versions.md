# Category-version integration milestones

The [individual category specifications and research](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs) live at the computational owner. Each specifies its formal prerequisites, supported interface and native implementation decisions. This file owns the independent integration order and mathematical acceptance.

Use the [scaffolding decision](research.md#mathematical-scaffolding): recover the spike by broad, thin, composable category interfaces, beginning with finite mathematics. The groups below are useful mathematical frontiers, not globally sequential phases. Within and across groups, start each closed workload once its actual selected input, output and map interfaces are available. A later version in one category may proceed before an unrelated earlier version in another. Mutually dependent selected interfaces are developed together; their joint acceptance must pass. No obligation is transferred to a different category because its parameters involve that category. A purely formally discharged interface requires no fabricated leaf registration.

## A. Finite mathematical interface

Start with finite labeled extents, actual maps and their graphs, composition, chosen inclusions, membership, equality and cardinality. Co-develop the closed finite part of Sets and its subobject/predicate routes with the first common contract. Extend it to products, coproducts, power objects and finite algebra of subsets, keeping the defining maps.

| Category version | Owner specification | Independent mathematical acceptance |
| --- | --- | --- |
| `cat.sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-0) | Joint initial Sets/Core(Sets)/Cardinals acceptance below. |
| `cat.arrows_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/041-arrows-sets/spec.md#version-0) | Finite selected map objects and squares, where demanded by the finite-map and subobject interface. |
| `cat.subobjects_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/006-subobjects-sets/spec.md#version-0) | Initial finite membership and extensional equality in sets-v0.cas; original named extent/image cases remain due at version 1. |
| `cat.core_subobjects_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/042-core-subobjects-sets/spec.md#version-0) | Selected subobject membership/equality routes; actual inclusion and inverse comparison data. |
| `cat.subsets.point_predicates@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/043-subsets-point-predicates/spec.md#version-0) | Finite point membership and nonmembership in sets-v0.cas. |
| `cat.subsets.subset_predicates@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/044-subsets-subset-predicates/spec.md#version-0) | Finite extensional equality in sets-v0.cas; actual fixed ambient and inclusions. |
| `cat.core_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/002-core-sets/spec.md#version-0) | Joint initial Sets/Core(Sets)/Cardinals acceptance below. |
| `cat.cardinals@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/003-cardinals/spec.md#version-0) | Joint initial Sets/Core(Sets)/Cardinals acceptance below. |
| `cat.sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-1) | all of `sets-v1.cas`: in particular `assert \|X × Y\| = 6`, `assert \|X ⊔ Y\| = 5`, `assert \|𝒫(X)\| = 4`. |
| `cat.finite_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/005-finite-sets/spec.md#version-0) | Initial actual finite classification, forgetting and selected finite products/coproducts with maps. |
| `cat.boolean_algebras@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/007-boolean-algebras/spec.md#version-0) | finite_sets.cas union, intersection, difference and symmetric difference. |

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

Also execute [sets-maps-v0.cas](../../tests/category-versions/sets-maps-v0.cas), with the actual selected finite maps, including application, identity and composition, and the unchanged sets-v1.cas. The membership and equality obligations must use their declared subobject/predicate paths; counts alone are not a finite-sets implementation.

## B. Broad elementary algebra and named carriers

As soon as the selected carrier and scalar interfaces exist, build the additive and multiplicative branches, exact rings and fields, and the ordinary module graph. In parallel extend Sets to named finite/countable domains, selected enumerations, orders and subobject maps. Reuse native operations across category implementations. Do not complete every possible set comprehension before implementing integer arithmetic or modules.

| Category version | Owner specification | Independent mathematical acceptance |
| --- | --- | --- |
| `cat.sets@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-2) | sets.cas: `assert \|(ℤ/4)^3\| = 64`, `assert \|(ℤ/5)^0\| = 1`, `assert \|pullback(f, g)\| = 3`, all original session controls. |
| `cat.cardinals@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/003-cardinals/spec.md#version-1) | `assert \|ℤ\| = ℵ₀` and `assert \|ℕ\| = ℵ₀` in sets.cas, without enumerating an infinite carrier. |
| `cat.cardinalities@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/004-cardinalities/spec.md#version-0) | consume actual cardinal results in the original cardinal/rank/comparison cases whenever that route is selected. |
| `cat.countable_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/045-countable-sets/spec.md#version-0) | Named countable carriers and declared countability; sets.cas and spike named-domain cardinality. |
| `cat.enumerated_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/046-enumerated-sets/spec.md#version-0) | Recover spike N25 and selected finite enumeration; actual ranked/index maps and realized positions. No implicit indexing of merely countable sets. |
| `cat.partial_orders@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/008-partial-orders/spec.md#version-0) | RX01 relation and reversed-order cases. |
| `cat.linear_orders@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/009-linear-orders/spec.md#version-0) | all RX01 assertions, including the two distinct selected presentations. |
| `cat.finite_sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/005-finite-sets/spec.md#version-1) | Original sets.cas finite-set placement and pullback; RX04 finite square bound, extent and actual forgetting. |
| `cat.core_sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/002-core-sets/spec.md#version-1) | both RX02 files, whole direct image and composition, not just cardinal samples. |
| `cat.subobjects_sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/006-subobjects-sets/spec.md#version-1) | Original finite_sets.cas and RX02 complete extent and image cases, on actual named and admitted symbolic carriers. |
| `cat.magmas@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/010-magmas/spec.md#version-0) | RX05 complete multiplicative and additive carrier paths and map actions. |
| `cat.semigroups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/011-semigroups/spec.md#version-0) | RX05 semigroup-to-magma paths and maps. |
| `cat.monoids@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/012-monoids/spec.md#version-0) | ring arithmetic session and RX05 monoid path, with complete selected operands. |
| `cat.groups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/013-groups/spec.md#version-0) | RX03 both files including actual inverse and quotient maps. |
| `cat.additive_magmas@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/014-additive-magmas/spec.md#version-0) | complete ring arithmetic session and RX05 additive path. |
| `cat.additive_semigroups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/015-additive-semigroups/spec.md#version-0) | RX05 and ring arithmetic session. |
| `cat.additive_monoids@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/016-additive-monoids/spec.md#version-0) | numbers.cas and RX05 actual additive operations. |
| `cat.additive_groups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/017-additive-groups/spec.md#version-0) | numbers.cas negation/difference and RX05 complete additive path. |
| `cat.additive_commutative_monoids@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/018-additive-commutative-monoids/spec.md#version-0) | numbers.cas and finite sums in composed.cas through their selected routes. |
| `cat.semirings@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/019-semirings/spec.md#version-0) | numeric and series assertions at the actual selected semiring route. |
| `cat.rings@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/spec.md#version-0) | ring-arithmetic.cas and numbers.cas exact arithmetic; RX05 all selected carrier and comparison maps. In particular `assert 2 · 3 = 6 in ℤ`, `assert 2 · 3 = 1 in ℤ/5`. |
| `cat.commutative_monoids@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/021-commutative-monoids/spec.md#version-0) | finite products and commutative-ring structural paths. |
| `cat.commutative_rings@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/022-commutative-rings/spec.md#version-0) | numbers.cas, RX05 and RX06 actual maps. |
| `cat.fields@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/023-fields/spec.md#version-0) | Rational and prime-residue field computations, exact fractions and the field-to-ring part of full RX05. |
| `cat.modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/025-modules-r/spec.md#version-0) | linear_algebra.cas, inverses.cas, and RX06 action (not an independently guessed carrier). |
| `cat.modules_total@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/026-modules-total/spec.md#version-0) | complete RX06 and RX10. `assert restrictedMap(3) = 1 in M` uses the actual restricted map. |
| `cat.module_points@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/049-module-points/spec.md#version-0) | Actual module, point and projection where demanded by selected module applications, not a new scalar-operation owner. |
| `cat.core_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/030-core-modules-r/spec.md#version-0) | linear_algebra.cas and lattices.cas ranks through the required selected routes. |
| `cat.ideals_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/047-ideals-r/spec.md#version-0) | Recover spike R01: the actual restricted integer module has annihilator the principal ideal (4); use an admitted ideal constructor and equality at its actual base. |
| `cat.arrows_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/027-arrows-modules-r/spec.md#version-0) | RX08 ordinary kernel and defining map. |
| `cat.subobjects_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/028-subobjects-modules-r/spec.md#version-0) | RX08, linear_algebra.cas. |
| `cat.core_subobjects_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/029-core-subobjects-modules-r/spec.md#version-0) | RX08 selected kernel and rank cases. |
| `cat.quotients_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/048-quotients-modules-r/spec.md#version-0) | Actual ordinary module quotient, projection and induced maps used by the selected kernel/image/coimage/cokernel interfaces. |
| `cat.core_groups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/024-core-groups/spec.md#version-0) | all RX03 actual inverse, conjugation and later-use cases. |
| `cat.arrows_groups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/039-arrows-groups/spec.md#version-0) | Actual group arrow kernel and defining map; preserve original group/subgroup acceptance. |
| `cat.subobjects_groups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/040-subobjects-groups/spec.md#version-0) | Actual subgroup and inclusion on the selected group-kernel routes. |

**Early algebra integration.** The first scalar domain is integers, rationals and finite residue parents. The multiplicative branch provides selected binary operations, semigroup and monoid actions, inverses and the necessary commutative restrictions; the additive branch provides the corresponding additive structures. Co-develop the two branches at these concrete parents with semirings, rings and commutative rings. The field refinement uses the actual prime-residue evidence, not an assumed field structure on every residue ring. Implement the actual coefficient maps as soon as the base parents exist.

The early module workload needs only the selected scalar interfaces, regular/free modules and the actual reindexing along a residue quotient. Work on rank, annihilator, ordinary kernels and images with their targets (Cardinals, Ideals, Subobjects and Quotients). Extend the rational matrix and integer/rational polynomial interfaces in C concurrently; they do not depend on the later symbolic, F9 or formed-module cases.

Execute ring-arithmetic.cas and the full carrier-diamond RX05. The actual prime field, both selected ring carrier paths, their agreement cell and the coefficient map must survive composition. Execute RX06/RX10 with the actual restricted module and base morphism. For the early spike recovery also execute the independently admitted principal-ideal equality for the integer residue module, and the ordinary rational matrix inverse/determinant and map-kernel cases. These require their declared output categories, not general symbolic Sets or bilinear-form machinery.

## C. Algebraic and symbolic spike recovery

Extend the selected parents to polynomials and matrices over actual coefficient rings. Wire their elementary exact operations early, together with ordinary module maps, kernels, images and spans; do not wait for all symbolic/analytic cases in Sets@3/4. Continue through the admitted algebraic real/complex values, nonidentity coefficient maps, symbolic sets and functions, differential and primitive data, exact calculus and formal series. The fixed source workloads and the archived spike inventory determine the required supported domains and additional acceptance.

| Category version | Owner specification | Independent mathematical acceptance |
| --- | --- | --- |
| `cat.rings@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/spec.md#version-1) | polynomials.cas, several_variables.cas, linear_algebra.cas, factorization.cas, composed.cas. |
| `cat.commutative_rings@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/022-commutative-rings/spec.md#version-1) | complete polynomial and factorization assertions, including selected coefficient changes. |
| `cat.sets@3` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-3) | Exact elementary algebraic maps and the actual polynomial/matrix, ordinary module and arithmetic workloads in numbers.cas, linear_algebra.cas, inverses.cas, polynomials.cas and factorization.cas, including missing spike cases in the supported domains. |
| `cat.algebras@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/035-algebras/spec.md#version-0) | algebras_schemes.cas algebra placements and later computations. |
| `cat.schemes@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/036-schemes/spec.md#version-0) | algebras_schemes.cas exact Spec placements. |
| `cat.schemes_over_ring@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/037-schemes-over-ring/spec.md#version-0) | algebras_schemes.cas relative placements, not equality of ambient varieties. |
| `cat.fields@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/023-fields/spec.md#version-1) | Full RX07 nonidentity F9 presentations, comparison maps and their inverse compositions. |
| `cat.sets@4` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-4) | Complete finite_sets.cas, functions.cas and ellipses.cas; factorization.cas, differentials.cas, calculus.cas, composed.cas and all remaining numeric/functional assertions in the admitted exact/symbolic domains. No eager infinite enumeration. |
| `cat.hausdorff_topological_commutative_monoids@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/038-hausdorff-topological-commutative-monoids/spec.md#version-0) | series.cas, RX09 positive successor-series and prescribed rejection before execution. |
| `cat.rings@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/spec.md#version-2) | series.cas and RX09, with no construction-time enumeration. |
| `cat.sets@5` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-5) | all remaining fixed statements in the 32-file corpus, no weakened assertion or hidden unimplemented route. |

## D. Formed and lattice mathematics

After the particular ordinary module, map and subobject interfaces needed by each question exist, extend the corresponding category implementations to actual scalar/value modules, pairings, restrictions, lattice invariants and defining maps. Ordinary linear algebra is not blocked on this work. RX08 is a joint ordinary/formed-module workload; complete both full RX-LIFT chains with their selected maps and compositions.

| Category version | Owner specification | Independent mathematical acceptance |
| --- | --- | --- |
| `cat.bil_wform@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/031-bil-wform/spec.md#version-0) | lattices.cas cokernels, ranks and cardinalities, both RX-LIFT files where selected. |
| `cat.bilin_module@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/032-bilin-module/spec.md#version-0) | both complete RX-LIFT files, all 22 bindings and nonzero factors. |
| `cat.arrows_bilin_module@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/033-arrows-bilin-module/spec.md#version-0) | full prescribed RX-LIFT continuations. |
| `cat.subobjects_bilin_module@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/050-subobjects-bilin-module/spec.md#version-0) | Actual restricted formed-module subobjects and inclusions in RX08 and the full RX-LIFT continuations. |
| `cat.integral_lattice@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/034-integral-lattice/spec.md#version-0) | lattices.cas and original lattice consumers. |

## Recovery and completion target

The [archived spike inventory](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md) and [original specification](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb11/SPEC.md) are independent acceptance inputs. Recover all mathematically valid computations and required language features, not just the assertions already in the 32 fixed files. Admit any missing literal cases before implementing their selected ports. Correct mathematically false or ambiguous historical expectations against the actual declarations; e.g. root support versus multiplicity and a chosen enumeration versus bare countability. Keep the original extended workloads, full B0, later parity and consumer requirements.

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
