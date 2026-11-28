# Category-version integration milestones

The [individual category specifications and research](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs) live at the computational owner. Each specifies its formal prerequisites, supported interface and native implementation decisions. This file owns the kernel's independent integration order and mathematical acceptance, not leaf implementation details.

Develop the one common kernel with real category implementations, following their actual categorical dependencies. Start with Sets@0, Core(Sets)@0 and Cardinals@0 and the released contract. The rows identify independent category versions, not kernel subsystems or a mandatory serial schedule.

## Initial integration

| Category version | Owner specification | Independent mathematical acceptance |
| --- | --- | --- |
| `cat.sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-0) | Joint initial Sets/Core(Sets)/Cardinals acceptance below. |
| `cat.core_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/002-core-sets/spec.md#version-0) | Joint initial Sets/Core(Sets)/Cardinals acceptance below. |
| `cat.cardinals@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/003-cardinals/spec.md#version-0) | Joint initial Sets/Core(Sets)/Cardinals acceptance below. |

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

## Remaining baseline integrations

| Category version | Owner specification | Independent mathematical acceptance |
| --- | --- | --- |
| `cat.sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-1) | all of `sets-v1.cas`: in particular `assert \|X × Y\| = 6`, `assert \|X ⊔ Y\| = 5`, `assert \|𝒫(X)\| = 4`. |
| `cat.cardinals@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/003-cardinals/spec.md#version-1) | `assert \|ℤ\| = ℵ₀` and `assert \|ℕ\| = ℵ₀` in sets.cas, without enumerating an infinite carrier. |
| `cat.cardinalities@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/004-cardinalities/spec.md#version-0) | consume actual cardinal results in the original cardinal/rank/comparison cases whenever that route is selected. |
| `cat.sets@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-2) | sets.cas: `assert \|(ℤ/4)^3\| = 64`, `assert \|(ℤ/5)^0\| = 1`, `assert \|pullback(f, g)\| = 3`, all original session controls. |
| `cat.finite_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/005-finite-sets/spec.md#version-0) | sets.cas finite-set placement and pullback assertions; RX04 finite square bound, extent and actual forgetting. |
| `cat.core_sets@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/002-core-sets/spec.md#version-1) | both RX02 files, whole direct image and composition, not just cardinal samples. |
| `cat.subobjects_sets@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/006-subobjects-sets/spec.md#version-0) | finite_sets.cas and RX02 complete extent cases. |
| `cat.boolean_algebras@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/007-boolean-algebras/spec.md#version-0) | finite_sets.cas union, intersection, difference and symmetric difference. |
| `cat.partial_orders@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/008-partial-orders/spec.md#version-0) | RX01 relation and reversed-order cases. |
| `cat.linear_orders@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/009-linear-orders/spec.md#version-0) | all RX01 assertions, including the two distinct selected presentations. |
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
| `cat.fields@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/023-fields/spec.md#version-0) | fractions.cas, RX05 and RX07 complete nonidentity transports (not merely equal cardinalities). |
| `cat.core_groups@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/024-core-groups/spec.md#version-0) | all RX03 actual inverse, conjugation and later-use cases. |
| `cat.sets@3` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-3) | Complete finite_sets.cas, functions.cas, ellipses.cas; no eager infinite enumeration. |
| `cat.modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/025-modules-r/spec.md#version-0) | linear_algebra.cas, inverses.cas, and RX06 action (not an independently guessed carrier). |
| `cat.modules_total@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/026-modules-total/spec.md#version-0) | complete RX06 and RX10. `assert restrictedMap(3) = 1 in M` uses the actual restricted map. |
| `cat.arrows_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/027-arrows-modules-r/spec.md#version-0) | RX08 ordinary kernel and defining map. |
| `cat.subobjects_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/028-subobjects-modules-r/spec.md#version-0) | RX08, linear_algebra.cas. |
| `cat.core_subobjects_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/029-core-subobjects-modules-r/spec.md#version-0) | RX08 selected kernel and rank cases. |
| `cat.core_modules_r@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/030-core-modules-r/spec.md#version-0) | linear_algebra.cas and lattices.cas ranks through the required selected routes. |
| `cat.bil_wform@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/031-bil-wform/spec.md#version-0) | lattices.cas cokernels, ranks and cardinalities, both RX-LIFT files where selected. |
| `cat.bilin_module@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/032-bilin-module/spec.md#version-0) | both complete RX-LIFT files, all 22 bindings and nonzero factors. |
| `cat.arrows_bilin_module@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/033-arrows-bilin-module/spec.md#version-0) | full prescribed RX-LIFT continuations. |
| `cat.integral_lattice@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/034-integral-lattice/spec.md#version-0) | lattices.cas and original lattice consumers. |
| `cat.rings@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/spec.md#version-1) | polynomials.cas, several_variables.cas, linear_algebra.cas, factorization.cas, composed.cas. |
| `cat.commutative_rings@1` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/022-commutative-rings/spec.md#version-1) | complete polynomial and factorization assertions, including selected coefficient changes. |
| `cat.algebras@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/035-algebras/spec.md#version-0) | algebras_schemes.cas algebra placements and later computations. |
| `cat.schemes@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/036-schemes/spec.md#version-0) | algebras_schemes.cas exact Spec placements. |
| `cat.schemes_over_ring@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/037-schemes-over-ring/spec.md#version-0) | algebras_schemes.cas relative placements, not equality of ambient varieties. |
| `cat.sets@4` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-4) | factorization.cas, differentials.cas, calculus.cas, composed.cas and all remaining numeric/functional assertions. |
| `cat.hausdorff_topological_commutative_monoids@0` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/038-hausdorff-topological-commutative-monoids/spec.md#version-0) | series.cas, RX09 positive successor-series and prescribed rejection before execution. |
| `cat.rings@2` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/020-rings/spec.md#version-2) | series.cas and RX09, with no construction-time enumeration. |
| `cat.sets@5` | [specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/spec.md#version-5) | all remaining fixed statements in the 32-file corpus, no weakened assertion or hidden unimplemented route. |

The existing registrations for [Arrows(Groups)](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/039-arrows-groups/spec.md) and [Subobjects(Groups)](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/040-subobjects-groups/spec.md) also have their own leaf specifications; exercise their actual interfaces wherever required by the existing group/subgroup acceptance.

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
