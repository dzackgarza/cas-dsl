# Closing tasks of version 2

Each section closes one version of a mathematical category. The category version is delivered when the integration task of its milestone has run and every statement that the section names prints `pass`, or prints `gap` because the release manifest declares its region as not yet covered. The sections state the mathematics in words; the files state it in the surface language. The mathematical sentence is binding.

The generated tasks of a category contain a statement for every catalogue item. The statements here are the ones that several items answer together, with their maps, their factors and the counterexamples that distinguish similar notions. The requirement ids are those of [spec.md](../../001-categorical-research-language/spec.md). The rules for test files are in [tests.md](../../001-categorical-research-language/architecture/tests.md), the terms in [kernel-conventions.md](../../001-categorical-research-language/kernel-conventions.md).

The entry of a task in [tasks.md](../tasks.md) names its milestone and the milestones of the formalization and of the leaves whose results it uses.

## T004: Seal the statements that close Sets, version 0
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T266, lean-categories 015 T20026, lean-categories 015 T29001, lean-categories 015 T29004, lean-categories 015 T20032, lean-categories 015 T20031, T29065
Paths: tests/fixed/001-sets/**, tests/checked/Sets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 001.strings, 001.finite-set, 001.map, 001.evaluate, 001.identity, 001.compose, 001.equal-elements, 001.equal-maps, 001.inverse, 006.contains, 006.equal-subobjects, 006.empty, 005.cardinality
Category: 001-sets
Proves: finite extents, membership, graphs, identities and both inverse compositions

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/sets-v0.cas`
- `tests/category-versions/sets-maps-v0.cas`: `sets_maps_v0.application`, `sets_maps_v0.reverse_application`, `sets_maps_v0.left_inverse`, `sets_maps_v0.right_inverse`

1. `sets-v0`: |{"a","b"}| = 2; |{"a","a","b"}| = 2, because repetition does not change a set; the empty subset of the set of symbols has 0 elements; "a" ∈ {"a","b"}; "c" ∉ {"a","b"}; {"a","b"} = {"b","a"}.
2. `sets-maps-v0`, with A = {"a","b"}, B = {"c","d"}, f : A → B, a ↦ c, b ↦ d, and g : B → A, c ↦ a, d ↦ b: f(a) = c in B, g(d) = b in A, g ∘ f = id_A and f ∘ g = id_B.
3. New: a map is its graph together with its domain and its codomain, and both inverse equations are needed. With h : A → A constant with value "a", h ∘ h = h but h ≠ id_A. With i : {"a"} → A the inclusion and r : A → {"a"} the only map, r ∘ i is the identity and i ∘ r is not.

File `tests/fixed/001-sets/acceptance-v0.cas`:

```cas
let A := {"a", "b"}
let P := {"a"}
let h := {"a" ↦ "a", "b" ↦ "a"} : A → A
let i := {"a" ↦ "a"} : P → A
let r := {"a" ↦ "a", "b" ↦ "a"} : A → P
test sets_v0.idempotent "Both points go to a, and a goes to a":
  assert h ∘ h = h
  assert h ≠ id(A)
test sets_v0.one_sided "r after i fixes the only point; i after r sends b to a":
  assert r ∘ i = id(P)
  assert i ∘ r = h
  assert i ∘ r ≠ id(A)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/001-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Sets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Sets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/001-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/001-sets/acceptance-v0.cas` prints `pass tests/fixed/001-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T057: Seal the statements that close arrows of sets, version 0
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T266, lean-categories 015 T20045, lean-categories 015 T20014, lean-categories 015 T20015, lean-categories 015 T20016, T28008
Paths: tests/fixed/041-arrows-sets/**, tests/checked/ArrowsSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 041.arrow, 041.square, 041.domain, 041.codomain, 041.arrow-map, 041.whole-comparison, 041.isomorphism, 041.hom-set, 001.compose, 001.equal-maps
Category: 041-arrows-sets
Proves: maps as objects, commuting squares as morphisms, both projections

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-structured-maps-v0.cas`: `finite_structures.arrow.left`, `finite_structures.arrow.right`, `finite_structures.arrow.square`

An object is a map f : X → Y of sets. A morphism f → f' is a pair (u, v) with v ∘ f = f' ∘ u. The two projections send (u, v) to u and to v.

1. `finite-structured-maps-v0`, with X = {0,1,2}, Y = {0,1}, P = {0}, f = (0↦0, 1↦1, 2↦1) : X → Y and g the only map Y → P. The square A = (f, g) : f → g and the square B = (g, id_P) : g → id_P compose to C = B ∘ A : f → id_P with left component g ∘ f, right component g, and g ∘ f = id_P ∘ (g ∘ f).
2. New: with s = (0↦1, 1↦0) : Y → Y the pair (id_X, s) is not a square f → f, because s(f(0)) = 1 and f(0) = 0; it is a square f → s ∘ f, and it is an isomorphism of arrows with inverse (id_X, s). Its composite with its inverse is the identity square of f.
3. The complete action of the reversal of Fin(5) on two-element subsets is an endomorphism of one selected object; it is closed by T012, which names the maps.

File `tests/fixed/041-arrows-sets/acceptance-v0.cas`:

```cas
let X := Fin(3) in Sets
let Y := Fin(2) in Sets
let f := {0 ↦ 0, 1 ↦ 1, 2 ↦ 1} : X → Y
let s := {0 ↦ 1, 1 ↦ 0} : Y → Y
let k := {0 ↦ 0, 1 ↦ 2, 2 ↦ 1} : X → X
let T := ArrowMap(f, s ∘ f, id(X), s)
let U := ArrowMap(s ∘ f, f, id(X), s)
let K := ArrowMap(f, f, k, id(Y))
test arrows_sets_v0.isomorphism "s is an involution, so the two squares are mutually inverse":
  assert (U ∘ T).left() = id(X)
  assert (U ∘ T).right() = id(Y)
  assert (T ∘ U).right() = id(Y)
  assert T.right() ∘ f = (s ∘ f) ∘ T.left()
test arrows_sets_v0.faithful "k exchanges two points of one fibre, so the squares K and id have equal right component and different left component":
  assert K.right() = id(Y)
  assert K.left() ≠ id(X)
  assert (K ∘ K).left() = id(X)
```

File `tests/fixed/041-arrows-sets/refused/acceptance-v0-square.cas`, refused as invalid: The pair (id, s) is not a morphism f → f, because s(f(0)) = 1 ≠ 0 = f(0).

```cas
let X := Fin(3) in Sets
let Y := Fin(2) in Sets
let f := {0 ↦ 0, 1 ↦ 1, 2 ↦ 1} : X → Y
let s := {0 ↦ 1, 1 ↦ 0} : Y → Y
let T := ArrowMap(f, f, id(X), s)
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/041-arrows-sets/acceptance-v0.cas	pass	default	-
tests/fixed/041-arrows-sets/refused/acceptance-v0-square.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ArrowsSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ArrowsSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/041-arrows-sets/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/041-arrows-sets/acceptance-v0.cas` prints `pass tests/fixed/041-arrows-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T007: Seal the finite limits and colimits that close Sets, version 1
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T174, T175, T004, T057, T013, T266, lean-categories 015 T20099, lean-categories 015 T20003, lean-categories 015 T20013, lean-categories 015 T20006, lean-categories 015 T20005, lean-categories 015 T29001, lean-categories 015 T20033, lean-categories 015 T20034, lean-categories 015 T20019, lean-categories 015 T20018, T20110
Paths: tests/fixed/001-sets/**, tests/checked/Sets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 001.product, 001.coproduct, 001.equalizer, 001.coequalizer, 001.pullback, 001.powerset, 001.curry, 001.terminal, 001.initial, 001.limit-map, 006.join, 006.meet, 006.difference, 003.product, 003.sum
Category: 001-sets
Proves: finite limits and colimits with their maps and unique factors

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/sets-v1.cas`
- `tests/category-versions/sets-defining-maps-v1.cas`
- `tests/category-versions/finite-diagrams-v1.cas`
- `tests/acceptance/sets.cas`: `sets.card.fin2_times_z3`, `sets.finite.fin2_times_z3`, `sets.card.square`, `sets.card.fin2_sqcup_fin3`, `sets.finite.fin2_sqcup_fin3`, `sets.eq.rev_rev`, `sets.limit.pullback.card`, `sets.apply.rev`, `sets.apply.rev_rev`

1. `sets-v1`, X = {a,b}, Y = {b,c,d}: |X × Y| = 6, |X ⊔ Y| = 5, |𝒫(X)| = 4, |X ∪ Y| = 4, |X ∩ Y| = 1, |X ∖ Y| = 1.
2. `sets-defining-maps-v1`, k = (a↦b, b↦c) : X → Y, r = (b↦b, c↦a, d↦a) : Y → X. The mediator m of (id_X, k) into X × Y satisfies pr₀ ∘ m = id_X and pr₁ ∘ m = k; the mediator of the two projections is the identity. In X × X the two projections differ; the swap s, the mediator of (pr₁, pr₀), satisfies pr₀ ∘ s = pr₁ and s ∘ s = id. In X ⊔ Y (5 elements) the map u induced by (id_X, r) satisfies u ∘ in₀ = id_X and u ∘ in₁ = r, the map induced by the injections is the identity, and in₀(b) ≠ in₁(b).
3. `finite-diagrams-v1`, f = (0↦a, 1↦b), g = (0↦b, 1↦b) : {0,1} → {a,b,c}. The equalizer E = {1} has 1 element, its inclusion j satisfies f ∘ j = g ∘ j, the map h : {p} → {0,1}, p ↦ 1, factors as j ∘ u = h, and j itself factors through the identity. The coequalizer q has the 2 classes {a,b} and {c}: q ∘ f = q ∘ g, q(a) = q(b), q(a) ≠ q(c); k = (a↦left, b↦left, c↦right) descends to v with v ∘ q = k; q factors through the identity.
4. Pullback of f = (0↦0, 1↦1, 2↦1) : Fin(3) → Fin(2) and g = (0↦1, 1↦0) on Fin(2): the pairs (0,1), (1,0), (2,0), so 3 elements.
5. `acceptance/sets`: |Fin(2) × ℤ/3| = 6 and it is finite; its square has 36 elements; |Fin(2) ⊔ Fin(3)| = 5 and it is finite; the reversal i ↦ 2 − i of Fin(3) is an involution with 0 ↦ 2, and the reversal i ↦ 3 − i of Fin(4) applied twice fixes 1.
6. New: a product with an empty factor is empty, and the empty product and the empty coproduct are the one-point set and the empty set. Currying: maps X × Y → Z correspond to maps X → Zʸ, both 2⁶ = 64 for |X| = 2, |Y| = 3, |Z| = 2.

File `tests/fixed/001-sets/acceptance-v1.cas`:

```cas
let X := {"a", "b"}
let Y := {"b", "c", "d"}
let Z := Fin(2) in Sets
let E := Fin(0) in Sets
let T := Product() in Sets
let I := Coproduct() in Sets
test sets_v1.empty_factor "No pair has a second component in the empty set":
  assert |X × E| = 0
  assert |X ⊔ E| = 2
test sets_v1.nullary "The unique maps to the terminal and from the initial set":
  assert |T.obj()| = 1
  assert |I.obj()| = 0
  assert T.factor(T.obj()) = id(T.obj())
  assert I.factor(I.obj()) = id(I.obj())
test sets_v1.curry "2^(2*3) = (2^3)^2 = 64":
  assert |Hom(X × Y, Z)| = 64
  assert |Hom(X, Hom(Y, Z))| = 64
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/001-sets/acceptance-v1.cas	pass	default	-
tests/acceptance/sets.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Sets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Sets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/001-sets/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/001-sets/acceptance-v1.cas` prints `pass tests/fixed/001-sets/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T010: Seal the products with named infinite sets that close Sets, version 2
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T007, T008, lean-categories 015 T20099, lean-categories 015 T20001, lean-categories 015 T29006, lean-categories 015 T20019, lean-categories 015 T20023, lean-categories 015 T20073, T20110
Paths: tests/fixed/001-sets/**, tests/checked/Sets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 001.number-sets, 001.naturals, 001.residue-set, 001.product, 001.map, 001.compose, 001.terminal, 003.power, 003.product, 005.is-finite, 045.cardinality
Category: 001-sets
Proves: named infinite sets as factors, without listing them

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/mixed-products-v2.cas`: `mixed_products.countable`, `mixed_products.first_leg`, `mixed_products.second_leg`, `mixed_products.empty_factor`, `mixed_products.rational_zero_power`
- `tests/acceptance/sets.cas`: `sets.card.z4_cubed`, `sets.card.z7`, `sets.card.z5_empty_power`, `sets.finite.integers`

1. |(ℤ/4)³| = 64, |(ℤ/7)¹| = 7, |(ℤ/5)⁰| = 1; ℤ is not finite.
2. `mixed-products-v2`, X = Fin(2): |X × ℤ| = ℵ₀; for h = (0↦−3, 1↦7) : X → ℤ the pair (id, h) into X × ℤ has first projection id and second projection h; |∅ × ℤ| = 0; |ℚ⁰| = 1.
3. New: the coproduct Fin(2) ⊔ ℤ has ℵ₀ elements, its injections are injective with disjoint images, and the map ℤ → ℤ/6, n ↦ n mod 6, takes the values 5 at −1 and 0 at 12. A map out of an infinite set is given by a formula, and equality with another formula is decided from the formulas or reported as undecided.

File `tests/fixed/001-sets/acceptance-v2.cas`:

```cas
let X := Fin(2) in Sets
let C := Coproduct(X, ℤ in Sets)
let r := n ↦ n in Hom(ℤ, ℤ/6)
let h := {0 ↦ 5, 1 ↦ 5} : X → ℤ
let k := {0 ↦ 0, 1 ↦ -1} : X → ℤ
let u := C.factor(k, n ↦ n + 1 in Hom(ℤ, ℤ))
test sets_v2.coproduct "Two more points do not change a countably infinite set":
  assert |C.obj()| = ℵ₀
  assert u ∘ C.leg(0) = k
  assert u(C.leg(1)(-4)) = -3 in ℤ
test sets_v2.residue "-1 = 5 and 12 = 0 modulo 6":
  assert r(-1) = 5 in ℤ/6
  assert r(12) = 0 in ℤ/6
  assert (r ∘ k)(1) = (r ∘ h)(1)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/001-sets/acceptance-v2.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Sets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Sets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/001-sets/.*acceptance-v2' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/001-sets/acceptance-v2.cas` prints `pass tests/fixed/001-sets/acceptance-v2.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T032: Seal the statements that close sets, version 3: exact arithmetic
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T030, T014, T043, lean-categories 015 T20099, lean-categories 015 T20240, lean-categories 015 T20242, lean-categories 015 T20280, lean-categories 015 T20218, lean-categories 015 T20247, lean-categories 015 T20419, lean-categories 015 T20353, lean-categories 015 T20426, lean-categories 015 T20314, lean-categories 015 T29038, lean-categories 015 T20342, lean-categories 015 T20319, lean-categories 015 T20318, T28077
Paths: tests/fixed/001-sets/**, tests/checked/Sets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 001.map, 001.compose, 020.numeral, 022.evaluation, 022.divides, 021.factorization, 021.gcd-lcm, integer-ring.integers, integer-ring.is-prime, polynomial-rings.degree, polynomial-rings.roots-with-multiplicity, polynomial-rings.gcd-over-field, matrices-r.composition, matrices-r.determinant, matrices-r.rank, matrices-r.trace, matrices-r.characteristic-polynomial, matrices-r.kernel, matrices-r.inverse, matrices-r.solve
Category: 001-sets
Proves: exact values of arithmetic, polynomial and matrix operations as maps of sets

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/numbers.cas`: `numbers.integers.sum`, `numbers.zmod5.sum`, `numbers.zmod5.product`, `numbers.zmod5.negation`, `numbers.zmod5.difference`, `numbers.zmod7.distributive`, `numbers.zmod7.value`, `numbers.rationals.sum`, `numbers.membership.zmod`, `numbers.membership.negative`, `numbers.gcd`
- `tests/acceptance/polynomials.cas`: `polynomials.variable`, `polynomials.member`, `polynomials.degree`, `polynomials.root`, `polynomials.factors`, `polynomials.degree_over_rationals`, `polynomials.no_rational_roots`
- `tests/acceptance/linear_algebra.cas`
- `tests/acceptance/inverses.cas`
- `tests/spike/arithmetic.cas`
- `tests/spike/finite-sets.cas`
- `tests/spike/linear-algebra.cas`
- `tests/spike/polynomials.cas`: `spike.P13.support`, `spike.P13.total_multiplicity`, `spike.P13.original_cardinality`, `spike.P13.original_equality`, `spike.P13.original_membership`, `spike.P13.occurrence_fold`, `spike.P13.multiplicity`, `spike.P13.multiset_support`, `spike.P17.unit`, `spike.P17.product`, `spike.P17.one`, `spike.P17.negative_unit`, `spike.P17.negative_product`, `spike.P17.one_factors`, `spike.P17.negative_content`
- `tests/spike/ceiling-recovery.cas`: `ceiling.X10.reducible`, `ceiling.X10.original_prime_method`, `ceiling.X11.polynomial_gcd`
- `tests/category-versions/ideal-generators-v0.cas`: `rank_v0.same_invariant`, `rank_v0.cardinal`, `rank_v0.finite_observation`, `rank_v0.span`
- `tests/spike/negative/singular-inverse.cas`, refused as invalid

The operations of rings, polynomials and matrices give maps of sets. This record fixes their values. It draws on categories that are delivered later in this version, so it runs after them.

1. Numbers. The sums, products, negatives and differences of T027; 3 ∈ ℤ/5; −3 ∈ ℤ; gcd(84, 30) = 6; gcd(0, −7) = 7; 2¹⁰ = 1024; 10³ = 1000; 360 = 3 in ℤ/7, because 360 = 7 · 51 + 3.
2. Factorization keeps the unit and the multiplicities. −12 = (−1) · 2² · 3; 360 = 2³ · 3² · 5 with multiplicity 0 at 7. 7 and 2¹²⁷ − 1 are prime natural numbers, 8 is not. As elements of the ring ℤ: −7 and 7 are prime; 0, 1 and 8 are not.
3. Finite folds. Over {1,2,3}: sum 6, product 6, sum of squares 14, product of doubles 48. Over ∅: sum 0, product 1. 1/2 + 1/3 = 5/6. {1,2,2,3} = {1,2,3} has 3 elements; {1,3,…,9} = {1,3,5,7,9}; {1,2,…,9999} has 9999 elements; |𝒫({1,2,3})| = 8; |𝒫(ℤ/10)| = 1024. {1,2,3} ⊄ {3,4,5}, and the union of the two is not a subset of the first.
4. Polynomials. p = x³ − 2x + 1 has degree 3, p(1) = 0 and p = (x − 1)(x² + x − 1), whose quadratic factor has the nonsquare discriminant 5. x² − 2 has no rational root. (x − 1)² has one root with multiplicity 2: the root multiset has 2 members, its support has 1, and the sum over the multiset is 2. 2x² − 2 = 2(x − 1)(x + 1) has unit 2 over ℚ. −2x − 2 = (−1) · 2 · (x + 1) over ℤ: 2 is an irreducible element of ℤ[x], not a unit. The constant 1 has no factor.
5. Divisibility readings. 2x² − 2 is reducible in ℚ[x] and p is not prime in ℤ[x]. The gcd in ℤ[x], normalized to a positive leading coefficient, satisfies gcd(x² + 1, x² + 1) = x² + 1.
6. Matrices, M = [1,2;3,4] over ℚ: M(1,2) = (5,11), M(1,0) = (1,3); det M = −2; rank 2; kernel 0; trace 5; characteristic polynomial x² − 5x − 2; M⁻¹ = [−2, 1; 3/2, −1/2] with determinant −1/2; M⁻¹(5,11) = (1,2). A transposition matrix has determinant −1. [0,−2;1,3] has characteristic polynomial x² − 3x + 2. [1,2;2,4] is not invertible and has rank 1. The trace of M over ℤ/5 is 0.
7. Subspaces. W = span{(1,0,1),(0,1,1)} has dimension 2, contains (1,1,2), does not contain (1,1,0), and is the kernel of (a,b,c) ↦ a + b − c. |W| = ℵ₀. The zero subspace has dimension 0 and 1 element. The map (x,y,z) ↦ (2x+3y+z, x−y, 3z−x) has determinant −16, so its kernel is 0 and its image is ℚ³; (1,0,0) ↦ (2,1,−1) ↦ (6,1,−5); composed with (a,b,c) ↦ a+b−c it is 4x + 2y − 2z.
8. The rank of a matrix and the rank of its image are the same cardinal; for [1,2;2,4] both are 1, and as a natural number the rank is 1.
9. Rejected: `singular-inverse`, the inverse of a matrix with determinant 0.
10. New: a determinant and a rank that depend on the coefficient ring, and a map that is a function of its values only.

File `tests/fixed/001-sets/acceptance-v3.cas`:

```cas
let M := [2, 0; 0, 3] in Mat₂(ℤ)
let D := [2, 0; 0, 3] in Mat₂(ℤ/2)
let f := n ↦ (n + 1)^2 in Hom(ℤ, ℤ)
let g := n ↦ n^2 + 2n + 1 in Hom(ℤ, ℤ)
test sets_v3.base "6 is not a unit of ℤ and is 0 modulo 2":
  assert M.det() = 6
  assert M ∉ Mat₂(ℤ)ˣ
  assert D.det() = 0 in ℤ/2
  assert D.rank() = 1
test sets_v3.extensional "The two formulas define one map":
  assert f = g
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/001-sets/acceptance-v3.cas	pass	default	-
tests/acceptance/numbers.cas	pass	default	-
tests/acceptance/polynomials.cas	pass	default	-
tests/acceptance/linear_algebra.cas	pass	default	-
tests/acceptance/inverses.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Sets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Sets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/001-sets/.*acceptance-v3' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/001-sets/acceptance-v3.cas` prints `pass tests/fixed/001-sets/acceptance-v3.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T005: Seal the statements that close isomorphisms of sets, version 0
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, lean-categories 015 T20022, lean-categories 015 T20021, lean-categories 015 T20020, lean-categories 015 T29004, lean-categories 015 T29003, T28003
Paths: tests/fixed/002-core-sets/**, tests/checked/CoreSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 002.iso, 002.compose, 002.inclusion, 002.cardinality, 002.iso-set, 003.equality, 001.inverse, 001.is-bijective
Category: 002-core-sets
Proves: isomorphisms as pairs of inverse maps; composition in the right order

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/sets-maps-v0.cas`: `sets_maps_v0.core_transport`, `sets_maps_v0.parallel_core_transport`
- `tests/category-versions/finite-structured-maps-v0.cas`: `finite_structures.core.involution`, `finite_structures.core.ordered_composition`, `finite_structures.core.reverse_order`, `finite_structures.core.inverse_composition`
- `tests/spike/negative/core-inverse-endpoints.cas`, refused as invalid
- `tests/spike/negative/core-noninverse-maps.cas`, refused as invalid

A morphism X → Y of Core(Sets) is a pair (f, g) with f : X → Y, g : Y → X, g ∘ f = id_X and f ∘ g = id_Y.

1. `sets-maps-v0`, with A = {a,b}, B = {c,d}. e = (f, g) with f = (a↦c, b↦d), and e₂ = (f₂, g₂) with f₂ = (a↦d, b↦c). The forward and backward maps of e and of e₂ are the given ones, f ≠ f₂ and g ≠ g₂. The cardinality functor Core(Sets) → Cardinals sends e and e₂ to the same arrow, the identity of the cardinal 2, whose source is |A| and whose target is |B|. Cardinality therefore forgets which bijection was chosen, and the bijection keeps it.
2. `finite-structured-maps-v0`: the transposition s of Fin(2) gives (s, s) with (s, s) ∘ (s, s) = id. On Fin(3) with r = (0↦1, 1↦2, 2↦0) and t = (0↦1, 1↦0, 2↦2): t ∘ r = (0↦0, 1↦2, 2↦1), the transposition of 1 and 2, whereas r ∘ t = (0↦2, 1↦1, 2↦0) is a different transposition; and r⁻¹ ∘ t ∘ (t ∘ r) = id.
3. Rejected before any computation: `core-inverse-endpoints` (the second map does not go from the target to the source) and `core-noninverse-maps` (the two maps are not inverse to one another).
4. New: Iso(X, Y) is a set of pairs, with 3! = 6 elements for two three-element sets and no element for sets of different size.

File `tests/fixed/002-core-sets/acceptance-v0.cas`:

```cas
let X := Fin(3) in Sets
let Y := {"a", "b", "c"}
let Z := Fin(2) in Sets
let r := {0 ↦ 1, 1 ↦ 2, 2 ↦ 0} : X → X
let q := {0 ↦ 2, 1 ↦ 0, 2 ↦ 1} : X → X
let t := {0 ↦ 1, 1 ↦ 0, 2 ↦ 2} : X → X
let R := CoreMap(X, X, r, q)
let T := CoreMap(X, X, t, t)
test core_sets_v0.order "t after r sends 1 to 2; r after t sends 1 to 1":
  assert (T ∘ R).forward()(1) = 2 in X
  assert (R ∘ T).forward()(1) = 1 in X
  assert (T ∘ R).backward() = q ∘ t
test core_sets_v0.count "Six bijections between two sets of three elements, none between three and two elements":
  assert |Iso(X, Y)| = 6
  assert |Iso(X, Z)| = 0
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/002-core-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CoreSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CoreSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/002-core-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/002-core-sets/acceptance-v0.cas` prints `pass tests/fixed/002-core-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T006: Seal the statements that close cardinals, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, lean-categories 015 T20020, lean-categories 015 T20018, lean-categories 015 T20019, T20020
Paths: tests/fixed/003-cardinals/**, tests/checked/Cardinals.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 003.cardinal, 003.equality, 003.sum, 003.product, 003.power, 003.to-natural, 005.cardinality
Category: 003-cardinals
Proves: finite cardinals with sum, product and power

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/sets-v0.cas`: `sets_v0.two_symbols`, `sets_v0.repeated_symbol`, `sets_v0.empty`
- `tests/category-versions/sets-v1.cas`: `sets_v1.product`, `sets_v1.coproduct`, `sets_v1.power`
- `tests/spike/finite-sets.cas`: `spike.F08.cardinal_power`, `spike.F08.residue_power`, `spike.F08.power_literal`

1. Finite values: |{a,b}| = 2, |{a,a,b}| = 2, |∅| = 0. For X = {a,b} and Y = {b,c,d}: |X × Y| = 6, |X ⊔ Y| = 5 (the symbol b is counted in both summands), |𝒫(X)| = 4.
2. Powers: for A = {1,2,3} ⊂ ℤ, |𝒫(A)| = 2^|A| = 8 and |2^{1,2,3}| = 8; |𝒫(ℤ/10)| = 1024.
3. Rank and dimension are cardinals too: for N = [1,2;2,4] over ℚ, rank N = 1 as a cardinal, the image of the linear map of N has the same rank, and the natural number read from it is 1 in ℕ. These four equations are the tests `rank_v0.*` of `ideal-generators-v0`; they need modules and are closed by T032.
4. New: cardinals form a commutative semiring under disjoint union and product, and the exponent laws hold; 0⁰ = 1 because the empty set has exactly one map to the empty set.

File `tests/fixed/003-cardinals/acceptance-v0.cas`:

```cas
let X := {"a", "b"}
let Y := {"b", "c", "d"}
let E := Fin(0) in Sets
test cardinals_v0.laws "2+3 = 5, 2·3 = 6 and distributivity 2·(3+2) = 10":
  assert |X ⊔ Y| = |X| + |Y|
  assert |X × Y| = |X| * |Y|
  assert |X × (Y ⊔ X)| = |X| * |Y| + |X| * |X|
test cardinals_v0.power "Maps Y → X are 2^3 = 8, maps X → Y are 3^2 = 9":
  assert |Hom(Y, X)| = |X|^|Y|
  assert |Hom(Y, X)| = 8
  assert |Hom(X, Y)| = 9
test cardinals_v0.empty "One map from the empty set to itself, none from a nonempty set to it":
  assert |Hom(E, E)| = 1
  assert |Hom(X, E)| = 0
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/003-cardinals/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Cardinals.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Cardinals.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/003-cardinals/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/003-cardinals/acceptance-v0.cas` prints `pass tests/fixed/003-cardinals/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T011: Seal the statements that close finite sets, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T007, lean-categories 015 T20085, lean-categories 015 T20023, lean-categories 015 T20024, lean-categories 015 T20025, lean-categories 015 T20003, T20110
Paths: tests/fixed/005-finite-sets/**, tests/checked/FiniteSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 005.is-finite, 005.forget-to-sets, 005.cardinality, 005.finite-limits, 005.finite-colimits, 005.finite-map, 005.pigeonhole, 001.pullback
Category: 005-finite-sets
Proves: finite limits of finite sets are the limits of the underlying sets

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-diagrams-v1.cas`: `finite_diagrams.created_pullback.card`, `finite_diagrams.created_pullback.cone`, `finite_diagrams.created_pullback.first`, `finite_diagrams.created_pullback.second`, `finite_diagrams.created_pullback.unique`
- `tests/acceptance/sets.cas`: `finite_sets.card.three`, `finite_sets.limit.pullback.card`, `sets.implemented.card_fin`

1. |Fin(3)| = 3 in FiniteSets, and this cardinality is computed by an engine.
2. In FiniteSets let cf = (0↦0, 1↦1, 2↦1) : Fin(3) → Fin(2) and cg = (0↦1, 1↦0) on Fin(2). The pullback has the 3 elements (0,1), (1,0), (2,0); with legs p and r, cf ∘ p = cg ∘ r. The pair (id, b) with b = (0↦1, 1↦0, 2↦0) factors through w with p ∘ w = id and r ∘ w = b, and the factor of (p, r) is the identity.
3. The inclusion FiniteSets → Sets sends this pullback, with its legs and its factor, to the pullback of the underlying maps in Sets.
4. New: products and coproducts, and the pigeonhole principle: an injective map between finite sets with the same number of elements is bijective, and no map Fin(3) → Fin(2) is injective.

File `tests/fixed/005-finite-sets/acceptance-v0.cas`:

```cas
let X := Fin(3) in FiniteSets
let Y := Fin(2) in FiniteSets
let f := {0 ↦ 0, 1 ↦ 1, 2 ↦ 1} : X → Y
let g := {0 ↦ 1, 1 ↦ 0} : Y → Y
let C := Pullback(f, g)
let SX := Fin(3) in Sets
let SY := Fin(2) in Sets
let sf := {0 ↦ 0, 1 ↦ 1, 2 ↦ 1} : SX → SY
let sg := {0 ↦ 1, 1 ↦ 0} : SY → SY
let D := Pullback(sf, sg)
let P := Product(X, Y)
let Q := Coproduct(X, Y)
test finite_sets_v0.created "The same three pairs (0,1), (1,0), (2,0) in both categories":
  assert |C.obj()| = |D.obj()|
  assert |P.obj()| = 6
  assert |Q.obj()| = 5
test finite_sets_v0.pigeonhole "1 and 2 have the same image; the transposition of two points is bijective":
  assert f.is_injective() = false
  assert f.is_surjective()
  assert g.is_bijective()
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/005-finite-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FiniteSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FiniteSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/005-finite-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/005-finite-sets/acceptance-v0.cas` prints `pass tests/fixed/005-finite-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T013: Seal the image and preimage statements that close subsets, version 0
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T174, T175, T234, lean-categories 015 T20035, lean-categories 015 T20029, lean-categories 015 T20030, lean-categories 015 T20032, lean-categories 015 T20034, lean-categories 015 T29005, lean-categories 015 T20003, T29065
Paths: tests/fixed/006-subobjects-sets/**, tests/checked/SubobjectsSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 006.from-mono, 006.morphism, 006.domain, 006.ambient, 006.inclusion-map, 006.contains, 006.equal-subobjects, 006.inclusion, 006.preimage, 006.direct-image, 006.image-adjunctions, 006.mono-over, 001.image, 001.pullback, 001.factor-through-mono
Category: 006-subobjects-sets
Proves: direct image is left adjoint to preimage, on inclusions and on subsets

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-subobject-actions-v0.cas`
- `tests/category-versions/sets-v0.cas`: `sets_v0.membership`, `sets_v0.nonmembership`, `sets_v0.extensionality`
- `tests/spike/negative/noncommuting-subobject-square.cas`, refused as invalid

Let f = (0↦0, 1↦0, 2↦1, 3↦1) : X = {0,1,2,3} → Y = {0,1,2}, S the mono {0} → X with 0 ↦ 1, and T the mono j = (0↦2, 1↦0) : {0,1} → Y, whose image is {0,2}.

1. The square (a, f) : S → T has a(0) = 1. The image of f ∘ inc is {0}; its projection v and its inclusion satisfy j ∘ m₁ = incl and m₁ ∘ v = a.
2. The pullback of j along f has 2 elements; its mono p into X has image {0,1}; the transpose of the square has components inc and a; the factor of the two legs is the identity.
3. The unit S → f⁻¹(f(S)) goes to a set with 2 elements, and the counit f(f⁻¹(T)) → T comes from a set with 1 element: the counit misses the point 2 of T.
4. On subsets, with A = {1} ⊂ X, B = {0,2} and C = {1,2} ⊂ Y: f(A) = {0}, f⁻¹(B) = {0,1}; f(A) ⊆ B and A ⊆ f⁻¹(B) both hold; f(A) ⊆ C and A ⊆ f⁻¹(C) both fail; f⁻¹(f(A)) = {0,1}; f(f⁻¹(B)) = {0}.
5. In the category of monos over X and over Y: the chosen left and right adjoint agree with the image and with the pullback by inverse comparison maps; transposition and its inverse exchange the two squares; both triangle identities hold; the unit is natural for the map from {1} ⊂ X to the whole of X.
6. Membership, non-membership and extensional equality of `sets-v0`: a ∈ {a,b}, c ∉ {a,b}, {a,b} = {b,a}.
7. Rejected: `noncommuting-subobject-square`, a pair of maps that does not commute with the two inclusions.
8. New: preimage preserves unions, intersections and inclusions; direct image preserves unions and not intersections. With A₁ = {0}, A₂ = {1} ⊂ X, f(A₁ ∩ A₂) = ∅ and f(A₁) ∩ f(A₂) = {0}. Frobenius: f(A ∩ f⁻¹(B)) = f(A) ∩ B.

File `tests/fixed/006-subobjects-sets/acceptance-v0.cas`:

```cas
let X := Fin(4) in Sets
let Y := Fin(3) in Sets
let f := {0 ↦ 0, 1 ↦ 0, 2 ↦ 1, 3 ↦ 1} : X → Y
let d := DirectImage(f)
let p := InverseImage(f)
let A := {0, 2} in 𝒫(X)
let B := {0, 2} in 𝒫(Y)
let C := {1, 2} in 𝒫(Y)
let P0 := {0} in 𝒫(X)
let P1 := {1} in 𝒫(X)
test subobjects_sets_v0.preimage "f⁻¹{0,2} = {0,1}, f⁻¹{1,2} = {2,3}":
  assert p(B ∪ C) = p(B) ∪ p(C)
  assert p(B ∩ C) = p(B) ∩ p(C)
  assert p(B ∩ C) = {} in 𝒫(X)
test subobjects_sets_v0.image "0 and 1 are different points with one image":
  assert d(P0 ∪ P1) = d(P0) ∪ d(P1)
  assert d(P0 ∩ P1) = {} in 𝒫(Y)
  assert d(P0) ∩ d(P1) = {0} in 𝒫(Y)
test subobjects_sets_v0.frobenius "A ∩ f⁻¹(B) = {0}, f(A) = {0,1}":
  assert d(A ∩ p(B)) = d(A) ∩ B
  assert d(A) ∩ B = {0} in 𝒫(Y)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/006-subobjects-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SubobjectsSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SubobjectsSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/006-subobjects-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/006-subobjects-sets/acceptance-v0.cas` prints `pass tests/fixed/006-subobjects-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T058: Seal the statements that close isomorphisms of subsets, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T013, lean-categories 015 T20219, lean-categories 015 T20036, lean-categories 015 T20037, lean-categories 015 T20042, lean-categories 015 T20029, lean-categories 015 T29005, T28036
Paths: tests/fixed/042-core-subobjects-sets/**, tests/checked/CoreSubobjectsSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 042.iso, 042.inclusion, 042.ambient, 042.domain, 042.classification, 042.contains, 042.set-eq, 042.transport, 006.from-mono, 001.factor-through-mono
Category: 042-core-subobjects-sets
Proves: two inclusions with one image are isomorphic over the ambient set

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/sets-v0.cas`: `sets_v0.membership`, `sets_v0.nonmembership`, `sets_v0.extensionality`

An isomorphism of subobjects i : A → X, i' : A' → X' is a pair of bijections (u : A → A', v : X → X') with v ∘ i = i' ∘ u.

1. Membership and equality routes: "a" ∈ {"a","b"}, "c" ∉ {"a","b"}, {"a","b"} = {"b","a"}.
2. New: i = (0↦0, 1↦2) and i' = (0↦2, 1↦0) are two inclusions of Fin(2) into Fin(4) with the same image {0,2}. The factor u of i through i' is the transposition, its inverse is the factor of i' through i, and both compositions are identities. The inclusion of Fin(2) with image {0,1} is not isomorphic to i over the identity of Fin(4), and it is isomorphic to i over the bijection v that exchanges 1 and 2.

File `tests/fixed/042-core-subobjects-sets/acceptance-v0.cas`:

```cas
let X := Fin(4) in Sets
let A := Fin(2) in Sets
let i := {0 ↦ 0, 1 ↦ 2} : A → X
let k := {0 ↦ 2, 1 ↦ 0} : A → X
let l := {0 ↦ 0, 1 ↦ 1} : A → X
let v := {0 ↦ 0, 1 ↦ 2, 2 ↦ 1, 3 ↦ 3} : X → X
let u := FactorThroughMono(k, i)
let w := FactorThroughMono(i, k)
test core_subobjects_sets_v0.same_image "Both inclusions have image {0, 2}; the comparison exchanges the labels":
  assert k ∘ u = i
  assert i ∘ w = k
  assert u(0) = 1 in A
  assert w ∘ u = id(A)
  assert u ∘ w = id(A)
let S := i in Subobjects(Sets)
let T := l in Subobjects(Sets)
let m := ArrowMap(l, i, id(A), v) in Hom(T, S)
let n := ArrowMap(i, l, id(A), v) in Hom(S, T)
test core_subobjects_sets_v0.moved_image "v sends {0,1} to {0,2} and is its own inverse":
  assert (n ∘ m).left() = id(A)
  assert (n ∘ m).right() = id(X)
  assert DirectImage(v)({0, 1} in 𝒫(X)) = {0, 2} in 𝒫(X)
```

File `tests/fixed/042-core-subobjects-sets/refused/acceptance-v0-image.cas`, refused as invalid: The point 1 is in the image of l and not in the image of i, so l does not factor through i.

```cas
let X := Fin(4) in Sets
let A := Fin(2) in Sets
let i := {0 ↦ 0, 1 ↦ 2} : A → X
let l := {0 ↦ 0, 1 ↦ 1} : A → X
let u := FactorThroughMono(i, l)
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/042-core-subobjects-sets/acceptance-v0.cas	pass	default	-
tests/fixed/042-core-subobjects-sets/refused/acceptance-v0-image.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CoreSubobjectsSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CoreSubobjectsSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/042-core-subobjects-sets/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/042-core-subobjects-sets/acceptance-v0.cas` prints `pass tests/fixed/042-core-subobjects-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T059: Seal the statements that close predicates on points, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T013, lean-categories 015 T20039, lean-categories 015 T20038, lean-categories 015 T20031, lean-categories 015 T20032, lean-categories 015 T20008, T20038
Paths: tests/fixed/043-subsets-point-predicates/**, tests/checked/SubsetsPointPredicates.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 043.object, 043.projection, 043.evaluate, 043.transport, 043.extent, 043.boolean-operations, 006.from-predicate, 006.contains, 001.singleton
Category: 043-subsets-point-predicates
Proves: a predicate on points is a subset, transported along bijections

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/sets-v0.cas`: `sets_v0.membership`, `sets_v0.nonmembership`

An object is a set X with a predicate P on X. A bijection e : X → Y transports P to the predicate y ↦ P(e⁻¹(y)).

1. Evaluation: "a" ∈ {"a","b"} is true and "c" ∈ {"a","b"} is false; both answers are values of the predicate of the displayed subset.
2. New: on X = Fin(4) the predicate "x lies in {1,3}" has extent {1,3} and the values false, true, false, true at 0, 1, 2, 3. Under the bijection e = (0↦1, 1↦2, 2↦3, 3↦0) it becomes "y lies in {0,2}": e(1) = 2 and e(3) = 0. Conjunction, disjunction and negation of predicates are intersection, union and complement of extents.

File `tests/fixed/043-subsets-point-predicates/acceptance-v0.cas`:

```cas
let X := Fin(4) in Sets
let P := {1, 3} in 𝒫(X)
let Q := {0, 1} in 𝒫(X)
let e := {0 ↦ 1, 1 ↦ 2, 2 ↦ 3, 3 ↦ 0} : X → X
let g := {0 ↦ 3, 1 ↦ 0, 2 ↦ 1, 3 ↦ 2} : X → X
test subsets_point_predicates_v0.values "The four values of one predicate":
  assert (0 ∈ P) = false
  assert 1 ∈ P
  assert (2 ∈ P) = false
  assert 3 ∈ P
test subsets_point_predicates_v0.transport "The transported predicate at y is the predicate at g(y), with g inverse to e":
  assert g ∘ e = id(X)
  assert DirectImage(e)(P) = {0, 2} in 𝒫(X)
  assert InverseImage(g)(P) = DirectImage(e)(P)
test subsets_point_predicates_v0.boolean "1 satisfies both predicates, 2 satisfies neither":
  assert P ∩ Q = {1} in 𝒫(X)
  assert P ∪ Q = {0, 1, 3} in 𝒫(X)
  assert 2 ∈ WholeSubset(X) \ (P ∪ Q)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/043-subsets-point-predicates/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SubsetsPointPredicates.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SubsetsPointPredicates.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/043-subsets-point-predicates/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/043-subsets-point-predicates/acceptance-v0.cas` prints `pass tests/fixed/043-subsets-point-predicates/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T060: Seal the statements that close predicates on subsets, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T013, lean-categories 015 T20043, lean-categories 015 T20040, lean-categories 015 T20041, lean-categories 015 T20032, T20046
Paths: tests/fixed/044-subsets-subset-predicates/**, tests/checked/SubsetsSubsetPredicates.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 044.object, 044.projection, 044.evaluate, 044.transport, 044.equality-predicate, 044.inclusion-predicates, 044.quantifiers, 044.restrict-to-singletons, 006.equal-subobjects, 006.inclusion
Category: 044-subsets-subset-predicates
Proves: predicates on the power set: equality with and inclusion in a subset

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/sets-v0.cas`: `sets_v0.extensionality`

An object is a set X with a predicate on 𝒫(X). A bijection X → Y transports it along the induced bijection of power sets.

1. "Is equal to {a,b}" holds of {"b","a"} (`sets-v0`, extensional equality).
2. New: on X = Fin(3) with A = {0,1}, the predicate "S ⊆ A" holds for exactly the 4 subsets ∅, {0}, {1}, {0,1} of the 8 subsets; "A ⊆ S" holds for exactly the 2 subsets {0,1} and X. As a predicate of S, "S ⊆ A" is invariant under the bijection that exchanges 0 and 1 and not under the one that exchanges 1 and 2, because it sends {1} to {2}. Restricted to singletons, "{x} ⊆ A" is "x ∈ A".

File `tests/fixed/044-subsets-subset-predicates/acceptance-v0.cas`:

```cas
let X := Fin(3) in Sets
let A := {0, 1} in 𝒫(X)
let s := {0 ↦ 1, 1 ↦ 0, 2 ↦ 2} : X → X
let t := {0 ↦ 0, 1 ↦ 2, 2 ↦ 1} : X → X
let L := {S ∈ 𝒫(X) | S ⊆ A}
let U := {S ∈ 𝒫(X) | A ⊆ S}
test subsets_subset_predicates_v0.counts "Subsets of a 2-element set, and subsets of X containing it":
  assert |L| = 4
  assert |U| = 2
  assert |𝒫(X)| = 8
test subsets_subset_predicates_v0.transport "s maps A to A; t maps A to {0, 2}":
  assert DirectImage(s)(A) = A
  assert DirectImage(t)(A) = {0, 2} in 𝒫(X)
  assert (DirectImage(t)({1} in 𝒫(X)) ⊆ A) = false
test subsets_subset_predicates_v0.singletons "{x} ⊆ A exactly when x ∈ A":
  assert ({1} in 𝒫(X)) ⊆ A
  assert (({2} in 𝒫(X)) ⊆ A) = false
  assert 2 ∉ A
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/044-subsets-subset-predicates/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SubsetsSubsetPredicates.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SubsetsSubsetPredicates.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/044-subsets-subset-predicates/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/044-subsets-subset-predicates/acceptance-v0.cas` prints `pass tests/fixed/044-subsets-subset-predicates/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T156: Seal the statements that close injective maps of sets
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T007, T234, lean-categories 015 T20022, lean-categories 015 T29003, T20110
Paths: tests/fixed/087-mono-sets/**, tests/checked/MonoSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 015 v2.48
Leaves milestone: lean-cas-dsl-leaves 094 v2.208
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 087.injection, 087.to-sets, 087.core-inclusion, 087.core-triangle, 087.k-subsets, 087.k-subsets-inclusion, 087.two-subsets-comparison, 087.count-injections, 002.two-subsets, 001.is-injective
Category: 087-mono-sets
Scope: v2.48
Proves: subsets with k elements are functorial exactly for injections

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-functor-actions-v1.cas`: `finite_functor.fixed_subsets`, `finite_functor.fixed_subsets_composition`, `finite_functor.fixed_subsets_boundary`, `finite_functor.fixed_subsets_core`, `finite_functor.fixed_subsets_core_comparison`
- `tests/spike/negative/noninjective-fixed-subset-action.cas`, refused as invalid
- `tests/spike/negative/noninjective-zero-subset-action.cas`, refused as invalid

For a set X, 𝒫ₖ(X) is the set of subsets with k elements. An injection sends it to 𝒫ₖ of the target by direct image.

1. inc = (0↦1, 1↦2, 2↦3) : Fin(3) → Fin(5) sends {0,2} ∈ 𝒫₂(Fin 3) to {1,3}. With j : Fin(5) → Fin(6), x ↦ x + 1: the sets 𝒫₂ have 3, 10 and 15 elements; the action of j ∘ inc is the composite of the actions and sends {0,2} to {2,4}; the action of the identity is the identity; the inclusions 𝒫₂(X) → 𝒫(X) are natural for direct image along inc, j and j ∘ inc.
2. Boundary: 𝒫₀(∅) and 𝒫₀(X) have the 1 element ∅, and the action of ∅ → X sends ∅ to ∅; 𝒫₄(Fin 3) is empty, 𝒫₄(Fin 5) has 5 elements, and the action between them is the empty map.
3. For the bijection r = (0↦2, 1↦1, 2↦0), 𝒫₂(r) sends {0,1} to {1,2} and is an involution. The functor "two-element subsets" on Core(Sets) is the restriction of 𝒫₂ to bijections: the comparison maps are mutually inverse and natural for r.
4. Rejected: `noninjective-fixed-subset-action`, because the image of {0,1} under a map that identifies 0 and 1 has one element; `noninjective-zero-subset-action`, because the functor is defined on injections, also for k = 0 where the function on {∅} would exist.
5. New: the number of injections Fin(2) → Fin(4) is 4 · 3 = 12, and there is none from Fin(3) to Fin(2). The composite of two injections is injective, and a map with a left inverse is injective.

File `tests/fixed/087-mono-sets/acceptance-v0.cas`:

```cas
let A := Fin(2) in Sets
let B := Fin(4) in Sets
let C := Fin(3) in Sets
let i := {0 ↦ 3, 1 ↦ 1} : A → B
let r := {0 ↦ 0, 1 ↦ 1, 2 ↦ 0, 3 ↦ 0} : B → A
test mono_sets_v0.count "Injections 4·3 = 12; none into a smaller set; subsets 4 choose 2 = 6":
  assert |{f ∈ Hom(A, B) | f.is_injective()}| = 12
  assert |{f ∈ Hom(C, A) | f.is_injective()}| = 0
  assert |FixedSubsets(B, 2)| = 6
test mono_sets_v0.left_inverse "r recovers 0 from 3 and 1 from 1":
  assert r ∘ i = id(A)
  assert i.is_injective()
  assert r.is_injective() = false
  assert FixedSubsetsMap(2, i)({0, 1} in FixedSubsets(A, 2)) = {1, 3} in FixedSubsets(B, 2)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/087-mono-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/MonoSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/MonoSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/087-mono-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/087-mono-sets/acceptance-v0.cas` prints `pass tests/fixed/087-mono-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T008: Seal the statements that close cardinals, version 1
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T006, lean-categories 015 T20065, lean-categories 015 T20018, lean-categories 015 T20020, lean-categories 015 T20019, lean-categories 015 T20073, lean-categories 015 T29012, T20093
Paths: tests/fixed/003-cardinals/**, tests/checked/Cardinals.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 003.cardinal, 003.equality, 003.power, 003.cantor, 003.aleph, 003.beth, 045.cardinality, 001.cantor
Category: 003-cardinals
Proves: ℵ₀ and the continuum as exact cardinals

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/sets.cas`: `sets.card.integers`, `sets.card.naturals`
- `tests/spike/ceiling-recovery.cas`: `ceiling.X06.real_cardinal`, `ceiling.X06.complex_cardinal`, `ceiling.X06.power_cardinal`, `ceiling.X06.method`, `ceiling.X06.binary_power`, `ceiling.X06.series_cardinal`, `ceiling.X07.primes`

1. |ℤ| = |ℕ| = ℵ₀. The set of prime numbers has ℵ₀ elements (Euclid).
2. |ℝ| = 2^ℵ₀, also through the spelling `ℝ.cardinality()`; |ℂ ∖ ℚ| = 2^ℵ₀, because removing a countable set does not change an uncountable cardinal; |𝒫(ℕ)| = |2^ℕ| = 2^ℵ₀; |ℤ[[t]]| = ℵ₀^ℵ₀ = 2^ℵ₀.
3. The answers are cardinals. No infinite set is listed to obtain them.
4. New: ℵ₀ + ℵ₀ = ℵ₀ · ℵ₀ = ℵ₀, ℵ₀ < 2^ℵ₀ (Cantor), and no statement decides whether 2^ℵ₀ = ℵ₁: that equality is independent of the axioms and is not asserted.

File `tests/fixed/003-cardinals/acceptance-v1.cas`:

```cas
test cardinals_v1.countable "Sums and products of countably infinite sets":
  assert |ℤ ⊔ ℕ| = ℵ₀
  assert |ℤ × ℕ| = ℵ₀
  assert |ℤ| = |ℕ|
test cardinals_v1.cantor "Cantor: a set is never as large as its power set":
  assert |𝒫(ℕ)| ≠ |ℕ|
  assert |ℝ| = |𝒫(ℤ)|
  assert |ℝ × ℝ| = |ℝ|
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/003-cardinals/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Cardinals.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Cardinals.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/003-cardinals/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/003-cardinals/acceptance-v1.cas` prints `pass tests/fixed/003-cardinals/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T012: Seal the automorphism and two-subset statements that close Core(Sets), version 1
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T005, T156, lean-categories 015 T20217, lean-categories 015 T20084, lean-categories 015 T20022, lean-categories 015 T20021, lean-categories 015 T20034, T28036
Paths: tests/fixed/002-core-sets/**, tests/checked/CoreSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 002.automorphism-group, 002.displacement, 002.reversal, 002.two-subsets, 002.compose, 002.inclusion, 002.iso-set, 087.two-subsets-comparison, 006.direct-image
Category: 002-core-sets
Proves: automorphism groups, their transport, and the action on two-element subsets

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx02-complete-core-action.cas`
- `tests/acceptance/extensions/rx02-two-subsets.cas`
- `tests/category-versions/pointed-stabilizers-v0.cas`: `pointed_stab.relabel`, `pointed_stab.empty_aut`

1. Two-element subsets of Fin(5): 5 · 4 / 2 = 10; the one-element set {0} is not a member.
2. The reversal ρ : i ↦ 4 − i of Fin(5) is an isomorphism with inverse ρ; ρ(0) = 4, so ρ ≠ id. The functor "two-element subsets" sends ρ ∘ ρ to 𝒫₂(ρ) ∘ 𝒫₂(ρ), which is the identity of the whole set of 10 subsets. For every two-element subset s the set 𝒫₂(ρ)(s) is the direct image {ρ(x) | x ∈ s}; this is an equality of maps into 𝒫(Fin 5), not a sample.
3. Transport of automorphisms along a bijection, `pointed-stabilizers-v0`: X = {a,b,c,d}, l = (a↦q, b↦s, c↦p, d↦r) : X → Y = {p,q,r,s}, and the automorphism a₀ = (b c) of X. Then l ∘ a₀ ∘ l⁻¹ = (p s), it satisfies (l a₀ l⁻¹) ∘ l = l ∘ a₀, and the two transports Aut(X) → Aut(Y) → Aut(X) and back are identities.
4. The empty set has exactly one automorphism, the empty map.
5. New: |Aut(Fin(4))| = 24. The action of Aut(Fin(3)) on the 3 two-element subsets is faithful: the transposition (0 1) fixes {0,1} and exchanges {0,2} and {1,2}. An isomorphism e : X → Y and a second one e' differ by the automorphism e'⁻¹ ∘ e of X.

File `tests/fixed/002-core-sets/acceptance-v1.cas`:

```cas
let X := Fin(3) in Sets
let W := Fin(4) in Sets
let t := {0 ↦ 1, 1 ↦ 0, 2 ↦ 2} : X → X
let T := CoreMap(X, X, t, t)
let F := «fun.core_sets.two_subsets»()
let S := TwoSubsets(X)
let a := map T along F
test core_sets_v1.aut "4! = 24 and 3! = 6":
  assert |Aut(W)| = 24
  assert |Aut(X)| = 6
test core_sets_v1.two_subsets "(0 1) fixes {0,1} and exchanges the other two":
  assert a({0, 1} in S) = {0, 1} in S
  assert a({0, 2} in S) = {1, 2} in S
  assert a({1, 2} in S) = {0, 2} in S
  assert a ≠ id(S)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/002-core-sets/acceptance-v1.cas	pass	default	-
tests/acceptance/extensions/rx02-complete-core-action.cas	pass	default	-
tests/acceptance/extensions/rx02-two-subsets.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CoreSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CoreSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/002-core-sets/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/002-core-sets/acceptance-v1.cas` prints `pass tests/fixed/002-core-sets/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T069: Seal the statements that close subsets, version 1
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T013, T010, lean-categories 015 T20035, lean-categories 015 T20031, lean-categories 015 T20032, lean-categories 015 T20033, lean-categories 015 T20034, lean-categories 015 T20007, lean-categories 015 T29005, lean-categories 015 T20006, T20110
Paths: tests/fixed/006-subobjects-sets/**, tests/checked/SubobjectsSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 006.from-predicate, 006.contains, 006.equal-subobjects, 006.inclusion, 006.meet, 006.join, 006.difference, 006.symmetric-difference, 006.inclusion-exclusion, 006.direct-image, 001.subset-by-predicate, 001.image, 001.powerset
Category: 006-subobjects-sets
Proves: finite and predicate subsets of ℤ and ℕ with exact answers

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/finite_sets.cas`
- `tests/acceptance/extensions/rx02-complete-core-action.cas`: `reconstructed_extensions_20261024.addition.rx02.whole_direct_image`

1. `finite_sets`, A = {1,2,3}, B = {3,4,5} ⊂ ℤ: A ∪ B = {1,2,3,4,5}, A ∩ B = {3}, A ∖ B = {1,2}, A △ B = {1,2,4,5}, |A| = 3, |A × B| = 9, |𝒫(A)| = 8, 2 ∈ A, 4 ∉ A, A ⊆ A ∪ B, A ∩ B ⊆ A.
2. S = {n ∈ ℤ | n² ≤ 20} is a subset of ℤ equal to {−4, …, 4} with 9 elements, because 4² = 16 ≤ 20 < 25 = 5².
3. E = {2n | n ∈ ℕ} is a subset of ℕ; 8 ∈ E and 9 ∉ E.
4. For the reversal ρ of Fin(5) the map from two-element subsets to 𝒫(Fin 5) that sends s to its image under ρ equals the action of ρ followed by the inclusion.
5. New: inclusion and exclusion on the same A and B, and a subset given by a predicate compared with one given by a list.

File `tests/fixed/006-subobjects-sets/acceptance-v1.cas`:

```cas
let A := {1, 2, 3} in 𝒫(ℤ)
let B := {3, 4, 5} in 𝒫(ℤ)
let S := {n ∈ ℤ | n^2 ≤ 9}
test subobjects_sets_v1.inclusion_exclusion "5 + 1 = 3 + 3":
  assert |A ∪ B| + |A ∩ B| = |A| + |B|
  assert |A △ B| = 4
test subobjects_sets_v1.predicate "-3..3, and A consists of its positive members":
  assert S = {-3, -2, -1, 0, 1, 2, 3} in 𝒫(ℤ)
  assert A ⊆ S
  assert (B ⊆ S) = false
  assert S ∩ B = {3} in 𝒫(ℤ)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/006-subobjects-sets/acceptance-v1.cas	pass	default	-
tests/acceptance/finite_sets.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SubobjectsSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SubobjectsSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/006-subobjects-sets/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/006-subobjects-sets/acceptance-v1.cas` prints `pass tests/fixed/006-subobjects-sets/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T070: Seal the statements that close finite sets, version 1
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T011, T069, lean-categories 015 T20085, lean-categories 015 T20023, lean-categories 015 T20025, lean-categories 015 T20031, lean-categories 015 T20030, lean-categories 015 T20007, lean-categories 015 T20001, T20110
Paths: tests/fixed/005-finite-sets/**, tests/checked/FiniteSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 005.is-finite, 005.forget-to-sets, 005.cardinality, 005.finite-map, 006.from-predicate, 006.domain, 001.subset-by-predicate, 001.number-sets
Category: 005-finite-sets
Proves: finiteness of a subset of an infinite set, without changing the subset

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx04-square-bound.cas`

Let Q(b) = {n ∈ ℤ | n² ≤ b²}.

1. Q(3) is finite with 7 elements; forgetting finiteness returns the same subset with 7 elements; Q(3) = {n ∈ ℤ | n² ≤ 9} = {−3, −2, −1, 0, 1, 2, 3} as subsets of ℤ; ℤ itself is not finite; the finite subset, included in 𝒫(ℤ), equals the original subset.
2. New: |Q(b)| = 2b + 1, so |Q(0)| = 1 and |Q(10)| = 21; the complement of a finite subset of ℤ is infinite.

File `tests/fixed/005-finite-sets/acceptance-v1.cas`:

```cas
test finite_sets_v1.sizes "2b+1 integers have square at most b²":
  assert |IntegerSquareBound(0) in FiniteSets| = 1
  assert |IntegerSquareBound(10) in FiniteSets| = 21
let S := {n ∈ ℤ | n^2 ≤ 9}
let T := {n ∈ ℤ | n^2 ≥ 10}
test finite_sets_v1.complement "n² ≥ 10 exactly when n² ≤ 9 fails":
  assert S.is_finite()
  assert T.is_finite() = false
  assert S ∩ T = {} in 𝒫(ℤ)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/005-finite-sets/acceptance-v1.cas	pass	default	-
tests/acceptance/extensions/rx04-square-bound.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FiniteSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FiniteSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/005-finite-sets/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/005-finite-sets/acceptance-v1.cas` prints `pass tests/fixed/005-finite-sets/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T079: Seal the statements that close Core(Sets), version 2
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T010, T012, lean-categories 015 T20217, lean-categories 015 T20022, lean-categories 015 T20145, lean-categories 015 T20020, lean-categories 015 T20073, T28036
Paths: tests/fixed/002-core-sets/**, tests/checked/CoreSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 002.cardinality, 002.automorphism-group, 002.endomorphism-monoid, 002.units-of-endomorphisms, 002.exists-isomorphism, 003.equality, 045.cardinality
Category: 002-core-sets
Proves: cardinality on named sets; endomorphisms, automorphisms and units

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/mixed-products-v2.cas`: `mixed_products.countable`, `mixed_products.empty_factor`, `mixed_products.rational_zero_power`
- `tests/acceptance/sets.cas`: `sets.card.z4_cubed`, `sets.card.z5_empty_power`, `sets.card.integers`, `sets.card.naturals`
- `tests/spike/enumeration.cas`: `spike.N26.residues`, `spike.N26.pairs`, `spike.N26.matrices`, `spike.N26.polynomials`, `spike.N26.vectors`

1. Cardinals of named sets: |ℤ| = |ℕ| = ℵ₀, |(ℤ/4)³| = 64, |(ℤ/5)⁰| = 1, |Fin(2) × ℤ| = ℵ₀, |∅ × ℤ| = 0, |ℚ⁰| = 1, |ℤ/6| = 6, |(ℤ/3)²| = 9, |Mat₂(ℤ/3)| = 81, |ℚ[x]| = ℵ₀, |ℚ³| = ℵ₀. No enumeration is chosen to obtain them.
2. New: End(X) has nⁿ elements and Aut(X) is its group of units, with n! elements. An isomorphism between infinite sets acts on cardinals by the identity: n ↦ n + 1 on ℤ is an automorphism, and n ↦ 2n is an injective endomorphism that is not one.

File `tests/fixed/002-core-sets/acceptance-v2.cas`:

```cas
let X := Fin(3) in Sets
let s := n ↦ n + 1 in Hom(ℤ, ℤ)
let p := n ↦ n - 1 in Hom(ℤ, ℤ)
let e := CoreMap(ℤ in Sets, ℤ in Sets, s, p)
test core_sets_v2.endomorphisms "3^3 = 27, of which 3! = 6 are invertible":
  assert |End(X)| = 27
  assert |Units(End(X))| = 6
  assert |Aut(X)| = 6
test core_sets_v2.translation "A translation is invertible and acts as the identity on the cardinal":
  assert e.forward() ∘ e.backward() = id(ℤ in Sets)
  assert map e along «fun.sets.cardinality»() = id(ℵ₀ in Cardinals)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/002-core-sets/acceptance-v2.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CoreSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CoreSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/002-core-sets/.*acceptance-v2' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/002-core-sets/acceptance-v2.cas` prints `pass tests/fixed/002-core-sets/acceptance-v2.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T127: Seal the statements that close slices of sets
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T007, lean-categories 015 T20048, lean-categories 015 T20046, lean-categories 015 T20047, lean-categories 015 T20003, lean-categories 015 T20013, T20113
Paths: tests/fixed/060-slice-sets/**, tests/checked/SliceSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 060.object, 060.morphism, 060.domain, 060.fibre, 060.base-change, 060.sum, 060.limits, 060.colimits, 060.classification, 001.pullback, 001.coequalizer
Category: 060-slice-sets
Proves: maps over a base, base change with its left adjoint, relative limits and colimits

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-slice-base-change-v0.cas`: `finite_relative.slice.selection`, `finite_relative.slice.action`, `finite_relative.slice.transpose`, `finite_relative.slice.product`, `finite_relative.slice.coequalizer`, `finite_relative.nullary`
- `tests/category-versions/finite-structured-maps-v0.cas`: `finite_structures.slice.triangle`, `finite_structures.slice.composition`
- `tests/spike/negative/noncommuting-slice-triangle.cas`, refused as invalid
- `tests/spike/negative/non-coequalizing-slice-factor.cas`, refused as invalid

An object over B is a map p : X → B; a morphism p → q is a map s with q ∘ s = p.

1. `finite-structured-maps-v0`: for f = (0↦0, 1↦1, 2↦1) : Fin(3) → Fin(2) the transposition k of 1 and 2 is a map over Fin(2) (f ∘ k = f) and k ∘ k = id.
2. `finite-slice-base-change-v0`, h = (0↦0, 1↦0) : A = {0,1} → B = {0,1}, p = (0↦0, 1↦1, 2↦1) and q = (0↦1, 1↦0, 2↦1) on X = {0,1,2}: F = p and G = q are different objects over B with the same domain; s = (0↦1, 1↦0, 2↦2) is a morphism p → q.
3. Base change along h: h*F and h*G have 2 elements each; the counit ε satisfies p ∘ ε_F = h ∘ (structure of h*F), and the same for G; h*(s) commutes with the structures and with the counits.
4. Postcomposition with h is left adjoint to base change. For the terminal object T = id_A over A and the constant map a : A → X with value 0, the transpose v of a : h_!(T) → F has structure(h*F) ∘ v = id_A and ε_F ∘ v = a; transposing back gives a; both triangle identities hold; the unit is natural for h*(s).
5. The product of p and q over B has the 5 elements (0,1), (1,0), (1,2), (2,0), (2,2); both projections are maps over B; the pair (a₀, a₁) from a five-element set enumerates the 5 pairs without repetition; the factor of the two projections is the identity.
6. Coequalizer over B of sf = (0↦0, 1↦1, 2↦3) and sg = (0↦1, 1↦2, 2↦3) from X with structure (0,0,1) to Y = {0,1,2,3} with structure (0,0,0,1): the classes are {0,1,2} and {3}, and the structure descends to a map that is not constant.
7. Over B the empty product is id_B, with 2 elements, and the empty coproduct is ∅ → B, with 0 elements; their factors to and from F commute with p.
8. Rejected: `noncommuting-slice-triangle`, the identity of one carrier between two different structures; `non-coequalizing-slice-factor`, a map that is not constant on the classes.
9. New: fibres and classification. p has fibres of sizes 1 and 2, q has fibres of sizes 1 and 2; two maps over B are isomorphic over B exactly when the fibres over each point have the same number of elements. There are 1² · 2² = 4 maps p → p over B, of which 2 are isomorphisms.

File `tests/fixed/060-slice-sets/acceptance-v0.cas`:

```cas
let B := Fin(2) in Sets
let X := Fin(3) in Sets
let p := {0 ↦ 0, 1 ↦ 1, 2 ↦ 1} : X → B
let q := {0 ↦ 0, 1 ↦ 0, 2 ↦ 1} : X → B
let F := SliceObject(B, p)
let G := SliceObject(B, q)
test slice_sets_v0.fibres "Fibre sizes (1,2) for p and (2,1) for q":
  assert InverseImage(p)({0} in 𝒫(B)) = {0} in 𝒫(X)
  assert InverseImage(p)({1} in 𝒫(B)) = {1, 2} in 𝒫(X)
  assert InverseImage(q)({0} in 𝒫(B)) = {0, 1} in 𝒫(X)
test slice_sets_v0.hom "Maps over B: 1^1·2^2 = 4 from p to p, 2^1·1^2 = 2 from p to q, 1^2·2^1 = 2 from q to p":
  assert |Hom(F, F)| = 4
  assert |Hom(F, G)| = 2
  assert |Hom(G, F)| = 2
test slice_sets_v0.iso "Equal fibre sizes are needed for an isomorphism over B":
  assert |Iso(F, F)| = 2
  assert |Iso(F, G)| = 0
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/060-slice-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SliceSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SliceSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/060-slice-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/060-slice-sets/acceptance-v0.cas` prints `pass tests/fixed/060-slice-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T128: Seal the statements that close coslices of sets
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T007, lean-categories 015 T20053, lean-categories 015 T20051, lean-categories 015 T20052, lean-categories 015 T20013, lean-categories 015 T20003, T20113
Paths: tests/fixed/061-coslice-sets/**, tests/checked/CosliceSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 061.object, 061.morphism, 061.codomain, 061.restriction, 061.cobase-change, 061.colimits, 061.limits, 061.duality-with-slice, 061.classification, 001.pushout, 001.equalizer
Category: 061-coslice-sets
Proves: maps under a set, cobase change with its right adjoint, relative limits and colimits

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-slice-base-change-v0.cas`: `finite_relative.coslice.pushout`, `finite_relative.coslice.action`, `finite_relative.coslice.transpose`, `finite_relative.coslice.coproduct`, `finite_relative.coslice.equalizer`, `finite_relative.nullary`
- `tests/category-versions/finite-structured-maps-v0.cas`: `finite_structures.coslice.triangle`
- `tests/spike/negative/noncommuting-coslice-triangle.cas`, refused as invalid
- `tests/spike/negative/non-equalizing-coslice-factor.cas`, refused as invalid

An object under A is a map i : A → X; a morphism i → i' is a map m with m ∘ i = i'.

1. `finite-structured-maps-v0`: f = (0↦0, 1↦1, 2↦1) preserves the chosen points 0 ↦ 0 of Fin(3) and Fin(2).
2. `finite-slice-base-change-v0`, h constant 0 : A = {0,1} → B = {0,1}, i = (0↦0, 1↦1) : A → X = {0,1,2}. The pushout of i along h has 3 elements: with k : X → P and j : B → P, k ∘ i = j ∘ h, k(0) = k(1), k(0) ≠ k(2), j(0) ≠ j(1), j(1) ≠ k(2).
3. For i' = (0↦0, 1↦2) the transposition r of 1 and 2 is a morphism i → i'. Cobase change sends it to a map that commutes with the injections of B and with the units.
4. Cobase change is left adjoint to precomposition with h. For b = (0↦0, 1↦0, 2↦1) : X → B, the descended map z satisfies z ∘ k = b and z ∘ j = id_B; its transpose is b; both triangle identities hold; the counit is natural for the pushed-out r.
5. The coproduct of i and i' under A has the 4 classes in₀(0) = in₁(0), in₀(1) = in₁(2), in₀(2), in₁(1). The map induced by (r, id) restricts to r and to the identity.
6. Equalizer under A of ff = (0↦0, 1↦1, 2↦3) and gg = (0↦0, 1↦2, 2↦3), with marked points (0,2) in the source and (0,3) in the target: the 2 points 0 and 2, both marked, and the two marked points stay different.
7. Under A the empty product has 1 element and the empty coproduct is id_A with 2 elements; their factors commute with i.
8. Rejected: `noncommuting-coslice-triangle` and `non-equalizing-coslice-factor`.
9. New: an object under A = {0,1} is determined up to isomorphism by whether the two marked points agree and by the number of unmarked points. Number of maps under A from i to i': the unmarked point 2 has 3 possible images, so 3.

File `tests/fixed/061-coslice-sets/acceptance-v0.cas`:

```cas
let A := Fin(2) in Sets
let X := Fin(3) in Sets
let i := {0 ↦ 0, 1 ↦ 1} : A → X
let c := {0 ↦ 0, 1 ↦ 0} : A → X
let I := CosliceObject(A, i)
let C := CosliceObject(A, c)
test coslice_sets_v0.hom "The marked points are fixed; one unmarked point for i, two for c":
  assert |Hom(I, I)| = 3
  assert |Hom(C, C)| = 9
  assert |Hom(I, C)| = 3
  assert |Hom(C, I)| = 0
test coslice_sets_v0.iso "The constant structure is not isomorphic to the injective one":
  assert |Iso(I, C)| = 0
  assert |Iso(C, C)| = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/061-coslice-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CosliceSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CosliceSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/061-coslice-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/061-coslice-sets/acceptance-v0.cas` prints `pass tests/fixed/061-coslice-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T129: Seal the statements that close pointed sets
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T007, T128, lean-categories 015 T20056, lean-categories 015 T20054, lean-categories 015 T20055, T20113
Paths: tests/fixed/062-pointed-sets/**, tests/checked/PointedSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 062.pointed-set, 062.point, 062.forget, 062.coslice-comparison, 062.zero-object, 062.limits, 062.colimits, 062.wedge, 062.smash, 062.pointed-hom, 062.kernel, 062.cokernel, 062.add-point
Category: 062-pointed-sets
Proves: the selected point is data; limits and colimits carry the induced point

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-structured-maps-v0.cas`: `finite_structures.pointed.map`, `finite_structures.pointed.wedge`, `finite_structures.pointed.mark`, `finite_structures.pointed.selection`, `finite_structures.pointed.product`, `finite_structures.pointed.wedge_factor`, `finite_structures.pointed.kernel`, `finite_structures.pointed.cokernel`, `finite_structures.pointed.subquotient_factors`, `finite_structures.pointed.coequalizer`, `finite_structures.pointed.pullback`, `finite_structures.pointed.pushout`, `finite_structures.pointed.zero`
- `tests/spike/negative/nonpointed-identity.cas`, refused as invalid
- `tests/spike/negative/non-coequalizing-pointed-factor.cas`, refused as invalid

1. (Fin(3), 0) and (Fin(2), 0) with f = (0↦0, 1↦1, 2↦1): f preserves the points and keeps its underlying map.
2. Wedge: 3 + 2 − 1 = 4 elements; the two injections send the two points to the same element; the map induced by (f, id) restricts to f and id.
3. The same carrier with point 0 and with point 1 gives two different pointed sets; (0↦1, 1↦0, 2↦2) is a morphism between them.
4. Product: 6 elements with point (0,0); both projections are pointed; the pair (id, f) factors; the factor of the projections is the identity.
5. Kernel of hp = (0↦0, 1↦0, 2↦1) on Fin(3): the 2 elements 0 and 1, with point 0. Cokernel of hp: the classes {0,1} and {2}, 2 elements. The map (0↦0, 1↦1) : Fin(2) → Fin(3) factors through the kernel, and (0↦0, 1↦0, 2↦1) : Fin(3) → Fin(2) factors through the cokernel.
6. Coequalizer of two maps that differ away from the point: af = (0↦0, 1↦1, 2↦3), ag = (0↦1, 1↦2, 2↦3) : (Fin(3), 2) → (Fin(4), 3). The classes are {0,1,2} and {3}: the relation closes transitively, and the unmarked class does not merge with the marked one. The induced map to (Fin(2), 1) is an isomorphism with inverse (0↦[2], 1↦[3]).
7. Pullback of af and ag: the pairs (1,0) and (2,2), 2 elements with point (2,2). Pushout of af and ag: 4 + 4 − 3 = 5 classes with the common induced point; the maps (0,0,0↦0, 3↦1) on both sides factor.
8. The empty product and the empty coproduct both have 1 element and are isomorphic by the unique maps. The map (Fin(3), 2) → (Fin(4), 3) through them is constant with value 3.
9. Rejected: `nonpointed-identity`, the identity between two different points, and `non-coequalizing-pointed-factor`.
10. New: adding a free point is left adjoint to forgetting the point. Pointed maps from X with a point added, |X| = 2, to (Fin(3), 0) correspond to maps X → Fin(3), so there are 9. The smash product of pointed sets with 3 and 2 elements has 2 · 1 + 1 = 3 elements.

File `tests/fixed/062-pointed-sets/acceptance-v0.cas`:

```cas
let P := Fin(1) in Sets
let X := Fin(3) in Sets
let Y := Fin(2) in Sets
let x0 := {0 ↦ 0} : P → X
let y0 := {0 ↦ 0} : P → Y
let Xp := PointedSet(X, x0)
let Yp := PointedSet(Y, y0)
test pointed_sets_v0.hom "The point is fixed: 3^2 = 9, 2^2 = 4 and 3^1 = 3 choices":
  assert |Hom(Xp, Xp)| = 9
  assert |Hom(Xp, Yp)| = 4
  assert |Hom(Yp, Xp)| = 3
test pointed_sets_v0.sizes "Product 3·2 and wedge 3+2-1":
  assert |Product(Xp, Yp).obj()| = 6
  assert |Coproduct(Xp, Yp).obj()| = 4
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/062-pointed-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/PointedSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/PointedSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/062-pointed-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/062-pointed-sets/acceptance-v0.cas` prints `pass tests/fixed/062-pointed-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T130: Seal the statements that close endofunctors of Sets, version 0
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T007, lean-categories 015 T20100, lean-categories 015 T20059, lean-categories 015 T20060, lean-categories 015 T20061, lean-categories 015 T20005, lean-categories 015 T20008, lean-categories 015 T20034, T29071
Paths: tests/fixed/064-endofunctors-sets/**, tests/checked/EndofunctorsSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-009, FR-010, SC-001
Catalogue items: 064.functor, 064.transformation, 064.evaluate, 064.compose, 064.evaluate-composite, 064.vertical-composite, 064.horizontal-composite, 064.interchange, 064.limits-and-colimits, 064.product-exponential-adjunction, 064.powerset-functors, 001.curry, 001.singleton, 006.direct-image, 006.preimage
Category: 064-endofunctors-sets
Proves: functors act on maps; natural transformations compose in two directions

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-endofunctors-v0.cas`
- `tests/category-versions/finite-functor-actions-v1.cas`: `finite_functor.exponential.whole`, `finite_functor.exponential.first`, `finite_functor.exponential.second`, `finite_functor.inverse_image`, `finite_functor.direct_image`, `finite_functor.singleton_naturality`, `finite_functor.power_composition`
- `tests/spike/negative/noncomposable-singleton-cells.cas`, refused as invalid

Let X = {0,1,2}, Y = {0,1}, f = (0↦0, 1↦1, 2↦0) : X → Y and g the transposition of Y. P is the covariant power-set functor (direct image) and S : Id ⇒ P sends x to {x}.

1. |P(X)| = 8, |P(Y)| = 4, P(f)({0,2}) = {0}, P(g ∘ f) = P(g) ∘ P(f), P(id) = id, S_X(2) = {2}, P(f) ∘ S_X = S_Y ∘ f.
2. Horizontal composite S * S : Id ⇒ P ∘ P: its component at X is P(S_X) ∘ S_X = S_{P(X)} ∘ S_X, it is natural for f, it sends 2 to {{2}}; P(P(f))({{0},{2}}) = {{0}}.
3. Product Id × P: |X × P(X)| = 24, |Y × P(Y)| = 8; both projections and the map (id, S) are natural; the factor of the projections is the identity.
4. Coproduct Id ⊔ P: |X ⊔ P(X)| = 11, |Y ⊔ P(Y)| = 6; the map induced by (S, id) restricts to S and to the identity and is natural.
5. The constant functor with value Y sends every map to id_Y.
6. (−) × Y is left adjoint to (−)^Y. |Y^Y| = 4; for h : X → Y^Y with values id, g, id the untransposed k has k(1,0) = 1 and k(1,1) = 0; transposing back returns h; the counit at Y sends (g,0) to 1 and (g,1) to 0; both triangle identities hold; postcomposition with g sends g to id.
7. The empty product of functors is constant with 1 element, the empty coproduct constant with 0 elements.
8. `finite-functor-actions-v1`: for u = (0↦0, 1↦1) : Fin(2) → Fin(3) and v = (0↦1, 1↦2) : Fin(2) → Fin(3) the induced map φ ↦ v ∘ φ ∘ u sends f to the map with values 1, 2. With q = reduction modulo 2 on Fin(4): q⁻¹({1}) = {1,3}, q({0,1,2}) = {0,1}, and direct image commutes with singletons. |𝒫(𝒫(Y))| = 2⁴ = 16.
9. Rejected: `noncomposable-singleton-cells`, a vertical composite of two transformations whose middle functors differ.
10. New: interchange law on concrete cells, and the contravariant power functor is a different functor: |P(Y)| is the same, but the preimage along g ∘ f is f⁻¹ ∘ g⁻¹.

File `tests/fixed/064-endofunctors-sets/acceptance-v0.cas`:

```cas
let X := Fin(3) in Sets
let Y := Fin(2) in Sets
let f := {0 ↦ 0, 1 ↦ 1, 2 ↦ 0} : X → Y
let g := {0 ↦ 1, 1 ↦ 0} : Y → Y
let P := «fun.sets.power_set»()
let S := SingletonTransformation()
let s := component(S, X, [])
let l := HorizontalCompose(id(P), S)
let m := HorizontalCompose(S, id(P))
test endofunctors_sets_v0.whiskers "The two whiskerings P(S) and S(P) differ on {0,1}: {{0},{1}} against {{0,1}}":
  assert component(l, X, [])({0, 1} in 𝒫(X)) = {{0}, {1}} in 𝒫(𝒫(X))
  assert component(m, X, [])({0, 1} in 𝒫(X)) = {{0, 1}} in 𝒫(𝒫(X))
  assert component(l, X, []) ≠ component(m, X, [])
  assert component(l, X, []) ∘ s = component(m, X, []) ∘ s
test endofunctors_sets_v0.contravariant "Preimage reverses the order of composition":
  assert InverseImage(g ∘ f) = InverseImage(f) ∘ InverseImage(g)
  assert InverseImage(g ∘ f)({0} in 𝒫(Y)) = {1} in 𝒫(X)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/064-endofunctors-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/EndofunctorsSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/EndofunctorsSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/064-endofunctors-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/064-endofunctors-sets/acceptance-v0.cas` prints `pass tests/fixed/064-endofunctors-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T159: Seal the list functor statements that close endofunctors of Sets, version 1
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T130, T010, lean-categories 015 T20100, lean-categories 015 T20062, lean-categories 015 T20061, lean-categories 015 T20060, lean-categories 015 T29010, T29071
Paths: tests/fixed/064-endofunctors-sets/**, tests/checked/EndofunctorsSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-009, FR-010, SC-001
Catalogue items: 064.list-functor, 064.list-reversal, 064.monad, 064.horizontal-composite, 064.evaluate, 064.vertical-composite, 001.lists
Category: 064-endofunctors-sets
Proves: the list monad and list reversal on supplied sequences

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/list-functor-actions-v1.cas`

L is the functor of finite sequences. X = {0,1,2}, Y = {0,1}, f = (0↦0, 1↦1, 2↦0), g the transposition of Y, w = [0,2,1,0].

1. L(f)(w) = [0,0,1,0], L(f)([]) = [], L(g)(L(f)(w)) = [1,1,0,1] = L(g ∘ f)(w), L(id)(w) = w. Order and multiplicity are kept, although f is not injective.
2. Unit: u(2) = [2], and L(f)(u(2)) = u(f(2)). Join: for v = [[0,2],[],[1,0]] the join is w, and join commutes with f. Reversal: w ↦ [0,1,2,0]; it is an involution and commutes with f.
3. Monad laws on given values: join of [w] and join of [[0],[2],[1],[0]] are both w; for z = [[[0,2],[]],[],[[1,0]]] both ways to join twice give w; both unit laws hold for [].
4. Horizontal composite of the unit with itself: 2 ↦ [[2]], equal to L(u) ∘ u and to u ∘ u.
5. A map from a finite set into ℤ, a = (0↦−2, 1↦5, 2↦−2), acts on the given list: L(a)(w) = [−2,−2,5,−2], L(a)([]) = [].
6. New: reversal is an anti-automorphism of concatenation, and lengths add.

File `tests/fixed/064-endofunctors-sets/acceptance-v1.cas`:

```cas
let X := Fin(3) in Sets
let L := «fun.sets.list»()
let LX := view X along L
let LLX := view LX along L
let j := component(«cell.sets.list.join»(), X, [])
let r := component(«cell.sets.list.reverse»(), X, [])
let v : LLX := [[0, 1], [2]]
let vr : LLX := [[2], [1, 0]]
let c : LLX := [[2], [0, 1]]
test endofunctors_sets_v1.reverse_join "[0,1]·[2] reversed is [2]·[1,0]":
  assert r(j(v)) = j(vr)
  assert r(j(v)) = [2, 1, 0] in LX
test endofunctors_sets_v1.not_commutative "Concatenation depends on the order":
  assert j(v) ≠ j(c)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/064-endofunctors-sets/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/EndofunctorsSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/EndofunctorsSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/064-endofunctors-sets/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/064-endofunctors-sets/acceptance-v1.cas` prints `pass tests/fixed/064-endofunctors-sets/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T009: Seal the statements that close the ordered cardinals
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T006, lean-categories 015 T20066, lean-categories 015 T20063, lean-categories 015 T20064, lean-categories 015 T20065, T20073
Paths: tests/fixed/004-cardinalities/**, tests/checked/Cardinalities.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 004.order, 004.from-equality, 004.total, 004.monotone-operations, 004.finite-part, 004.surjection-comparison, 003.to-cardinalities, 003.cantor
Category: 004-cardinalities
Proves: cardinals as an ordered set; monotone sum, product and power

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/ordered-cardinals-ordinals-v0.cas`: `ordered_cardinals.composition`, `ordered_cardinals.sum`, `ordered_cardinals.product`, `ordered_cardinals.power`, `ordered_cardinals.reverse_absent`
- `tests/spike/negative/zero-source-base-power-map.cas`, refused as invalid

There is one arrow a → b when a ≤ b and none otherwise.

1. (3 ≤ 5) ∘ (2 ≤ 3) = (2 ≤ 5).
2. The sum of (2 ≤ 3) and (4 ≤ 5) is (6 ≤ 8), their product is (8 ≤ 15), and their power is (2⁴ ≤ 3⁵) = (16 ≤ 243).
3. There is no arrow 3 → 2.
4. Rejected before any computation: `zero-source-base-power-map`. The power map (a ≤ b, c ≤ d) ↦ (a^c ≤ b^d) needs a ≥ 1: 0⁰ = 1 and 0¹ = 0, so 0 ≤ 0 and 0 ≤ 1 would give 1 ≤ 0.
5. New: 5 ≤ ℵ₀ ≤ 2^ℵ₀, with no arrow back from 2^ℵ₀ to ℵ₀.

File `tests/fixed/004-cardinalities/acceptance-v0.cas`:

```cas
let a := OrderArrow(5 in Cardinalities, ℵ₀ in Cardinalities)
let b := OrderArrow(ℵ₀ in Cardinalities, 2^ℵ₀ in Cardinalities)
test cardinalities_v0.infinite "Finite, countably infinite and continuum in one chain":
  assert b ∘ a = OrderArrow(5 in Cardinalities, 2^ℵ₀ in Cardinalities)
  assert |Hom(2^ℵ₀ in Cardinalities, ℵ₀ in Cardinalities)| = 0
  assert |Hom(ℵ₀ in Cardinalities, ℵ₀ in Cardinalities)| = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/004-cardinalities/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Cardinalities.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Cardinalities.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/004-cardinalities/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/004-cardinalities/acceptance-v0.cas` prints `pass tests/fixed/004-cardinalities/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T061: Seal the statements that close countable sets, version 0
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T011, T010, lean-categories 015 T20078, lean-categories 015 T20073, lean-categories 015 T20072, lean-categories 015 T20023, lean-categories 015 T20085, T28020
Paths: tests/fixed/045-countable-sets/**, tests/checked/CountableSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 045.countable, 045.forget-to-sets, 045.closure, 045.finite-limits, 045.cardinality, 045.no-canonical-enumeration, 005.to-countable, 005.countable-triangle, 046.forget-to-countable, 046.forget-triangle
Category: 045-countable-sets
Proves: countability is a property; no enumeration is chosen by it

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/countable-actions-v0.cas`
- `tests/category-versions/mixed-products-v2.cas`: `mixed_products.countable_lift`
- `tests/spike/enumeration.cas`: `spike.N26.residues`, `spike.N26.pairs`

An object is a set for which some injection into ℕ exists. The injection is not part of the object. Morphisms are all functions.

1. `countable-actions-v0`, f = (0↦0, 1↦1, 2↦1) : Fin(3) → Fin(2), g the transposition: the functor FiniteSets → CountableSets keeps the carriers (3 and 2 elements) and sends g ∘ f to the composite of the images; its underlying map is (0↦1, 1↦0, 2↦0). f is not injective, and it is a morphism.
2. The functor from enumerated sets forgets the enumeration: Fin(3) with its usual ranking goes to the set Fin(3), and the map q = (0↦0, 1↦1, 2↦1) between enumerated sets goes to q.
3. The product of the two countable sets has 6 elements, and the pair (id, f) has projections id and f after forgetting to Sets. The product with the empty set is empty. The empty product has 1 element, and the unique maps to it satisfy v ∘ f = u.
4. `mixed-products-v2`: Fin(2) × ℤ is a countable set with ℵ₀ elements, with both projection equations for h = (0↦−3, 1↦7).
5. |ℤ/6| = 6 and |(ℤ/3)²| = 9.
6. New: ℤ, ℚ and every finite product of them are countable; ℕ → {0,1}, i.e. 2^ℕ, is not.

File `tests/fixed/045-countable-sets/acceptance-v0.cas`:

```cas
let Z := ℤ in CountableSets
let Q := ℚ in CountableSets
let U := CountableToSets()
test countable_sets_v0.named "Countable infinite sets and their product":
  assert |Z| = ℵ₀
  assert |Product(Z, Q).obj()| = ℵ₀
  assert view Z along U = ℤ
  assert |Product(Z, Fin(0) in CountableSets).obj()| = 0
```

File `tests/fixed/045-countable-sets/refused/acceptance-v0-power-set.cas`, refused as invalid: The set of subsets of ℕ has 2^ℵ₀ elements (Cantor), so it is not an object of CountableSets.

```cas
let P := 𝒫(ℕ) in CountableSets
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/045-countable-sets/acceptance-v0.cas	pass	default	-
tests/fixed/045-countable-sets/refused/acceptance-v0-power-set.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CountableSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CountableSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/045-countable-sets/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/045-countable-sets/acceptance-v0.cas` prints `pass tests/fixed/045-countable-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T062: Seal the statements that close enumerated sets, version 0
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T061, lean-categories 015 T20074, lean-categories 015 T20068, lean-categories 015 T20069, T28020
Paths: tests/fixed/046-enumerated-sets/**, tests/checked/EnumeratedSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 046.enumeration, 046.rank, 046.nth, 046.from-encoding, 046.realized-positions, 046.singleton, 046.integers-traversal, 046.rationals-traversal, 046.change-of-enumeration, 046.forget-to-sets
Category: 046-enumerated-sets
Proves: a chosen enumeration with rank and position inverse to one another

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-encoded-positions-v0.cas`
- `tests/spike/enumeration.cas`: `spike.N25.integer_three`, `spike.N25.integer_four`, `spike.N25.integer_inverse`, `spike.N25.rational_two`, `spike.N25.rational_three`, `spike.N25.rational_inverse`
- `tests/spike/negative/unrealized-encoded-position.cas`, refused as invalid
- `tests/spike/negative/noninjective-encoding.cas`, refused as invalid
- `tests/spike/negative/unselected-enumeration.cas`, refused as invalid

1. The chosen enumeration of ℤ is 0, −1, 1, −2, 2, …: position 3 is −2, position 4 is 2, and the rank of −2 is 3. In general position 2k is k and position 2k + 1 is −(k + 1).
2. The chosen enumeration of ℚ has −1/2 at position 2 and 1 at position 3, and the rank of −1/2 is 2.
3. A finite set with an injective encoding e = (0↦5, 1↦2) : Fin(2) → ℕ: the realized positions are exactly {2, 5}, so 0 and 3 are not positions; position 2 is the element 1, position 5 is the element 0; rank and position are inverse to one another in both directions. The realized positions are the image of e. They are not the interval {0, 1}, and replacing the encoding by ranks 0, 1 is a different object.
4. A decoder that answers at a position outside the image does not make that position realized: for the one-element set encoded at 2 with a decoder that is constant, the realized positions are {2} and not ℕ.
5. Rejected: `unrealized-encoded-position` (position 3 of the encoding above), `noninjective-encoding` (two elements with one code), `unselected-enumeration` (the position of an element in a set for which no enumeration was chosen).
6. New: two enumerations of the same set are different objects, and the change between them is a permutation of positions.

File `tests/fixed/046-enumerated-sets/acceptance-v0.cas`:

```cas
let I := RankedIntegers()
let X := Fin(3) in Sets
let r := {0 ↦ 2, 1 ↦ 0, 2 ↦ 1} : X → X
let ri := {0 ↦ 1, 1 ↦ 2, 2 ↦ 0} : X → X
let E := RankedFin(3)
let F := RankedFinite(X, CoreMap(X, X, r, ri))
test enumerated_sets_v0.integers "Positions 0..6 are 0, -1, 1, -2, 2, -3, 3":
  assert I[0] = 0 in ℤ
  assert I[5] = -3 in ℤ
  assert I[6] = 3 in ℤ
  assert I.indexOf(10) = 20
  assert I.indexOf(-10) = 19
test enumerated_sets_v0.two_rankings "F lists 2, 0, 1; E lists 0, 1, 2":
  assert F[0] = 2 in X
  assert F[1] = 0 in X
  assert F.indexOf(2) = 0
  assert E.indexOf(F[0]) = 2
let Y := Fin(1) in Sets
let c := {0 ↦ 2} : Y → ℕ
let G := EncodedFinite(Y, c)
test enumerated_sets_v0.singleton "Only position 2 is realized":
  assert |RealizedPositions(G)| = 1
  assert 2 ∈ RealizedPositions(G)
  assert 0 ∉ RealizedPositions(G)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/046-enumerated-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/EnumeratedSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/EnumeratedSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/046-enumerated-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/046-enumerated-sets/acceptance-v0.cas` prints `pass tests/fixed/046-enumerated-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T158: Seal the statements that close countable sets, version 1
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T061, T234, lean-categories 015 T20078, lean-categories 015 T20072, lean-categories 015 T20073, T28020
Paths: tests/fixed/045-countable-sets/**, tests/checked/CountableSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, FR-014, SC-001
Catalogue items: 045.countable, 045.closure, 045.countable-colimits, 045.cardinality, 045.countably-infinite-unique, 046.finite-support-traversal
Category: 045-countable-sets
Proves: polynomials and coordinate modules over countable rings are countable

### Write
The statements already exist in the files below, except those marked as new.

- `tests/spike/enumeration.cas`: `spike.N26.matrices`, `spike.N26.polynomials`, `spike.N26.vectors`
- `tests/spike/negative/uncountable-refinement.cas`, refused as invalid

1. |Mat₂(ℤ/3)| = 3⁴ = 81. |ℚ[x]| = ℵ₀: a polynomial is a finite sequence of rationals, and the constants embed ℚ. |ℚ³| = ℵ₀.
2. For the integral lattices of `b0-formed-positives` the module ℤ² has ℵ₀ elements and ℤ⁰ has 1 element. Those tests need bilinear forms and are run by T042; the statements on the modules alone are repeated below.
3. Rejected before any computation: `uncountable-refinement`, the claim that ℝ is an object of CountableSets.
4. New: a finite power is countable, and a countable power of a two-element set is not; the exponent decides. A countably infinite set is isomorphic to ℕ, but no isomorphism is chosen.

File `tests/fixed/045-countable-sets/acceptance-v1.cas`:

```cas
test countable_sets_v1.modules "Rank zero gives one element, positive rank over ℤ gives ℵ₀":
  assert |ℤ^0| = 1
  assert |ℤ²| = ℵ₀
  assert |ℤ[x]| = ℵ₀
  assert |(ℤ/2)[x]| = ℵ₀
test countable_sets_v1.finite_support_against_all "Polynomials are finite sequences, power series are all sequences":
  assert |ℤ[x]| ≠ |ℤ[[x]]|
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/045-countable-sets/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CountableSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CountableSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/045-countable-sets/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/045-countable-sets/acceptance-v1.cas` prints `pass tests/fixed/045-countable-sets/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T133: Seal the statements that close enumerated sets with monotone maps
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T062, T131, lean-categories 015 T20131, lean-categories 015 T20075, lean-categories 015 T20076, lean-categories 015 T20079, lean-categories 015 T20071, T20141
Paths: tests/fixed/067-enumerated-monotone-sets/**, tests/checked/EnumeratedMonotoneSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 067.monotone-map, 067.to-enumerated, 067.to-linear-orders, 067.order-route, 067.order-equivalence, 067.rigid, 067.count-monotone-maps, 046.induced-order, 046.rank
Category: 067-enumerated-monotone-sets
Proves: an enumeration orders a set; maps that respect ranks

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/ordered-cardinals-ordinals-v0.cas`: `ordered_rankings.selected`, `ordered_rankings.transport`
- `tests/spike/negative/nonmonotone-enumerated-map.cas`, refused as invalid

An object is a set with a chosen enumeration; a morphism is a map f with rank(x) ≤ rank(y) ⇒ rank(f x) ≤ rank(f y).

1. E lists Fin(3) as 0, 1, 2 and R lists it as 2, 1, 0. Position 0 of R is the element 2, and rank and position are inverse to one another. In the order induced by R, 2 ≤ 0 holds; in the order induced by E it fails. One set, two enumerations, two orders.
2. a₁ = r = (0↦2, 1↦1, 2↦0) : E → R is monotone; f = (0↦1, 1↦0, 2↦0) : R → {0,1} is monotone and not injective; their composite is (0↦0, 1↦0, 2↦1). The functors to well-orders and to enumerated sets both send composites to composites, and both routes to sets give the same underlying maps.
3. As a map E → E of enumerated sets r is allowed and keeps its underlying function.
4. Rejected: `nonmonotone-enumerated-map`, the same function r as a monotone map E → E, because rank 0 goes to rank 2 and rank 1 to rank 1.
5. New: the monotone maps from an enumerated set with m elements to one with n elements number (n+m−1 choose m): 10 for m = 3, n = 3.

File `tests/fixed/067-enumerated-monotone-sets/acceptance-v0.cas`:

```cas
let E := RankedFin(3) in EnumeratedMonotoneSets
let T := RankedFin(2) in EnumeratedMonotoneSets
test enumerated_monotone_sets_v0.count "Weakly increasing sequences: 5 choose 3 = 10, 4 choose 3 = 4, 4 choose 2 = 6":
  assert |Hom(E, E)| = 10
  assert |Hom(E, T)| = 4
  assert |Hom(T, E)| = 6
  assert |Aut(E)| = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/067-enumerated-monotone-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/EnumeratedMonotoneSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/EnumeratedMonotoneSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/067-enumerated-monotone-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/067-enumerated-monotone-sets/acceptance-v0.cas` prints `pass tests/fixed/067-enumerated-monotone-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T135: Seal the statements that close quotients of sets
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T174, T175, T234, T007, T013, lean-categories 015 T20089, lean-categories 015 T20086, lean-categories 015 T20087, lean-categories 015 T20088, lean-categories 015 T20012, lean-categories 015 T29007, lean-categories 015 T29005, T20110
Paths: tests/fixed/073-quotients-sets/**, tests/checked/QuotientsSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 073.from-surjection, 073.from-relation, 073.domain, 073.codomain, 073.descend, 073.kernel-pair, 073.relation-comparison, 073.generated-equivalence, 073.class, 073.equivalent, 073.number-of-classes, 073.image-comparison, 073.inclusion-to-arrows, 001.coimage-image, 001.factor-through-mono
Category: 073-quotients-sets
Proves: quotients as surjections; kernel pairs, descent, image and coimage

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-quotient-actions-v0.cas`
- `tests/spike/negative/nonconstant-quotient-descent.cas`, refused as invalid
- `tests/spike/negative/nonimage-mono-factor.cas`, refused as invalid
- `tests/spike/negative/noncommuting-subquotient-span.cas`, refused as invalid

1. The relation on X = {0,1,2,3} generated by 0 ~ 1 and 1 ~ 2 has the 2 classes {0,1,2} and {3}: q(0) = q(2), q(0) ≠ q(3).
2. The kernel pair of q has 3² + 1² = 10 elements; both projections agree after q; the quotient by the kernel pair is isomorphic to the first quotient by mutually inverse maps that commute with both projections.
3. t : Y = {0,1,2} → T identifies 0 and 1. For f = (0↦0, 1↦1, 2↦0, 3↦2) and g = (0↦2, 1↦2, 2↦2, 3↦0) : X → Y the maps t ∘ f and t ∘ g are constant on the classes of q and descend to u and v with u ∘ q = t ∘ f, v ∘ q = t ∘ g, u(q(0)) = t(0), v(q(0)) = t(2), so u ≠ v. The squares (f, u) and (g, v) are two morphisms q → t.
4. Image of z = (0↦1, 1↦1, 2↦2, 3↦1) : X → Y: 2 elements; its kernel pair has 3² + 1² = 10 elements; the quotient by the kernel pair has 2 elements and maps isomorphically to the image, compatibly with both projections; the class of 2 is not the class of 0.
5. The image presented by j = (0↦2, 1↦1) : {0,1} → Y: z = j ∘ k₀ with k₀(0) = 1, k₀(2) = 0, and the two presentations of the image are isomorphic by the factors of one through the other.
6. A subquotient is a span X₀ ← X → Q with a mono and a surjection. For sx = x + 1 : X → {0,…,4}, sy = (0↦3, 1↦1, 2↦0) : Y → {0,…,3} and amb = (0↦2, 1↦3, 2↦1, 3↦3, 4↦0), the triple (amb, f, u) is a morphism of spans: amb ∘ sx = sy ∘ f and u ∘ q = t ∘ f.
7. Rejected: `nonconstant-quotient-descent`, `nonimage-mono-factor`, `noncommuting-subquotient-span`.
8. New: a set with 3 elements has 5 partitions, and parity on Fin(5) gives classes of sizes 3 and 2, kernel pair with 9 + 4 = 13 elements.

File `tests/fixed/073-quotients-sets/acceptance-v0.cas`:

```cas
let X := Fin(5) in Sets
let Y := Fin(2) in Sets
let q := {0 ↦ 0, 1 ↦ 1, 2 ↦ 0, 3 ↦ 1, 4 ↦ 0} : X → Y
let K := Pullback(q, q)
let C := Coequalizer(K.leg(0), K.leg(2))
let c := C.leg(1)
let d := C.factor(q)
test quotients_sets_v0.parity "Classes {0,2,4} and {1,3}":
  assert |K.obj()| = 13
  assert |C.obj()| = 2
  assert c(0) = c(4)
  assert c(0) ≠ c(1)
  assert d ∘ c = q
  assert d.is_bijective()
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/073-quotients-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/QuotientsSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/QuotientsSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/073-quotients-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/073-quotients-sets/acceptance-v0.cas` prints `pass tests/fixed/073-quotients-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T014: Seal the statements that close Boolean algebras, version 0
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T007, T013, T268, lean-categories 015 T20141, lean-categories 015 T20140, lean-categories 015 T20034, lean-categories 015 T20142, lean-categories 015 T20031, T20158
Paths: tests/fixed/007-boolean-algebras/**, tests/checked/BooleanAlgebras.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 007.boolean-algebra, 007.power-set, 007.complement, 007.meet-join-difference, 007.symmetric-difference, 007.subset-relation, 006.preimage, 006.direct-image, 006.to-boolean-algebras, 006.whole
Category: 007-boolean-algebras
Proves: the Boolean algebra of subsets; preimage preserves it, direct image does not

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-boolean-algebra-v0.cas`
- `tests/category-versions/sets-v1.cas`: `sets_v1.union`, `sets_v1.intersection`, `sets_v1.difference`

1. `finite-boolean-algebra-v0`, X = {0,1,2,3}, A = {0,1}, B = {1,2}, T = X, E = ∅: the whole subset is {0,1,2,3}; A ∪ B = {0,1,2}; A ∩ B = {1}; A ∖ B = {0}; A △ B = {0,2}; the complement C = T ∖ A = {2,3}, with A ∪ C = T and A ∩ C = E; A ⊆ B is false; A ⊆ A ∪ B; T ∖ E = T.
2. For q : X → Y = {0,1}, x ↦ x mod 2, the preimage is a morphism of Boolean algebras 𝒫(Y) → 𝒫(X) whose underlying map is the preimage map: q⁻¹(Y ∖ {0}) = X ∖ q⁻¹({0}); q⁻¹({1}) = {1,3}; q⁻¹(Y) = X; q⁻¹(∅) = ∅. The assignment is contravariant: for the transposition s of Y, (s ∘ q)⁻¹ = q⁻¹ ∘ s⁻¹, and (s ∘ q)⁻¹({0}) = {1,3}.
3. Direct image is not a morphism of Boolean algebras: {0} ∩ {2} = ∅ has image ∅, while q({0}) ∩ q({2}) = {0}.
4. `sets-v1`: |X ∪ Y| = 4, |X ∩ Y| = 1, |X ∖ Y| = 1 for X = {a,b} and Y = {b,c,d}. No complement in the infinite set of all symbols is computed or claimed.
5. New: distributivity and both De Morgan laws on a concrete triple.

File `tests/fixed/007-boolean-algebras/acceptance-v0.cas`:

```cas
let X := Fin(4) in Sets
let A := {0, 1} in 𝒫(X)
let B := {1, 2} in 𝒫(X)
let C := {2, 3} in 𝒫(X)
let T := WholeSubset(X)
test boolean_algebras_v0.distributive "Both sides are {1, 2}":
  assert B ∩ (A ∪ C) = (B ∩ A) ∪ (B ∩ C)
  assert B ∩ (A ∪ C) = {1, 2} in 𝒫(X)
test boolean_algebras_v0.de_morgan "A ∪ B = {0,1,2} and A ∩ B = {1}":
  assert T \ (A ∪ B) = (T \ A) ∩ (T \ B)
  assert T \ (A ∪ B) = {3} in 𝒫(X)
  assert T \ (A ∩ B) = (T \ A) ∪ (T \ B)
  assert T \ (A ∩ B) = {0, 2, 3} in 𝒫(X)
test boolean_algebras_v0.ring "Symmetric difference is associative, and A △ A is empty":
  assert (A △ B) △ C = A △ (B △ C)
  assert A △ A = {} in 𝒫(X)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/007-boolean-algebras/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/BooleanAlgebras.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/BooleanAlgebras.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/007-boolean-algebras/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/007-boolean-algebras/acceptance-v0.cas` prints `pass tests/fixed/007-boolean-algebras/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T015: Seal the statements that close partial orders, version 0
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T007, lean-categories 015 T20028, lean-categories 015 T20105, lean-categories 015 T20106, lean-categories 015 T20107, lean-categories 015 T20110, lean-categories 015 T20108, lean-categories 015 T20104, T29074
Paths: tests/fixed/008-partial-orders/**, tests/checked/PartialOrders.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 008.poset, 008.monotone-map, 008.le, 008.dual, 008.upper-bounds, 008.supremum, 008.product, 008.subposet, 008.embedding, 008.isomorphism, 008.limit, 008.colimit, 008.coproduct, 008.forget-to-sets, preorders.antisymmetrization
Category: 008-partial-orders
Proves: relations given by tables; monotone maps, limits and colimits of finite orders

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-partial-orders-v0.cas`
- `tests/acceptance/extensions/rx01-selected-orders.cas`
- `tests/spike/negative/invalid-partial-order-table.cas`, refused as invalid
- `tests/spike/negative/nonmonotone-order-map.cas`, refused as invalid
- `tests/spike/negative/order-isomorphism-not-reflecting.cas`, refused as invalid
- `tests/spike/negative/order-factor-outside-image.cas`, refused as invalid
- `tests/spike/negative/non-equalizing-order-factor.cas`, refused as invalid
- `tests/spike/negative/non-coequalizing-order-factor.cas`, refused as invalid

P is {0,1,2} with 0 ≤ 1 and 0 ≤ 2 only; Q is the chain 0 ≤ 1; m = (0↦0, 1↦1, 2↦1) : P → Q.

1. In P, 0 ≤ 1 holds and 1 ≤ 2, 2 ≤ 1 fail. {1,2} has no upper bound and so no least upper bound; its greatest lower bound is 0; the least upper bound of ∅ is 0.
2. The dual order has 1 ≤ 0 and not 0 ≤ 1; the dual of m has the same underlying function.
3. P × Q has 6 elements; (id, m) factors with projections id and m; the factor of the projections is the identity.
4. The subset {2, 0} of P with labels 0 ↦ 2, 1 ↦ 0 carries the induced order 1 ≤ 0. The constant map with value 2 factors through it, and the factor of the inclusion is the identity.
5. The identity of {0,1} from the discrete order to the chain is monotone and bijective. It is neither an order embedding nor an order isomorphism, because 0 ≤ 1 holds only in the target. The inclusion of item 4 is an order embedding.
6. The equalizer of m and (0↦0, 1↦0, 2↦1) is {0, 2} with 0 ≤ 2, isomorphic to the order of item 4 by mutually inverse factors.
7. The coequalizer of the points 0 and 2 of the chain 0 < 1 < 2 < 3 has the 2 classes {0,1,2} and {3}: [0] ≤ [1] ≤ [2] = [0] forces [1] = [0]. The map (0,0,0↦0, 3↦1) descends to an isomorphism with the chain of two elements.
8. The pullback of m and the constant map 1 : Q → Q is {1,2} × Q with 4 elements, where 1 and 2 are incomparable; the comparison with the product of the discrete order on two elements and Q is an isomorphism.
9. The empty product has 1 element and the empty coproduct 0 elements, with unique maps from and to Q.
10. `rx01-selected-orders`: Fin(5) with its usual and with its reversed order has 5 elements in both cases; 0 ≤ 1 holds in the first and fails in the second.
11. Rejected: a table that is not a partial order, a map that is not monotone, the inverse of the map of item 5 as a monotone map, a factor through a subposet that misses a value, and factors through an equalizer or a coequalizer that do not satisfy the equation.
12. New: divisors of 12 under divisibility.

File `tests/fixed/008-partial-orders/acceptance-v0.cas`:

```cas
let X := Fin(6) in Sets
let D := PartialOrder(X, {(0,0),(1,1),(2,2),(3,3),(4,4),(5,5),(0,1),(0,2),(0,3),(0,4),(0,5),(1,3),(1,4),(1,5),(2,4),(2,5),(3,5),(4,5)})
test partial_orders_v0.divisors "0..5 stand for 1,2,3,4,6,12: gcd(4,6) = 2, lcm(2,3) = 6, lcm(4,6) = 12":
  assert (3 ≤ 4 in D) = false
  assert (4 ≤ 3 in D) = false
  assert GreatestLowerBound(D, {3, 4}) = 1 in D
  assert LeastUpperBound(D, {1, 2}) = 4 in D
  assert LeastUpperBound(D, {3, 4}) = 5 in D
  assert |UpperBounds(D, {1, 2})| = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/008-partial-orders/acceptance-v0.cas	pass	default	-
tests/acceptance/extensions/rx01-selected-orders.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/PartialOrders.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/PartialOrders.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/008-partial-orders/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/008-partial-orders/acceptance-v0.cas` prints `pass tests/fixed/008-partial-orders/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T016: Seal the statements that close linear orders, version 0
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T015, lean-categories 015 T20044, lean-categories 015 T20113, lean-categories 015 T20114, lean-categories 015 T20105, lean-categories 015 T20106, T29074
Paths: tests/fixed/009-linear-orders/**, tests/checked/LinearOrders.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 009.linear-order, 009.forget-to-partial-orders, 009.forget-to-sets, 009.compare, 009.dual, 009.finite-chain, 009.finite-classification, 009.isomorphism, 008.monotone-map, 008.strict-order-equivalence
Category: 009-linear-orders
Proves: total orders, monotone maps that identify points, the dual and its square

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-linear-orders-v0.cas`
- `tests/acceptance/extensions/rx01-selected-orders.cas`
- `tests/spike/negative/non-total-linear-order.cas`, refused as invalid

L is {0,1,2} with 2 < 0 < 1; M is the chain 0 < 1; N is the reversed chain 1 < 0; a = (0↦0, 1↦1, 2↦0) : L → M and b = (0↦1, 1↦0) : M → N.

1. In L, 2 < 0 holds and 0 < 2 fails; in the partial order of L, 2 ≤ 1 holds and 1 ≤ 2 fails. The order is the given relation and not the order of the labels.
2. a is monotone and identifies 2 and 0, which are strictly ordered; 0 < 0 fails in M. Monotone maps preserve ≤ and need not preserve <.
3. The two routes linear orders → sets and linear orders → partial orders → sets agree by an isomorphism with identity components, natural for b ∘ a = (0↦1, 1↦0, 2↦1); its two composites with the inverse are identities.
4. The dual functor keeps the direction of maps and their underlying functions: in the dual of L, 0 < 2 holds; the dual of b ∘ a is dual(b) ∘ dual(a). The comparison of an order with its double dual is the identity on elements, natural for a and invertible.
5. The empty order is total and has 0 elements.
6. The weak relation of the partial order underlying a linear order L is the weak relation of L, for every L at once. No equality of strict relations is claimed from this.
7. `rx01-selected-orders`: 5 elements in both orders on Fin(5); 0 ≤ 1 in the usual order only.
8. Rejected: `non-total-linear-order`, a partial order with two incomparable elements.
9. New: two linear orders with the same finite number of elements are isomorphic by exactly one monotone bijection. Number of monotone maps from a chain of 3 to a chain of 2: 4, given by the number of elements sent to 0.

File `tests/fixed/009-linear-orders/acceptance-v0.cas`:

```cas
let X := Fin(3) in Sets
let L := LinearOrder(X, {(0,0),(1,1),(2,2),(2,0),(0,1),(2,1)})
let C := FinOrder(3)
let M := FinOrder(2)
let u := MonotoneMap(L, C, {0 ↦ 1, 1 ↦ 2, 2 ↦ 0} : X → X)
let v := MonotoneMap(C, L, {0 ↦ 2, 1 ↦ 0, 2 ↦ 1} : X → X)
test linear_orders_v0.rigid "The only isomorphism 2<0<1 to 0<1<2":
  assert v ∘ u = id(L)
  assert u ∘ v = id(C)
  assert |Iso(L, C)| = 1
  assert |Hom(L, M)| = 4
  assert |Hom(M, C)| = 6
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/009-linear-orders/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/LinearOrders.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/LinearOrders.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/009-linear-orders/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/009-linear-orders/acceptance-v0.cas` prints `pass tests/fixed/009-linear-orders/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T085: Seal the statements that close linear orders, version 1
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T268, T016, lean-categories 015 T20119, lean-categories 015 T20114, lean-categories 015 T20113, lean-categories 015 T29011, lean-categories 015 T20001, T28022
Paths: tests/fixed/009-linear-orders/**, tests/checked/LinearOrders.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 009.number-orders, 009.compare, 009.forget-to-partial-orders, 001.approximate-real, 001.number-sets
Category: 009-linear-orders
Proves: exact comparison of rational and algebraic numbers, and proved error bounds

### Write
The statements already exist in the files below, except those marked as new.

- `tests/spike/exact-algebraic.cas`: `spike.N17.error`, `spike.N17.tolerance`, `spike.N17.achieved`, `spike.N17.hundredth`, `spike.N17.rational_input`, `spike.N17.integer_input`, `spike.N21.negative_abs`, `spike.N21.abs`
- `tests/acceptance/factorization.cas`: `factorization.approximation`

1. The order of ℝ on exact algebraic numbers: 1 < √2, so |1 − √2| = √2 − 1, and |√2| = √2.
2. An approximation of a real number a with rational tolerance ε > 0 returns a rational v and a bound δ with |v − a| < δ ≤ ε. For a = √2: ε = 10⁻¹⁰ and ε = 1/100; for a = 1/3: ε = 1/3; for a = 3: ε = 1/100. The returned value is not fixed; its error is what is asserted.
3. |√2 − 1.4142135623| < 10⁻¹⁰, because √2 = 1.41421356237….
4. New: comparisons that a rounded value could get wrong.

File `tests/fixed/009-linear-orders/acceptance-v1.cas`:

```cas
test linear_orders_v1.close_rationals "99/70 squared is 9801/4900 > 2; 140/99 squared is 19600/9801 < 2":
  assert 140/99 < √2
  assert √2 < 99/70
  assert 140/99 < 99/70
test linear_orders_v1.integers "The order of the integers restricted from the reals":
  assert -3 < -2
  assert (2 < 2) = false
  assert 2 ≤ 2
  assert √2 + √3 < √10
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/009-linear-orders/acceptance-v1.cas	pass	default	-
tests/acceptance/factorization.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/LinearOrders.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/LinearOrders.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/009-linear-orders/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/009-linear-orders/acceptance-v1.cas` prints `pass tests/fixed/009-linear-orders/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T088: Seal the statements that close partial orders, version 1
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T268, T015, T085, lean-categories 015 T20118, lean-categories 015 T20112, lean-categories 015 T20107, lean-categories 015 T20106, lean-categories 015 T20032, T28022
Paths: tests/fixed/008-partial-orders/**, tests/checked/PartialOrders.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 008.number-orders, 008.divisibility-order, 008.product, 008.le, 006.inclusion
Category: 008-partial-orders
Proves: number orders and divisibility as partial orders

### Write
The statements already exist in the files below, except those marked as new.

- `tests/spike/exact-algebraic.cas`: `spike.N07.nonrational_real`, `spike.N07.nonintegral_rational`, `spike.N07.integer_real`, `spike.N07.rational_complex`, `spike.N07.natural_integer`
- `tests/acceptance/numbers.cas`: `numbers.containments`, `numbers.containments.transitive`

1. Inclusion order of the number sets as subsets of ℂ: ℕ ⊆ ℤ ⊆ ℚ ⊆ ℝ ⊆ ℂ; ℝ ⊆ ℚ and ℚ ⊆ ℤ fail, by √2 and by 1/2.
2. New: the usual orders of ℤ, ℚ and ℝ agree along the inclusions. On positive integers divisibility is a partial order that is not total: 2 and 3 are incomparable, their meet is 1 and their join is 6. On nonzero integers divisibility is only a preorder, because 2 and −2 divide one another. The complex numbers carry no order compatible with ring operations, and none is asserted.

File `tests/fixed/008-partial-orders/acceptance-v1.cas`:

```cas
let D := DivisibilityOrder(ℕ⁺)
test partial_orders_v1.divisibility "4 = gcd(8,12) and 24 = lcm(8,12)":
  assert 2 ≤ 6 in D
  assert (2 ≤ 3 in D) = false
  assert (3 ≤ 2 in D) = false
  assert GreatestLowerBound(D, {8, 12}) = 4 in D
  assert LeastUpperBound(D, {8, 12}) = 24 in D
let P := Product(FinOrder(3) in PartialOrders, FinOrder(3) in PartialOrders)
test partial_orders_v1.componentwise "(1,2) and (2,1) are incomparable in the product order":
  assert (1, 1) ≤ (2, 1) in P.obj()
  assert ((1, 2) ≤ (2, 1) in P.obj()) = false
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/008-partial-orders/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/PartialOrders.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/PartialOrders.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/008-partial-orders/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/008-partial-orders/acceptance-v1.cas` prints `pass tests/fixed/008-partial-orders/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T131: Seal the statements that close well-ordered sets
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T016, T085, lean-categories 015 T20120, lean-categories 015 T20116, lean-categories 015 T20117, lean-categories 015 T20113, lean-categories 015 T20125, T20141
Paths: tests/fixed/065-well-ordered-sets/**, tests/checked/WellOrderedSetsInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 065.is-well-ordered, 065.forget-to-linear-orders, 065.least-element, 065.finite-and-omega-isomorphisms, 065.initial-segment, 009.finite-chain, 068.cardinality
Category: 065-well-ordered-sets
Proves: finite chains and ℕ as well-orders, with least elements

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/ordered-cardinals-ordinals-v0.cas`: `ordered_cardinals.finite_order_type`, `ordered_cardinals.rank`, `ordered_cardinals.reverse_order_type`, `ordered_cardinals.named_natural_order`

1. The chain of 5 elements has order type 5; the element at position 3 has rank 3; the reversed chain also has order type 5.
2. The usual order of ℕ is a well-order of type ω; 2 ≤ 5 holds and 5 ≤ 2 fails in it.
3. New: least elements of nonempty subsets, and an order that is not a well-order: ℤ with its usual order has no least element.

File `tests/fixed/065-well-ordered-sets/acceptance-v0.cas`:

```cas
let N := ℕ in WellOrderedSets
let C := FinOrder(5) in WellOrderedSets
let R := ReverseFinOrder(5) in WellOrderedSets
test well_ordered_sets_v0.least "Least elements depend on the order, not on the labels":
  assert LeastElement(N, {n ∈ ℕ | n^2 ≥ 20}) = 5 in N
  assert LeastElement(C, {1, 3}) = 1 in C
  assert LeastElement(R, {1, 3}) = 3 in R
```

File `tests/fixed/065-well-ordered-sets/refused/acceptance-v0-integers.cas`, refused as invalid: The set of all integers has no least element, so the usual order of ℤ is not a well-order.

```cas
let Z := ℤ in WellOrderedSets
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/065-well-ordered-sets/acceptance-v0.cas	pass	default	-
tests/fixed/065-well-ordered-sets/refused/acceptance-v0-integers.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/WellOrderedSetsInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/WellOrderedSetsInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/065-well-ordered-sets/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/065-well-ordered-sets/acceptance-v0.cas` prints `pass tests/fixed/065-well-ordered-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T132: Seal the statements that close isomorphisms of well-ordered sets
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T131, T134, lean-categories 015 T20126, lean-categories 015 T20123, lean-categories 015 T20114, T20141
Paths: tests/fixed/066-core-well-ordered-sets/**, tests/checked/CoreWellOrderedSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 066.core-isomorphism, 066.inclusion, 066.at-most-one-arrow, 066.order-type, 009.isomorphism
Category: 066-core-well-ordered-sets
Proves: at most one isomorphism between well-orders; order type as a functor

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/ordered-cardinals-ordinals-v0.cas`: `ordered_cardinals.actual_reverse_comparison`, `ordered_rankings.core`

1. The unique isomorphism from the reversed chain on Fin(5) to the usual chain sends 0 to 4, and its inverse sends 4 to 0.
2. On Fin(3) with the usual order Q and the order P in which 2 < 1 < 0, the map r = (0↦2, 1↦1, 2↦0) and its inverse r give mutually inverse isomorphisms Q ≅ P, and the order-type functor sends this isomorphism to the identity arrow 3 ≤ 3.
3. The order-type functor is defined on isomorphisms. A monotone map does not give an inequality of order types: the map from the chain of 3 elements to the chain of 1 element is monotone and 3 ≤ 1 is false.
4. New: automorphisms of a well-order are trivial, and well-orders of different type are not isomorphic.

File `tests/fixed/066-core-well-ordered-sets/acceptance-v0.cas`:

```cas
let C3 := FinOrder(3) in WellOrderedSets
let C2 := FinOrder(2) in WellOrderedSets
let N := ℕ in WellOrderedSets
test core_well_ordered_sets_v0.rigid "One automorphism; no isomorphism between different types":
  assert |Iso(C3, C3)| = 1
  assert |Iso(C3, C2)| = 0
  assert |Aut(N)| = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/066-core-well-ordered-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CoreWellOrderedSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CoreWellOrderedSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/066-core-well-ordered-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/066-core-well-ordered-sets/acceptance-v0.cas` prints `pass tests/fixed/066-core-well-ordered-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T134: Seal the statements that close ordinals
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T009, T131, lean-categories 015 T20128, lean-categories 015 T20124, lean-categories 015 T20127, lean-categories 015 T20125, lean-categories 015 T20063, T20141
Paths: tests/fixed/068-ordinals/**, tests/checked/OrdinalsInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 068.ordinal, 068.le, 068.addition, 068.multiplication, 068.exponentiation, 068.natural-sum, 068.natural-product, 068.sum-to-natural-sum, 068.cardinality, 068.cantor-normal-form, 004.order
Category: 068-ordinals
Proves: ordinary and natural arithmetic of ordinals, and their cardinals

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/ordered-cardinals-ordinals-v0.cas`: `ordinals.ordinary_left`, `ordinals.ordinary_right`, `ordinals.natural_product`, `ordinals.natural_distinction`, `ordinals.power`, `ordinals.cardinal_power`, `ordinals.natural_arrow_actions`, `ordinals.cardinal_arrow_action`

Convention: α · β is β copies of α one after another, so 2 · ω = ω and ω · 2 = ω + ω.

1. 2 · ω = ω; ω < ω · 2; the natural (Hessenberg) product is commutative: 2 ⊗ ω = ω ⊗ 2 = ω · 2, which differs from 2 · ω.
2. ω < ω^2, and the cardinal of ω^2 is ℵ₀.
3. Natural sum and product act on inequalities. (2 ≤ ω) ⊕ (1 ≤ 2) = (3 ≤ ω + 2); (ω ≤ ω + 1) ⊕ (2 ≤ 2) = (ω + 2 ≤ ω + 3); (2 ≤ ω) ⊗ (1 ≤ 2) = (2 ≤ ω · 2); (ω ≤ ω + 1) ⊗ (2 ≤ 2) = (ω · 2 ≤ ω · 2 + 2). Both operations preserve composition. With three factors, (2 ≤ ω) ⊕ (1 ≤ 2) ⊕ (2 ≤ 2) = (5 ≤ ω + 4) and the product is (4 ≤ ω · 4). The empty sum is the identity of 0 and the empty product the identity of 1.
4. The cardinal functor sends 2 ≤ ω to 2 ≤ ℵ₀ and ω ≤ ω + 1 to the identity of ℵ₀, although ω < ω + 1, and it preserves the composite.
5. New: ordinary sum is not commutative and not equal to the natural sum; one Cantor normal form computation.

File `tests/fixed/068-ordinals/acceptance-v0.cas`:

```cas
let w := FirstInfiniteOrdinal()
let one := Ordinal(1)
let two := Ordinal(2)
let a := OrdinalSum(w, one)
test ordinals_v0.sum "1 + ω = ω < ω + 1, and the natural sum of 1 and ω is ω + 1":
  assert OrdinalSum(one, w) = w
  assert w < a
  assert NaturalOrdinalSum(one, w) = a
test ordinals_v0.product "(ω+1)·2 = ω·2+1, 2·(ω+1) = ω+2, (ω+1)⊗2 = ω·2+2":
  assert OrdinalProduct(a, two) = OrdinalSum(OrdinalProduct(w, two), one)
  assert OrdinalProduct(two, a) = OrdinalSum(w, two)
  assert NaturalOrdinalProduct(a, two) = OrdinalSum(OrdinalProduct(w, two), two)
test ordinals_v0.power "2^ω = ω is the supremum of 2^n, whereas the cardinal 2^ℵ₀ is uncountable":
  assert OrdinalPower(two, w) = w
  assert OrdinalCardinal(OrdinalPower(two, w)) = ℵ₀ in Cardinalities
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/068-ordinals/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/OrdinalsInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/OrdinalsInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/068-ordinals/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/068-ordinals/acceptance-v0.cas` prints `pass tests/fixed/068-ordinals/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T017: Seal the statements that close magmas
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T266, lean-categories 015 T20153, lean-categories 015 T20129, lean-categories 015 T20147, lean-categories 015 T20152, lean-categories 015 T20151, lean-categories 015 T20148, T20173
Paths: tests/fixed/010-magmas/**, tests/checked/MagmasInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 010.magma, 010.op, 010.hom, 010.is-associative, 010.is-commutative, 010.free-magma, 010.free-adjunction, 010.table, 010.forget-to-sets, 010.product, 010.hom-set
Category: 010-magmas
Proves: a binary operation as data, homomorphisms, free magmas

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/algebra-v0.cas`: `algebra_v0.magma.product`, `algebra_v0.magma.nonassociativity`, `algebra_v0.monoid.forget`
- `tests/category-versions/free-algebraic-constructions-v0.cas`: `free_magma.tree_shape`
- `tests/acceptance/extensions/rx05-carrier-diamond.cas`: `reconstructed_extensions_20261024.complete.rx05.inherited_cardinality`, `reconstructed_extensions_20261024.complete.rx05.multiplicative_cardinality`, `reconstructed_extensions_20261024.complete.rx05.additive_cardinality`, `reconstructed_extensions_20261024.complete.rx05.operations_distinct`

1. On X = {a,b} the operation x · y = σ(x), with σ the exchange of a and b: a · b = b; (a · a) · a = b · a = a, while a · (a · a) = σ(a) = b, so the operation is not associative.
2. Forgetting a monoid to its semigroup and then to its magma keeps the multiplication: b · b = a for the group operation of two elements.
3. In the free magma on {a,b} the trees (a · b) · a and a · (b · a) are different.
4. The field ℤ/5 has two magmas on one carrier with 5 elements, addition and multiplication; 1 + 1 = 2 and 1 · 1 = 1, so they differ. The routes to sets through both agree (T027).
5. New: homomorphisms. A map h is a homomorphism of the magma of item 1 exactly when h ∘ σ = σ ∘ h, so exactly the identity and σ. Homomorphisms from the free magma on {a,b} to it correspond to the 4 maps {a,b} → X.

File `tests/fixed/010-magmas/acceptance-v0.cas`:

```cas
let X := {"a", "b"}
let flip := {("a","a") ↦ "b", ("a","b") ↦ "b", ("b","a") ↦ "a", ("b","b") ↦ "a"} : X × X → X
let M := Magma(X, flip)
let F := FreeMagma(X)
test magmas_v0.hom "Commuting with the exchange of a and b":
  assert |Hom(M, M)| = 2
  assert |Hom(F, M)| = 4
  assert M.is_commutative() = false
test magmas_v0.product "Componentwise operation on four elements":
  assert |Product(M, M).obj()| = 4
  assert ("a", "b") · ("b", "b") = ("b", "a") in Product(M, M).obj()
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/010-magmas/acceptance-v0.cas	pass	default	-
tests/acceptance/extensions/rx05-carrier-diamond.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/MagmasInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/MagmasInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/010-magmas/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/010-magmas/acceptance-v0.cas` prints `pass tests/fixed/010-magmas/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T018: Seal the statements that close semigroups
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T017, lean-categories 015 T20158, lean-categories 015 T20130, lean-categories 015 T20156, lean-categories 015 T20129, lean-categories 015 T20152, T20179
Paths: tests/fixed/011-semigroups/**, tests/checked/Semigroups.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 011.semigroup, 011.forget-to-magmas, 011.free-semigroup, 011.free-adjunction, 011.natural-idempotent-order, 011.fold, 010.is-associative, 010.is-commutative
Category: 011-semigroups
Proves: associativity as a condition on a table; free semigroups as nonempty words

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/algebra-v0.cas`: `algebra_v0.semigroup.product`, `algebra_v0.semigroup.associativity`, `algebra_v0.semigroup.noncommutative`
- `tests/category-versions/free-algebraic-constructions-v0.cas`: `free_semigroup.associative_word`
- `tests/spike/negative/nonassociative-semigroup.cas`, refused as invalid

1. The left-zero operation x · y = x on {a,b}: b · a = b; (a · b) · b = a · (b · b) = a; it is not commutative, because a · b = a and b · a = b.
2. In the free semigroup on {a,b}, (a · b) · a = a · (b · a): both are the word aba.
3. Rejected: `nonassociative-semigroup`, the table of T017 as a semigroup.
4. New: every element of the left-zero semigroup is idempotent, and every map is an endomorphism, so there are 4; the free semigroup on one element is the positive integers under addition.

File `tests/fixed/011-semigroups/acceptance-v0.cas`:

```cas
let X := {"a", "b"}
let left := {("a","a") ↦ "a", ("a","b") ↦ "a", ("b","a") ↦ "b", ("b","b") ↦ "b"} : X × X → X
let S := Semigroup(X, left)
let T := FreeSemigroup({"x"})
let x := FreeUnit(T)("x")
test semigroups_v0.left_zero "x·y = x is respected by every map":
  assert "a" · "a" = "a" in S
  assert "b" · "b" = "b" in S
  assert |Hom(S, S)| = 4
test semigroups_v0.one_generator "x·x² = x²·x, and no word is empty, so x ≠ x²":
  assert x · (x · x) = (x · x) · x
  assert x ≠ x · x
  assert |T| = ℵ₀
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/011-semigroups/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Semigroups.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Semigroups.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/011-semigroups/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/011-semigroups/acceptance-v0.cas` prints `pass tests/fixed/011-semigroups/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T019: Seal the statements that close monoids
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T018, lean-categories 015 T20188, lean-categories 015 T20144, lean-categories 015 T20159, lean-categories 015 T20160, lean-categories 015 T20161, lean-categories 015 T20130, T20212
Paths: tests/fixed/012-monoids/**, tests/checked/Monoids.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 012.monoid, 012.one, 012.power, 012.free-monoid, 012.free-adjunction, 012.word-letters, 012.units, 012.forget-to-semigroups, 012.fold, 020.multiplicative-monoid, 011.semigroup
Category: 012-monoids
Proves: units, free monoids as words, and the multiplicative monoid of a ring

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/algebra-v0.cas`: `algebra_v0.monoid.unit`, `algebra_v0.monoid.product`, `algebra_v0.monoid.forget`, `algebra_v0.monoid.commutative`
- `tests/category-versions/free-algebraic-constructions-v0.cas`: `free_monoid.word_order`, `free_monoid.empty_index`
- `tests/session/ring-arithmetic.cas`

1. On {a,b} with a as unit and b · b = a: a · b = b, b · b = a, and the monoid is commutative.
2. In the free monoid on {a,b} the words ab and ba differ; the free monoid on the empty set has 1 element.
3. Arithmetic through the multiplicative monoid of a ring: 2 · 3 = 6 in ℤ and 2 · 3 = 1 in ℤ/5. Through the additive group: 2 + 3 = 5 in ℤ, 2 + 3 = 0 in ℤ/5, −2 = 3 in ℤ/5, 2 − 3 = 4 in ℤ/5. Distributivity 3 · (4 + 5) = 3 · 4 + 3 · 5 in ℤ/7, both 6.
4. New: a homomorphism of monoids must preserve the unit. The constant map 0 of the multiplicative monoid of ℤ/6 preserves products and not the unit. The map x ↦ 3x of ℤ/6 preserves products, because 9 = 3, and also not the unit. Units of ℤ/6 are 1 and 5.

File `tests/fixed/012-monoids/acceptance-v0.cas`:

```cas
let M := view (ZMod(6) in Rings) along «fun.rings.multiplicative_monoid»()
let F := FreeMonoid({"a", "b"})
let N := Monoid({"a", "b"}, {("a","a") ↦ "a", ("a","b") ↦ "b", ("b","a") ↦ "b", ("b","b") ↦ "a"} : {"a", "b"} × {"a", "b"} → {"a", "b"}, "a")
test monoids_v0.units "1 and 5 are invertible modulo 6; 3 is idempotent":
  assert |Units(M)| = 2
  assert 5 · 5 = 1 in M
  assert 3 · 3 = 3 in M
test monoids_v0.free "Two free choices of images: 2^2 = 4 and 6^2 = 36":
  assert |Hom(F, N)| = 4
  assert |Hom(F, M)| = 36
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/012-monoids/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Monoids.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Monoids.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/012-monoids/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/012-monoids/acceptance-v0.cas` prints `pass tests/fixed/012-monoids/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T021: Seal the statements that close additive magmas
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T017, lean-categories 015 T20166, lean-categories 015 T20165, lean-categories 015 T20129, T20189
Paths: tests/fixed/014-additive-magmas/**, tests/checked/AdditiveMagmas.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 014.additive-magma, 014.add, 014.multiplicative, 014.carrier-cell, 014.forget-to-sets, 010.magma, 020.additive-group
Category: 014-additive-magmas
Proves: additive notation is a separate category equivalent to magmas

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/algebra-v0.cas`: `algebra_v0.additive_magma.sum`
- `tests/acceptance/extensions/rx05-carrier-diamond.cas`: `reconstructed_extensions_20261024.complete.rx05.additive_cardinality`, `reconstructed_extensions_20261024.complete.rx05.addition`, `reconstructed_extensions_20261024.complete.rx05.additive_map_sample`

The categories of magmas and of additive magmas are isomorphic by renaming the operation. The renaming is an explicit functor, because a ring gives two different magmas.

1. For the operation x + y = σ(x) on {a,b}, with σ the exchange: a + b = b.
2. The additive route of ℤ/5 has 5 elements, 1 + 1 = 2, and the reduction ℤ → ℤ/5 sends 7 to 2 along it.
3. `ring-arithmetic`, run by T019, uses the additive route for 2 + 3 = 5 in ℤ and 2 + 3 = 0 in ℤ/5.
4. New: the renaming functor keeps the carrier and turns + into ·.

File `tests/fixed/014-additive-magmas/acceptance-v0.cas`:

```cas
let X := {"a", "b"}
let flip := {("a","a") ↦ "b", ("a","b") ↦ "b", ("b","a") ↦ "a", ("b","b") ↦ "a"} : X × X → X
let A := AdditiveMagma(X, flip)
let M := Magma(X, flip)
let B := view A along «fun.additive_magmas.to_magmas»()
test additive_magmas_v0.renaming "The same table with two notations":
  assert "a" + "a" = "b" in A
  assert "a" · "a" = "b" in B
  assert B = M
  assert |A| = 2
```

File `tests/fixed/014-additive-magmas/refused/acceptance-v0-notation.cas`, refused as invalid: No multiplication is selected on an additive magma, so a product of its elements has no reading.

```cas
let X := {"a", "b"}
let flip := {("a","a") ↦ "b", ("a","b") ↦ "b", ("b","a") ↦ "a", ("b","b") ↦ "a"} : X × X → X
let A := AdditiveMagma(X, flip)
"a" · "b" in A
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/014-additive-magmas/acceptance-v0.cas	pass	default	-
tests/fixed/014-additive-magmas/refused/acceptance-v0-notation.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/AdditiveMagmas.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/AdditiveMagmas.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/014-additive-magmas/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/014-additive-magmas/acceptance-v0.cas` prints `pass tests/fixed/014-additive-magmas/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T022: Seal the statements that close additive semigroups
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T018, T021, lean-categories 015 T20168, lean-categories 015 T20167, lean-categories 015 T20130, T20189
Paths: tests/fixed/015-additive-semigroups/**, tests/checked/AdditiveSemigroups.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 015.additive-semigroup, 015.forget-to-additive-magmas, 015.multiplicative, 015.route-cell, 015.fold, 011.semigroup
Category: 015-additive-semigroups
Proves: associative addition, with one meaning of a sum of three terms

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/algebra-v0.cas`: `algebra_v0.additive_semigroup.sum`
- `tests/acceptance/extensions/rx05-carrier-diamond.cas`: `reconstructed_extensions_20261024.complete.rx05.additive_cardinality`, `reconstructed_extensions_20261024.complete.rx05.addition`

1. For the left-zero operation x + y = x on {a,b}: b + a = b.
2. ℤ/5 through its additive route has 5 elements and 1 + 1 = 2 there.
3. New: a sum of three terms does not depend on the brackets, but depends on the order in a semigroup that is not commutative. The two routes additive semigroups → magmas (renaming first, or forgetting associativity first) agree.

File `tests/fixed/015-additive-semigroups/acceptance-v0.cas`:

```cas
let X := {"a", "b"}
let left := {("a","a") ↦ "a", ("a","b") ↦ "a", ("b","a") ↦ "b", ("b","b") ↦ "b"} : X × X → X
let S := AdditiveSemigroup(X, left)
test additive_semigroups_v0.associative "The first term is the sum":
  assert ("b" + "a") + "a" = "b" + ("a" + "a") in S
  assert "b" + "a" + "a" = "b" in S
  assert ("a" + "b" = "b" + "a" in S) = false
```

File `tests/fixed/015-additive-semigroups/refused/acceptance-v0-associativity.cas`, refused as invalid: (a + a) + a = a and a + (a + a) = b for this table, so it is not an additive semigroup.

```cas
let X := {"a", "b"}
let flip := {("a","a") ↦ "b", ("a","b") ↦ "b", ("b","a") ↦ "a", ("b","b") ↦ "a"} : X × X → X
let S := AdditiveSemigroup(X, flip)
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/015-additive-semigroups/acceptance-v0.cas	pass	default	-
tests/fixed/015-additive-semigroups/refused/acceptance-v0-associativity.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/AdditiveSemigroups.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/AdditiveSemigroups.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/015-additive-semigroups/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/015-additive-semigroups/acceptance-v0.cas` prints `pass tests/fixed/015-additive-semigroups/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T023: Seal the statements that close additive monoids
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T019, T022, lean-categories 015 T20170, lean-categories 015 T20169, lean-categories 015 T20144, T20189
Paths: tests/fixed/016-additive-monoids/**, tests/checked/AdditiveMonoids.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 016.additive-monoid, 016.zero, 016.sum, 016.multiplicative, 016.route-cell, 016.forget-to-additive-semigroups, 012.monoid, 020.additive-group
Category: 016-additive-monoids
Proves: addition with zero, finite sums in a fixed order

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/algebra-v0.cas`: `algebra_v0.additive_monoid.zero`
- `tests/acceptance/numbers.cas`: `numbers.integers.sum`, `numbers.zmod5.sum`, `numbers.rationals.sum`
- `tests/acceptance/extensions/rx05-carrier-diamond.cas`: `reconstructed_extensions_20261024.complete.rx05.addition`, `reconstructed_extensions_20261024.complete.rx05.additive_map_sample`

1. On {a,b} with zero a and b + b = a: a + b = b.
2. 2 + 3 = 5 in ℤ and in ℚ; 2 + 3 = 0 in ℤ/5; 1 + 1 = 2 in ℤ/5. The reduction ℤ → ℤ/5 is a homomorphism of additive monoids and sends 7 to 2.
3. New: the empty sum is zero in every additive monoid; ℕ is an additive monoid in which only 0 has a negative; the free monoid on one element is ℕ by the length of a word.

File `tests/fixed/016-additive-monoids/acceptance-v0.cas`:

```cas
let N := ℕ in AdditiveMonoids
let X := {"a", "b"}
let xor := {("a","a") ↦ "a", ("a","b") ↦ "b", ("b","a") ↦ "b", ("b","b") ↦ "a"} : X × X → X
let C := AdditiveMonoid(X, xor, "a")
let E := {} in 𝒫(ℕ)
test additive_monoids_v0.sums "Empty sum, a sum of three terms, and the zero of the displayed monoid":
  assert ∑_{n ∈ E} n = 0 in N
  assert 2 + 3 + 4 = 9 in N
  assert "b" + "b" = "a" in C
  assert "b" + "a" = "b" in C
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/016-additive-monoids/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/AdditiveMonoids.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/AdditiveMonoids.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/016-additive-monoids/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/016-additive-monoids/acceptance-v0.cas` prints `pass tests/fixed/016-additive-monoids/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T025: Seal the statements that close additive commutative monoids
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T023, lean-categories 015 T20176, lean-categories 015 T20175, lean-categories 015 T20170, lean-categories 015 T20171, T20196
Paths: tests/fixed/018-additive-commutative-monoids/**, tests/checked/AdditiveCommutativeMonoids.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 018.additive-commutative-monoid, 018.finite-sum, 018.forget-to-additive-monoids, 018.route-cell, 016.sum, 021.commutative-monoid
Category: 018-additive-commutative-monoids
Proves: a sum over a finite set needs commutativity, not an order of the set

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/numbers.cas`: `numbers.integers.sum`, `numbers.rationals.sum`
- `tests/spike/finite-sets.cas`: `spike.F16.sum`, `spike.F16.empty_sum`, `spike.F16.sum_squares`, `spike.F16.rational_sum`
- `tests/acceptance/composed.cas`: `composed.root_sum`

A sum over a finite set S of a function S → A is defined when A is commutative, because S has no chosen order.

1. 2 + 3 = 5 in ℤ and ℚ.
2. Over A = {1,2,3}: Σ a = 6, Σ a² = 14. Over ∅ the sum is 0. Over {1/2, 1/3}: 5/6.
3. The sum of the three roots of x³ − 2x + 1 in ℂ, counted with multiplicity, is 0, the negative of the coefficient of x². It needs the factorization over ℂ and prints `gap` until that is delivered.
4. New: a sum over a set that is written in another order or with a repetition is the same; a sum over a disjoint union is the sum of the two sums; reindexing along a bijection does not change a sum.

File `tests/fixed/018-additive-commutative-monoids/acceptance-v0.cas`:

```cas
let A := {1, 2, 3} in 𝒫(ℤ)
let B := {3, 1, 2, 1} in 𝒫(ℤ)
let C := {10, 20} in 𝒫(ℤ)
test additive_commutative_monoids_v0.order_free "B = A as a set, so 1 is counted once":
  assert ∑_{a ∈ B} a = ∑_{a ∈ A} a
test additive_commutative_monoids_v0.union "6 + 30 = 36":
  assert ∑_{a ∈ A ∪ C} a = 36
  assert ∑_{a ∈ A ∪ C} a = ∑_{a ∈ A} a + ∑_{a ∈ C} a
test additive_commutative_monoids_v0.reindex "a ↦ 4 - a permutes {1, 2, 3}":
  assert ∑_{a ∈ A} (4 - a)^2 = ∑_{a ∈ A} a^2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/018-additive-commutative-monoids/acceptance-v0.cas	pass	default	-
tests/acceptance/composed.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/AdditiveCommutativeMonoids.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/AdditiveCommutativeMonoids.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/018-additive-commutative-monoids/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/018-additive-commutative-monoids/acceptance-v0.cas` prints `pass tests/fixed/018-additive-commutative-monoids/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T028: Seal the statements that close commutative monoids
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T019, T025, lean-categories 015 T20218, lean-categories 015 T20171, lean-categories 015 T20172, lean-categories 015 T20173, lean-categories 015 T29018, lean-categories 015 T20241, T29096
Paths: tests/fixed/021-commutative-monoids/**, tests/checked/CommutativeMonoidsInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 021.commutative-monoid, 021.forget-to-monoids, 021.forget-to-sets, 021.unordered-product, 021.biproduct, 021.limit, 021.divisibility, 021.gcd-lcm, 021.factorization, 021.irreducible-and-prime, 021.free-commutative-monoid, 022.multiplicative-commutative-monoid
Category: 021-commutative-monoids
Proves: products over finite sets; factorization as a unit times a finite multiset

### Write
The statements already exist in the files below, except those marked as new.

- `tests/spike/finite-sets.cas`: `spike.F16.product`, `spike.F16.empty_product`, `spike.F16.double_product`
- `tests/spike/arithmetic.cas`: `spike.N06.product`, `spike.N05.product`, `spike.N05.support`

A product over a finite set needs a commutative monoid, because the set carries no order. The multiplicative monoid of a commutative ring is commutative, and the two ways from commutative rings to monoids, through rings and through commutative monoids, agree.

1. Over A = {1,2,3}: Π a = 6 and Π 2a = 48. Over ∅ the product is 1.
2. In the nonzero integers under multiplication: −12 = (−1) · 2² · 3 and 360 = 2³ · 3² · 5; the prime divisors of 360 are 2, 3, 5, and the product of the unit and of the primes with multiplicity gives the element back.
3. New: binary products and binary coproducts of commutative monoids agree (C₂ × C₃ is the coproduct), which fails for monoids. Divisibility in ℕ under multiplication: gcd(12, 18) = 6, lcm(12, 18) = 36, and 6 · 36 = 12 · 18 = 216.

File `tests/fixed/021-commutative-monoids/acceptance-v0.cas`:

```cas
let C2 := ZMod(2) in AdditiveCommutativeMonoids
let C3 := ZMod(3) in AdditiveCommutativeMonoids
let P := Product(C2, C3)
let Q := Coproduct(C2, C3)
let B := {3, 1, 2, 1} in 𝒫(ℤ)
test commutative_monoids_v0.biproduct "Six elements in both constructions":
  assert |P.obj()| = 6
  assert |Q.obj()| = 6
  assert |Hom(P.obj(), Q.obj())| = 6
test commutative_monoids_v0.set_product "B = {1,2,3} as a set":
  assert ∏_{a ∈ B} a = 6 in ℤ
test commutative_monoids_v0.gcd_lcm "216 = 6·36":
  assert gcd(12, 18) = 6
  assert gcd(12, 18) * 36 = 12 * 18 in ℤ
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/021-commutative-monoids/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CommutativeMonoidsInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CommutativeMonoidsInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/021-commutative-monoids/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/021-commutative-monoids/acceptance-v0.cas` prints `pass tests/fixed/021-commutative-monoids/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T020: Seal the statements that close groups, version 0
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T019, T007, lean-categories 015 T20199, lean-categories 015 T20181, lean-categories 015 T20182, lean-categories 015 T29019, lean-categories 015 T20185, lean-categories 015 T20184, lean-categories 015 T20183, lean-categories 015 T20198, lean-categories 015 T20186, lean-categories 015 T29020, lean-categories 015 T20189, lean-categories 015 T20192, T28030
Paths: tests/fixed/013-groups/**, tests/checked/Groups.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 013.group, 013.homomorphism, 013.inverse, 013.free-group, 013.free-adjunction, 013.free-group-element-methods, 013.coproduct, 013.quotient, 013.colimit, 013.limit, 013.kernel, 013.abelianization, 013.hom-set, 013.is-abelian, 013.trivial-group, 040.generated, 040.normal-closure
Category: 013-groups
Proves: free groups and their maps, limits and colimits of groups

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/algebra-v0.cas`: `algebra_v0.group.inverse`, `algebra_v0.group_map.application`, `algebra_v0.group_map.composition`, `algebra_v0.group.abelian`
- `tests/category-versions/free-algebraic-constructions-v0.cas`: `free_group.cancellation`, `free_group.hom_cyclic`, `free_group.hom_symmetric`, `free_group.actual_relabel`, `free_group.distinct_relabel`, `free_group.transpose`, `free_group.transpose_naturality`, `free_group.identity_action`, `group_coproduct.left_factor`, `group_coproduct.right_factor`, `group_coproduct.noncommutativity`, `abelianization.order`, `abelianization.actual_descent`, `group_coequalizer.selected_subgroup`, `group_coequalizer.normal_closure`, `group_coequalizer.free_relation`
- `tests/category-versions/finite-group-limits-v0.cas`
- `tests/spike/negative/noncoequalizing-group-factor.cas`, refused as invalid
- `tests/spike/negative/non-equalizing-group-factor.cas`, refused as invalid
- `tests/spike/negative/noncompatible-group-pullback-factor.cas`, refused as invalid

Notation: C_n is the cyclic group of order n written with residues, S₃ the permutations of {0,1,2}, F(S) the free group on S.

1. The group {a,b} with unit a: b⁻¹ = b; the identity homomorphism sends b to b and is idempotent; the group is abelian.
2. Free groups: (x · y) · y⁻¹ = x in F(a,b); |Hom(F(a,b), C₂)| = 2² = 4; |Hom(F(a,b), S₃)| = 6² = 36. For the relabelings a ↦ c, b ↦ b and a ↦ b, b ↦ c of {a,b} to {b,c} the induced homomorphisms p, p₂ send the generators to the relabeled generators and p(x) ≠ p₂(x). For k = (b↦1, c↦2) into C₃ the extension t has t(b) = 1, t(c) = 2, t(p(x · y⁻¹)) = 2 − 1 = 1, and t ∘ p is the extension of k ∘ relabeling. The identity relabeling induces the identity.
3. Coproduct C₂ * C₂: the fold map restricts to both identities, and the two generators do not commute. Contrast with the abelian coproduct of T157.
4. Abelianization of S₃ has 2 elements; the sign homomorphism factors through it.
5. Coequalizers. For the subgroup {0,2} of C₄ and the trivial map: the quotient identifies 0 and 2, not 0 and 1, and reduction modulo 2 induces an isomorphism with C₂. For the subgroup generated by a transposition of S₃: the quotient is by the normal closure, so it is trivial (1 element), although the subgroup has 3 cosets. For x ↦ x³ and the identity on F(x): the relation is x³ = x, so x² = 1 and the quotient is C₂, with x ≠ 1.
6. Limits. Pullback of sign : S₃ → C₂ and reduction C₄ → C₂: 6 · 4 / 2 = 12 elements; the pair (h, id) with h(1) = (0 1) factors. Pullback of sign and the trivial map C₄ → C₂: A₃ × C₄, also 12 elements, isomorphic to the product of the sign kernel (3 elements) with C₄ by mutually inverse maps. Equalizer of the identity and inversion on C₄: {0,2}. Equalizer of the identity and conjugation by a = (0 1) on S₃: the centralizer {1, a}, a subgroup of order 2 that is not normal, because conjugation by (1 2) moves (0 1) to (0 2).
7. The empty product and the empty coproduct are trivial groups, isomorphic by the unique maps; the composite C₄ → 1 → C₄ is the trivial homomorphism.
8. Rejected: the three files above, each a map that does not satisfy the equation of its universal property.
9. New: a table that is a monoid and not a group, and the order of elements.

File `tests/fixed/013-groups/acceptance-v0.cas`:

```cas
let S3 := Sym(3) in Groups
let Z6 := ZMod(6) in Groups
let C4 := ZMod(4) in Groups
let K := Product(ZMod(2) in Groups, ZMod(2) in Groups)
test groups_v0.hom_counts "From Z6 to S3: elements whose order divides 6, all 6; from C4 to S3: orders 1, 2, so 4; from S3 to Z6: through C2, so 2":
  assert |Hom(Z6, S3)| = 6
  assert |Hom(C4, S3)| = 4
  assert |Hom(S3, Z6)| = 2
test groups_v0.not_isomorphic "Groups of equal order that are not isomorphic":
  assert |Iso(S3, Z6)| = 0
  assert |Iso(K.obj(), C4)| = 0
  assert |Aut(K.obj())| = 6
```

File `tests/fixed/013-groups/refused/acceptance-v0-inverse.cas`, refused as invalid: With 0 in the carrier the multiplication of ℤ/2 has no inverse of 0, so the table is a monoid and not a group.

```cas
let X := Fin(2) in Sets
let m := {(0,0) ↦ 0, (0,1) ↦ 0, (1,0) ↦ 0, (1,1) ↦ 1} : X × X → X
let G := Group(X, m, 1, id(X))
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/013-groups/acceptance-v0.cas	pass	default	-
tests/fixed/013-groups/refused/acceptance-v0-inverse.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Groups.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Groups.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/013-groups/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/013-groups/acceptance-v0.cas` prints `pass tests/fixed/013-groups/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T157: Seal the statements that close abelian groups
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T020, lean-categories 015 T20299, lean-categories 015 T20214, lean-categories 015 T20215, lean-categories 015 T20216, lean-categories 015 T20198, lean-categories 015 T29019, T20338
Paths: tests/fixed/088-abelian-groups/**, tests/checked/AbelianGroups.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 088.abelian-group, 088.forget-to-groups, 088.biproduct, 088.equalizer, 088.coequalizer, 088.free-abelian, 088.hom-group, 088.torsion-subgroup, 013.abelianization, 013.free-adjunction
Category: 088-abelian-groups
Proves: biproducts, quotients and kernels with ℤ summands, abelianization as left adjoint

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/free-algebraic-constructions-v0.cas`: `abelian_coproduct.cardinality`, `abelian_coproduct.commutativity`, `abelian_coproduct.left_factor`, `abelian_coproduct.right_factor`, `abelian_coequalizer.distinct_inputs`, `abelian_coequalizer.equal_composites`, `abelian_coequalizer.same_class`, `abelian_coequalizer.distinct_class`, `abelian_coequalizer.cardinality`, `abelian_coequalizer.descent`, `abelian_coequalizer.iso`, `abelianization.naturality`, `abelianization.selected_quotients`, `abelianization.adjunction`, `abelianization.free_comparison`, `abelianization.free_action`
- `tests/category-versions/mixed-abelian-coequalizer-v0.cas`
- `tests/category-versions/mixed-abelian-equalizer-v0.cas`
- `tests/spike/negative/noncoequalizing-abelian-factor.cas`, refused as invalid
- `tests/spike/negative/non-equalizing-abelian-factor.cas`, refused as invalid

Abelian groups are written with the group operation; residues name the elements of C_n.

1. The coproduct of C₂ with itself has 4 elements, its injections commute, and the fold restricts to both identities.
2. Coequalizer of 0 and x ↦ 2x : C₂ → C₄: the two maps differ; the quotient has 2 elements, identifies 0 and 2, separates 0 and 1; reduction modulo 2 descends to an isomorphism with C₂.
3. Abelianization is left adjoint to the inclusion into groups. For sign : S₃ → C₂, the inclusion i : C₂ → C₄, 1 ↦ 2, and the zero map C₂ → C₄ the units are natural; i and 0 have different images; the abelianization preserves composites and identities. The universal map from the quotient of T020 to this one and back are inverse isomorphisms. Both triangle identities hold, and transposing i ∘ sign to a map S₃^ab → C₄ and back returns i ∘ sign.
4. F(a,b)^ab is the free abelian group on a, b by mutually inverse maps that preserve the generators: the classes of xy and yx agree, the classes of x and y differ. The two relabelings of T020 induce different maps.
5. `mixed-abelian-coequalizer-v0`: in the free abelian group on x, y the maps t ↦ x + 2(x + y) and t ↦ x are different, and their coequalizer is ℤ²/(2,2) ≅ C₂ ⊕ ℤ. The class of x + y has order 2 and is not 0; the class of x is not 0. The isomorphism sends x to (1, t) and y to (0, −t); its inverse is given on both summands; both composites are identities.
6. `mixed-abelian-equalizer-v0`: f(a,n) = 2a + 3n and g(a,n) = n from C₂ ⊕ ℤ to C₄. They agree when 2a + 2n = 0 in C₄, that is a ≡ n modulo 2. The equalizer is generated by (1,1), where the common value is 1 ≠ 0; it is infinite cyclic, and projection to ℤ is an isomorphism. It is not the summand ℤ and not the kernel of f or of g.
7. Rejected: `noncoequalizing-abelian-factor`, `non-equalizing-abelian-factor`.
8. New: Hom(C₄, C₆) has gcd(4,6) = 2 elements; the torsion subgroup of C₂ ⊕ ℤ has 2 elements; the inclusion of abelian groups into groups does not preserve coproducts, by item 1 and C₂ * C₂, which is infinite.

File `tests/fixed/088-abelian-groups/acceptance-v0.cas`:

```cas
let C2 := ZMod(2) in AbelianGroups
let C4 := ZMod(4) in AbelianGroups
let Z6 := ZMod(6) in AbelianGroups
let Z := FreeAbelianGroup({"t"})
let B := Coproduct(C2, Z)
test abelian_groups_v0.hom "Elements of Z6 killed by 4: 0 and 3; elements of C4 killed by 6: 0 and 2":
  assert |Hom(C4, Z6)| = 2
  assert |Hom(Z6, C4)| = 2
  assert |Hom(C2, Z)| = 1
test abelian_groups_v0.coproducts "Abelian coproduct finite, free product infinite":
  assert |Coproduct(C2, C2).obj()| = 4
  assert |Coproduct(ZMod(2) in Groups, ZMod(2) in Groups).obj()| = ℵ₀
  assert |B.obj()| = ℵ₀
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/088-abelian-groups/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/AbelianGroups.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/AbelianGroups.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/088-abelian-groups/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/088-abelian-groups/acceptance-v0.cas` prints `pass tests/fixed/088-abelian-groups/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T024: Seal the statements that close additive groups
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T020, T023, lean-categories 015 T20213, lean-categories 015 T20212, lean-categories 015 T20181, T28034
Paths: tests/fixed/017-additive-groups/**, tests/checked/AdditiveGroups.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 017.additive-group, 017.neg, 017.integer-multiple, 017.multiplicative, 017.route-cell, 017.carrier-cell, 017.residue-groups, 013.group
Category: 017-additive-groups
Proves: negation, differences and integer multiples

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/algebra-v0.cas`: `algebra_v0.additive_group.negation`
- `tests/acceptance/numbers.cas`: `numbers.zmod5.negation`, `numbers.zmod5.difference`
- `tests/acceptance/extensions/rx05-carrier-diamond.cas`: `reconstructed_extensions_20261024.complete.rx05.complete_component`, `reconstructed_extensions_20261024.complete.rx05.complete_inverse_component`, `reconstructed_extensions_20261024.complete.rx05.component_left_inverse`, `reconstructed_extensions_20261024.complete.rx05.component_right_inverse`, `reconstructed_extensions_20261024.complete.rx05.additive_map_sample`

1. On {a,b} with zero a: −b = b.
2. −2 = 3 and 2 − 3 = 4 in ℤ/5.
3. The additive route of ℤ/5 and the multiplicative route have the same carrier: the comparison is the identity on the five residues in both directions, and both composites are identities. The reduction ℤ → ℤ/5 sends 7 to 2 on the additive route.
4. New: integer multiples n·x: 7 · 2 = 4 in ℤ/5 and (−3) · 1 = 2; a subtraction that is not defined in ℕ is defined in ℤ.

File `tests/fixed/017-additive-groups/acceptance-v0.cas`:

```cas
let A := ZMod(5) in AdditiveGroups
let Z := ℤ in AdditiveGroups
test additive_groups_v0.multiples "14 = 4 and -3 = 2 modulo 5":
  assert 7 • (2 in A) = 4 in A
  assert (-3) • (1 in A) = 2 in A
  assert -(2 - 3) = 1 in Z
  assert |Hom(A, Z)| = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/017-additive-groups/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/AdditiveGroups.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/AdditiveGroups.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/017-additive-groups/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/017-additive-groups/acceptance-v0.cas` prints `pass tests/fixed/017-additive-groups/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T031: Seal the statements that close isomorphisms of groups
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T020, lean-categories 015 T20206, lean-categories 015 T20202, lean-categories 015 T20203, lean-categories 015 T20187, lean-categories 015 T20183, lean-categories 015 T20198, lean-categories 015 T20188, T28032
Paths: tests/fixed/024-core-groups/**, tests/checked/CoreGroups.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 024.isomorphism, 024.inclusion, 024.automorphism-group, 024.iso-bitorsor, 024.inner-automorphisms, 013.isomorphism, 013.quotient, 013.standard-groups, 012.units
Category: 024-core-groups
Proves: automorphism groups, their transport along an isomorphism, inverses as maps

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx03-cyclic-automorphisms.cas`
- `tests/acceptance/extensions/rx03-complete-automorphism-arrows.cas`

G = ℤ/5ℤ as the quotient group of ℤ by 5ℤ, R = the group of residues modulo 5, e : G → R the comparison.

1. e has a two-sided inverse as a homomorphism. |Aut(G)| = 4.
2. For a unit u of ℤ/5 the automorphism μ_u multiplies by u. μ₂⁻¹ = μ₃, μ₂ μ₃ = μ₃ μ₂ = 1 because 2 · 3 = 6 = 1; μ₂⁴ = 1 because 16 = 1; μ₂² ≠ 1 because 4 ≠ 1.
3. Transport α ↦ e ∘ α ∘ e⁻¹ is an isomorphism Aut(G) → Aut(R); its inverse is the transport along e⁻¹; it preserves inverses; μ₂ transported and transported back is μ₂.
4. As maps: the backward map of μ₂ is the forward map of μ₃; both composites of μ₂ with its inverse are identities; e ∘ μ₂ is z ↦ 2z after e and e ∘ μ₃ is z ↦ 3z after e; the transported automorphisms are z ↦ 2z and z ↦ 3z on R, with inverse e ∘ μ₂⁻¹ ∘ e⁻¹.
5. On classes of integers k: μ₂[k] = [2k] and μ₃[k] = [3k] for all k; μ₂[1] = [2], μ₂[3] = [6] = [1], μ₂⁻¹[2] = [1].
6. New: Aut(S₃) consists of the 6 conjugations; Aut(C₂ × C₂) has 6 elements and is not commutative; Iso(G, H) is empty for groups that are not isomorphic.

File `tests/fixed/024-core-groups/acceptance-v0.cas`:

```cas
let S3 := Sym(3) in Groups
let K := Product(ZMod(2) in Groups, ZMod(2) in Groups).obj()
let C4 := ZMod(4) in Groups
let C8 := ZMod(8) in Groups
test core_groups_v0.orders "All automorphisms of S3 are inner; units modulo 8 are 1, 3, 5, 7":
  assert |Aut(S3)| = 6
  assert |Aut(K)| = 6
  assert Aut(K).is_abelian() = false
  assert |Aut(C8)| = 4
  assert Aut(C8).is_abelian()
test core_groups_v0.torsor "Isomorphisms between isomorphic groups are as many as automorphisms":
  assert |Iso(K, C4)| = 0
  assert |Iso(C8, C8)| = |Aut(C8)|
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/024-core-groups/acceptance-v0.cas	pass	default	-
tests/acceptance/extensions/rx03-cyclic-automorphisms.cas	pass	default	-
tests/acceptance/extensions/rx03-complete-automorphism-arrows.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CoreGroups.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CoreGroups.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/024-core-groups/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/024-core-groups/acceptance-v0.cas` prints `pass tests/fixed/024-core-groups/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T067: Seal the statements that close arrows of groups
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T020, lean-categories 015 T20211, lean-categories 015 T20208, lean-categories 015 T20209, lean-categories 015 T20183, T20235
Paths: tests/fixed/039-arrows-groups/**, tests/checked/ArrowsGroups.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 039.arrow, 039.domain-codomain, 039.kernel, 039.image, 039.cokernel-and-exactness, 039.limits-colimits, 013.kernel, 013.image
Category: 039-arrows-groups
Proves: kernels and images as functors on homomorphisms

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/b0-required-positives.cas`: `groups.kernel.sign_card`, `groups.kernel.trivial_card`, `groups.kernel.identity_card`

1. The kernel of sign : S₃ → C₂ is A₃ with 3 elements; the kernel of the trivial homomorphism S₃ → C₂ has 6 elements; the kernel of id_{S₃} has 1 element.
2. New: a commuting square (u, v) from f to f' induces ker f → ker f'. For f = f' = sign, u = conjugation by a = (0 1) and v = id, the induced map on A₃ exchanges the two 3-cycles, so it is not the identity although v is. The order of the kernel times the order of the image is the order of the source: 3 · 2 = 6.

File `tests/fixed/039-arrows-groups/acceptance-v0.cas`:

```cas
let S3 := Sym(3) in Groups
let C2 := ZMod(2) in Groups
let I := Fin(3) in Sets
let f := sign(3) in Hom(S3, C2)
let a := PermutationPoint(S3, {0 ↦ 1, 1 ↦ 0, 2 ↦ 2} : I → I)
let c := PermutationPoint(S3, {0 ↦ 1, 1 ↦ 2, 2 ↦ 0} : I → I)
let b := PermutationPoint(S3, {0 ↦ 0, 1 ↦ 2, 2 ↦ 1} : I → I)
let U := UnderlyingSet(S3)
let u := GroupMap(S3, S3, {a · a ↦ a · a, a ↦ a, b ↦ a · b · a, a · b · a ↦ b, a · b ↦ b · a, b · a ↦ a · b} : U → U)
let K := Equalizer(f, trivial(S3, C2))
let j := K.leg(0)
let k := K.factor(u ∘ j)
test arrows_groups_v0.square "sign(a x a⁻¹) = sign(x)":
  assert f ∘ u = f
  assert j ∘ k = u ∘ j
  assert k ∘ k = id(K.obj())
  assert k ≠ id(K.obj())
  assert a · c · a = c · c in S3
test arrows_groups_v0.orders "3 · 2 = 6":
  assert |f.ker()| * |f.im()| = |S3|
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/039-arrows-groups/acceptance-v0.cas	pass	default	-
tests/category-versions/b0-required-positives.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ArrowsGroups.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ArrowsGroups.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/039-arrows-groups/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/039-arrows-groups/acceptance-v0.cas` prints `pass tests/fixed/039-arrows-groups/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T068: Seal the coset and subgroup statements that close subgroups
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T067, T135, lean-categories 015 T20210, lean-categories 015 T20189, lean-categories 015 T20190, lean-categories 015 T20191, lean-categories 015 T29021, lean-categories 015 T20192, lean-categories 015 T20205, lean-categories 015 T20183, lean-categories 015 T20196, T20235
Paths: tests/fixed/040-subobjects-groups/**, tests/checked/SubobjectsGroups.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 040.subgroup, 040.domain, 040.ambient, 040.inclusion, 040.membership, 040.generated, 040.cosets, 040.index, 040.double-cosets, 040.normal-subgroup, 040.stabilizer-subgroup, 040.quotient-functor, 013.quotient, 074.stabilizer
Category: 040-subobjects-groups
Proves: left, right and double cosets; only normal subgroups give quotient groups

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-cosets-v0.cas`
- `tests/category-versions/b0-required-positives.cas`: `groups.alternating.three_card`, `groups.abelian.cyclic_three`, `groups.abelian.symmetric_three`
- `tests/spike/negative/nonnormal-group-quotient.cas`, refused as invalid
- `tests/spike/negative/noninvariant-coset-factor.cas`, refused as invalid

In S₃ permutations compose as functions, (ab)(x) = a(b(x)); a = (0 1), b = (1 2), c = aba = (0 2), H = {1,a}, K = {1,b}. A right coset is Hx, a left coset is xH.

1. H has 3 left and 3 right cosets. Hab = Hb and Hba ≠ Hb; baH = bH and abH ≠ bH. The two partitions of S₃ differ because H is not normal.
2. There are 2 double cosets HxK: HK = {1, a, b, ab} with 4 elements and {c, ba} with 2 elements. The projection to double cosets factors through the right cosets of H and through the left cosets of K; c and 1 have different images.
3. For the action of H × K on S₃ by (h,k)·x = h x k⁻¹ the stabilizer of 1 is H ∩ K with 1 element and the stabilizer of c has 2 elements, generated by (a,b), because a c b = c; (a,b) moves 1. Orbit sizes 4/1 = 4 and 4/2 = 2.
4. |A₃| = 3; C₃ is abelian; S₃ is not, because ab ≠ ba.
5. Rejected: `nonnormal-group-quotient`, the quotient group of S₃ by H; `noninvariant-coset-factor`, a map that is not constant on cosets.
6. New: the subgroups of S₃: 6 in total, of which 3 are normal; the index of A₃ is 2, and S₃/A₃ is isomorphic to C₂ by the sign.

File `tests/fixed/040-subobjects-groups/acceptance-v0.cas`:

```cas
let S3 := Sym(3) in Groups
let I := Fin(3) in Sets
let c := PermutationPoint(S3, {0 ↦ 1, 1 ↦ 2, 2 ↦ 0} : I → I)
let a := PermutationPoint(S3, {0 ↦ 1, 1 ↦ 0, 2 ↦ 2} : I → I)
let A := GeneratedSubgroup(S3, {c})
let H := GeneratedSubgroup(S3, {a})
let L := LeftCosets(S3, A)
let R := RightCosets(S3, A)
test subobjects_groups_v0.normal "Left and right cosets of A3 agree: aA = Aa":
  assert |A| = 3
  assert |L.obj()| = 2
  assert L.projection()(a) = L.projection()(a · c)
  assert R.projection()(a) = R.projection()(a · c)
  assert A.is_normal()
  assert H.is_normal() = false
test subobjects_groups_v0.generated "A transposition and a 3-cycle generate S3":
  assert |GeneratedSubgroup(S3, {a, c})| = 6
  assert a ∉ A
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/040-subobjects-groups/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SubobjectsGroups.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SubobjectsGroups.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/040-subobjects-groups/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/040-subobjects-groups/acceptance-v0.cas` prints `pass tests/fixed/040-subobjects-groups/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T026: Seal the statements that close semirings
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T017, T023, lean-categories 015 T20227, lean-categories 015 T20228, lean-categories 015 T20229, lean-categories 015 T29022, lean-categories 015 T20231, T29090
Paths: tests/fixed/019-semirings/**, tests/checked/SemiringsInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 019.additive-monoid, 019.multiplicative-monoid, 019.carrier-agreement, 019.naturals, 019.numeral, 019.sum-and-product, 019.sum-distributes, 019.hom, 019.is-semiring, 019.matrix-semiring, 019.tropical, 020.to-semirings
Category: 019-semirings
Proves: numerals, finite sums and distributivity without subtraction

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/numbers.cas`: `numbers.zmod7.distributive`, `numbers.zmod7.value`, `numbers.integers.sum`, `numbers.rationals.sum`
- `tests/spike/finite-sets.cas`: `spike.F16.sum_squares`, `spike.F16.double_product`

A semiring has an addition with zero and a multiplication with unit, the multiplication distributes over the addition, and 0 · x = x · 0 = 0. No element needs a negative.

1. 3 · (4 + 5) = 3 · 4 + 3 · 5 = 6 in ℤ/7, and 2 + 3 = 5 in ℤ and in ℚ, computed in the underlying semiring of the ring.
2. A finite sum of products: over {1,2,3}, Σ a² = 14; a finite product of multiples: Π 2a = 2 · 4 · 6 = 48.
3. New: ℕ is a semiring and 1 has no negative in it. A finite sum distributes: c · Σ a = Σ c · a. The two functors to monoids have the same underlying set. For every semiring S there is exactly one homomorphism ℕ → S, and it sends n to the numeral n. The coefficient of x² in (1 + x)³ is 3.

File `tests/fixed/019-semirings/acceptance-v0.cas`:

```cas
let N := ℕ in Semirings
let F := ZMod(5) in Semirings
let A := {1, 2, 3} in 𝒫(ℕ)
test semirings_v0.distributes "4·(1+2+3) = 4+8+12 = 24":
  assert 4 * ∑_{a ∈ A} a = ∑_{a ∈ A} 4*a in N
  assert ∑_{a ∈ A} 4*a = 24 in N
test semirings_v0.initial "A homomorphism from ℕ is determined by the image of 1":
  assert |Hom(N, F)| = 1
  assert 7 = 2 in F
test semirings_v0.absorbs "Zero absorbs and one is the unit of multiplication":
  assert 0 * 7 = 0 in N
  assert 1 * 7 = 7 in N
test semirings_v0.coefficient "(1+x)^3 = 1+3x+3x^2+x^3":
  assert (1 + x)^3 = 1 + 3x + 3x^2 + x^3 in ℕ[x]
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/019-semirings/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SemiringsInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SemiringsInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/019-semirings/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/019-semirings/acceptance-v0.cas` prints `pass tests/fixed/019-semirings/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T027: Seal the statements that close rings, exact arithmetic
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T026, T020, T024, lean-categories 015 T20240, lean-categories 015 T20231, lean-categories 015 T20232, lean-categories 015 T20233, lean-categories 015 T20234, lean-categories 015 T20279, T20312
Paths: tests/fixed/020-rings/**, tests/checked/RingsInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 020.hom, 020.additive-group, 020.multiplicative-monoid, 020.carrier-agreement, 020.no-additive-multiplicative-cell, 020.forget-to-sets, 020.integers, 020.numeral, 020.operations, 020.units, 020.nilpotent-elements, 020.idempotents, 020.characteristic, 022.residue-ring
Category: 020-rings
Proves: the two operations of a ring are read along two functors with one carrier

### Write
The statements already exist in the files below, except those marked as new.

- `tests/session/ring-arithmetic.cas`
- `tests/acceptance/extensions/rx05-carrier-diamond.cas`
- `tests/acceptance/numbers.cas`: `numbers.integers.sum`, `numbers.zmod5.sum`, `numbers.zmod5.product`, `numbers.zmod5.negation`, `numbers.zmod5.difference`, `numbers.zmod7.distributive`, `numbers.zmod7.value`, `numbers.rationals.sum`

1. Exact arithmetic: 2 + 3 = 5 and 2 · 3 = 6 in ℤ; 2 + 3 = 0, 2 · 3 = 1, −2 = 3 and 2 − 3 = 4 in ℤ/5; 3 · (4 + 5) = 3 · 4 + 3 · 5 = 6 in ℤ/7; 2 + 3 = 5 in ℚ.
2. A ring R has an additive group and a multiplicative monoid. For ℤ/5 both carriers have 5 elements, and so has the underlying set of the ring. The comparison of the two carriers is the identity on residues in both directions, and both composites are identities.
3. The operations differ on one carrier: 1 + 1 = 2 and 1 · 1 = 1 in ℤ/5. No natural transformation relates the additive group to the multiplicative monoid through the carrier identity.
4. The reduction ℤ → ℤ/5 is a homomorphism of rings. The square formed by the carrier comparisons of ℤ and ℤ/5 and the two images of the reduction commutes as a whole map, and the reduction sends 7 to 2 along both routes.
5. New: the units of ℤ/12 are 1, 5, 7, 11; its nilpotent elements are 0 and 6; its idempotents are 0, 1, 4, 9. Exactly one homomorphism ℤ → ℤ/12 exists and none exists from ℤ/5 to ℤ/12, because 5 · 1 ≠ 0 in ℤ/12.

File `tests/fixed/020-rings/acceptance-v0.cas`:

```cas
let Z := ℤ in Rings
let R := ZMod(12) in Rings
let S := ZMod(5) in Rings
test rings_v0.units "φ(12) = 4":
  assert |Units(R)| = 4
  assert 5*5 = 1 in R
  assert 7*7 = 1 in R
  assert 11*11 = 1 in R
test rings_v0.nilpotent "6 is nonzero and 6^2 = 36 = 0":
  assert 6 ≠ 0 in R
  assert 6*6 = 0 in R
test rings_v0.idempotent "4^2 = 16 = 4, 9^2 = 81 = 9, 4·9 = 0, 4+9 = 1":
  assert 4*4 = 4 in R
  assert 9*9 = 9 in R
  assert 4*9 = 0 in R
  assert 4 + 9 = 1 in R
test rings_v0.homs "A homomorphism of rings preserves 1":
  assert |Hom(Z, R)| = 1
  assert |Hom(R, S)| = 0
  assert |Hom(S, R)| = 0
  assert |Hom(R, ZMod(4) in Rings)| = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/020-rings/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/RingsInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/RingsInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/020-rings/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/020-rings/acceptance-v0.cas` prints `pass tests/fixed/020-rings/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T029: Seal the statements that close commutative rings, localization
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T027, T028, lean-categories 015 T20281, lean-categories 015 T29035, lean-categories 015 T20241, lean-categories 015 T20279, lean-categories 015 T29034, lean-categories 015 T20280, lean-categories 015 T20298, lean-categories 015 T20236, T29113
Paths: tests/fixed/022-commutative-rings/**, tests/checked/CommutativeRings.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 022.to-rings, 022.multiplicative-commutative-monoid, 022.monoid-square, 022.residue-ring, 022.localization, 022.principal-localization, 022.quotient, 022.coproduct, 022.divides, 023.integers-in-fractions, 020.inverse-morphism
Category: 022-commutative-rings
Proves: the localization at an element with its two universal factors

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/localization-maps-v0.cas`
- `tests/acceptance/extensions/rx05-carrier-diamond.cas`: `reconstructed_extensions_20261024.complete.rx05.whole_map_naturality`, `reconstructed_extensions_20261024.complete.rx05.multiplicative_map_sample`
- `tests/acceptance/extensions/rx06-reindexing.cas`: `reconstructed_extensions_20261024.complete.rx06.action_two_three`, `reconstructed_extensions_20261024.complete.rx06.action_five_one`
- `tests/acceptance/numbers.cas`: `numbers.zmod5.product`, `numbers.gcd`
- `tests/spike/negative/nonunit-localization-factor.cas`, refused as invalid

1. ℤ[1/5] with i : ℤ → ℤ[1/5]. The map ℤ → ℚ factors as u ∘ i and the map ℤ → ℤ/2 factors as v ∘ i, since 5 is invertible in ℚ and is 1 in ℤ/2. For a = i(5)⁻¹: u(a) = 1/5 and v(a) = 1, because 1 is its own inverse in ℤ/2.
2. v is not injective: i(2) ≠ 0 but v(i(2)) = 0. The factor to ℤ/2 therefore does not pass through ℚ.
3. ℤ[1/0] is the zero ring: 0 = 1 in it, and i(1) = 0.
4. Rejected: `nonunit-localization-factor`, a factorization of ℤ → ℤ/5 through ℤ[1/5]: 5 is 0 in ℤ/5, not a unit.
5. The reduction ℤ → ℤ/5 on products, with 7 ↦ 2, and the action of ℤ on ℤ/5 through it: 2 • 3 = 6 = 1 and 5 • 1 = 0.
6. New: i is an epimorphism of commutative rings although it is not surjective: two homomorphisms from ℤ[1/5] that agree on ℤ agree. Localizing at 5 and at 25 gives the same subring. ℤ/2 ⊗ ℤ/3 = 0, and ℤ[1/5] ⊗ ℤ/2 = ℤ/2.

File `tests/fixed/022-commutative-rings/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let F := ZMod(2) in CommutativeRings
let T := ZMod(3) in CommutativeRings
let C := Localization(R, 5 in R)
let D := Localization(R, 25 in R)
let s := C.factor(D.projection())
let t := D.factor(C.projection())
test commutative_rings_v0.same_subring "5 is a unit after inverting 25, as 5·(5/25) = 1":
  assert t ∘ s = id(C.obj())
  assert s ∘ t = id(D.obj())
test commutative_rings_v0.homs "Homomorphisms out of a localization of ℤ are unique if they exist":
  assert |Hom(C.obj(), F)| = 1
  assert |Hom(C.obj(), ZMod(5) in CommutativeRings)| = 0
test commutative_rings_v0.coproduct "3 - 2 = 1 lies in the ideal generated by 2 and 3":
  assert |Coproduct(F, T).obj()| = 1
  assert |Coproduct(C.obj(), F).obj()| = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/022-commutative-rings/acceptance-v0.cas	pass	default	-
tests/acceptance/extensions/rx06-reindexing.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CommutativeRings.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CommutativeRings.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/022-commutative-rings/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/022-commutative-rings/acceptance-v0.cas` prints `pass tests/fixed/022-commutative-rings/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T030: Seal the statements that close fields, rational and prime fields
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T029, lean-categories 015 T20298, lean-categories 015 T20245, lean-categories 015 T20246, lean-categories 015 T29025, T29113
Paths: tests/fixed/023-fields/**, tests/checked/FieldsInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 023.is-field, 023.to-commutative-rings, 023.prime-fields, 023.units-and-inverse, 023.morphisms-are-injective, 023.fraction-field, 023.integers-in-fractions, 020.is-domain
Category: 023-fields
Proves: division by nonzero elements; ℤ/n is a field exactly when n is prime

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/fractions.cas`: `fractions.member`, `fractions.halves`, `fractions.cancel`, `fractions.lowest_terms`
- `tests/acceptance/extensions/rx05-carrier-diamond.cas`: `reconstructed_extensions_20261024.complete.rx05.multiplication`, `reconstructed_extensions_20261024.complete.rx05.multiplicative_map_sample`
- `tests/spike/arithmetic.cas`: `spike.N22.rational_join`, `spike.N23.zero_power`, `spike.N23.reciprocal`, `spike.N23.braced_reciprocal`

1. 7/3 ∈ ℚ; 1/2 + 1/2 = 1; (7/3) · 3 = 7; 6/4 = 3/2; 1 + 1/2 = 3/2; (1/2)⁰ = 1; 1/10² = 1/100.
2. A field is a commutative ring by a functor that forgets nothing. ℤ/5 is a field: 2 · 3 = 1.
3. The tests `fractions.sqrt_member` and `fractions.modulus` of the same file use ℝ and ℂ and belong to T071.
4. New: 3⁻¹ = 1/3 in ℚ and 3⁻¹ = 2 in ℤ/5; every homomorphism of fields is injective, so there is none from ℚ to ℤ/5 and none from ℤ/5 to ℤ/7; ℤ/6 is a commutative ring that is not a field, since 2 · 3 = 0.

File `tests/fixed/023-fields/acceptance-v0.cas`:

```cas
let K := ℚ in Fields
let F := ZMod(5) in Fields
let G := ZMod(7) in Fields
let S := ZMod(6) in CommutativeRings
let three := 3 in ℚˣ
test fields_v0.inverse "The inverse of 3 in two fields":
  assert three⁻¹ = 1/3 in ℚ
  assert 3 * 2 = 1 in F
  assert 1/3 = 2 in F
test fields_v0.maps "A homomorphism of fields preserves the characteristic":
  assert |Hom(K, F)| = 0
  assert |Hom(F, G)| = 0
  assert |Hom(K, K)| = 1
test fields_v0.not_a_field "2 is a zero divisor modulo 6":
  assert 2 * 3 = 0 in S
  assert 2 ≠ 0 in S
  assert 3 ≠ 0 in S
```

File `tests/fixed/023-fields/refused/acceptance-v0-residues-mod-six.cas`, refused as invalid: ℤ/6 has zero divisors, so it is not an object of the category of fields.

```cas
let S := ZMod(6) in Fields
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/023-fields/acceptance-v0.cas	pass	default	-
tests/fixed/023-fields/refused/acceptance-v0-residues-mod-six.cas	refused:invalid	default	-
tests/acceptance/fractions.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FieldsInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FieldsInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/023-fields/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/023-fields/acceptance-v0.cas` prints `pass tests/fixed/023-fields/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T044: Seal the statements that close commutative rings, factorization
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T029, lean-categories 015 T20391, lean-categories 015 T20242, lean-categories 015 T20279, lean-categories 015 T20280, lean-categories 015 T29034, lean-categories 015 T20218, lean-categories 015 T20426, lean-categories 015 T20353, lean-categories 015 T20247, T28077
Paths: tests/fixed/022-commutative-rings/**, tests/checked/CommutativeRings.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 022.polynomial-ring, 022.evaluation, 022.quotient, 022.divides, 022.prime-element, 022.adjoin-root, 022.is-reduced, 022.frobenius, 021.factorization, polynomial-rings.roots-with-multiplicity, polynomial-rings.gcd-over-field, polynomial-rings.degree, integer-ring.integers
Category: 022-commutative-rings
Proves: factorization over ℤ and ℚ with unit and multiplicities; roots over a ring

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/polynomials.cas`: `polynomials.factors`, `polynomials.degree_over_rationals`, `polynomials.no_rational_roots`
- `tests/spike/polynomials.cas`: `spike.P10.factor`, `spike.P10.evaluate`, `spike.P11.coefficient_inclusion`, `spike.P12.integer_roots`, `spike.P12.two_roots`, `spike.P12.half_root`, `spike.P13.support`, `spike.P13.total_multiplicity`, `spike.P13.multiplicity`, `spike.P13.residue_ring_roots`, `spike.P13.residue_ring_multiplicity`, `spike.P13.residue_ring_pointwise`, `spike.P15.factor`, `spike.P15.rational_roots`, `spike.P15.integer_roots`, `spike.P15.rational_factors`, `spike.P15.full_integer_factorization`, `spike.P15.full_rational_factorization`, `spike.P17.unit`, `spike.P17.product`, `spike.P17.one`, `spike.P17.one_factors`, `spike.P17.negative_unit`, `spike.P17.negative_product`, `spike.P17.negative_content`

1. x³ − 2x + 1 = (x − 1)(x² + x − 1) over ℤ and over ℚ. Its only integer root is 1. x² − 3x + 2 has roots 1, 2; 2x − 1 has the root 1/2; x² − 2 has none in ℚ.
2. x⁵ − x⁴ − x³ + x² − 2x + 2 = (x − 1)(x² − 2)(x² + 1) over ℤ and over ℚ, with the single rational root 1; the product of the factors gives the polynomial back in both rings.
3. Units and content: over ℚ, 2x² − 2 has unit 2 and monic factors x − 1 and x + 1; over ℤ, −2x − 2 has unit −1 and the two factors 2 and x + 1; the constant 1 has no factor.
4. (x − 1)² has the root 1 with multiplicity 2. The multiplicity of a root a is the largest k such that (x − a)ᵏ divides the polynomial.
5. Over ℤ/8, which is not a domain, x² − 1 has the four roots 1, 3, 5, 7, each of multiplicity 1, although its degree is 2; 2 is not a root.
6. New: factorization is not preserved by coefficient maps. x² + 1 is irreducible over ℤ, equals (x + 1)² over ℤ/2 and (x + 2)(x + 3) over ℤ/5, and stays irreducible over ℤ/3.

File `tests/fixed/022-commutative-rings/acceptance-v1.cas`:

```cas
let p(x) := x^2 + 1 in ℤ[x]
let p2 := map p to (ℤ/2)[x]
let p3 := map p to (ℤ/3)[x]
let p5 := map p to (ℤ/5)[x]
test commutative_rings_v1.integers "A primitive quadratic without rational roots is irreducible":
  assert (p in ℤ[x] ∖ 0).factors() = {x^2 + 1}
test commutative_rings_v1.mod_two "(x+1)^2 = x^2+2x+1":
  assert p2 = (x + 1)^2 in (ℤ/2)[x]
  assert (p2 in (ℤ/2)[x] ∖ 0).roots().multiplicity(1) = 2
test commutative_rings_v1.mod_three "The squares modulo 3 are 0 and 1, so -1 is not a square":
  assert (p3 in (ℤ/3)[x] ∖ 0).roots().size() = 0
test commutative_rings_v1.mod_five "2·3 = 6 = 1 and 2+3 = 0":
  assert p5 = (x + 2)*(x + 3) in (ℤ/5)[x]
  assert (p5 in (ℤ/5)[x] ∖ 0).root_support() = {2, 3}
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/022-commutative-rings/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CommutativeRings.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CommutativeRings.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/022-commutative-rings/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/022-commutative-rings/acceptance-v1.cas` prints `pass tests/fixed/022-commutative-rings/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T071: Seal the statements that close fields, two presentations of one field
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T030, T044, lean-categories 015 T20418, lean-categories 015 T20349, lean-categories 015 T20417, lean-categories 015 T20350, lean-categories 015 T29034, lean-categories 015 T20236, lean-categories 015 T20422, lean-categories 015 T20423, T28075
Paths: tests/fixed/023-fields/**, tests/checked/FieldsInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 023.simple-extension, 023.embeddings, 023.normal-and-galois, 023.extension-degree, 023.square-root-branches, 023.real-and-complex-fields, 022.adjoin-root, 022.adjoin-root-translation, 022.hom-from-presentation, 020.inverse-morphism, finite-fields.presentation, finite-fields.frobenius, finite-fields.existence-and-uniqueness
Category: 023-fields
Proves: an isomorphism of two presentations is a map that is not the identity on names

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx07-f9-transport.cas`
- `tests/category-versions/ordinary-structured-algebra-v0.cas`: `bimodule.quadratic_generator`, `bimodule.conjugation`, `bimodule.conjugation_involution`
- `tests/acceptance/fractions.cas`: `fractions.sqrt_member`, `fractions.modulus`

A = 𝔽₃[x]/(x² + 1) and B = 𝔽₃[y]/(y² + y + 2) are fields with 9 elements.

1. e : A → B is determined by e(x) = y + 2. It is well defined: (y + 2)² + 1 = y² + 4y + 5 = y² + y + 2 = 0 in characteristic 3. The inverse sends y to x − 2. e(x) ≠ y, so e is not the map that renames x to y. Both composites are identities, and both maps fix every constant.
2. Successive values: u = x + 1 ↦ y; y² = −y − 2 = 2y + 1; back in A this is 2(x − 2) + 1 = 2x − 3 = 2x, and indeed (x + 1)² = x² + 2x + 1 = 2x.
3. Whole maps. For f(c) = x + c on 𝔽₃: e ∘ f = (c ↦ y + 2 + c), its pointwise square is c ↦ (y + 2 + c)², and the inverse sends this to c ↦ (x + c)². The inverse applied to e ∘ f is f. At c = 1 the values are y, 2y + 1 and 2x.
4. In K = ℚ(i), with the selected generator j: j² = −1; the conjugation σ sends j to −j and σ² = 1. This does not use an embedding of K into ℂ.
5. √2 ∈ ℝ and |2 + 2i| = 2√2.
6. New: automorphisms and embeddings. Aut(A) has 2 elements, the identity and the Frobenius map a ↦ a³, which sends x to x³ = −x. There are 2 isomorphisms A → B. ℚ(i) and ℚ(√2) are not isomorphic.

File `tests/fixed/023-fields/acceptance-v1.cas`:

```cas
let A := F9x in Fields
let B := F9y in Fields
let x := generator(A)
let K := QuadraticField(-1) in Fields
let L := QuadraticField(2) in Fields
test fields_v1.frobenius "x^2 = -1, so x^3 = -x":
  assert x^3 = -x in A
  assert x^9 = x in A
  assert x^4 = 1 in A
test fields_v1.automorphisms "The degree of the extension is 2, and it is Galois":
  assert |A| = 9
  assert |Aut(A)| = 2
  assert |Iso(A, B)| = 2
test fields_v1.quadratic "-1 is not a square in ℚ(√2), which has an embedding into ℝ":
  assert |Aut(K)| = 2
  assert |Hom(K, L)| = 0
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/023-fields/acceptance-v1.cas	pass	default	-
tests/acceptance/extensions/rx07-f9-transport.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FieldsInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FieldsInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/023-fields/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/023-fields/acceptance-v1.cas` prints `pass tests/fixed/023-fields/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T063: Seal the statements that close ideals of ℤ
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T027, T067, lean-categories 015 T20364, lean-categories 015 T20276, lean-categories 015 T20277, lean-categories 015 T20278, lean-categories 015 T20363, lean-categories 015 T29036, lean-categories 015 T20300, lean-categories 015 T20403, lean-categories 015 T20301, lean-categories 015 T20404, T20460
Paths: tests/fixed/047-ideals-r/**, tests/checked/IdealsR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, FR-013, SC-001
Catalogue items: 047.ideal, 047.core, 047.containment, 047.membership, 047.to-submodules, 047.cyclic-quotient, 047.zero-and-unit, 047.generated-by, 047.sum, 047.intersection, 047.product, 047.colon, 047.radical, 047.annihilator, 047.is-principal, 047.is-prime, generated-ideals.from-family, generated-ideals.forget-generators, generated-ideals.free-cover-map, generated-ideals.principal-generator, generated-ideals.bezout-relation
Category: 047-ideals-r
Proves: ideals as a partially ordered set; generators as chosen data

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/ideal-generators-v0.cas`: `ideal_v0.image`, `ideal_v0.generator`, `ideal_v0.generating_cover`, `ideal_v0.containment`, `ideal_v0.variadic`, `ideal_v0.permuted`, `ideal_v0.zero`, `ideal_v0.empty`, `ideal_v0.negative`
- `tests/spike/modules.cas`: `spike.R01.annihilator`, `spike.R01.twelve`, `spike.R01.generator_action`, `spike.R01.nonannihilator`

The ideals of ℤ form a partially ordered set under containment, so two ideals are isomorphic exactly when they are equal. A generating family (a₁,…,aₙ) is a map ℤⁿ → ℤ; the ideal is its image. Choosing generators is extra data.

1. (6,10,14) = (2), because each is even and 2 = 2 · 6 − 10. The normalized generator is 2 ≥ 0. The ideal generated by the chosen generators of I is I again.
2. (6) ⊆ (2). gcd(2,4,6) = 2; gcd(14,6,10,6) = 2: order and repetition do not matter; gcd(0,0,0) = 0; the empty gcd is 0; gcd(−6,10,14) = 2.
3. The annihilator of the ℤ-module ℤ/4 is (4): 4 · 1 = 0 and 2 · 1 ≠ 0. The annihilator of ℤ/12 is (12).
4. New, for I = (12) and J = (18): I + J = (6), I ∩ J = (36), IJ = (216), I : J = (2), √I = (6). I ∩ J ≠ IJ because I + J ≠ (1). (0) and (5) are prime ideals; (1) and (6) are not.

File `tests/fixed/047-ideals-r/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let I := PrincipalIdeal(R, 12)
let J := PrincipalIdeal(R, 18)
test ideals_r_v0.sum "6 = 18 - 12":
  assert GeneratedIdeal(R, (12, 18) in ℤ²) = PrincipalIdeal(R, 6)
  assert I + J = PrincipalIdeal(R, 6)
test ideals_r_v0.meet_and_product "lcm(12,18) = 36 and 12·18 = 216":
  assert I ∩ J = PrincipalIdeal(R, 36)
  assert I * J = PrincipalIdeal(R, 216)
  assert I * J ⊆ I ∩ J
  assert I ∩ J ≠ I * J
test ideals_r_v0.colon "18n is a multiple of 12 exactly when n is even":
  assert I.colon(J) = PrincipalIdeal(R, 2)
  assert I.radical() = PrincipalIdeal(R, 6)
test ideals_r_v0.prime "Zero is prime because ℤ is a domain; the unit ideal is not prime":
  assert PrincipalIdeal(R, 0).is_prime()
  assert PrincipalIdeal(R, 5).is_prime()
  assert PrincipalIdeal(R, 6).is_prime() = false
  assert PrincipalIdeal(R, 1).is_prime() = false
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/047-ideals-r/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/IdealsR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/IdealsR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/047-ideals-r/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/047-ideals-r/acceptance-v0.cas` prints `pass tests/fixed/047-ideals-r/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T109: Seal the statements that close ideals of polynomial rings
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T270, T234, T063, T044, lean-categories 015 T20405, lean-categories 015 T20276, lean-categories 015 T20277, lean-categories 015 T20363, lean-categories 015 T20364, lean-categories 015 T20351, lean-categories 015 T20279, lean-categories 015 T29034, lean-categories 015 T20391, lean-categories 015 T20403, lean-categories 015 T20302, lean-categories 015 T20250, T28059
Paths: tests/fixed/groebner-ideals/**, tests/checked/GroebnerIdeals.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 047.membership, 047.quotient-comparison, 047.cyclic-quotient, 047.colon, 047.saturation, 047.radical, 047.intersection, 047.jacobian-ideal, 047.contraction, 047.is-prime, 022.quotient, 022.polynomial-ring, 022.hom-from-presentation, 022.is-reduced, generated-ideals.syzygies, generated-ideals.lift, groebner-ideals.groebner-basis, groebner-ideals.normal-form
Category: groebner-ideals
Proves: membership with coefficients, quotients, saturation and Jacobian ideals

### Write
Every statement is about ideals of a polynomial ring over ℚ. A reduced form depends on the chosen monomial order; the ideal, the quotient ring and membership do not.

1. Membership with a certificate. In ℚ[x,y], I = (x² + y, xy − 1). y² + x = y(x² + y) − x(xy − 1) lies in I. x ∉ I, because an ideal that contains x and xy − 1 contains 1, while I is proper. For the order with x > y the reduced basis is {x + y², y³ + 1}: from x = −y² and xy = 1 follows y³ = −1. The quotient ℚ[x,y]/I has dimension 3, with basis 1, y, y².
2. Relations of a map. The kernel of ℚ[u,v] → ℚ[t], u ↦ t², v ↦ t³, is (u³ − v²), and the map induces an isomorphism of ℚ[u,v]/(u³ − v²) with the subring generated by t² and t³. t is not in this subring.
3. Jacobian ideals. For X = V(x² − y²) the ideal generated by f, 2x, −2y is (x,y): one reduced point. For the cusp y² = x³ the ideal is (y, x²), of colength 2; its radical is (x,y), so the singular point is one point and the singular scheme is not reduced. For xy = 0 it is (x,y). For the parabola y = x² it is (1).
4. Quotients by an ideal and saturation. (x²y, xy²) : (x) = (xy, y²), and the saturation of (x²y, xy²) by (x) is (y), because x²y lies in the ideal. The saturation of (xy) by (x) is (y). The saturation of (x²) by (x) is (1).
5. Intersection and radical. (x) ∩ (y) = (xy); the radical of (x²y³) is (xy); (x², xy) = (x) ∩ (x², y), which is not radical although it contains x².
6. Contraction. The contraction of (y) along ℚ[x] → ℚ[y], x ↦ 1 + y², is (x − 1), as 1 + y² = 1 modulo y.

File `tests/fixed/groebner-ideals/acceptance-v1.cas`:

```cas
let R := ℚ[x,y] in CommutativeRings
let U := ℚ[u,v] in CommutativeRings
let T := ℚ[t] in CommutativeRings
let I := GeneratedIdeal(R, (x^2 + y, x*y - 1) in R²)
let Q := RingQuotient(R, I)
let q := Q.projection()
test groebner_ideals_v1.membership "y(x²+y) - x(xy-1) = y²+x":
  assert y^2 + x ∈ I
  assert y^3 + 1 ∈ I
  assert x ∉ I
  assert I = GeneratedIdeal(R, (x + y^2, y^3 + 1) in R²)
test groebner_ideals_v1.quotient "xy = 1 and y³ = -1 in the quotient":
  assert q(x)*q(y) = 1 in Q.obj()
  assert q(y)^3 = -1 in Q.obj()
let f := PolynomialMap(U, T, {"u" ↦ t^2 in T, "v" ↦ t^3 in T})
test groebner_ideals_v1.kernel "(t²)³ = (t³)²":
  assert f.ker() = PrincipalIdeal(U, u^3 - v^2 in U)
  assert (t in T) ∉ f.im()
let node := GeneratedIdeal(R, (x^2 - y^2, 2x, -2y) in R³)
let cusp := GeneratedIdeal(R, (y^2 - x^3, -3x^2, 2y) in R³)
let parabola := GeneratedIdeal(R, (y - x^2, -2x, 1) in R³)
let origin := GeneratedIdeal(R, (x, y) in R²)
test groebner_ideals_v1.jacobian "The three singular schemes":
  assert node = origin
  assert cusp = GeneratedIdeal(R, (x^2, y) in R²)
  assert cusp ≠ origin
  assert cusp.radical() = origin
  assert parabola = PrincipalIdeal(R, 1)
let J := GeneratedIdeal(R, (x^2*y, x*y^2) in R²)
let X := PrincipalIdeal(R, x)
test groebner_ideals_v1.colon "x²y in J gives y in the saturation":
  assert J.colon(X) = GeneratedIdeal(R, (x*y, y^2) in R²)
  assert J.saturation(X) = PrincipalIdeal(R, y)
  assert PrincipalIdeal(R, x*y).saturation(X) = PrincipalIdeal(R, y)
  assert PrincipalIdeal(R, x^2).saturation(X) = PrincipalIdeal(R, 1)
test groebner_ideals_v1.intersection "Two axes; the radical of x²y³":
  assert X ∩ PrincipalIdeal(R, y) = PrincipalIdeal(R, x*y)
  assert PrincipalIdeal(R, x^2*y^3).radical() = PrincipalIdeal(R, x*y)
  assert X ∩ GeneratedIdeal(R, (x^2, y) in R²) = GeneratedIdeal(R, (x^2, x*y) in R²)
let P := ℚ[x] in CommutativeRings
let S := ℚ[y] in CommutativeRings
let h := PolynomialMap(P, S, {"x" ↦ 1 + y^2 in S})
test groebner_ideals_v1.contraction "1 + y² - 1 = y² lies in (y)":
  assert ContractIdeal(h, PrincipalIdeal(S, y in S)) = PrincipalIdeal(P, x - 1 in P)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/groebner-ideals/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/GroebnerIdeals.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/GroebnerIdeals.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/groebner-ideals/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/groebner-ideals/acceptance-v1.cas` prints `pass tests/fixed/groebner-ideals/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T033: Seal the statements that close modules, version 0
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T271, T030, lean-categories 015 T20282, lean-categories 015 T20255, lean-categories 015 T20257, lean-categories 015 T20265, lean-categories 015 T20258, lean-categories 015 T20259, lean-categories 015 T20272, lean-categories 015 T20262, lean-categories 015 T20261, lean-categories 015 T20256, lean-categories 015 T20254, lean-categories 015 T20266, lean-categories 015 T20271, T28048
Paths: tests/fixed/025-modules-r/**, tests/checked/ModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 025.from-action, 025.regular, 025.scalar-action, 025.addition, 025.linear-combination, 025.linear-map, 025.compose, 025.apply, 025.map-equality, 025.is-isomorphism, 025.kernel, 025.integer-modules, 025.forget-to-sets, 025.represented-by-regular, 025.hom-group, 025.biproduct, 028.span
Category: 025-modules-r
Proves: modules over a ring that carry no form; linear maps with their values

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/linear_algebra.cas`
- `tests/acceptance/inverses.cas`
- `tests/acceptance/extensions/rx06-reindexing.cas`: `reconstructed_extensions_20261024.complete.rx06.original_dimension`, `reconstructed_extensions_20261024.complete.rx06.action_two_three`, `reconstructed_extensions_20261024.complete.rx06.action_five_one`, `reconstructed_extensions_20261024.complete.rx06.action_negative_one_two`, `reconstructed_extensions_20261024.complete.rx06.whole_scalar_action`
- `tests/acceptance/extensions/rx10-fixed-execution-question.cas`
- `tests/spike/modules.cas`: `spike.R01.generator_action`, `spike.R01.nonannihilator`, `spike.R02.cardinality`, `spike.R02.member`, `spike.R03.set_eq`, `spike.R03.category_bound`
- `tests/spike/linear-algebra.cas`: `spike.M12.add`, `spike.M12.difference`, `spike.M12.sum`, `spike.W04.kernel`, `spike.W05.redundant`, `spike.W05.changed_basis`, `spike.W05.different_plane`, `spike.W06.containment`, `spike.W07.dimension`, `spike.W07.cardinality`, `spike.W07.zero`, `spike.W08.kernel_element`, `spike.W08.outside_kernel`, `spike.W09.first_image`, `spike.W09.composite`, `spike.W09.whole_composite`, `spike.W08.original_ascii`, `spike.W01.subobject_ascription`, `spike.W01.module_alias`
- `tests/spike/negative/vector-product.cas`, refused as invalid

A module over a ring R is an abelian group with an action of R. None of the statements uses a bilinear form.

1. Over ℚ: the matrix [1,2;3,4] as a linear map sends (1,2) to (5,11) and its inverse sends (5,11) to (1,2); both composites are identities on these vectors. (1,2) + (5,11) = (6,13); (5,11) − (1,2) = (4,9); the sum over the set of the two vectors is (6,13).
2. φ(a,b,c) = a + b − c is linear; φ(1,1,2) = 0 and φ(1,1,0) = 2. f(x,y,z) = (2x+3y+z, x−y, 3z−x) sends (1,0,0) to (2,1,−1) and this to (6,1,−5). φ ∘ f = 4x + 2y − 2z.
3. The group ℤ/5 as a module over ℤ along the reduction q: 2 • 3 = 1, 5 • 1 = 0, (−1) • 2 = 3; the whole action is (r, m) ↦ q(r) m. Over ℤ/5 the same group has dimension 1. The restriction of the doubling map sends 3 to 1.
4. ℤ/4 as a ℤ-module has the 4 elements 0,1,2,3; 4 • 1 = 0 and 2 • 1 ≠ 0. A set with 4 elements is not a module: the equation with the bare set is false, because the set also carries the module (ℤ/2)².
5. Rejected: `vector-product`, a product of two vectors of ℚ²: a module has no multiplication.
6. New: a linear map R → M is an element of M. So |Hom(ℤ, ℤ/4)| = 4. |Hom(ℤ/4, ℤ/6)| = 2, since the image of 1 is an element x with 4x = 0 in ℤ/6, that is 0 or 3. Every homomorphism of the additive groups of two ℤ-modules is linear; over ℤ[i] this fails: complex conjugation is additive and not ℤ[i]-linear.

File `tests/fixed/025-modules-r/acceptance-v0.cas`:

```cas
let R := ℤ in Rings
let A := ℤ/4 in Modules(R)
let B := ℤ/6 in Modules(R)
let C := ℤ/2 in Modules(R)
let P := Product(C, C)
let h := LinearMapByGenerator(A, B, 1 in A, 3 in B)
test modules_r_v0.points "Elements of a module are the maps from the regular module":
  assert |Hom(RegularModule(R), A)| = 4
test modules_r_v0.hom "gcd(4,6) = 2; 4·3 = 12 = 0 modulo 6":
  assert |Hom(A, B)| = 2
  assert |Hom(B, A)| = 2
  assert h(1 in A) = 3 in B
  assert h(2 in A) = 0 in B
test modules_r_v0.four_elements "ℤ/4 has an element of order 4 and ℤ/2 ⊕ ℤ/2 has none":
  assert |P.obj()| = 4
  assert |Iso(A, P.obj())| = 0
  assert |Hom(P.obj(), P.obj())| = 16
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/025-modules-r/acceptance-v0.cas	pass	default	-
tests/acceptance/extensions/rx10-fixed-execution-question.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/025-modules-r/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/025-modules-r/acceptance-v0.cas` prints `pass tests/fixed/025-modules-r/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T034: Seal the statements that close modules over varying rings, version 0
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T271, T033, lean-categories 015 T20397, lean-categories 015 T20284, lean-categories 015 T20285, lean-categories 015 T20287, lean-categories 015 T20286, lean-categories 015 T29030, lean-categories 015 T20275, T29136
Paths: tests/fixed/026-modules-total/**, tests/checked/ModulesTotal.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 026.object, 026.semilinear-map, 026.compose, 026.projection, 026.fibre-inclusion, 026.cartesian-lift, 026.is-cartesian, 026.factorization, 026.fibre-forget-cell, 026.forget-to-sets, 025.restriction-of-scalars, 025.extension-of-scalars, 025.extension-restriction-adjunction
Category: 026-modules-total
Proves: restriction along a ring homomorphism is a cartesian lift and keeps the carrier

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx06-reindexing.cas`
- `tests/acceptance/extensions/rx10-fixed-execution-question.cas`
- `tests/category-versions/scalar-change-v0.cas`

An object is a pair (R, M); a morphism (R, M) → (S, N) is a homomorphism q : R → S with an additive map f that satisfies f(r m) = q(r) f(m).

1. Restriction of the regular module of S = ℤ/5 along q : ℤ → ℤ/5. The module has 5 elements, and the construction named by R, S, q gives the same module. The cartesian arrow over q has the identity as its map of underlying sets, while its base is q, not the identity.
2. The restriction of d(m) = 2m is the map m ↦ 2m of the restricted module, for all m; it sends 3 to 6 = 1.
3. The action is (r, m) ↦ q(r) m for every integer r and every residue m.
4. Extension of the free module ℤ along q : ℤ → ℤ/2. Doubling is nonzero on ℤ and extends to 0. The identity extends to the identity, which is not 0. The unit sends 1 to 1 ⊗ 1, which differs from the image of 0, and it is natural: Res(D) ∘ η = η ∘ d.
5. New: extension does not preserve injective maps. Doubling is injective on ℤ and its extension to ℤ/2 is not. Restriction along q₁ and then q₂ is the restriction along the composite, on the same underlying set.

File `tests/fixed/026-modules-total/acceptance-v0.cas`:

```cas
let R := ℤ in Rings
let Z := ℤ in CommutativeRings
let S4comm := ZMod(4) in CommutativeRings
let S4 := view S4comm along «fun.commutative_rings.ring»()
let Q12 := RingQuotient(Z, PrincipalIdeal(Z, 12))
let a := map Q12.projection() along «fun.commutative_rings.ring»()
let c := map integerCoefficients(S4comm) along «fun.commutative_rings.ring»()
let b := map Q12.factor(integerCoefficients(S4comm)) along «fun.commutative_rings.ring»()
let N := RegularModule(S4)
let M := reindex(reindex(N, b), a)
let L := reindex(N, c)
test modules_total_v0.composite "The factor b : ℤ/12 → ℤ/4 composed with ℤ → ℤ/12 is the reduction modulo 4":
  assert b ∘ a = c
  assert M = L
  assert |M| = 4
  assert 6 • 3 = 2 in M
let F := FreeModule(R, Fin(1))
let d := t ↦ 2*t in Hom(F, F)
test modules_total_v0.not_exact "The kernel of doubling is 0 before and everything after reduction modulo 2":
  assert |d.ker()| = 1
  assert |ExtendMap(c, d).ker()| = 2
  assert |ExtendMap(c, d).im()| = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/026-modules-total/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ModulesTotal.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ModulesTotal.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/026-modules-total/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/026-modules-total/acceptance-v0.cas` prints `pass tests/fixed/026-modules-total/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T035: Seal the statements that close linear maps as objects, version 0
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T271, T033, lean-categories 015 T20393, lean-categories 015 T20288, lean-categories 015 T20289, lean-categories 015 T20290, lean-categories 015 T20392, lean-categories 015 T20358, lean-categories 015 T20366, T20445
Paths: tests/fixed/027-arrows-modules-r/**, tests/checked/ArrowsModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 027.arrow, 027.square, 027.domain, 027.codomain, 027.kernel, 027.kernel-cell, 027.image, 027.cokernel, 027.coimage-image, 027.lift, 027.rank, 027.nullity, 027.rank-nullity, 028.inclusion, 048.quotient-by-submodule
Category: 027-arrows-modules-r
Proves: kernel and image of a linear map with their inclusions

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/linear_algebra.cas`: `matrices.kernel`, `matrices.rank`, `subspaces.kernel`
- `tests/spike/linear-algebra.cas`: `spike.W04.kernel`, `ceiling.X14.linear_image`, `spike.W09.kernel`, `spike.W09.image`, `spike.W09.composite`, `spike.W09.whole_composite`
- `tests/acceptance/extensions/rx08-ordinary-kernel.cas`: `reconstructed_extensions_20261024.complete.rx08.full_projection`, `reconstructed_extensions_20261024.complete.rx08.kernel_dimension`, `reconstructed_extensions_20261024.complete.rx08.kernel_zero_composite`

1. Over ℚ: [1,2;3,4] has kernel 0 and rank 2. The kernel of φ(a,b,c) = a + b − c is span{(1,0,1),(0,1,1)}; its image is ℚ, because (a,0,0) ↦ a. f(x,y,z) = (2x+3y+z, x−y, 3z−x) has kernel 0 and image ℚ³.
2. The projection p : ℚ² → ℚ, (a,b) ↦ a, given by the row [1,0]: its kernel has dimension 1, and p composed with the inclusion of the kernel is zero.
3. New: a commuting square (u,v) from f to f' induces maps on kernels, images and cokernels. For f = f' = p, u(a,b) = (2a, 3b), v(a) = 2a the map on the kernel is multiplication by 3 and the map on the image is multiplication by 2. For a map ℚᵐ → ℚⁿ the rank and the nullity add to m.

File `tests/fixed/027-arrows-modules-r/acceptance-v0.cas`:

```cas
let T := view (ℚ in CommutativeRings) along «fun.commutative_rings.ring»()
let V := Vec(T, 2) in Modules(T)
let U := RegularModule(T)
let p := (a, b) ↦ a in Hom(V, U)
let u := (a, b) ↦ (2*a, 3*b) in Hom(V, V)
let v := a ↦ 2*a in Hom(U, U)
let E := Equalizer(p, ((a, b) ↦ 0 in Hom(V, U)))
let j := E.leg(0)
let w := E.factor(u ∘ j)
test arrows_modules_r_v0.square "p(2a,3b) = 2a":
  assert p ∘ u = v ∘ p
  assert j ∘ w = u ∘ j
test arrows_modules_r_v0.kernel_map "On (0,b) the map u is multiplication by 3":
  assert w = (t ↦ 3 • t in Hom(E.obj(), E.obj()))
test arrows_modules_r_v0.rank_nullity "1 + 1 = 2":
  assert p.im().dim() = 1
  assert p.ker().dim() = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/027-arrows-modules-r/acceptance-v0.cas	pass	default	-
tests/acceptance/extensions/rx08-ordinary-kernel.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ArrowsModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ArrowsModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/027-arrows-modules-r/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/027-arrows-modules-r/acceptance-v0.cas` prints `pass tests/fixed/027-arrows-modules-r/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T097: Seal the statements that close generated modules, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T063, lean-categories 015 T20294, lean-categories 015 T29037, lean-categories 015 T20291, lean-categories 015 T20292, lean-categories 015 T20293, lean-categories 015 T20277, lean-categories 015 T20403, T20460
Paths: tests/fixed/051-free-cover-indexed/**, tests/checked/FreeCoverIndexed.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, FR-013, SC-001
Catalogue items: 051.from-generators, 051.generators, 051.forget-to-modules, 051.forget-to-index, 051.relations, 051.span-cover, 051.canonical-cover, 051.representations, 047.generated-by, generated-ideals.free-cover-map, generated-ideals.cover-ideal-comparison, generated-ideals.syzygies
Category: 051-free-cover-indexed
Proves: a family of generators as an epimorphism from a free module on its index

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/ideal-cover-v0.cas`
- `tests/category-versions/ideal-generators-v0.cas`: `ideal_v0.image`, `ideal_v0.generating_cover`

A family a : S → M gives a linear map R^(S) → M. Its image factorization is R^(S) ↠ N ↪ M, and N is the submodule generated by the family.

1. For (6,10,14) in ℤ: the free source has rank 3, one generator for each index, although the image I = (2) has a single generator. With q the epimorphism onto I and i the inclusion: i(q(e₁)) = 6, i(q(e₂)) = 10, i(q(e₃)) = 14.
2. (2,−1,0) ↦ 2 · 6 − 10 = 2. (5,−3,0) ↦ 5 · 6 − 3 · 10 = 0, a nonzero relation.
3. I has another generating family, chosen from I itself; the ideal it generates is I. The two covers have different sources.
4. New: the relations form a module of rank 2: {(x,y,z) : 3x + 5y + 7z = 0}. It is generated by (5,−3,0) and (1,−2,1): (x,y,z) − z(1,−2,1) = (x−z, y+2z, 0) with 3(x−z) + 5(y+2z) = 0, so this vector is a multiple of (5,−3,0).

File `tests/fixed/051-free-cover-indexed/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let F := FreeModule(R, Fin(3))
let N := FreeModule(R, Fin(1))
let G := FreeModule(R, Fin(2))
let f := (x, y, z) ↦ 6*x + 10*y + 14*z in Hom(F, N)
let g := (s, t) ↦ (5*s + t, -3*s - 2*t, t) in Hom(G, F)
test free_cover_indexed_v0.relations "6·1 - 10·2 + 14 = 0":
  assert f((1, -2, 1) in F) = 0 in N
  assert f.ker().rank() = 2
  assert f.ker() = span({((5, -3, 0) in F), ((1, -2, 1) in F)})
  assert g.im() = f.ker()
  assert |g.ker()| = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/051-free-cover-indexed/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FreeCoverIndexed.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FreeCoverIndexed.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/051-free-cover-indexed/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/051-free-cover-indexed/acceptance-v0.cas` prints `pass tests/fixed/051-free-cover-indexed/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T098: Seal the statements that close modules with n generators, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T271, T097, lean-categories 015 T20394, lean-categories 015 T20295, lean-categories 015 T20329, lean-categories 015 T20267, T20460
Paths: tests/fixed/052-free-cover/**, tests/checked/FreeCover.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 052.free-cover, 052.to-indexed, 052.source-comparison, 052.forget-to-finitely-generated, 052.forget-square, 052.relation-quotient, 025.free-to-functions
Category: 052-free-cover
Proves: the finite index gives coordinates; the comparison of sources has an inverse

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/ideal-cover-v0.cas`: `ideal_cover_v0.coordinates`, `ideal_cover_v0.coordinate_cover`

1. The comparison c : ℤ^(Fin 3) ≅ ℤ³ sends a function of finite support to the triple of its values: (2,−1,0) ↦ (2,−1,0). Both composites with the inverse are identities.
2. The cover in coordinates is q ∘ c⁻¹, and (2,−1,0) ↦ 2 again.
3. New: the module is the quotient of ℤ³ by the relations of T097, so ℤ³/ker(q) ≅ (2) by the map that q induces, and (2) ≅ ℤ by 2k ↦ k. A cover by one generator of the same ideal has relation module 0.

File `tests/fixed/052-free-cover/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let F := FreeModule(R, Fin(3))
let N := FreeModule(R, Fin(1))
let G := FreeModule(R, Fin(2))
let f := (x, y, z) ↦ 3*x + 5*y + 7*z in Hom(F, N)
let g := (s, t) ↦ (5*s + t, -3*s - 2*t, t) in Hom(G, F)
let zero := (s, t) ↦ (0, 0, 0) in Hom(G, F)
let Q := Coequalizer(zero, g)
let d := Q.factor(f)
let s := t ↦ (2*t, -t, 0) in Hom(N, F)
test free_cover_v0.quotient "3·2 - 5 = 1, so t ↦ (2t,-t,0) is a section of the surjection":
  assert f ∘ g = ((s, t) ↦ 0 in Hom(G, N))
  assert f ∘ s = id(N)
  assert d ∘ Q.leg(1) = f
  assert d.is_isomorphism()
  assert d ∘ (Q.leg(1) ∘ s) = id(N)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/052-free-cover/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FreeCover.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FreeCover.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/052-free-cover/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/052-free-cover/acceptance-v0.cas` prints `pass tests/fixed/052-free-cover/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T073: Seal the statements that close linear maps as objects, version 1
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T271, T035, T157, lean-categories 015 T20393, lean-categories 015 T20290, lean-categories 015 T20392, lean-categories 015 T20289, lean-categories 015 T20261, lean-categories 015 T20263, T20445
Paths: tests/fixed/027-arrows-modules-r/**, tests/checked/ArrowsModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 027.kernel, 027.image, 027.cokernel, 027.coimage, 027.coimage-image, 027.lift, 027.colift, 027.kernel-cokernel-sequence, 027.is-abelian, 027.induced-on-kernel-image, 025.equalizer, 025.coequalizer
Category: 027-arrows-modules-r
Proves: kernels, cokernels and lifts over ℤ with torsion

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/module-universal-v1.cas`
- `tests/category-versions/mixed-abelian-equalizer-v0.cas`
- `tests/category-versions/mixed-abelian-coequalizer-v0.cas`
- `tests/spike/calculus-series.cas`: `spike.I01.kernel`

1. The equalizer of the two projections ℤ² → ℤ is the diagonal: rank 1, the map t ↦ (t,t) factors through it, and the factor of the inclusion is the identity. The coequalizer of t ↦ (t,0) and t ↦ (0,t) is ℤ by (x,y) ↦ x + y.
2. The equalizer of 0 and 2 on ℤ is 0. Their coequalizer has 2 elements.
3. Mixed equalizer. On B = ℤ/2 ⊕ ℤ let f(a,n) = 2a + 3n and g(a,n) = n in ℤ/4. They agree exactly when 2(a + n) = 0 in ℤ/4, that is a ≡ n mod 2. So the equalizer is {(n mod 2, n)}, isomorphic to ℤ by the second coordinate. It is not the free summand, not ker f and not ker g. The generator (1,1) has f = g = 1.
4. Mixed coequalizer. The quotient of ℤ² by 2(x + y) is isomorphic to ℤ/2 ⊕ ℤ: x ↦ (1, 1), y ↦ (0, −1), with inverse (1,0) ↦ x + y, (0,1) ↦ −y. In it x ≠ 0, x + y ≠ 0 and 2(x + y) = 0.
5. Over a field of characteristic 0 the kernel of the derivative of polynomials is the submodule of constants. The derivative is ℚ-linear and not ℚ[x]-linear.
6. Doubling h on ℤ/4: ker h = im h = {0,2}, h(1) = 2, h(2) = 0; coker h ≅ ℤ/2 by x ↦ x mod 2; coimage → image is an isomorphism of groups of order 2.
7. New: a lift through a map exists exactly when the image is contained: 6 = 2 · 3 lifts through multiplication by 2 on ℤ and 3 does not. The sequence 0 → ker → M → N → coker → 0 for h has orders 2, 4, 4, 2, and 2 · 4 = 4 · 2.

File `tests/fixed/027-arrows-modules-r/acceptance-v1.cas`:

```cas
let R := ℤ in Rings
let A := ℤ/4 in Modules(R)
let C := ℤ/2 in Modules(R)
let h := LinearMapByGenerator(A, A, 1 in A, 2 in A)
let z := t ↦ 0 in Hom(A, A)
let E := Equalizer(z, h)
let Q := Coequalizer(z, h)
let r := LinearMapByGenerator(A, C, 1 in A, 1 in C)
let i := LinearMapByGenerator(C, A, 1 in C, 2 in A)
let s := E.factor(i)
let t := Q.factor(r)
test arrows_modules_r_v1.doubling "ker h = im h = {0,2} and the cokernel is reduction modulo 2":
  assert |E.obj()| = 2
  assert |Q.obj()| = 2
  assert E.leg(0) ∘ s = i
  assert s.is_isomorphism()
  assert t ∘ Q.leg(1) = r
  assert t.is_isomorphism()
  assert i ∘ r = h
let Z := RegularModule(R)
let two := n ↦ 2*n in Hom(Z, Z)
test arrows_modules_r_v1.solve "The fibre over 6 is {3}; the fibre over 3 is empty":
  assert |{n ∈ Z | two(n) = 6}| = 1
  assert |{n ∈ Z | two(n) = 3}| = 0
  assert two(3) = 6
```

File `tests/fixed/027-arrows-modules-r/refused/acceptance-v1-lift.cas`, refused as invalid: Multiplication by 3 on ℤ has odd values, so its image is not contained in 2ℤ and it does not factor through 2ℤ → ℤ.

```cas
let R := ℤ in Rings
let C := ℤ/2 in Modules(R)
let Z := RegularModule(R)
let q := LinearMapByGenerator(Z, C, 1 in Z, 1 in C)
let E := Equalizer(q, (n ↦ 0 in Hom(Z, C)))
let bad := E.factor((n ↦ 3*n in Hom(Z, Z)))
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/027-arrows-modules-r/acceptance-v1.cas	pass	default	-
tests/fixed/027-arrows-modules-r/refused/acceptance-v1-lift.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ArrowsModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ArrowsModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/027-arrows-modules-r/.*acceptance-v1' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/027-arrows-modules-r/acceptance-v1.cas` prints `pass tests/fixed/027-arrows-modules-r/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T110: Seal the statements that close generated modules, version 1
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T271, T234, T097, lean-categories 015 T20294, lean-categories 015 T29037, lean-categories 015 T20292, lean-categories 015 T20293, lean-categories 015 T20394, T20460
Paths: tests/fixed/051-free-cover-indexed/**, tests/checked/FreeCoverIndexed.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 051.relations, 051.canonical-cover, 051.reindex, 051.hom-by-images, 051.compatible-lifts, 051.schanuel, 051.quotient-cover, 051.direct-sum, 051.tensor, 051.base-change, 052.relation-quotient
Category: 051-free-cover-indexed
Proves: a map out of a generated module is a map of generators that kills the relations

### Write
1. A linear map M → N out of a module generated by a family is given by the images of the generators; it exists exactly when the images satisfy the relations. ℤ/6 with generator 1 has the relation 6: 1 ↦ 3 defines ℤ/6 → ℤ/9, because 6 · 3 = 18 = 0; 1 ↦ 1 does not, because 6 ≠ 0 in ℤ/9. |Hom(ℤ/6, ℤ/9)| = 3.
2. For the generators 2 and 3 of ℤ the relation module is generated by (3,−2). A map with images a and b exists exactly when 3a = 2b.
3. Over ℚ[x,y] the ideal (x,y) with the generators x and y has the relation module generated by (y, −x), free of rank 1. So the ideal is not free, although it has two generators and is contained in a free module of rank 1.
4. New: two covers R^(S) → M and R^(T) → M with relation modules K and L satisfy K ⊕ R^(T) ≅ L ⊕ R^(S). For ℤ/6 with the covers by 1 and by the pair (1, 1): K = 6ℤ, L = {(m,n) : 6 divides m + n}, and the ranks are 1 + 2 = 2 + 1.

File `tests/fixed/051-free-cover-indexed/acceptance-v1.cas`:

```cas
let R := ℤ in CommutativeRings
let A := ℤ/6 in Modules(R)
let B := ℤ/9 in Modules(R)
let f := LinearMapByGenerator(A, B, 1 in A, 3 in B)
let F := FreeModule(R, Fin(2))
let p := (m, n) ↦ (m + n in A) in Hom(F, A)
test free_cover_indexed_v1.hom "gcd(6,9) = 3":
  assert |Hom(A, B)| = 3
  assert f(2 in A) = 6 in B
  assert f(3 in A) = 0 in B
test free_cover_indexed_v1.relations "The index of {(m,n) : 6 | m+n} in ℤ² is 6":
  assert p.ker().rank() = 2
  assert p.ker().index() = 6
let S := ℚ[x,y] in CommutativeRings
let E := FreeModule(S, Fin(2))
let L := FreeModule(S, Fin(1))
let q := (a, b) ↦ x*a + y*b in Hom(E, L)
let k := t ↦ (y*t, -x*t) in Hom(L, E)
test free_cover_indexed_v1.koszul "xy - yx = 0, and x and y have no common factor":
  assert q ∘ k = (t ↦ 0 in Hom(L, L))
  assert q.ker() = k.im()
  assert k.ker().rank() = 0
```

File `tests/fixed/051-free-cover-indexed/refused/acceptance-v1-relation.cas`, refused as invalid: 6 · 1 = 6 is not 0 in ℤ/9, so 1 ↦ 1 does not extend to a linear map ℤ/6 → ℤ/9.

```cas
let R := ℤ in CommutativeRings
let A := ℤ/6 in Modules(R)
let B := ℤ/9 in Modules(R)
let bad := LinearMapByGenerator(A, B, 1 in A, 1 in B)
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/051-free-cover-indexed/acceptance-v1.cas	pass	default	-
tests/fixed/051-free-cover-indexed/refused/acceptance-v1-relation.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FreeCoverIndexed.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FreeCoverIndexed.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/051-free-cover-indexed/.*acceptance-v1' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/051-free-cover-indexed/acceptance-v1.cas` prints `pass tests/fixed/051-free-cover-indexed/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T111: Seal the statements that close modules with n generators, version 1
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T271, T234, T098, T110, lean-categories 015 T20394, lean-categories 015 T20295, lean-categories 015 T20329, lean-categories 015 T20296, T20460
Paths: tests/fixed/052-free-cover/**, tests/checked/FreeCover.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 052.free-cover, 052.to-indexed, 052.matrix-lift, 052.relation-quotient, 052.minimal-cover, 052.enumeration-with-repetition, 052.source-comparison
Category: 052-free-cover
Proves: maps between covered modules lift to matrices, unique up to relations

### Write
1. A map f : M → N of modules covered by ℤᵐ and ℤⁿ lifts to a matrix F with q_N ∘ F = f ∘ q_M. F carries relations to relations. Two lifts differ by a map into the relations of N. For ℤ/4 → ℤ/2, 1 ↦ 1, the lifts are the odd integers.
2. ℤ/2 ⊕ ℤ/3 has a cover by one generator, (1,1), and a cover by two generators; the number of generators is not an invariant of the module, its minimum is.
3. The cover ℤ² → ℤ/2 ⊕ ℤ/4 has relation module 2ℤ ⊕ 4ℤ of index 8, and no cover by one generator exists.

File `tests/fixed/052-free-cover/acceptance-v1.cas`:

```cas
let R := ℤ in CommutativeRings
let Z := FreeModule(R, Fin(1))
let A := ℤ/4 in Modules(R)
let B := ℤ/2 in Modules(R)
let qA := n ↦ (n in A) in Hom(Z, A)
let qB := n ↦ (n in B) in Hom(Z, B)
let f := LinearMapByGenerator(A, B, 1 in A, 1 in B)
let one := id(Z)
let three := n ↦ 3*n in Hom(Z, Z)
let two := n ↦ 2*n in Hom(Z, Z)
test free_cover_v1.lifts "1 and 3 are odd, 2 is even":
  assert qB ∘ one = f ∘ qA
  assert qB ∘ three = f ∘ qA
  assert qB ∘ two ≠ f ∘ qA
test free_cover_v1.relations "2·4 = 8":
  let F := FreeModule(R, Fin(2))
  let P := Product(B, A).obj()
  let q := (m, n) ↦ ((m, n) in P) in Hom(F, P)
  assert q.ker().index() = 8
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/052-free-cover/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FreeCover.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FreeCover.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/052-free-cover/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/052-free-cover/acceptance-v1.cas` prints `pass tests/fixed/052-free-cover/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T043: Seal the statements that close rings, polynomials and matrices
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T027, T030, lean-categories 015 T20342, lean-categories 015 T20237, lean-categories 015 T20341, lean-categories 015 T20231, lean-categories 015 T20233, lean-categories 015 T20242, lean-categories 015 T29038, lean-categories 015 T20319, lean-categories 015 T20353, T20397
Paths: tests/fixed/020-rings/**, tests/checked/RingsInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 020.matrix-ring, 020.matrix-ring-as-endomorphisms, 020.hom, 020.centralizer, 020.units, 020.is-commutative, 022.polynomial-ring, 022.evaluation, matrices-r.matrix-ring, matrices-r.determinant, matrices-r.trace, matrices-r.characteristic-polynomial, polynomial-rings.coefficients
Category: matrices-r
Proves: polynomial rings, matrix rings and the homomorphisms between them

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/polynomials.cas`: `polynomials.variable`, `polynomials.member`, `polynomials.degree`, `polynomials.root`, `polynomials.factors`, `polynomials.degree_over_rationals`, `polynomials.no_rational_roots`
- `tests/acceptance/linear_algebra.cas`: `matrices.product`, `matrices.juxtaposition`, `matrices.application`, `matrices.det`, `matrices.rank`, `matrices.kernel`, `matrices.trace`, `matrices.charpoly`
- `tests/spike/polynomials.cas`: `spike.P10.evaluate`, `spike.P11.coefficient_inclusion`, `spike.P11.half_not_integral`, `spike.P11.half_rational`, `spike.P11.nonintegral_coefficient`, `spike.P18.multiply`, `spike.P18.evaluate`, `spike.P18.square_eval`, `spike.P18.linear_eval`, `spike.P18.substitution`, `spike.P18.substitution_zero`
- `tests/spike/linear-algebra.cas`: `spike.M01.first_column`, `spike.M02.swap_det`, `spike.M02.zero_det`, `spike.M10.charpoly`, `spike.M11.nonunit`, `spike.M13.residue_trace`

1. Evaluation at 1 and at 2 on ℤ[x]: x³ − 2x + 1 ↦ 0 and ↦ 5. 2x² ↦ 18 at 3; 3 − x ↦ 2 at 1; x² + 1 ↦ 5 at 2 and ↦ 1 at 0. (1 + 2x)(1 + 3x) = 1 + 5x + 6x² in ℤ[x].
2. The coefficient map ℤ[x] → ℚ[x] is injective and keeps the degree 3 and the root 1 of x³ − 2x + 1. 1/2 and x + 1/2 lie in ℚ[x] and not in ℤ[x].
3. Matrices over ℚ, ℤ and ℤ/5, with the values of item 6 of T032. The determinant is a homomorphism of the multiplicative monoids and not of rings. The trace is additive and not multiplicative.
4. New: reduction ℤ → ℤ/5 induces Mat₂(ℤ) → Mat₂(ℤ/5) and ℤ[x] → (ℤ/5)[x], and commutes with the determinant; Mat₂ is not commutative; its unit group over 𝔽₂ has 6 elements.

File `tests/fixed/020-rings/acceptance-v1.cas`:

```cas
let A := [1, 2; 3, 4] in Mat₂(ℤ)
let B := [0, 1; 1, 0] in Mat₂(ℤ)
let G := Mat₂(ℤ/2) in Rings
let e := [1, 0; 0, 0] in Mat₂(ℤ)
let f := [0, 0; 0, 1] in Mat₂(ℤ)
test rings_v1.determinant "(-2)·(-1) = 2, and det(e+f) = 1 although det e = det f = 0":
  assert (A*B).det() = A.det() * B.det()
  assert (A*B).det() = 2
  assert (e + f).det() = 1
  assert e.det() + f.det() = 0
test rings_v1.noncommutative "AB exchanges the columns of A, BA exchanges its rows":
  assert A*B = [2, 1; 4, 3] in Mat₂(ℤ)
  assert B*A = [3, 4; 1, 2] in Mat₂(ℤ)
  assert (A*B).trace() = (B*A).trace()
test rings_v1.reduction "det A = -2 = 3 modulo 5":
  assert ([1, 2; 3, 4] in Mat₂(ℤ/5)).det() = 3 in ℤ/5
test rings_v1.units "(4-1)(4-2) = 6 invertible matrices over the field of 2 elements":
  assert |G| = 16
  assert |Units(G)| = 6
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/020-rings/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/RingsInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/RingsInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/020-rings/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/020-rings/acceptance-v1.cas` prints `pass tests/fixed/020-rings/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T154: Seal the statements that close cyclic modules
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T063, T097, T064, lean-categories 015 T20398, lean-categories 015 T20327, lean-categories 015 T20328, lean-categories 015 T20277, lean-categories 015 T20278, lean-categories 015 T20356, T20460
Paths: tests/fixed/085-cyclic-modules/**, tests/checked/CyclicModules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 085.cyclic, 085.forget-to-finitely-generated, 085.from-ideal, 085.generator-cover, 085.generators, 085.hom, 085.endomorphism-ring, 085.chinese-remainder, 047.cyclic-quotient, 047.annihilator, 030.annihilator
Category: 085-cyclic-modules
Proves: a module with one generator is R modulo its annihilator

### Write
The statements already exist in the files below, except those marked as new.

- `tests/spike/modules.cas`
- `tests/spike/negative/non-generating-cyclic-point.cas`, refused as invalid
- `tests/spike/negative/non-descending-cyclic-map.cas`, refused as invalid

A module is cyclic when some element generates it. The generator is not part of the object, so the morphisms are all linear maps.

1. The annihilators of ℤ/4 and ℤ/12 over ℤ are (4) and (12). ℤ/4 as a cyclic module has annihilator (4) and the 4 elements 0,1,2,3. It is not equal to a set of 4 elements.
2. 3 generates ℤ/4. The map that sends 3 to 1 sends 1 = 3 · 3 to 3, and it is its own inverse.
3. down : ℤ/4 → ℤ/2, 1 ↦ 1, and up : ℤ/2 → ℤ/4, 1 ↦ 2: down(3) = 1, up(1) = 2, up ∘ down is multiplication by 2 and sends 1 to 2, down ∘ up = 0.
4. ℤ/2 and ℤ/4 are different objects. ℤ/1 is the zero module with 1 element, and its map to ℤ/4 is zero.
5. Rejected: `non-generating-cyclic-point`, a map given by its value at 2 ∈ ℤ/4, which does not generate; `non-descending-cyclic-map`, a map ℤ/2 → ℤ/4 with 1 ↦ 1, because 2 · 1 = 0 in the source and 2 · 1 = 2 ≠ 0 in the target.
6. New: Hom(R/I, R/J) is (J : I)/J. For ℤ/4 and ℤ/6 it has gcd(4,6) = 2 elements. ℤ/2 ⊕ ℤ/3 is cyclic, generated by (1,1), and isomorphic to ℤ/6; ℤ/2 ⊕ ℤ/2 is not cyclic.

File `tests/fixed/085-cyclic-modules/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let A := ℤ/4 in CyclicModules(ℤ)
let C := ℤ/6 in Modules(R)
let P := Product(ℤ/2 in Modules(R), ℤ/3 in Modules(R)).obj()
let g := (1, 1) in P
let G := {x ∈ A | span({x}) = span({1 in A})}
test cyclic_modules_v0.generators "1 and 3 generate ℤ/4":
  assert |G| = 2
test cyclic_modules_v0.remainders "3·(1,1) = (1,0) and 4·(1,1) = (0,1)":
  assert 3 • g = (1, 0) in P
  assert 4 • g = (0, 1) in P
  assert |Iso(P, C)| = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/085-cyclic-modules/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CyclicModules.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CyclicModules.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/085-cyclic-modules/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/085-cyclic-modules/acceptance-v0.cas` prints `pass tests/fixed/085-cyclic-modules/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T099: Seal the statements that close based modules with an index set
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T097, lean-categories 015 T20322, lean-categories 015 T20303, lean-categories 015 T20304, lean-categories 015 T20305, lean-categories 015 T20306, T28066
Paths: tests/fixed/053-based-module-indexed/**, tests/checked/BasedModuleIndexed.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 053.from-basis, 053.standard, 053.forget-to-index, 053.forget-to-modules, 053.to-free-cover, 053.coordinates, 053.coordinate-functional, 053.support, 053.linear-combination, 053.change-of-frame, 053.reindex, 053.direct-sum, 053.tensor
Category: 053-based-module-indexed
Proves: a chosen basis gives coordinates of finite support

### Write
An object is a module with a basis indexed by a set S, that is an isomorphism R^(S) ≅ M. The basis is data: the same module with another basis is another object.

1. The even-sum submodule S = ker(ℤ² → ℤ/2, (x,y) ↦ x + y): with a = (1,0) and b = (0,1), a and 3a are not in S; 2a, a + b and a − b are in S. The vectors s = (1,1), t = (1,−1) form a basis: (x,y) = ((x+y)/2) s + ((x−y)/2) t, and both coordinates are integers exactly when x + y is even. The determinant of (s,t) is −2, so S has index 2.
2. Coordinates of (5,3) in this basis: (4,1). Of 2a: (1,1).
3. For an infinite index set S the coordinates have finite support: in R^(ℕ) the constant family 1 is not an element.
4. The change of frame between the bases (s,t) and (s, s + t) of S is invertible over ℤ, while (s, 2t) is a basis of a submodule of index 2 in S.

File `tests/fixed/053-based-module-indexed/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let M := FreeModule(R, Fin(2))
let C := ℤ/2 in Modules(R)
let p := (x, y) ↦ (x + y in C) in Hom(M, C)
let S := p.ker()
let i := (u, v) ↦ (u + v, u - v) in Hom(M, M)
let zero := (x, y) ↦ (0 in C) in Hom(M, C)
let E := Equalizer(p, zero)
let c := E.factor(i)
test based_module_indexed_v0.membership "x + y is 1, 3, 2, 2, 0":
  assert ((1, 0) in M) ∉ S
  assert ((3, 0) in M) ∉ S
  assert ((2, 0) in M) ∈ S
  assert ((1, 1) in M) ∈ S
  assert ((1, -1) in M) ∈ S
test based_module_indexed_v0.basis "u(1,1) + v(1,-1) = (u+v, u-v)":
  assert i((4, 1) in M) = (5, 3) in M
  assert i((1, 1) in M) = (2, 0) in M
  assert E.leg(0) ∘ c = i
  assert c.is_isomorphism()
  assert S.index() = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/053-based-module-indexed/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/BasedModuleIndexed.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/BasedModuleIndexed.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/053-based-module-indexed/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/053-based-module-indexed/acceptance-v0.cas` prints `pass tests/fixed/053-based-module-indexed/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T100: Seal the statements that close modules with a finite ordered basis
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T099, T098, lean-categories 015 T20335, lean-categories 015 T20307, lean-categories 015 T20308, lean-categories 015 T20309, lean-categories 015 T20305, T28066
Paths: tests/fixed/054-based-module/**, tests/checked/BasedModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 054.basis, 054.to-indexed, 054.to-free-cover, 054.to-finite-free, 054.generated-square, 054.length, 054.coordinates, 054.transport, 054.basis-torsor, 054.dual-basis, 054.direct-sum, 054.tensor, 053.change-of-frame
Category: 054-based-module
Proves: finite bases are permuted freely and transitively by the automorphisms

### Write
1. Even-sum submodule S with the ordered basis (s,t) of T099: length 2, coordinates of (x,y) are ((x+y)/2, (x−y)/2).
2. A module with n generators and no relation is a module with a basis of n elements. The two ways to the modules with n generators, through the index Fin(n) and through the ordered basis, agree.
3. A direct sum has the concatenated basis and a tensor product the basis bᵢ ⊗ c_j: for ranks 2 and 3 the lengths are 5 and 6.
4. The swap e₁ ↔ e₂ of ℤ² is an automorphism of the module with determinant −1. It does not preserve the ordered basis, so it is not an automorphism of the based module.
5. New: the set of ordered bases of a free module of rank n is a torsor under its automorphism group. (𝔽₂)² has 6 ordered bases and |GL₂(𝔽₂)| = 6. The dual basis of (s,t) in ℚ² is ((x+y)/2, (x−y)/2).

File `tests/fixed/054-based-module/acceptance-v0.cas`:

```cas
let R := ZMod(2) in CommutativeRings
let V := FreeModule(R, Fin(2))
let Z := ℤ in CommutativeRings
let M := FreeModule(Z, Fin(2))
let N := FreeModule(Z, Fin(3))
let swap := (x, y) ↦ (y, x) in Hom(M, M)
test based_module_v0.bases "3 choices for the first vector and 2 for the second":
  assert |Aut(V)| = 6
  assert |{u ∈ V | u ≠ 0}| = 3
  assert |{v ∈ V | v ≠ 0 and v ≠ (1, 0)}| = 2
test based_module_v0.lengths "2+3 = 5":
  assert Coproduct(M, N).obj().rank() = 5
test based_module_v0.swap "The swap is an involution that moves the first basis vector":
  assert swap ∘ swap = id(M)
  assert swap((1, 0) in M) = (0, 1) in M
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/054-based-module/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/BasedModule.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/BasedModule.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/054-based-module/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/054-based-module/acceptance-v0.cas` prints `pass tests/fixed/054-based-module/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T101: Seal the statements that close based modules with all linear maps
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T099, lean-categories 015 T20323, lean-categories 015 T20310, lean-categories 015 T20311, lean-categories 015 T20312, lean-categories 015 T20306, T28066
Paths: tests/fixed/055-coord-indexed/**, tests/checked/CoordIndexed.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 055.from-based, 055.forget-to-free, 055.based-square, 055.on-basis, 055.coordinate-map, 055.composition, 055.change-of-basis, 055.direct-sum, 055.scalar-diagonal-map, 055.quotient-basis, 053.projection-section
Category: 055-coord-indexed
Proves: coordinate maps depend on the bases and compose under one condition

### Write
The objects are the based modules of T099 and the morphisms are all linear maps, so the forgetful functor to free modules is fully faithful.

Let R be a nonzero commutative ring, M with basis b₁,…,bₙ and N with basis c₁,…,c_m, r = min(m,n). The coordinate map C = C_{m,n} : M → N sends bᵢ to cᵢ for i ≤ r and to 0 for i > r. It is defined by the bases, not by the modules.

1. Its kernel has the basis bᵢ, i > r; its image has the basis c₁,…,c_r; its cokernel is free of rank m − r. For m ≤ n the map cᵢ ↦ bᵢ is a section; for m ≥ n the map c_j ↦ b_j for j ≤ n, c_j ↦ 0 for j > n is a retraction.
2. If u : M → M' and v : N → N' are isomorphisms that carry the bases to the bases, then v ∘ C = C' ∘ u. Extension along R → S carries C to the coordinate map of the extended bases.
3. For C_{1,2}(x,y) = x: after the exchange of the two basis vectors of the source the coordinate map is y.
4. C_{ℓ,m} ∘ C_{m,n} = C_{ℓ,n} holds exactly when m ≥ min(n,ℓ). C_{2,1} ∘ C_{1,2} is the matrix [1,0;0,0] and not the identity; C_{1,2} ∘ C_{2,1} = 1.
5. With invertible matrices A and B for the changes of bases the matrix of a map F is B⁻¹ F A.

File `tests/fixed/055-coord-indexed/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let A := FreeModule(R, Fin(1))
let B := FreeModule(R, Fin(2))
let C := FreeModule(R, Fin(3))
let c12 := (x, y) ↦ x in Hom(B, A)
let c21 := x ↦ (x, 0) in Hom(A, B)
let c32 := (x, y) ↦ (x, y, 0) in Hom(B, C)
let c23 := (x, y, z) ↦ (x, y) in Hom(C, B)
let c13 := (x, y, z) ↦ x in Hom(C, A)
let c33 := (x, y, z) ↦ (x, 0, 0) in Hom(C, C)
let c31 := x ↦ (x, 0, 0) in Hom(A, C)
let swap := (x, y) ↦ (y, x) in Hom(B, B)
test coord_indexed_v0.composition "The middle rank must be at least the smaller outer rank":
  assert c12 ∘ c23 = c13
  assert c12 ∘ c21 = id(A)
  assert c21 ∘ c12 ≠ id(B)
  assert c21 ∘ c12 = ((x, y) ↦ (x, 0) in Hom(B, B))
  assert c31 ∘ c13 = c33
  assert c33 ≠ id(C)
test coord_indexed_v0.dependence "The exchanged basis gives the second coordinate":
  assert c12 ∘ swap = ((x, y) ↦ y in Hom(B, A))
  assert c12 ∘ swap ≠ c12
test coord_indexed_v0.section "c23 has the section c32, and the cokernel of c32 is free of rank 1":
  assert c23 ∘ c32 = id(B)
  assert c23.ker().rank() = 1
  assert c32.im().rank() = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/055-coord-indexed/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CoordIndexed.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CoordIndexed.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/055-coord-indexed/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/055-coord-indexed/acceptance-v0.cas` prints `pass tests/fixed/055-coord-indexed/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T102: Seal the statements that close matrices as linear maps
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T101, T100, lean-categories 015 T20343, lean-categories 015 T20336, lean-categories 015 T20337, lean-categories 015 T20338, lean-categories 015 T20339, lean-categories 015 T20314, lean-categories 015 T20342, T28066
Paths: tests/fixed/056-coord/**, tests/checked/Coord.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 056.from-based, 056.to-indexed, 056.forget-to-finite-free, 056.based-square, 056.free-square, 056.coordinates, 056.matrix-of-map, 056.composition, 056.change-of-basis, 056.equivalence-matrices, 056.dual, 056.tensor, 056.direct-sum, 056.general-linear-group, 056.based-submodule, 056.adapted-bases, matrices-r.to-modules, matrices-r.equivalence-finite-free
Category: 056-coord
Proves: a matrix is the coordinate table of a linear map between based modules

### Write
A matrix over R of size m × n is not a morphism of modules. It names a linear map after a basis is chosen on both sides.

1. In the bases (e₁,e₂) the inclusion of the even-sum submodule with basis s = (1,1), t = (1,−1) has the matrix [1,1;1,−1] with determinant −2 and Smith form diag(1,2), so the quotient is ℤ/2. Adapted bases: (1,1), (0,1) of ℤ² and (1,1), (0,2) of S.
2. Change of bases. The projection (x,y) ↦ x has the matrix [1,0] in the standard bases and [0,1] after the exchange of the source basis. With A for the source and B for the target the new matrix is B⁻¹ F A.
3. The swap e₁ ↔ e₂ of ℤ² has rank 2, matrix [0,1;1,0] and determinant −1.
4. Block sums and tensor products. For f : ℤ² → ℤ² and g : ℤ³ → ℤ³ the map f ⊕ g has rank rank(f) + rank(g), and f ⊗ g has rank rank(f) · rank(g). The map f ⊗ g goes from M₁ ⊗ M₂ to N₁ ⊗ N₂; it ends in a module N only after composition with a chosen bilinear N₁ × N₂ → N. The map M₁ ⊕ M₂ → N given by f and g is not f ⊕ g.
5. New: composition of maps is the product of the matrices in the order of composition, and the matrix of the dual map is the transpose.

File `tests/fixed/056-coord/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let F := FreeModule(R, Fin(2))
let G := FreeModule(R, Fin(1))
let N := [1, 1; 1, -1] in Mat₂(ℤ)
let P := [0, 1; 1, 0] in Mat₂(ℤ)
let S := SmithForm(((u, v) ↦ (u + v, u - v) in Hom(F, F)))
test coord_v0.determinant "1·(-1) - 1·1 = -2":
  assert N.det() = -2
  assert P.det() = -1
  assert (N * P).det() = 2
test coord_v0.smith "The entries generate the unit ideal and the determinant is 2 up to sign":
  assert S.diagonal() = ((u, v) ↦ (u, 2*v) in Hom(F, F))
test coord_v0.composition "N·P exchanges the columns of N":
  assert N * P = [1, 1; -1, 1] in Mat₂(ℤ)
  assert P * N = [1, -1; 1, 1] in Mat₂(ℤ)
let f := (x, y) ↦ (x, 0) in Hom(F, F)
let g := (x, y) ↦ (0, y) in Hom(F, F)
let D := Coproduct(F, F)
let both := D.factor(f, g)
test coord_v0.copairing "[f,g](u,v) = f(u) + g(v); on (e₂, e₁) it is 0, so it is not injective, while its image is all of ℤ²":
  assert both ∘ D.leg(0) = f
  assert both ∘ D.leg(1) = g
  assert both.ker().rank() = 2
  assert both.im().rank() = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/056-coord/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Coord.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Coord.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/056-coord/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/056-coord/acceptance-v0.cas` prints `pass tests/fixed/056-coord/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T104: Seal the statements that close finitely generated modules
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T078, T098, lean-categories 015 T20389, lean-categories 015 T20325, lean-categories 015 T20330, lean-categories 015 T20326, lean-categories 015 T29041, lean-categories 015 T20331, lean-categories 015 T20273, lean-categories 015 T20274, lean-categories 015 T20266, T28067
Paths: tests/fixed/058-finitely-generated-modules/**, tests/checked/FinitelyGeneratedModules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 058.finitely-generated, 058.forget-to-modules, 058.choose-cover, 058.closure, 058.noetherian, 058.minimal-number-of-generators, 058.structure-theorem, 058.invariant-factors, 058.torsion-splitting, 058.annihilator, 058.order-and-length, 058.isomorphism-decision, 058.homomorphism-group, 025.tensor, 025.tensor-direct-sum, 025.direct-sum
Category: 058-finitely-generated-modules
Proves: finite generation as existence of a cover; sums and tensor products over ℤ

### Write
Finite generation is a property: a surjection from some Rⁿ exists. A chosen surjection is an object of the category of T098.

1. (ℤ² ⊕ ℤ/5) ⊗ (ℤ³ ⊕ ℤ/7) ≅ ℤ⁶ ⊕ (ℤ/7)² ⊕ (ℤ/5)³, of rank 6, because ℤ/5 ⊗ ℤ/7 = 0. The direct sum of the two modules is another object: ℤ⁵ ⊕ ℤ/5 ⊕ ℤ/7 ≅ ℤ⁵ ⊕ ℤ/35, of rank 5.
2. The torsion of the tensor product has order 7² · 5³ = 6125 and invariant factors (5), (35), (35).
3. A submodule of ℤⁿ is finitely generated. ℚ is not a finitely generated ℤ-module: any finite set of fractions has a common denominator d, and 1/(2d) is not in its span.
4. New: a surjective endomorphism of a finitely generated module is an isomorphism; an injective one need not be, as doubling on ℤ shows. Hom(ℤ/4 ⊕ ℤ, ℤ/6) has 2 · 6 = 12 elements.

File `tests/fixed/058-finitely-generated-modules/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let F2 := FreeModule(R, Fin(2))
let F3 := FreeModule(R, Fin(3))
let A := Coproduct(F2, ℤ/5 in Modules(R)).obj()
let B := Coproduct(F3, ℤ/7 in Modules(R)).obj()
let T := TensorProduct(A, B)
let D := Coproduct(A, B).obj()
let c := InvariantFactorDecomposition(T)
let d := InvariantFactorDecomposition(D)
test finitely_generated_modules_v0.tensor "2·3 = 6 free summands, two copies of ℤ/7 and three copies of ℤ/5":
  assert c.free_rank() = 6
  assert c.invariant_factors() = (PrincipalIdeal(R, 5), PrincipalIdeal(R, 35), PrincipalIdeal(R, 35))
test finitely_generated_modules_v0.sum "2+3 = 5 and ℤ/5 ⊕ ℤ/7 ≅ ℤ/35":
  assert d.free_rank() = 5
  assert d.invariant_factors() = {0 ↦ PrincipalIdeal(R, 35)}
let G := Coproduct(ℤ/4 in Modules(R), RegularModule(R)).obj()
test finitely_generated_modules_v0.hom "gcd(4,6)·6 = 12":
  assert |Hom(G, ℤ/6 in Modules(R))| = 12
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/058-finitely-generated-modules/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FinitelyGeneratedModules.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FinitelyGeneratedModules.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/058-finitely-generated-modules/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/058-finitely-generated-modules/acceptance-v0.cas` prints `pass tests/fixed/058-finitely-generated-modules/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T105: Seal the statements that close finite free modules
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T100, T104, lean-categories 015 T20340, lean-categories 015 T20333, lean-categories 015 T20334, lean-categories 015 T20321, T28067
Paths: tests/fixed/059-finite-rank-modules/**, tests/checked/FiniteRankModules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, FR-013, SC-001
Catalogue items: 059.finite-free, 059.forget-to-free, 059.forget-to-finitely-generated, 059.forget-square, 059.choose-basis, 059.rank, 059.isomorphism-iff-rank, 059.determinant, 059.trace, 059.dual, 059.tensor-closure, 059.base-change, 057.invariant-basis-number
Category: 059-finite-rank-modules
Proves: the rank decides isomorphism over a nonzero commutative ring

### Write
1. The even-sum submodule S of ℤ² is free of rank 2, like ℤ² itself, and S ≠ ℤ²: rank does not detect the index 2. The saturation of S in ℤ² is ℤ², because 2ℤ² ⊆ S.
2. Ranks: ℤ² ⊕ ℤ³ has 5, ℤ² ⊗ ℤ³ has 6, Hom(ℤ², ℤ³) has 6, the dual of ℤ² has 2.
3. New: the determinant and the trace of an endomorphism need no basis. The endomorphism (x,y) ↦ (x + 2y, 3x + 4y) of ℤ² has determinant −2 and trace 5.

File `tests/fixed/059-finite-rank-modules/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let F := FreeModule(R, Fin(2))
let G := FreeModule(R, Fin(3))
test finite_rank_modules_v0.ranks "2+3, 2·3, 2·3":
  assert Coproduct(F, G).obj().rank() = 5
  assert TensorProduct(F, G).rank() = 6
  assert InternalHom(F, G).rank() = 6
let f := (x, y) ↦ (x + 2*y, 3*x + 4*y) in Hom(F, F)
test finite_rank_modules_v0.determinant "1·4 - 2·3 = -2 and 1 + 4 = 5":
  assert f.det() = -2
  assert f.trace() = 5
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/059-finite-rank-modules/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FiniteRankModules.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FiniteRankModules.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/059-finite-rank-modules/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/059-finite-rank-modules/acceptance-v0.cas` prints `pass tests/fixed/059-finite-rank-modules/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T103: Seal the statements that close free modules
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T105, T093, lean-categories 015 T20332, lean-categories 015 T20320, lean-categories 015 T20324, lean-categories 015 T20321, T20473
Paths: tests/fixed/057-free-modules/**, tests/checked/FreeModules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 057.free, 057.forget-to-modules, 057.free-module, 057.choose-basis, 057.closure, 057.submodules-over-pid, 057.projective-torsion-free, 057.invariant-basis-number, 057.rank, 057.isomorphism-decision, 057.torsion-free-decision, 057.vector-spaces
Category: 057-free-modules
Proves: freeness as existence of a basis; subgroups of ℤⁿ are free

### Write
Freeness is a property: some basis exists. A chosen basis is an object of the category of T099. A kernel does not come with a preferred basis.

1. The even-sum submodule S of ℤ² is free of rank 2. Every submodule of a free module over a principal ideal domain is free of rank at most that of the module.
2. Over ℚ[x,y] the ideal (x,y) is a submodule of a free module and is not free: any two of its elements f, g satisfy the relation g·f − f·g = 0, so a basis has one element, and (x,y) is not principal.
3. ℤ/2 is free over the ring ℤ/2 and not over ℤ. Restriction of scalars does not preserve freeness.
4. New: over the zero ring all free modules are isomorphic, so rank needs a nonzero ring. ℤ² and ℤ³ are not isomorphic: tensoring with 𝔽₂ gives 4 and 8 elements. A finitely generated torsion-free module over ℤ is free; ℚ is torsion-free over ℤ and not free, because every element is divisible by 2.

File `tests/fixed/057-free-modules/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let F := FreeModule(R, Fin(2))
let G := FreeModule(R, Fin(3))
let A := ℤ/2 in Modules(R)
let S := span({((1, 1) in F), ((1, -1) in F)})
test free_modules_v0.free "A finitely generated module over ℤ is free exactly when it has no torsion":
  assert S.domain().is_free()
  assert S.domain().rank() = 2
  assert A.is_free() = false
  assert Coproduct(F, A).obj().is_free() = false
test free_modules_v0.rank "2^2 = 4 and 2^3 = 8 maps to ℤ/2":
  assert |Hom(F, A)| = 4
  assert |Hom(G, A)| = 8
  assert |Iso(F, G)| = 0
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/057-free-modules/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FreeModules.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FreeModules.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/057-free-modules/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/057-free-modules/acceptance-v0.cas` prints `pass tests/fixed/057-free-modules/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T036: Seal the statements that close submodules, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T035, lean-categories 015 T20365, lean-categories 015 T20271, lean-categories 015 T20358, lean-categories 015 T20359, lean-categories 015 T20360, T20445
Paths: tests/fixed/028-subobjects-modules-r/**, tests/checked/SubobjectsModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 028.submodule, 028.domain, 028.ambient, 028.inclusion, 028.membership, 028.order, 028.equality, 028.span, 028.sum, 028.intersection, 028.bottom-top, 028.lattice
Category: 028-subobjects-modules-r
Proves: submodules are compared by containment inside one ambient module

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/linear_algebra.cas`: `subspaces.dim`, `subspaces.member`, `subspaces.not_member`, `subspaces.kernel`
- `tests/spike/linear-algebra.cas`: `spike.W04.kernel`, `spike.W05.redundant`, `spike.W05.changed_basis`, `spike.W05.different_plane`, `spike.W06.containment`, `spike.W07.zero`, `spike.W01.subobject_ascription`, `spike.W01.module_alias`
- `tests/acceptance/extensions/rx08-ordinary-kernel.cas`: `reconstructed_extensions_20261024.complete.rx08.kernel_zero_composite`, `reconstructed_extensions_20261024.complete.rx08.full_coordinate_inclusion`

1. In ℚ³ let W = span{u₁, u₂}, u₁ = (1,0,1), u₂ = (0,1,1). (1,1,2) = u₁ + u₂ ∈ W; (1,1,0) ∉ W. W is the kernel of a + b − c.
2. Different generators, one submodule: span{u₁, u₂, (1,1,2)} = span{(1,1,2), u₂} = W. span{(1,0,0), u₂} ≠ W. span{u₁} ⊆ W.
3. The span of the zero vector is the submodule {0}.
4. The kernel of the projection (a,b) ↦ a of ℚ² is {(0,t)}: the coordinate t ↦ (0,t) followed by the inclusion is the displayed map for every t.
5. New: sum and intersection. For W' = span{(1,0,0),(0,1,0)}: W ∩ W' = span{(1,−1,0)} and W + W' = ℚ³, with dimensions 2 + 2 = 3 + 1. Submodules do not form a distributive lattice: for the lines L₁, L₂, L₃ of ℚ² spanned by (1,0), (0,1), (1,1), L₃ ∩ (L₁ + L₂) = L₃ and (L₃ ∩ L₁) + (L₃ ∩ L₂) = 0.

File `tests/fixed/028-subobjects-modules-r/acceptance-v0.cas`:

```cas
let T := view (ℚ in CommutativeRings) along «fun.commutative_rings.ring»()
let V := Vec(T, 3) in Modules(T)
let W := span({((1, 0, 1) in V), ((0, 1, 1) in V)})
let X := span({((1, 0, 0) in V), ((0, 1, 0) in V)})
test subobjects_modules_r_v0.modular "a(1,0,1)+b(0,1,1) has third coordinate a+b, which is 0 for b = -a":
  assert W ∩ X = span({((1, -1, 0) in V)})
  assert (W + X).dim() = 3
let P := Vec(T, 2) in Modules(T)
let a := span({((1, 0) in P)})
let b := span({((0, 1) in P)})
let c := span({((1, 1) in P)})
test subobjects_modules_r_v0.not_distributive "The diagonal meets both axes in 0":
  assert c ∩ (a + b) = c
  assert ((c ∩ a) + (c ∩ b)).dim() = 0
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/028-subobjects-modules-r/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SubobjectsModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SubobjectsModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/028-subobjects-modules-r/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/028-subobjects-modules-r/acceptance-v0.cas` prints `pass tests/fixed/028-subobjects-modules-r/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T037: Seal the statements that close isomorphisms of submodules, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T036, lean-categories 015 T20375, lean-categories 015 T20370, lean-categories 015 T20371, T20445
Paths: tests/fixed/029-core-subobjects-modules-r/**, tests/checked/CoreSubobjectsModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 029.isomorphism, 029.domain, 029.ambient, 029.forget, 029.transport, 029.rank, 029.index, 029.quotient-invariants
Category: 029-core-subobjects-modules-r
Proves: invariants of the submodule and of its position differ

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx08-ordinary-kernel.cas`: `reconstructed_extensions_20261024.complete.rx08.kernel_dimension`, `reconstructed_extensions_20261024.complete.rx08.kernel_zero_composite`
- `tests/acceptance/linear_algebra.cas`: `subspaces.dim`
- `tests/spike/linear-algebra.cas`: `spike.W07.dimension`, `spike.W07.cardinality`, `spike.W06.countable`

An isomorphism of submodules N ⊆ M and N' ⊆ M' is an isomorphism M → M' that carries N onto N'.

1. The kernel of the projection ℚ² → ℚ has dimension 1. The plane span{(1,0,1),(0,1,1)} has dimension 2 and ℵ₀ elements; the zero subspace has dimension 0 and 1 element.
2. New: the domain is an invariant that does not determine the submodule. 2ℤ and 3ℤ in ℤ are isomorphic as modules, with quotients of order 2 and 3, so no automorphism of ℤ carries one onto the other. Subspaces of ℚⁿ of one dimension are carried onto each other by an automorphism of ℚⁿ.

File `tests/fixed/029-core-subobjects-modules-r/acceptance-v0.cas`:

```cas
let R := ℤ in Rings
let Z := RegularModule(R)
let A := span({2 in Z})
let B := span({3 in Z})
test core_subobjects_modules_r_v0.domains "Both are free of rank one":
  assert A.domain().rank() = 1
  assert B.domain().rank() = 1
test core_subobjects_modules_r_v0.positions "[ℤ : 2ℤ] = 2 and [ℤ : 3ℤ] = 3":
  assert A.index() = 2
  assert B.index() = 3
  assert A ≠ B
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/029-core-subobjects-modules-r/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CoreSubobjectsModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CoreSubobjectsModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/029-core-subobjects-modules-r/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/029-core-subobjects-modules-r/acceptance-v0.cas` prints `pass tests/fixed/029-core-subobjects-modules-r/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T038: Seal the statements that close isomorphisms of modules, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T033, T063, lean-categories 015 T20374, lean-categories 015 T20354, lean-categories 015 T20356, lean-categories 015 T20355, lean-categories 015 T20278, lean-categories 015 T20334, T28067
Paths: tests/fixed/030-core-modules-r/**, tests/checked/CoreModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 030.isomorphism, 030.forget-to-modules, 030.cardinality, 030.rank, 030.annihilator, 030.aut, 030.end, 030.faithful, 047.annihilator, 059.rank
Category: 030-core-modules-r
Proves: rank, cardinality and annihilator as functions on isomorphism classes

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/linear_algebra.cas`: `subspaces.dim`, `matrices.rank`
- `tests/spike/modules.cas`: `spike.R01.annihilator`, `spike.R01.twelve`, `spike.R01.cyclic_annihilator`, `spike.R02.cardinality`, `spike.R02.rank`, `spike.R02.cyclic_cardinality`
- `tests/category-versions/ideal-generators-v0.cas`: `rank_v0.same_invariant`, `rank_v0.cardinal`, `rank_v0.finite_observation`, `rank_v0.span`
- `tests/spike/negative/integer-module-dimension.cas`, refused as invalid

1. The annihilator of ℤ/4 over ℤ is (4), the annihilator of ℤ/12 is (12). ℤ/4 has 4 elements and rank 0 over ℤ, because no element is linearly independent.
2. The matrix [1,2;2,4] over ℚ has rank 1, and the module that is its image has rank 1: the span of (1,2). As a natural number the rank is 1. [1,2;3,4] has rank 2.
3. Rejected: `integer-module-dimension`: the ℤ-module ℤ/4 is not free, so it has no dimension over ℤ; its rank is 0.
4. New: rank and annihilator do not determine a module: ℤ/2 ⊕ ℤ/4 and ℤ/4 both have annihilator (4) and rank 0, with 8 and 4 elements. Aut(ℤ/4) has 2 elements and End(ℤ/4) has 4.

File `tests/fixed/030-core-modules-r/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let A := ℤ/4 in Modules(R)
let P := Product(ℤ/2 in Modules(R), A).obj()
let Z := RegularModule(R)
test core_modules_r_v0.annihilator "4·(1,1) = 0 and 2·(0,1) ≠ 0":
  assert P.annihilator() = PrincipalIdeal(R, 4)
  assert A.annihilator() = PrincipalIdeal(R, 4)
  assert |P| = 8
  assert P.rank() = 0
test core_modules_r_v0.faithful "Only 0 kills ℤ":
  assert Z.annihilator() = PrincipalIdeal(R, 0)
  assert Z.rank() = 1
test core_modules_r_v0.automorphisms "1 ↦ 1 and 1 ↦ 3":
  assert |Aut(A)| = 2
  assert |End(A)| = 4
  assert |Aut(Z)| = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/030-core-modules-r/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CoreModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CoreModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/030-core-modules-r/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/030-core-modules-r/acceptance-v0.cas` prints `pass tests/fixed/030-core-modules-r/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T064: Seal the statements that close quotient modules, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T036, lean-categories 015 T20372, lean-categories 015 T20366, lean-categories 015 T20367, lean-categories 015 T20368, lean-categories 015 T20261, lean-categories 015 T20262, T20445
Paths: tests/fixed/048-quotients-modules-r/**, tests/checked/QuotientsModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 048.quotient, 048.quotient-by-submodule, 048.ambient, 048.codomain, 048.kernel-correspondence, 048.point-equality, 048.descend, 048.induced-map, 048.order, 025.quotient, 025.cokernel
Category: 048-quotients-modules-r
Proves: quotients by a submodule with the projection and the descended map

### Write
The statements already exist in the files below, except those marked as new.

- `tests/spike/linear-algebra.cas`: `ceiling.X14.linear_image`
- `tests/acceptance/extensions/rx08-ordinary-kernel.cas`: `reconstructed_extensions_20261024.complete.rx08.kernel_zero_composite`
- `tests/spike/modules.cas`: `spike.cyclic.full_inclusion`

1. The linear form a + b − c on ℚ³ is surjective. The projection of ℚ² to the first coordinate vanishes on its kernel. The reduction ℤ/4 → ℤ/2 sends 3 to 1.
2. New: the quotient ℤ/4ℤ of ℤ: 1 and 5 have one image, 1 and 3 do not; a map f : ℤ → M descends exactly when f(4) = 0, and the descended map is unique. The quotient of ℚ³ by the kernel of a + b − c is isomorphic to ℚ. Quotients of M correspond to submodules of M with the order reversed: 4ℤ ⊆ 2ℤ gives ℤ/4 → ℤ/2.

File `tests/fixed/048-quotients-modules-r/acceptance-v0.cas`:

```cas
let R := ℤ in Rings
let Z := RegularModule(R)
let zero := t ↦ 0 in Hom(Z, Z)
let Q := Coequalizer(zero, (t ↦ 4*t in Hom(Z, Z)))
let D := Coequalizer(zero, (t ↦ 2*t in Hom(Z, Z)))
let q := Q.leg(1)
let r := D.leg(1)
let s := Q.factor(r)
test quotients_modules_r_v0.classes "5 - 1 = 4 and 3 - 1 = 2":
  assert |Q.obj()| = 4
  assert q(1) = q(5)
  assert q(1) ≠ q(3)
test quotients_modules_r_v0.descent "4 is a multiple of 2":
  assert s ∘ q = r
  assert s(q(3)) = r(1)
```

File `tests/fixed/048-quotients-modules-r/refused/acceptance-v0-descent.cas`, refused as invalid: The map ℤ → ℤ/4 does not send 2 to 0, so it does not descend to ℤ/2ℤ.

```cas
let R := ℤ in Rings
let Z := RegularModule(R)
let zero := t ↦ 0 in Hom(Z, Z)
let Q := Coequalizer(zero, (t ↦ 4*t in Hom(Z, Z)))
let D := Coequalizer(zero, (t ↦ 2*t in Hom(Z, Z)))
let bad := D.factor(Q.leg(1))
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/048-quotients-modules-r/acceptance-v0.cas	pass	default	-
tests/fixed/048-quotients-modules-r/refused/acceptance-v0-descent.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/QuotientsModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/QuotientsModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/048-quotients-modules-r/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/048-quotients-modules-r/acceptance-v0.cas` prints `pass tests/fixed/048-quotients-modules-r/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T065: Seal the statements that close modules with a point, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T033, lean-categories 015 T20382, lean-categories 015 T20380, lean-categories 015 T20381, lean-categories 015 T20258, T20430
Paths: tests/fixed/049-module-points/**, tests/checked/ModulePoints.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 049.point, 049.morphism, 049.projection, 049.zero-point, 049.forget-to-pointed-sets, 049.fibre-operations, 049.image-of-point, 049.annihilator-of-point, 025.represented-by-regular
Category: 049-module-points
Proves: a module with an element; morphisms carry the element to the element

### Write
The statements already exist in the files below, except those marked as new.

- `tests/spike/linear-algebra.cas`: `spike.M01.first_column`, `spike.W08.kernel_element`, `spike.W09.first_image`
- `tests/spike/modules.cas`: `spike.R02.member`, `spike.R01.nonannihilator`

An object is a pair (M, m) with m ∈ M; a morphism (M, m) → (N, n) is a linear map f with f(m) = n.

1. [1,2;3,4] sends (1,0) to (1,3), so it is a morphism from (ℚ², (1,0)) to (ℚ², (1,3)). The form a + b − c sends (1,1,2) to 0. (x,y,z) ↦ (2x+3y+z, x−y, 3z−x) sends (1,0,0) to (2,1,−1).
2. 2 is an element of ℤ/4 with 2 • 1 ≠ 0.
3. New: the annihilator of the point 2 of ℤ/4 is (2), the annihilator of 1 is (4), so no morphism (ℤ/4, 2) → (ℤ/4, 1) exists, while (ℤ/4, 1) → (ℤ/4, 2) has the one morphism t ↦ 2t. An operation of the module, such as (m, m') ↦ m + m', acts on the points of one module and not on pairs of points of different modules.

File `tests/fixed/049-module-points/acceptance-v0.cas`:

```cas
let R := ℤ in Rings
let A := ℤ/4 in Modules(R)
let H := {f ∈ Hom(A, A) | f(1 in A) = (2 in A)}
let K := {f ∈ Hom(A, A) | f(2 in A) = (1 in A)}
test module_points_v0.morphisms "f(2) = 2f(1) is even, so it is never 1":
  assert |H| = 1
  assert |K| = 0
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/049-module-points/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ModulePoints.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ModulePoints.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/049-module-points/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/049-module-points/acceptance-v0.cas` prints `pass tests/fixed/049-module-points/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T078: Seal the statements that close isomorphisms of modules, version 1
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T038, T073, lean-categories 015 T20374, lean-categories 015 T20357, lean-categories 015 T20355, lean-categories 015 T20356, lean-categories 015 T29041, lean-categories 015 T20389, lean-categories 015 T20318, lean-categories 015 T29040, lean-categories 015 T20388, lean-categories 015 T20394, T28067
Paths: tests/fixed/030-core-modules-r/**, tests/checked/CoreModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, FR-013, SC-001
Catalogue items: 030.invariant-factors, 030.fitting-ideal, 030.isomorphism-decision, 030.choose-isomorphism, 030.rank, 030.cardinality, 030.annihilator, 030.number-of-generators, 058.structure-theorem, 058.smith-generators, 058.elementary-divisors, 058.divisors-conversion, matrices-r.smith-form, matrices-r.smith-uniqueness, matrices-r.equivalence-decision, presentations-r.smith-decomposition, presentations-r.fitting-ideal, 052.relation-quotient
Category: 030-core-modules-r
Proves: invariant factors belong to the module, Smith transforms to the presentation

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/invariant-factors-v1.cas`
- `tests/category-versions/fitting-ideal-transport-v1.cas`

A decomposition is a chosen isomorphism M ≅ ℤʳ ⊕ ⊕ ℤ/dᵢ with dᵢ ∣ dᵢ₊₁ and no dᵢ a unit. The rank r and the ideals (dᵢ) do not depend on a choice; the isomorphism does.

1. M = ℤ/4 ⊕ ℤ/6 ⊕ ℤ, the cokernel of (a,b) ↦ (4a, 6b, 0): rank 1 and invariant factors (2), (12), not the entries 4 and 6 of the presentation. The decomposition and its inverse compose to both identities. The class of (1,0,0) has order 4 in M and in the decomposed module.
2. ℤ/2 ⊕ ℤ/12 ⊕ ℤ has the same invariants; the two chosen decompositions compose to mutually inverse isomorphisms with M. ℤ/24 ⊕ ℤ has rank 1 and torsion of the same order 24, but the single factor (24), so it is not isomorphic to M.
3. Smith form of the matrix d of M: invertible P and V with P d V = diag(2, 12), as a 3 × 2 matrix with a zero last row. P carries the image of d onto the image of the diagonal, so it induces an isomorphism of the cokernels whose inverse is induced by P⁻¹.
4. diag(1, 6, 0) on ℤ³: the nonzero diagonal entries are 1 and 6, the cokernel has rank 1 and the single factor (6). The unit entry gives no factor. Both comparison maps of cokernels are inverse to each other.
5. Fitting ideals. ℤ²: Fitt₀ = Fitt₁ = (0), Fitt₂ = Fitt₃ = (1). ℤ ⊕ ℤ/6: Fitt₀ = (0), Fitt₁ = (6), Fitt₂ = (1). ℤ/6: Fitt₀ = (6), Fitt₁ = (1). The ideals belong to the module; the module need not come with a presentation.
6. ℤ/2 × ℤ/3 has rank 0, the single factor (6) and 6 elements.
7. New: the least number of generators of ℤ/4 ⊕ ℤ/6 is 2 and that of ℤ/2 ⊕ ℤ/3 is 1. The elementary divisors of ℤ/4 ⊕ ℤ/6 are 2, 3, 4, and Fitt₀ = (24), Fitt₁ = (2). The annihilator is (12) and differs from Fitt₀.

File `tests/fixed/030-core-modules-r/acceptance-v1.cas`:

```cas
let R := ℤ in CommutativeRings
let M := Product(ℤ/4 in Modules(R), ℤ/6 in Modules(R)).obj()
let N := Product(ℤ/2 in Modules(R), ℤ/12 in Modules(R)).obj()
let K := ℤ/24 in Modules(R)
let c := InvariantFactorDecomposition(M)
test core_modules_r_v1.ideals "Fitt₀ = (4·6); Fitt₁ = (gcd(4,6)); the annihilator is (lcm(4,6))":
  assert FittingIdeal(M, 0) = PrincipalIdeal(R, 24)
  assert FittingIdeal(M, 1) = PrincipalIdeal(R, 2)
  assert FittingIdeal(M, 2) = PrincipalIdeal(R, 1)
  assert M.annihilator() = PrincipalIdeal(R, 12)
test core_modules_r_v1.classification "Three abelian groups of order 24":
  assert c.free_rank() = 0
  assert c.invariant_factors() = (PrincipalIdeal(R, 2), PrincipalIdeal(R, 12))
  assert InvariantFactorDecomposition(N).invariant_factors() = c.invariant_factors()
  assert |Iso(M, K)| = 0
  assert |K| = |M|
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/030-core-modules-r/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CoreModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CoreModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/030-core-modules-r/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/030-core-modules-r/acceptance-v1.cas` prints `pass tests/fixed/030-core-modules-r/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T087: Seal the statements that close modules, version 1
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T033, T078, lean-categories 015 T20379, lean-categories 015 T20259, lean-categories 015 T29030, lean-categories 015 T29032, lean-categories 015 T20273, lean-categories 015 T20274, lean-categories 015 T29031, lean-categories 015 T20270, lean-categories 015 T20264, lean-categories 015 T20356, lean-categories 015 T20387, T20473
Paths: tests/fixed/025-modules-r/**, tests/checked/ModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 025.hom-module, 025.dual, 025.dual-map, 025.double-dual, 025.evaluation-pairing, 025.tensor, 025.pure-tensors, 025.tensor-map, 025.tensor-hom-adjunction, 025.tensor-direct-sum, 025.torsion, 025.torsion-free-quotient, 025.point-annihilator, 025.solution-fibre, 030.action-by-functors, finitely-presented-modules-r.tensor-and-hom-objects, presentations-r.tensor, presentations-r.hom-module
Category: finitely-presented-modules-r
Proves: tensor products, Hom, duals and torsion of presented modules

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/internal-hom-v1.cas`
- `tests/category-versions/module-universal-v1.cas`
- `tests/spike/negative/wrong-internal-hom-endpoint.cas`, refused as invalid

1. Hom is contravariant in the first variable. With h : ℤ/2 → ℤ/4, 1 ↦ 2, and g : ℤ/4 → ℤ/2, 1 ↦ 1: precomposition with h sends id_{ℤ/4} to h, postcomposition with g sends it to g; the two operations commute, and both together are zero, because g ∘ h = 0. Identities act as the identity.
2. The dual Hom(ℤ/4, ℤ) and the double dual are 0, although ℤ/4 has 4 elements; the map to the double dual sends 1 to 0. For a finite free module this map is an isomorphism. A coevaluation ℤ → M ⊗ M* exists for finitely generated projective modules only.
3. New, for M = ℤ ⊕ ℤ/2, the cokernel of ℤ → ℤ², 1 ↦ (0,2): the torsion submodule is the summand ℤ/2; the torsion-free quotient is ℤ; M ⊗ M ≅ ℤ ⊕ (ℤ/2)³; the dual is ℤ; Hom(M, ℤ/2) has 4 elements; the extension to 𝔽₂ has dimension 2. The element (0,1) has annihilator (2), and (1,1) has annihilator 0.

File `tests/fixed/025-modules-r/acceptance-v1.cas`:

```cas
let R := ℤ in CommutativeRings
let F := FreeModule(R, Fin(2))
let G := FreeModule(R, Fin(1))
let Q := Coequalizer((t ↦ (0, 0) in Hom(G, F)), (t ↦ (0, 2*t) in Hom(G, F)))
let M := Q.obj()
let q := Q.leg(1)
let T := TensorProduct(M, M)
let c := InvariantFactorDecomposition(T)
test modules_r_v1.torsion "(m,n) is torsion exactly when m = 0":
  assert |M.torsion()| = 2
  assert q((0, 1) in F) ∈ M.torsion()
  assert q((1, 1) in F) ∉ M.torsion()
  assert 2 • q((0, 1) in F) = 0 in M
test modules_r_v1.tensor "(ℤ⊕ℤ/2)⊗(ℤ⊕ℤ/2) = ℤ⊕ℤ/2⊕ℤ/2⊕ℤ/2":
  assert c.free_rank() = 1
  assert c.invariant_factors() = (PrincipalIdeal(R, 2), PrincipalIdeal(R, 2), PrincipalIdeal(R, 2))
test modules_r_v1.hom "2·2 = 4 maps to ℤ/2, and the dual is free of rank 1":
  assert |Hom(M, ℤ/2 in Modules(R))| = 4
  assert InternalHom(M, G).rank() = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/025-modules-r/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/025-modules-r/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/025-modules-r/acceptance-v1.cas` prints `pass tests/fixed/025-modules-r/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T089: Seal the statements that close quotient modules, version 1
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T234, T064, T078, lean-categories 015 T20372, lean-categories 015 T20366, lean-categories 015 T20367, lean-categories 015 T20368, lean-categories 015 T20369, lean-categories 015 T20270, lean-categories 015 T20402, T20473
Paths: tests/fixed/048-quotients-modules-r/**, tests/checked/QuotientsModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 048.quotient-by-relations, 048.point-equality, 048.representative, 048.descend, 048.third-isomorphism, 048.quotient-isomorphism, 048.subquotient, 048.section-of-torsion-free-quotient, 048.dual-of-quotient, 025.torsion-free-quotient, endomorphism-modules.invariants-coinvariants
Category: 048-quotients-modules-r
Proves: representatives and sections of quotient maps are chosen data

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/module-universal-v1.cas`: `module_universal.coequalizer.equation`, `module_universal.coequalizer.factor`, `module_universal.coequalizer.iso`, `module_universal.residue_coequalizer`, `module_universal.residue_projection`
- `tests/category-versions/invariant-factors-v1.cas`: `invariant_factors_v1.smith_cokernel`, `invariant_factors_v1.unit_cokernel`

1. ℤ² modulo the relation (t,0) ~ (0,t) is ℤ by the sum of the coordinates. ℤ modulo 2ℤ has 2 elements. An invertible change of the target carries a relation module onto its image, and the cokernels are isomorphic by the induced maps.
2. M = ℤ ⊕ ℤ/2 modulo its torsion is ℤ. The projection has a section, because ℤ is free; the sections are n ↦ (n, 0) and n ↦ (n, n mod 2), so none is distinguished.
3. The projection ℤ/4 → ℤ/2 has no section: an element of ℤ/4 over 1 has order 4. A representative of a class can always be chosen; the choice is not linear here.
4. New: coinvariants. For the exchange of the coordinates of ℤ² the coinvariants are ℤ² modulo (1,−1), isomorphic to ℤ by the sum. For the sign action n ↦ −n on ℤ they are ℤ/2. 4ℤ ⊆ 2ℤ ⊆ ℤ: (ℤ/4ℤ)/(2ℤ/4ℤ) ≅ ℤ/2ℤ.

File `tests/fixed/048-quotients-modules-r/acceptance-v1.cas`:

```cas
let R := ℤ in CommutativeRings
let A := ℤ/4 in Modules(R)
let C := ℤ/2 in Modules(R)
let Z := RegularModule(R)
let r := LinearMapByGenerator(A, C, 1 in A, 1 in C)
test quotients_modules_r_v1.no_section "Homomorphisms ℤ/2 → ℤ/4 are 0 and 1 ↦ 2, and r(2) = 0":
  assert |Hom(C, A)| = 2
  assert |{s ∈ Hom(C, A) | r ∘ s = id(C)}| = 0
let neg := n ↦ -n in Hom(Z, Z)
let Q := Coequalizer(neg, id(Z))
test quotients_modules_r_v1.coinvariants "n - (-n) = 2n":
  assert |Q.obj()| = 2
  assert Q.leg(1)(3) = Q.leg(1)(1)
let F := FreeModule(R, Fin(2))
let swap := (x, y) ↦ (y, x) in Hom(F, F)
let P := Coequalizer(swap, id(F))
let d := P.factor(((x, y) ↦ x + y in Hom(F, Z)))
test quotients_modules_r_v1.exchange "(x,y) - (y,x) = (x-y)(1,-1)":
  assert d.is_isomorphism()
  assert d(P.leg(1)((2, 3) in F)) = 5 in Z
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/048-quotients-modules-r/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/QuotientsModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/QuotientsModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/048-quotients-modules-r/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/048-quotients-modules-r/acceptance-v1.cas` prints `pass tests/fixed/048-quotients-modules-r/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T093: Seal the statements that close submodules, version 1
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T234, T036, T089, lean-categories 015 T20365, lean-categories 015 T20360, lean-categories 015 T20359, lean-categories 015 T29042, lean-categories 015 T20361, lean-categories 015 T20362, lean-categories 015 T29031, lean-categories 015 T29040, lean-categories 015 T20402, lean-categories 015 T20248, T20473
Paths: tests/fixed/028-subobjects-modules-r/**, tests/checked/SubobjectsModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 028.sum, 028.intersection, 028.saturation, 028.is-saturated, 028.complement, 028.projection-along, 028.modular-isomorphism, 028.comap, 028.map, 028.cyclic-submodule, 028.invariant-submodules, 025.torsion, matrices-r.saturation, matrices-r.unimodular-completion, endomorphism-modules.invariants-coinvariants, polynomial-rings.partial-derivative
Category: 028-subobjects-modules-r
Proves: sums, intersections and saturation of submodules of ℤⁿ

### Write
The statements already exist in the files below, except those marked as new.

- `tests/spike/calculus-series.cas`: `spike.I01.kernel`
- `tests/category-versions/module-universal-v1.cas`: `module_universal.equalizer.rank`, `module_universal.equalizer.equation`, `module_universal.equalizer.factor`, `module_universal.zero_equalizer`

1. The kernel of the derivative on ℚ[x], as a ℚ-linear map, is the submodule of constants; the kernel is not an ideal and not a ℚ[x]-submodule.
2. The diagonal of ℤ² is the equalizer of the two projections. The kernel of 2 on ℤ is 0.
3. New, in ℤ² with S = {(x,y) : x + y even}, D = span{(1,1)}, E = span{(1,−1)}: D + E = S has index 2, and D ∩ E = 0. The saturation of S is ℤ². The saturation of span{(2,4)} is span{(1,2)}, with quotient of order 2.
4. D is saturated, so it has a complement, for example span{(0,1)}; E is not a complement of D, because D + E ≠ ℤ². span{(2,4)} has no complement, since the quotient ℤ²/span{(2,4)} ≅ ℤ ⊕ ℤ/2 has torsion.
5. Invariants of the exchange of the coordinates of ℤ² are D; the elements on which it acts by −1 are E. In M = ℤ ⊕ ℤ/2 the torsion submodule is a direct summand; its complements are span{(1,0)} and span{(1,1)}.
6. 4ℤ + 6ℤ = 2ℤ, 4ℤ ∩ 6ℤ = 12ℤ, and 4ℤ/(4ℤ ∩ 6ℤ) ≅ (4ℤ + 6ℤ)/6ℤ, both of order 3.

File `tests/fixed/028-subobjects-modules-r/acceptance-v1.cas`:

```cas
let R := ℤ in CommutativeRings
let F := FreeModule(R, Fin(2))
let D := span({((1, 1) in F)})
let E := span({((1, -1) in F)})
let N := span({((2, 4) in F)})
let H := span({((0, 1) in F)})
test subobjects_modules_r_v1.index "det(1,1;1,-1) = -2":
  assert (D + E).index() = 2
  assert (D ∩ E).rank() = 0
  assert ((1, 0) in F) ∉ D + E
  assert (D + H).index() = 1
test subobjects_modules_r_v1.saturation "gcd(2,4) = 2":
  assert N.saturation() = span({((1, 2) in F)})
  assert N ≠ N.saturation()
  assert D.saturation() = D
  assert (D + E).saturation().index() = 1
let swap := (x, y) ↦ (y, x) in Hom(F, F)
let I := Equalizer(swap, id(F))
let J := Equalizer(swap, ((x, y) ↦ (-x, -y) in Hom(F, F)))
test subobjects_modules_r_v1.invariants "(x,y) = (y,x) and (y,x) = (-x,-y)":
  assert I.leg(0).im() = D
  assert J.leg(0).im() = E
let Z := RegularModule(R)
test subobjects_modules_r_v1.integers "gcd 2 and lcm 12":
  assert span({4 in Z}) + span({6 in Z}) = span({2 in Z})
  assert span({4 in Z}) ∩ span({6 in Z}) = span({12 in Z})
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/028-subobjects-modules-r/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SubobjectsModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SubobjectsModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/028-subobjects-modules-r/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/028-subobjects-modules-r/acceptance-v1.cas` prints `pass tests/fixed/028-subobjects-modules-r/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T153: Seal the statements that close the inspection of objects
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T234, T099, lean-categories 015 T20384, lean-categories 015 T20303, lean-categories 015 T20305, lean-categories 015 T20306, lean-categories 015 T20308, lean-categories 015 T20310, lean-categories 015 T20383, lean-categories 015 T20073, T28066
Paths: tests/fixed/vector-spaces-k/**, tests/checked/VectorSpacesK.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-014, SC-001
Catalogue items: 053.standard, 053.coordinates, 053.change-of-frame, 053.cardinality, 053.enumeration, 054.enumeration, 055.from-based, vector-spaces-k.dimension, 046.rank, 046.nth, 045.cardinality
Category: vector-spaces-k
Proves: inspection reports hypotheses and constructions and computes nothing

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/object-discovery.cas`
- `tests/session/object-discovery-inert.cas`
- `tests/session/object-discovery-missing-evidence.cas`

`inspect X` prints what the registry knows of the object X: the categories in which it is placed, the constructions that apply to it, their hypotheses with the state `supplied` or `not supplied`, the functors from its category, and for each value whether it has been computed. It starts no computation and changes no binding.

1. (ℤ/5)³ with the standard basis. Before a computation `inspect` reports no cardinality; after `let n5 := |B5|` it reports the retained value 125. The comparison with triples of residues and its inverse compose to both identities.
2. Position 42 of the ranking is (1,3,2), as 42 = 1 · 25 + 3 · 5 + 2, and the position of (1,3,2) is 42.
3. The frame (e₂, e₁, e₃) of the same module: e₁ has the coordinates (0,1,0) and the position 5, while in the standard frame it has (1,0,0) and the position 25. Position 25 in the exchanged frame is e₂.
4. ℤ² with the standard basis has ℵ₀ elements, and position 4 is (−1,−1).
5. ℝ¹ has 2^ℵ₀ elements, and no enumeration. ℝ⁰ has 1 element, of position 0.
6. For an arbitrary rational a, `inspect a` reports that the inverse needs a ≠ 0 and that this is not supplied. After `assume ha : a ≠ 0` the hypothesis is reported as supplied by ha. `#explain_route` for 1/a reports the missing hypothesis in the first case and a route in the second.
7. The report of `object-discovery-inert` is the same with the released leaves and with the empty manifest, except for the lines that name a leaf.
8. New: the same distinctions for a second field and dimension.

File `tests/fixed/vector-spaces-k/acceptance-v0.cas`:

```cas
let k := ZMod(3) in CommutativeRings
let B := BasedVec(k, 2)
let c := based_carrier(B)
let P := target(c)
let e := presentation(c)
let d := inverse_presentation(c)
let E := RankedTransport(RankedProduct(RankedResidues(3), 2), c)
let s := {0 ↦ 1, 1 ↦ 0} : Fin(2) → Fin(2)
let D := PermutedBasedVec(k, 2, s)
let w := based_carrier(D)
let G := RankedTransport(RankedProduct(RankedResidues(3), 2), w)
inspect B
test vector_spaces_k_v0.positions "5 = 1·3 + 2, and with the exchanged frame 7 = 2·3 + 1":
  assert |B| = 9
  assert e(E[5]) = (1, 2) in P
  assert E.indexOf(d((1, 2))) = 5
  assert G.indexOf(d((1, 2))) = 7
  assert e ∘ d = id(P)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/vector-spaces-k/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/VectorSpacesK.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/VectorSpacesK.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/vector-spaces-k/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/vector-spaces-k/acceptance-v0.cas` prints `pass tests/fixed/vector-spaces-k/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.
