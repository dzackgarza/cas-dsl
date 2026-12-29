# Closing tasks of version 3

Each section closes one version of a mathematical category. The category version is delivered when the integration task of its milestone has run and every statement that the section names prints `pass`, or prints `gap` because the release manifest declares its region as not yet covered. The sections state the mathematics in words; the files state it in the surface language. The mathematical sentence is binding.

The generated tasks of a category contain a statement for every catalogue item. The statements here are the ones that several items answer together, with their maps, their factors and the counterexamples that distinguish similar notions. The requirement ids are those of [spec.md](../../001-categorical-research-language/spec.md). The rules for test files are in [tests.md](../../001-categorical-research-language/architecture/tests.md), the terms in [kernel-conventions.md](../../001-categorical-research-language/kernel-conventions.md).

The entry of a task in [tasks.md](../tasks.md) names its milestone and the milestones of the formalization and of the leaves whose results it uses.

## T045: Seal the statements that close commutative algebras, version 0
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, lean-categories 016 T30347, lean-categories 016 T30335, lean-categories 016 T30343, lean-categories 016 T30337, lean-categories 016 T30338, lean-categories 016 T30336, T30395
Paths: tests/fixed/035-algebras/**, tests/checked/AlgebrasInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 035.from-structure-map, 035.hom, 035.scalar-algebras, 035.initial-algebra, 035.free-commutative-algebra, 035.forget-to-commutative-rings, 035.forget-to-modules, 035.additive-magma, 035.multiplicative-magma, 035.magma-functors-differ, 035.underlying-set-cell
Category: 035-algebras
Proves: a commutative algebra is a homomorphism out of the base ring

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/algebras_schemes.cas`: `algebras.polynomials_several`, `algebras.polynomials`
- `tests/spike/negative/scalar-as-algebra.cas`, refused as invalid

A commutative R-algebra is a homomorphism of commutative rings R → A. Its morphisms are the homomorphisms A → B under R.

1. ℂ[x₀, …, x₉] with the inclusion of the constants is a ℂ-algebra; ℚ[x] is a ℚ-algebra in the same way.
2. The underlying commutative ring and the underlying module of an algebra have the same underlying set. The addition and the multiplication give two different magmas on it: in ℚ[x], x + x = 2x and x · x = x².
3. The base ring with its identity is the initial algebra, so there is exactly one algebra homomorphism ℚ → ℚ[x].
4. Rejected: `scalar-as-algebra`, the number 3 read as a ℂ-algebra: an element of ℂ is not a ring under ℂ.
5. New: an algebra homomorphism ℚ[x] → A corresponds to one element of A, the image of x. An algebra over ℤ/2 is a structure: the reduction ℤ → ℤ/2 makes ℤ/2 a ℤ-algebra, and there is no algebra structure of ℤ over ℤ/2.

File `tests/fixed/035-algebras/acceptance-v0.cas`:

```cas
let k := ZMod(3) in CommutativeRings
let R := k[x]
let S := ZMod(2) in Algebras/ℤ
test algebras_v0.initial "Exactly one homomorphism from the base ring":
  assert |Hom(k in Algebras/k, k in Algebras/k)| = 1
test algebras_v0.free "x may go to each of the 3 elements":
  assert |Hom(R in Algebras/k, k in Algebras/k)| = 3
test algebras_v0.structure "2 = 0 in the algebra ℤ/2, and no homomorphism ℤ/2 → ℤ exists":
  assert |Hom(S, S)| = 1
  assert |Hom(ZMod(2) in CommutativeRings, ℤ in CommutativeRings)| = 0
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/035-algebras/acceptance-v0.cas	pass	default	-
tests/acceptance/algebras_schemes.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/AlgebrasInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/AlgebrasInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/035-algebras/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/035-algebras/acceptance-v0.cas` prints `pass tests/fixed/035-algebras/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T137: Seal the statements that close isomorphisms of pointed sets
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, 002 T129, 002 T068, lean-categories 016 T30074, T38031
Paths: tests/fixed/063-core-pointed-sets/**, tests/checked/CorePointedSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 063.iso, 063.inclusion, 063.forget, 063.forget-square, 063.stabilizer, 063.stabilizer-ambient, 063.remove-point, 074.stabilizer
Category: 063-core-pointed-sets
Scope: v3.215
Proves: an isomorphism of pointed sets conjugates one stabilizer to the other

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/pointed-stabilizers-v0.cas`
- `tests/spike/negative/nonpointed-identity.cas`, refused as invalid
- `tests/spike/negative/nonstabilizer-point.cas`, refused as invalid
- `tests/spike/negative/missing-stabilizer-functor.cas`, refused as invalid

1. X = {a, b, c, d}, and f is the 3-cycle a ↦ b ↦ c ↦ a that fixes d. Then f is an isomorphism (X, a) → (X, b) with inverse g = f⁻¹. The stabilizers H of a and K of b in Aut(X) have 6 elements each.
2. Conjugation s ↦ f ∘ s ∘ g sends H onto K, and the square with the two inclusions commutes. It sends the transposition (b c) to (a c) and (b d) to (c d). The formula g ∘ s ∘ f gives another permutation. Conjugation by g is the inverse on both groups.
3. The square of the inclusion of the stabilizer and of the ambient group is natural: Aut(X, x) → Aut(X) for (X, a) and (X, b), compared by f. On the generators (a b), (b c), (c d) of S₄ the comparison is the identity on permutations.
4. For the relabelling l : X → {p, q, r, s}, a ↦ q, b ↦ s, c ↦ p, d ↦ r, the transposition (b c) goes to (p s), and back along l⁻¹. The empty set has exactly one automorphism.
5. The rejections: the identity of X is no pointed map (X, 0) → (X, 1); the transposition (b d) moves b and is no element of the stabilizer of b; `Stab(Xp)` without the functor on whose value the group acts is no stabilizer.
6. New, on three points: there are 3² = 9 pointed maps (Y, 0) → (Y, 1), of which 2 are isomorphisms, and the stabilizer of a point has 2 elements. Removing the base point leaves a set of 2 elements, on which the stabilizer acts as its full symmetric group.

File `tests/fixed/063-core-pointed-sets/acceptance-v0.cas`:

```cas
let Y := Fin(3) in Sets
let P := Fin(1) in Sets
let u := PointedSet(Y, ({0 ↦ 0} : P → Y))
let v := PointedSet(Y, ({0 ↦ 1} : P → Y))
test core_pointed_sets_v0.counts "3^2 pointed maps and 2! isomorphisms":
  assert |Hom(u, v)| = 9
  assert |Iso(u, v)| = 2
  assert |Stab(id(Sets), u)| = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/063-core-pointed-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/CorePointedSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/CorePointedSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/063-core-pointed-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/063-core-pointed-sets/acceptance-v0.cas` prints `pass tests/fixed/063-core-pointed-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T138: Seal the statements that close sets with two operations
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, lean-categories 016 T30138, T38041
Paths: tests/fixed/069-magmas-with-two-operations/**, tests/checked/MagmasWithTwoOperations.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 069.hom, 069.additive-magma, 069.multiplicative-magma, 069.forget-to-sets, 069.is-distributive, 069.exchange, 069.law-subcategories, 069.generated-subobject, 069.quotient, 069.opposite, 069.limit
Category: 069-magmas-with-two-operations
Scope: v3.220
Proves: the two operations have distinct roles; distributivity is a property of the pair

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/ordinary-structured-algebra-v0.cas`: `two_operations.multiplicative_role`, `two_operations.additive_role`, `two_operations.distributivity`

1. On {0, 1} with x·y the conjunction and x+y the exclusive or: 1·1 = 1, 1+1 = 0, and 1·(1+1) = 1·1 + 1·1 = 0. This is the field with two elements.
2. A homomorphism preserves both operations. The endomorphisms of this object are the identity and the zero map. The zero map preserves both operations and does not preserve 1, which is not part of the structure.
3. New: with the two operations exchanged the object is not isomorphic to the first; the zero map is the only homomorphism. With the disjunction in place of the conjunction multiplication does not distribute over addition: 1·(1+1) = 1·0 = 1 and 1·1 + 1·1 = 0.
4. The subset {0} is closed under both operations and is generated by 0. The product of the object with itself has 4 elements and componentwise operations.

File `tests/fixed/069-magmas-with-two-operations/acceptance-v0.cas`:

```cas
let X := Fin(2) in Sets
let m := {(0,0) ↦ 0, (0,1) ↦ 0, (1,0) ↦ 0, (1,1) ↦ 1} : X × X → X
let o := {(0,0) ↦ 0, (0,1) ↦ 1, (1,0) ↦ 1, (1,1) ↦ 1} : X × X → X
let a := {(0,0) ↦ 0, (0,1) ↦ 1, (1,0) ↦ 1, (1,1) ↦ 0} : X × X → X
let B := TwoOperationMagma(X, m, a)
let C := TwoOperationMagma(X, a, m)
let D := TwoOperationMagma(X, o, a)
test magmas_with_two_operations_v0.homs "A homomorphism of exclusive or sends 0 to 0":
  assert |Hom(B, B)| = 2
  assert |Hom(B, C)| = 1
test magmas_with_two_operations_v0.not_distributive "1 or 0 = 1, but 1 + 1 = 0":
  assert 1*(1+1) = 1 in D
  assert 1*1 + 1*1 = 0 in D
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/069-magmas-with-two-operations/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/MagmasWithTwoOperations.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/MagmasWithTwoOperations.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/069-magmas-with-two-operations/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/069-magmas-with-two-operations/acceptance-v0.cas` prints `pass tests/fixed/069-magmas-with-two-operations/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T139: Seal the statements that close division rings
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, 002 T026, lean-categories 016 T30139, T39089
Paths: tests/fixed/070-division-rings/**, tests/checked/DivisionRings.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 070.hom, 070.is-division-ring, 070.to-rings, 070.nonzero-group, 070.left-and-right-quotients, 070.center, 070.finite-is-commutative, 070.quaternion-algebra, 070.linear-algebra-over
Category: 070-division-rings
Scope: v3.413
Proves: left and right quotients differ in a noncommutative division ring

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/ordinary-structured-algebra-v0.cas`: `division_ring.noncommutative`, `division_ring.right_quotient`, `division_ring.left_quotient`

1. In the quaternions H over ℚ with i² = j² = −1 and k = ij: ji = −k, i·j⁻¹ = −k and j⁻¹·i = k. The notation i/j has no meaning in H without a side.
2. The nonzero elements of a division ring form a group; every homomorphism of division rings is injective. The center of H is ℚ. A finite division ring is commutative, and ℤ/n is a division ring exactly for n prime.
3. New: the norm of 1 + i + j + k is 4, so the inverse is (1 − i − j − k)/4. The equation x² = −1 has infinitely many solutions in H, among them (3i + 4j)/5: a polynomial of degree 2 can have more than two roots in a noncommutative division ring.
4. New refusal: the quaternion algebra with i² = j² = 1 is not a division ring, because (1 + i)(1 − i) = 0; it is isomorphic to Mat₂(ℚ).

File `tests/fixed/070-division-rings/acceptance-v0.cas`:

```cas
let H := QuaternionAlgebra(ℚ, -1, -1) in DivisionRings
let i1 := QuaternionGenerator(H, 0)
let j1 := QuaternionGenerator(H, 1)
let k1 := i1*j1 in H
let w := 1 + i1 + j1 + k1 in H
test division_rings_v0.inverse "The product with the conjugate is the norm 4":
  assert w*(1 - i1 - j1 - k1) = 4 in H
  assert w^(-1) = (1/4)*(1 - i1 - j1 - k1) in H
test division_rings_v0.roots "(-9-16)/25 = -1, as the mixed terms cancel":
  assert ((3/5)*i1 + (4/5)*j1)^2 = -1 in H
  assert (3/5)*i1 + (4/5)*j1 ≠ i1 in H
```

File `tests/fixed/070-division-rings/refused/acceptance-v0-split.cas`, refused as invalid: (1 + i)(1 − i) = 1 − i² = 0.

```cas
let H := QuaternionAlgebra(ℚ, 1, 1) in DivisionRings
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/070-division-rings/acceptance-v0.cas	pass	default	-
tests/fixed/070-division-rings/refused/acceptance-v0-split.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/DivisionRings.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/DivisionRings.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/070-division-rings/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/070-division-rings/acceptance-v0.cas` prints `pass tests/fixed/070-division-rings/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T118: Seal the statements that close modules over varying rings, version 1
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T244, 002 T034, 002 T087, lean-categories 016 T30256, lean-categories 016 T30229, T30287
Paths: tests/fixed/026-modules-total/**, tests/checked/ModulesTotal.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 025.restriction-of-scalars, 025.extension-of-scalars, 025.extension-restriction-adjunction, 025.coextension-of-scalars, 025.extension-composite-cell, 025.restriction-composite-cell, 025.projection-formula, 026.cartesian-lift, 026.factorization, 026.semilinear-map, 071.cocartesian-lift, 071.comparison-with-cartesian, presentations-r.base-change
Category: 071-modules-over-rings-ext
Scope: v3.434
Proves: extension is left adjoint and coextension right adjoint to restriction

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/scalar-change-v1.cas`

For q : R → S and an R-module M: the extension S ⊗ M, the restriction Res N of an S-module N, and the coextension Hom_R(S, M). Extension is left adjoint to restriction, coextension is right adjoint.

1. ℤ → ℚ, M = ℤ²: the extension has rank 2; its restriction to ℤ has ℵ₀ elements, is not finitely generated, and the unit sends (1,0) to 1 ⊗ (1,0). The triangle ε ∘ (extension of η) is the identity of the extension.
2. ℤ → ℤ/2, A = ℤ/4: the coextension Hom_ℤ(ℤ/2, ℤ/4) has 2 elements, the extension ℤ/2 ⊗ ℤ/4 has 2 elements.
3. The map h : ℤ/2 → ℤ/4, 1 ↦ 2, corresponds to an ℤ/2-linear map into the coextension; evaluation at 1 gives h back, and transposing again gives the same map. The map g : ℤ/4 → ℤ/2, 1 ↦ 1, corresponds to ĝ(1 ⊗ 1) = 1 on the extension, and Res(ĝ) ∘ η = g. The second triangle holds for the regular module of ℤ/2.
4. On the same two maps: extension sends h to 0 and g to a nonzero map; coextension sends g to 0 and h to a nonzero map. Neither functor is exact. Both preserve composites and identities, and the counit of the coextension is natural for h and for g.
5. New: the extension of ℤ ⊕ ℤ/2 to ℚ has rank 1, and to ℤ/2 rank 2. The coextension to ℚ of ℤ/2 is Hom_ℤ(ℚ, ℤ/2) = 0, because every element of ℚ is divisible by 2.

File `tests/fixed/026-modules-total/acceptance-v1.cas`:

```cas
let R := ℤ in CommutativeRings
let K := ℚ in CommutativeRings
let k := ZMod(2) in CommutativeRings
let a := integerCoefficients(K)
let b := integerCoefficients(k)
let M := Coproduct(FreeModule(R, Fin(1)), ℤ/2 in Modules(R)).obj()
let C := ℤ/2 in Modules(R)
test modules_total_v1.fibres "ℚ ⊗ ℤ/2 = 0 and 𝔽₂ ⊗ ℤ/2 = 𝔽₂":
  assert Extend(a, M).rank() = 1
  assert Extend(b, M).rank() = 2
  assert |Extend(a, C)| = 1
  assert |Coextend(a, C)| = 1
  assert |Coextend(b, C)| = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/026-modules-total/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ModulesTotal.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ModulesTotal.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/026-modules-total/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/026-modules-total/acceptance-v1.cas` prints `pass tests/fixed/026-modules-total/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T508: Seal the statements that close tensor, symmetric, exterior and divided powers
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T244, 002 T087, 002 T105, lean-categories 016 T30243, lean-categories 016 T39030, lean-categories 016 T30229, lean-categories 016 T30231, lean-categories 016 T30298, T30341
Paths: tests/fixed/025-modules-r/**, tests/checked/ModulesR.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 025.tensor-power, 025.symmetric-power, 025.exterior-power, 025.divided-power, 025.power-comparisons, 025.torsion-definitions, 059.exterior-symmetric-powers, 059.determinant-line
Category: 025-modules-r
Scope: v3.53
Proves: the four powers of a module are different functors with different orders and ranks

### Write
The statements already exist in the file below, except those marked as new.

- `tests/category-versions/module-powers-v1.cas`

1. Powers of ℤ²: T² has rank 4, S² rank 3, Λ² rank 1, Λ³ rank 0, Γ³ rank 4. The composite Γ² → T² → Γ², inclusion and then polarization, is multiplication by 2; T² → Γ² → T² is 1 + swap. Γ² preserves composition and identities.
2. Powers of ℤ/2: |T²| = 2, |S²| = 2, |Γ²| = 4, |Γ³| = 2, |Γ⁴| = 8. In general Γⁿ(ℤ/m) is ℤ modulo the ideal generated by C(n,i)·mⁱ for 1 ≤ i ≤ n.
3. Divided squares: |Γ²(ℤ/4)| = 8, |Γ²(ℤ/2)| = 4. With a₄, a₂ the divided squares of the generators: the inclusion ℤ/2 → ℤ/4 sends a₂ to 4a₄, the reduction ℤ/4 → ℤ/2 sends a₄ to a₂, reduction after inclusion sends a₂ to 0, inclusion after reduction sends a₄ to 4a₄. γ₂(2) = 4γ₂(1), and γ₁(1)·γ₁(1) = 2γ₂(1).
4. New: Λᵏ(ℤ³) has the ranks 1, 3, 3, 1 for k = 0, 1, 2, 3 and 0 for k > 3; S²(ℤ³) has rank 6.
5. New: on the ℚ-module with basis x, y let u(x) = x + y, u(y) = y. On S² the map u acts by x·x ↦ x² + 2xy + y²; on Λ² by x∧y ↦ x∧y. The endomorphism (x,y) ↦ (x + 2y, 3x + 4y) of ℤ² has determinant −2 and acts on Λ² by −2.
6. New: three notions of torsion. Over ℤ/6, the elements of ℤ/6 killed by a nonzero scalar are 0, 2, 3, 4; they are no submodule, because 2 + 3 = 5. The elements killed by a regular scalar are {0}.

File `tests/fixed/025-modules-r/acceptance-powers-v1.cas`:

```cas
let R := ℤ in CommutativeRings
let F := FreeModule(R, Fin(2))
let G := FreeModule(R, Fin(3))
test modules_r_v1.power_ranks "Binomial coefficients of 3, and 4 choose 2":
  assert ExteriorPower(G, 0).rank() = 1
  assert ExteriorPower(G, 1).rank() = 3
  assert ExteriorPower(G, 2).rank() = 3
  assert ExteriorPower(G, 3).rank() = 1
  assert ExteriorPower(G, 4).rank() = 0
  assert SymmetricPower(G, 2).rank() = 6
let f := (x, y) ↦ (x + 2*y, 3*x + 4*y) in Hom(F, F)
let D := ExteriorPower(F, 2)
test modules_r_v1.determinant_line "1·4 - 2·3 = -2 on the top exterior power":
  assert ExteriorPowerMap(D, D, f, 2) = -2 • id(D)
let K := ℚ in CommutativeRings
let V := FreeModule(K, Fin(2))
let u := (a, b) ↦ (a, a + b) in Hom(V, V)
let S2 := SymmetricPower(V, 2)
let L2 := ExteriorPower(V, 2)
test modules_r_v1.powers "det u = 1 and trace of S²(u) is 1+1+1":
  assert ExteriorPowerMap(L2, L2, u, 2) = id(L2)
  assert SymmetricPowerMap(S2, S2, u, 2).trace() = 3
  assert SymmetricPowerMap(S2, S2, u, 2) ≠ id(S2)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/025-modules-r/acceptance-powers-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ModulesR.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ModulesR.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/025-modules-r/acceptance-powers-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/025-modules-r/acceptance-powers-v1.cas` prints `pass tests/fixed/025-modules-r/acceptance-powers-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T140: Seal the statements that close extension of scalars as a fibration
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, T118, lean-categories 016 T30256, T30287
Paths: tests/fixed/071-modules-over-rings-ext/**, tests/checked/ModulesOverRingsExt.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 071.object, 071.morphism, 071.compose, 071.projection, 071.cocartesian-lift, 071.comparison-with-cartesian, 071.underlying-cell, 071.regular-section, 071.cocartesian-sections, 071.invariants-of-extension, 026.cartesian-lift
Category: 071-modules-over-rings-ext
Scope: v3.434
Proves: semilinear maps are maps out of the extension and maps into the restriction

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/scalar-change-v1.cas`

Objects are pairs of a commutative ring and a module. A morphism (R, M) → (S, N) over q : R → S is a q-semilinear map.

1. The map M → S ⊗ M, m ↦ 1 ⊗ m, is the cocartesian lift of q at M: every q-semilinear map M → N factors in one way through it. The identity Res N → N is the cartesian lift. So semilinear maps are linear maps S ⊗ M → N and linear maps M → Res N.
2. The unit and counit of extension and restriction are the comparison of the two lifts; the triangle identities are those of T118.
3. The regular module gives a section R ↦ (R, R), and S ⊗ R ≅ S makes it cocartesian: extension of the regular module is regular.
4. New, for q : ℤ → ℤ/2 and M = ℤ ⊕ ℤ/2, N = ℤ/2: there are 4 semilinear maps, by either description. The extension S ⊗ M has 4 elements, the restriction of N has 2, and extension after restriction gives ℤ/2 ⊗ ℤ/2 ≅ ℤ/2.
5. New: extension along ℤ → ℤ/6 sends ℤ/4 to ℤ/6 ⊗ ℤ/4 ≅ ℤ/2, and along ℤ → ℤ/3 it sends ℤ/4 to 0. Along ℤ → ℚ the unit of ℤ ⊕ ℤ/2 has the kernel ℤ/2, so the unit is not injective in general.

File `tests/fixed/071-modules-over-rings-ext/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let k := ZMod(2) in CommutativeRings
let k3 := ZMod(3) in CommutativeRings
let k6 := ZMod(6) in CommutativeRings
let q := integerCoefficients(k)
let M := Coproduct(FreeModule(R, Fin(1)), ℤ/2 in Modules(R)).obj()
let N := FreeModule(k, Fin(1))
let A := ℤ/4 in Modules(R)
test modules_over_rings_ext_v0.semilinear "2·2 choices for the images of the generators":
  assert |Extend(q, M)| = 4
  assert |Hom(Extend(q, M), N)| = 4
  assert |Hom(M, Restrict(q, N))| = 4
  assert |Extend(q, Restrict(q, N))| = 2
test modules_over_rings_ext_v0.gcd "|ℤ/6 ⊗ ℤ/4| = gcd(6,4) and |ℤ/3 ⊗ ℤ/4| = gcd(3,4)":
  assert |Extend(integerCoefficients(k6), A)| = 2
  assert |Extend(integerCoefficients(k3), A)| = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/071-modules-over-rings-ext/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ModulesOverRingsExt.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ModulesOverRingsExt.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/071-modules-over-rings-ext/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/071-modules-over-rings-ext/acceptance-v0.cas` prints `pass tests/fixed/071-modules-over-rings-ext/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T141: Seal the statements that close torsion-free modules
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, 002 T087, lean-categories 016 T30246, lean-categories 016 T30244, lean-categories 016 T30245, T30279
Paths: tests/fixed/072-torsion-free-modules/**, tests/checked/TorsionFreeModules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 072.torsion-free-module, 072.inclusion, 072.torsion-free-quotient, 072.cokernel, 072.colimits, 072.tensor, 072.embedding-in-fractions, 072.torsionless-embedding, 072.pure-subobjects, 072.flat-versus-torsion-free, 072.divisible, 025.torsion, 025.torsion-free-quotient, 057.torsion-free-decision
Category: 072-torsion-free-modules
Scope: v3.46
Proves: the torsion-free quotient is left adjoint to the inclusion

### Write
Over an integral domain a module is torsion-free when r·x = 0 with r ≠ 0 implies x = 0.

1. For M = ℤ ⊕ ℤ/2 the projection M → ℤ is the torsion-free quotient. Every map from M to a torsion-free module factors in one way through it, so Hom(M, ℤ) ≅ Hom(ℤ, ℤ), and a map M → ℤ kills (0, 1).
2. ℤ/2 has the torsion-free quotient 0. ℚ is torsion-free and not free. A finitely generated torsion-free module over a principal ideal domain is free.
3. In the category of torsion-free ℤ-modules the map 2 : ℤ → ℤ is a monomorphism and an epimorphism and not an isomorphism, because its cokernel there is the torsion-free quotient 0 of ℤ/2. The category is therefore not abelian.
4. A submodule N ⊆ M is saturated (pure over a principal ideal domain) exactly when M/N is torsion-free: span{(2,4)} ⊂ ℤ² is not, span{(1,2)} is.
5. Over ℚ[x,y] the ideal I = (x,y) is torsion-free and not flat, and I ⊗ I is not torsion-free: x⊗y − y⊗x is not 0 and is killed by x. Flat implies torsion-free over a domain; the converse holds over principal ideal domains.

File `tests/fixed/072-torsion-free-modules/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let Z := FreeModule(R, Fin(1))
let F := FreeModule(R, Fin(2))
let c := (0, 2) in F
let Q := Coequalizer((t ↦ (0, 0) in Hom(Z, F)), (t ↦ (0, 2*t) in Hom(Z, F)))
let M := Q.obj()
let p := Q.factor(((x, y) ↦ (x, 0) in Hom(F, F)))
let d := Q.leg(1)
test torsion_free_modules_v0.descent "A torsion element has torsion image, and ℤ² has none":
  assert |M.torsion()| = 2
  assert p(d((0, 1) in F)) = 0 in F
  assert p(d((3, 1) in F)) = (3, 0) in F
test torsion_free_modules_v0.saturated "ℤ²/span{(2,4)} has torsion of order 2":
  assert span({((2, 4) in F)}).saturation() ≠ span({((2, 4) in F)})
  assert span({((1, 2) in F)}).saturation() = span({((1, 2) in F)})
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/072-torsion-free-modules/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/TorsionFreeModules.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/TorsionFreeModules.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/072-torsion-free-modules/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/072-torsion-free-modules/acceptance-v0.cas` prints `pass tests/fixed/072-torsion-free-modules/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T142: Seal the statements that close sets with a group action
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T244, 002 T067, 002 T068, 002 T069, lean-categories 016 T30076, lean-categories 016 T30075, T30083
Paths: tests/fixed/074-group-actions-sets/**, tests/checked/GroupActionsSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 074.g-set, 074.forget-to-sets, 074.free, 074.cofree, 074.regular-action, 074.trivial-action, 074.orbits, 074.fixed-points, 074.limits-colimits, 074.restriction, 074.stabilizer, 074.orbit-stabilizer, 074.transporter, 074.cosets-as-g-sets, 074.counting
Category: 074-group-actions-sets
Scope: v3.14
Proves: orbits, fixed points, stabilizers and both adjoints of the underlying set

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/group-actions-v0.cas`
- `tests/category-versions/finite-action-restriction-v0.cas`
- `tests/category-versions/finite-action-diagrams-v0.cas`
- `tests/spike/negative/non-coequalizing-action-factor.cas`, refused as invalid
- `tests/spike/negative/non-equivariant-restricted-map.cas`, refused as invalid

1. Counts for G = ℤ/3 with X the regular action and Y the trivial action on 3 points: |Hom(X,X)| = 3, |Hom(Y,Y)| = 27, |Hom(Y,X)| = 0. X has one orbit and no fixed point.
2. The free action G × S is left adjoint to the underlying set. For S₃, S = {0, 1} and a = (0 1), b = (1 2) in S₃: the free action on S has 12 elements, and the equivariant extension u of 0 ↦ a, 1 ↦ b to the regular action has u(b·(e,0)) = ba and u(b·(e,1)) = b² = e. Unit, counit and both triangles hold, and the exchange of S extends to the exchange of the two copies.
3. The cofree action Map(G, S), (g·φ)(x) = φ(xg), is right adjoint. For S₃ and two values it has 2⁶ = 64 elements. For φ with φ(ab) = 1 and φ = 0 elsewhere, evaluation at e of a·(b·φ) is φ(ab) = 1 and of b·(a·φ) is φ(ba) = 0. Fixed points of the cofree action are the 2 constant functions.
4. Orbits are left adjoint and fixed points right adjoint to the trivial action. The exchange on S induces the exchange of the 2 orbits of the free action, and on fixed points of a trivial action the exchange itself.
5. Restriction along r : ℤ/4 → ℤ/2: the regular action of ℤ/2 becomes a transitive action of ℤ/4 with stabilizer {0, 2} = ker r, not the trivial stabilizer of the image. The elements of ℤ/4 that send 0 to 0 are {0, 2}, those that send 0 to 1 are {1, 3}; for the trivial action no element sends 0 to 1. Restriction preserves composition, limits and colimits.
6. Limits and colimits are formed on underlying sets. For the ℤ/4-set X on two points: X × X has 4 elements and 2 orbits, the diagonal and the antidiagonal. The equalizer of the identity and the exchange of X inside X ⊔ Y is Y. The coequalizer of the identity and the translation by 2 on the regular action of ℤ/4 is reduction modulo 2, with two elements that 1 exchanges; it is not the orbit set. For ℤ/8 the relation x ~ x + 2 needs its generated equivalence relation: 0 and 4 are identified through 2. The pullback of the reduction with itself has 8 elements and 2 orbits. The pushout of the reduction with itself is X, with the inverse comparison to the quotient of X ⊔ X. The terminal action has one point, the initial one none.
7. The rejections: a map that differs on x and x + 2 does not factor through the coequalizer; a function that does not commute with the restricted action is no map of actions.
8. New: ℤ/2 on {0, 1, 2} by the exchange of 0 and 1. There are 2 orbits and 1 fixed point, 0 has the trivial stabilizer, and there are 3 equivariant endomorphisms: 0 can go to any point, 2 only to 2. The square has (9 + 1)/2 = 5 orbits. On {0, 1} alone the orbit set has one element, there is no fixed point, and each stabilizer is trivial.

File `tests/fixed/074-group-actions-sets/acceptance-v0.cas`:

```cas
let G := ZMod(2) in Groups
let X := RegularAction(G)
let P := TrivialAction(G, Fin(1))
let C := Coproduct(X, P)
let Y := C.obj()
let S := Product(Y, Y).obj()
test group_actions_sets_v0.orbits "Orbits by counting fixed points: (3+1)/2 and (9+1)/2":
  assert |OrbitObject(Y).obj()| = 2
  assert |FixedObject(Y).obj()| = 1
  assert |OrbitObject(S).obj()| = 5
  assert |Hom(Y, Y)| = 3
test group_actions_sets_v0.transposition "The exchange of two points":
  assert |OrbitObject(X).obj()| = 1
  assert |FixedObject(X).obj()| = 0
  assert |Stabilizer(X, 0)| = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/074-group-actions-sets/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/GroupActionsSets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/GroupActionsSets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/074-group-actions-sets/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/074-group-actions-sets/acceptance-v0.cas` prints `pass tests/fixed/074-group-actions-sets/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T155: Seal the statements that close torsors
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, T142, lean-categories 016 T30077, T30083
Paths: tests/fixed/086-torsors/**, tests/checked/Torsors.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 086.torsor, 086.forget-to-g-sets, 086.transporter, 086.trivialization, 086.morphisms, 074.transporter, 074.regular-action
Category: 086-torsors
Scope: v3.14
Proves: a point of a torsor is an isomorphism with the group

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/group-actions-v0.cas`: `torsor.actual_transporter`, `torsor.identity`, `torsor.forward`, `torsor.backward`
- `tests/spike/negative/nonfree-transitive-action.cas`, refused as invalid
- `tests/spike/negative/empty-action-torsor.cas`, refused as invalid

A torsor is a nonempty action that is free and transitive. For points x, y there is exactly one g with g·x = y.

1. For the regular action of ℤ/3 with x = 0: the element that sends 0 to 1 is 1, the element that sends 0 to 0 is 0.
2. A point x gives the isomorphism G → T, g ↦ g·x, with the inverse y ↦ the element that sends x to y. Another point gives another isomorphism. A torsor has no distinguished point.
3. The rejections: the action of ℤ/4 on ℤ/2 through the reduction is transitive and not free, so two elements send 0 to 1; the empty action is free and transitive on no points and is not a torsor.
4. New, for ℤ/4: the element that sends 1 to 3 is 2, the one that sends 3 to 0 is 1, and t(y, z) + t(x, y) = t(x, z). Every equivariant map of torsors is an isomorphism; there are 4 endomorphisms.

File `tests/fixed/086-torsors/acceptance-v0.cas`:

```cas
let G := ZMod(4) in Groups
let X := RegularAction(G)
let T := X in Torsors(G)
let x := 1 in X
let y := 3 in X
let z := 0 in X
test torsors_v0.transporters "Differences modulo 4":
  assert T.transporter(x, y) = 2 in G
  assert T.transporter(y, z) = 1 in G
  assert T.transporter(x, z) = 3 in G
  assert |Hom(X, X)| = 4
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/086-torsors/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Torsors.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Torsors.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/086-torsors/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/086-torsors/acceptance-v0.cas` prints `pass tests/fixed/086-torsors/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T143: Seal the statements that close associative algebras
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T244, T508, lean-categories 016 T30407, lean-categories 016 T30306, lean-categories 016 T30308, lean-categories 016 T39041, lean-categories 016 T30340, lean-categories 016 T39030, lean-categories 016 T30229, T38097
Paths: tests/fixed/075-associative-unital-algebras/**, tests/checked/AssociativeUnitalAlgebras.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 075.from-central-map, 075.hom, 075.forget-to-modules, 075.free-algebra, 075.free-algebra-basis, 075.tensor-algebra, 075.exterior-algebra, 075.exterior-determinant, 035.symmetric-algebra, 035.symmetric-algebra-of-free, 035.divided-power-algebra, 025.divided-power, 025.power-comparisons, 025.tensor-power, 025.symmetric-power, 025.exterior-power
Category: 075-associative-unital-algebras
Proves: tensor, symmetric, exterior and divided power algebras over ℤ

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/module-powers-v1.cas`
- `tests/category-versions/graded-filtered-v0.cas`: `graded.word_order`
- `tests/spike/negative/nonlinear-divided-square.cas`, refused as invalid
- `tests/spike/negative/nonannihilating-symmetric-extension.cas`, refused as invalid

1. In the free associative algebra on x, y the products xy and yx differ. The tensor algebra of a free module on x, y is this algebra; a linear map M → A extends in one way to a homomorphism T(M) → A with 1 ↦ 1.
2. For ℤ² the parts of degree 2 of the tensor, symmetric and exterior algebra have the ranks 4, 3, 1; the exterior part of degree 3 is 0; the divided power of degree 3 has rank 4. The inclusion Γ² → T² followed by the polarization T² → Γ² is multiplication by 2, the other composite is 1 + swap.
3. For ℤ/4 → ℤ/2, a ↦ b, and ℤ/2 → ℤ/4, b ↦ 2a: the symmetric algebra maps send a² to b² and b² to 4a² = 0. In S(ℤ/4) the elements 2a and 2a² are not 0.
4. The divided squares have |Γ²(ℤ/4)| = 8 and |Γ²(ℤ/2)| = 4, whereas S² gives 4 and 2. The inclusion sends γ₂(b) to 4γ₂(a), the reduction sends γ₂(a) to γ₂(b). γ₂(2a) = 4γ₂(a) and a·a = 2γ₂(a).
5. The rejections: 1 ↦ γ₂(1) is no linear map ℤ/2 → Γ²(ℤ/2), because 2γ₂(1) ≠ 0; the relation 2·1 = 0 of ℤ/2 has to hold for its image in the target algebra, and 1 ∈ S(ℤ) has no such relation.
6. On ℚ² with x ↦ x + y, y ↦ y the exterior square sends x∧y to itself and the symmetric square sends x² to x² + 2xy + y².
7. New: Λ(ℤ³) has rank 8. For the generators a, b, c: ba = −ab, a² = 0, and (ab)c = c(ab). For homogeneous u, v of degrees p, q one has vu = (−1)^{pq} uv. The rule vu = −uv does not hold for all elements: it fails for u = v = 1.

File `tests/fixed/075-associative-unital-algebras/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let N := FreeModule(R, Fin(3))
let L := ExteriorAlgebra(N)
let a := AlgebraGenerator(L, 0)
let b := AlgebraGenerator(L, 1)
let c := AlgebraGenerator(L, 2)
let e := 1 in L
test associative_unital_algebras_v0.exterior "x∧x = 0, hence x∧y = -y∧x":
  assert L.rank() = 8
  assert b*a = -(a*b) in L
  assert a*a = 0 in L
  assert (a*b)*c = c*(a*b) in L
  assert a*b*c ≠ 0 in L
  assert (e + a)*(e - a) = e in L
test associative_unital_algebras_v0.degree_zero "The unit commutes, and 2 is not 0":
  assert e*e ≠ -(e*e) in L
  assert e*a = a*e in L
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/075-associative-unital-algebras/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/AssociativeUnitalAlgebras.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/AssociativeUnitalAlgebras.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/075-associative-unital-algebras/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/075-associative-unital-algebras/acceptance-v0.cas` prints `pass tests/fixed/075-associative-unital-algebras/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T145: Seal the statements that close bimodules
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T244, 002 T064, 002 T078, lean-categories 016 T30320, lean-categories 016 T30316, lean-categories 016 T30317, lean-categories 016 T30318, lean-categories 016 T30319, lean-categories 016 T39043, T39149
Paths: tests/fixed/077-bimodules/**, tests/checked/Bimodules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 077.object, 077.hom, 077.forget-to-left-modules, 077.forget-to-right-modules, 077.tensor, 077.associator, 077.bicategory, 077.companion-conjoint, 077.central-bimodules, 077.invertible-and-picard, 077.morita-equivalence
Category: 077-bimodules
Scope: v3.444
Proves: the two actions of a bimodule are independent, also over a field

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/ordinary-structured-algebra-v0.cas`
- `tests/spike/negative/unbalanced-twisted-tensor.cas`, refused as invalid
- `tests/spike/negative/non-bimodule-identity.cas`, refused as invalid

1. Mat₂(ℚ) is a bimodule over itself. With a = E₁₂ and b = E₂₁: (a·1)·b = a·(1·b) = E₁₁, whereas b·1·a = E₂₂.
2. In Mat₂(ℚ) ⊗ Mat₂(ℚ) over Mat₂(ℚ): a ⊗ b = E₁₁ ⊗ 1 = 1 ⊗ E₁₁. Multiplication is an isomorphism to Mat₂(ℚ) with the inverse z ↦ z ⊗ 1. The maps 2 ⊗ 3 and 5 ⊗ 7 compose to 210.
3. K = ℚ(i) with conjugation σ. In the bimodule K_σ the left action of i on 1 is i and the right action is σ(i) = −i. The two actions commute with each other and differ, although K is commutative.
4. In K_σ ⊗_K K_σ: i ⊗ 1 = −(1 ⊗ i). The map x ⊗ y ↦ xσ(y) is an isomorphism to the regular bimodule with the inverse z ↦ z ⊗ 1, with 1 ⊗ 1 ↦ 1, i ⊗ 1 ↦ i, 1 ⊗ i ↦ −i.
5. The rejections: x ⊗ y ↦ xy is not balanced over the middle action; the identity of K is left linear and no map of bimodules K_σ → K.
6. New: every map of bimodules K_σ → K is 0, since i·f(1) = f(i·1) = −f(1·i) = −f(1)·i forces f(1) = 0. So K_σ is not isomorphic to K, and it is its own inverse in the Picard group. The bimodules ℚ² of rows and columns give ℚ² ⊗_{Mat₂(ℚ)} ℚ² ≅ ℚ, a Morita equivalence between Mat₂(ℚ) and ℚ.

File `tests/fixed/077-bimodules/acceptance-v0.cas`:

```cas
let K := QuadraticField(-1) in Fields
let s := Conjugation(K)
let B := TwistedRightBimodule(K, s)
let C := RegularBimodule(K)
test bimodules_v0.homs "i f(1) = -f(1) i":
  assert |Hom(B, C)| = 1
  assert |Hom(B, B)| = ℵ₀
  assert |Hom(C, C)| = ℵ₀
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/077-bimodules/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Bimodules.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Bimodules.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/077-bimodules/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/077-bimodules/acceptance-v0.cas` prints `pass tests/fixed/077-bimodules/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T144: Seal the statements that close bialgebras
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T244, T143, 002 T020, lean-categories 016 T30388, lean-categories 016 T30389, lean-categories 016 T30390, lean-categories 016 T30391, lean-categories 016 T39048, lean-categories 016 T30392, T39165
Paths: tests/fixed/076-bialgebras-and-hopf-algebras/**, tests/checked/BialgebrasAndHopfAlgebras.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 076.bialgebra, 076.hom, 076.monoid-algebra, 076.monoid-algebra-adjunction, 076.group-like-monoid, 076.group-like-adjunction, 076.group-likes-of-monoid-algebra, 076.antipode, 076.is-hopf, 076.group-algebra, 076.augmentation-ideal, 076.group-algebra-is-domain
Category: 076-bialgebras-and-hopf-algebras
Proves: the monoid algebra is left adjoint to the monoid of group-like elements

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/group-algebra-v0.cas`
- `tests/category-versions/monoid-algebra-v0.cas`
- `tests/spike/negative/nonunital-monoid-map.cas`, refused as invalid
- `tests/spike/negative/monoid-algebra-antipode.cas`, refused as invalid

1. In ℤ[ℤ/4] with basis 1, a, a², a³ and N = 1 + a + a² + a³: the counit sends a to 1, aN = N, N² = 4N, Δ(a) = a ⊗ a, and the antipode sends a to a³. The inclusion ℤ/2 → ℤ/4 sends 1 + b to 1 + a².
2. For the monoid {z, u} with unit u and z·z = z: in the monoid algebra e = [z] satisfies e² = e, e ≠ 1, e ≠ 0, and the counit sends e to 1. The comultiplication is linear: Δ(e + 2) = e ⊗ e + 2(1 ⊗ 1).
3. Group-like means Δ(x) = x ⊗ x and ε(x) = 1. e is group-like. 0 satisfies the first equation and not the second. 2e − 1 satisfies the second and not the first. The group-like elements of this algebra are 1 and e.
4. The monoid map that sends both elements to u induces an algebra map k with k(e + 2) = 3, k² = k, k ≠ id, compatible with Δ and ε. Transposing along the adjunction restricts to the basis and extends back; both triangles hold.
5. The rejections: a map of monoids that does not preserve the unit; an antipode on the monoid algebra of {z, u}, which is no Hopf algebra because z is group-like without an inverse.
6. New, in ℤ[ℤ/3] with g the generator: (1 − g)(1 + g + g²) = 0, so the algebra is not a domain. 1 − g lies in the augmentation ideal, and the antipode sends it to 1 − g². The unit −1 is not group-like.

File `tests/fixed/076-bialgebras-and-hopf-algebras/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let G := ZMod(3) in Groups
let A := GroupAlgebra(R, G)
let u := GroupBasis(A, 0 in G)
let g := GroupBasis(A, 1 in G)
let eps := Augmentation(A)
test bialgebras_and_hopf_algebras_v0.zero_divisor "1 - g^3 = 0":
  assert (u - g)*(u + g + g^2) = 0 in A
  assert u - g ≠ 0 in A
  assert u + g + g^2 ≠ 0 in A
test bialgebras_and_hopf_algebras_v0.hopf "The augmentation ideal is stable under the antipode":
  assert eps(u - g) = 0 in R
  assert Antipode(A)(u - g) = u - g^2 in A
  assert IsGroupLike(A, g) = true
  assert IsGroupLike(A, -u) = false
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/076-bialgebras-and-hopf-algebras/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/BialgebrasAndHopfAlgebras.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/BialgebrasAndHopfAlgebras.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/076-bialgebras-and-hopf-algebras/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/076-bialgebras-and-hopf-algebras/acceptance-v0.cas` prints `pass tests/fixed/076-bialgebras-and-hopf-algebras/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T146: Seal the statements that close graded modules
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, 002 T087, lean-categories 016 T30353, lean-categories 016 T30354, lean-categories 016 T30356, lean-categories 016 T30357, T30404
Paths: tests/fixed/078-graded-modules/**, tests/checked/GradedModules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 078.object, 078.hom, 078.forget-to-modules, 078.evaluation, 078.homogeneous-elements, 078.shift, 078.tensor, 078.graded-submodule-quotient, 078.hilbert-series
Category: 078-graded-modules
Proves: homogeneous components and the degrees of a tensor product

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/graded-filtered-v0.cas`: `graded.components.first`, `graded.components.second`, `graded.word_order`, `graded.selected_map`
- `tests/spike/negative/non-degree-preserving-map.cas`, refused as invalid

1. In the tensor algebra of ℚ² with generators x, y the element x + y² has the components x in degree 1 and y² in degree 2. The part of degree n has dimension 2ⁿ. An element has finitely many nonzero components.
2. For P with ℚ in degrees 0 and 1: inclusion into degree 1 followed by the projection to degree 1 is the identity, to degree 0 it is 0. The map that is 2 in degree 1 and 0 in degree 0 is graded. The rejection: the map that sends degree 0 to degree 1 does not preserve degrees; it is a map to the shift.
3. The torsion pieces of a graded ℤ-module are graded: a homogeneous element is torsion exactly when its component is.
4. New, over 𝔽₂ with P one-dimensional in degrees 0 and 1: 4 of the 16 endomorphisms of the underlying module are graded. P ⊗ P has the dimensions 1, 2, 1 in degrees 0, 1, 2.

File `tests/fixed/078-graded-modules/acceptance-v0.cas`:

```cas
let k := ZMod(2) in CommutativeRings
let V := FreeModule(k, Fin(1))
let P := GradedModule(k, ℤ, {0 ↦ V, 1 ↦ V})
let U := GradedUnderlying(P)
let T := GradedTensor(P, P)
test graded_modules_v0.maps "Diagonal matrices among the 2-by-2 matrices over 𝔽₂":
  assert |Hom(P, P)| = 4
  assert |Hom(U, U)| = 16
test graded_modules_v0.tensor "Dimensions 1, 2, 1 from (1+s)^2":
  assert |target(DegreeProjection(T, 0))| = 2
  assert |target(DegreeProjection(T, 1))| = 4
  assert |target(DegreeProjection(T, 2))| = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/078-graded-modules/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/GradedModules.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/GradedModules.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/078-graded-modules/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/078-graded-modules/acceptance-v0.cas` prints `pass tests/fixed/078-graded-modules/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T147: Seal the statements that close filtered modules
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, T146, lean-categories 016 T30363, lean-categories 016 T30364, lean-categories 016 T30365, lean-categories 016 T30366, T30414
Paths: tests/fixed/079-filtered-modules/**, tests/checked/FilteredModules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 079.object, 079.hom, 079.filtration-step, 079.order-of-element, 079.associated-graded, 079.strict-maps, 079.induced-filtrations, 079.splitting, 079.gr-detects
Category: 079-filtered-modules
Proves: the associated graded module and its failure to commute with tensor products

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/graded-filtered-v0.cas`: `filtered.integral_quotient`, `filtered.actual_projection`, `filtered.nonzero_class`, `filtered.selected_quotients`, `filtered.functoriality`, `filtered.tensor_nonflat`
- `tests/spike/negative/nonfiltered-identity.cas`, refused as invalid

1. F is ℤ with the steps F₀ = 2ℤ, F₁ = ℤ, and G has G₀ = 4ℤ, G₁ = ℤ. The quotients of degree 1 are ℤ/2 and ℤ/4. The filtration F does not split: ℤ has no submodule ℤ/2.
2. Multiplication by 2 is a filtered map f : F → G, the identity a filtered map g : G → F. In degree 1, gr(f) sends 1 to 2 and gr(g) sends 1 to 1. gr(g ∘ f) is 0 on ℤ/2, and gr(f ∘ g) sends 1 to 2 in ℤ/4.
3. The rejection: the identity F → G is not filtered, since 2 lies in F₀ and not in G₀.
4. The tensor filtration on F ⊗ ℤ/2, with ℤ/2 in degree 0: the image of 2ℤ ⊗ ℤ/2 → ℤ ⊗ ℤ/2 is 0. The comparison gr(F) ⊗ gr(ℤ/2) → gr(F ⊗ ℤ/2) is 0 on the group ℤ/2 of degree 0 and is an isomorphism in degree 1. Over a field the comparison is an isomorphism.
5. New: ℤ with 8ℤ ⊂ 2ℤ ⊂ ℤ has the quotients ℤ/4 in degree 1 and ℤ/2 in degree 2. The identity from (4ℤ ⊂ ℤ) to (2ℤ ⊂ ℤ) is bijective and filtered, and its inverse is not; it is not an isomorphism of filtered modules, and gr of it is the surjection ℤ/4 → ℤ/2 in degree 1, which is not injective.

File `tests/fixed/079-filtered-modules/acceptance-v0.cas`:

```cas
let R := ℤ in CommutativeRings
let L := FreeModule(R, Fin(1))
let F := FilteredModule(L, {0 ↦ span({8 in L}), 1 ↦ span({2 in L}), 2 ↦ WholeSubmodule(L)})
let H := FilteredModule(L, {0 ↦ span({4 in L}), 1 ↦ WholeSubmodule(L)})
let E := FilteredModule(L, {0 ↦ span({2 in L}), 1 ↦ WholeSubmodule(L)})
let g := FilteredMap(H, E, id(L))
test filtered_modules_v0.steps "Indices 2ℤ:8ℤ = 4 and ℤ:2ℤ = 2":
  assert |AssociatedGradedPiece(F, 1).obj()| = 4
  assert |AssociatedGradedPiece(F, 2).obj()| = 2
test filtered_modules_v0.not_strict "ℤ/4 → ℤ/2 is not injective":
  assert g.is_isomorphism() = false
  assert |AssociatedGradedPiece(H, 1).obj()| = 4
  assert |AssociatedGradedPiece(E, 1).obj()| = 2
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/079-filtered-modules/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/FilteredModules.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/FilteredModules.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/079-filtered-modules/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/079-filtered-modules/acceptance-v0.cas` prints `pass tests/fixed/079-filtered-modules/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T148: Seal the statements that close super modules
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, T146, T143, lean-categories 016 T30361, lean-categories 016 T30358, lean-categories 016 T30359, lean-categories 016 T30360, T30409
Paths: tests/fixed/080-super-modules/**, tests/checked/SuperModules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 080.object, 080.forget-to-modules, 080.forget-to-graded-modules, 080.parity-from-grading, 080.parity-of-element, 080.tensor-and-symmetry, 080.symmetry, 080.parity-shift, 080.supertrace, 080.super-symmetric-and-exterior
Category: 080-super-modules
Proves: the sign of the exchange of two odd factors

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/graded-filtered-v0.cas`: `super.sign`, `super.nonzero`, `super.selected_symmetry`, `super.even_naturality`, `super.characteristic_two`, `super.module_convolution`
- `tests/spike/negative/non-even-map.cas`, refused as invalid

1. In the signed tensor product Λ(ℤ) ⊗ Λ(ℤ) with odd generators u and v of the two factors: vu = −uv ≠ 0.
2. The symmetry Λ(ℤ) ⊗ Λ(ℤ²) → Λ(ℤ²) ⊗ Λ(ℤ) sends x ⊗ j to −(j ⊗ x) for odd x and j, x ⊗ 1 to 1 ⊗ x, and x ⊗ jj′ to jj′ ⊗ x for the even product jj′. It is linear, natural for even maps (2 and diag(3,5) multiply x ⊗ j by 6), and the symmetry back composes with it to both identities.
3. Over 𝔽₂ the sign is 1, but a² = 0 still holds for the odd generator, and uv = vu ≠ 0.
4. For super modules odd ⊗ odd lies in the even part. The rejection: the map that sends the even part to the odd part is not even, so it is not a morphism.
5. New, over 𝔽₃ with P = k ⊕ k, one dimension even and one odd: 9 of the 81 endomorphisms are even. For the odd generator a the symmetry sends a ⊗ a to −a ⊗ a, which differs from a ⊗ a; the even generator e has e ⊗ e fixed. The supertrace of the identity is 1 − 1 = 0, whereas the trace is 2.

File `tests/fixed/080-super-modules/acceptance-v0.cas`:

```cas
let k := ZMod(3) in CommutativeRings
let I := ZMod(2) in AbelianGroups
let V := FreeModule(k, Fin(1))
let P := GradedModule(k, I, {0 ↦ V, 1 ↦ V})
let U := GradedUnderlying(P)
let T := GradedTensor(P, P)
let c := SuperSymmetry(T, T)
let e := DegreeInclusion(P, 0)(1 in V)
let a := DegreeInclusion(P, 1)(1 in V)
let aa := PureTensor(T, a, a)
let ee := PureTensor(T, e, e)
test super_modules_v0.even_maps "3^2 among 3^4":
  assert |Hom(P, P)| = 9
  assert |Hom(U, U)| = 81
test super_modules_v0.signs "(-1)^(1·1) = -1, and 2 ≠ 0 in 𝔽₃":
  assert c(aa) = -aa in GradedUnderlying(T)
  assert c(aa) ≠ aa in GradedUnderlying(T)
  assert c(ee) = ee in GradedUnderlying(T)
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/080-super-modules/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SuperModules.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SuperModules.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/080-super-modules/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/080-super-modules/acceptance-v0.cas` prints `pass tests/fixed/080-super-modules/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T149: Seal the statements that close complexes of modules
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T244, 002 T087, 002 T089, T118, lean-categories 016 T30378, lean-categories 016 T30368, lean-categories 016 T30369, lean-categories 016 T30370, lean-categories 016 T39046, lean-categories 016 T30371, lean-categories 016 T30372, lean-categories 016 T30373, lean-categories 016 T30377, lean-categories 016 T30374, lean-categories 016 T30375, T39161
Paths: tests/fixed/081-complexes-modules/**, tests/checked/ComplexesModules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, FR-012, SC-001
Catalogue items: 081.object, 081.hom, 081.evaluation, 081.cycles-boundaries, 081.homology, 081.homology-representatives, 081.shift, 081.homotopy, 081.contraction, 081.quasi-isomorphism, 081.cone, 081.long-exact-sequence, 081.tensor-complex, 081.change-of-rings, 081.free-resolution, 081.ext-tor, 081.k-projective-and-derived, 081.euler-characteristic, 081.koszul-complex
Category: 081-complexes-modules
Proves: cohomology with its classes, cones, resolutions and scalar extension

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/complexes-v0.cas`
- `tests/category-versions/complex-cones-v0.cas`
- `tests/spike/negative/invalid-cochain-differential.cas`, refused as invalid
- `tests/spike/negative/noncommuting-cochain-map.cas`, refused as invalid
- `tests/spike/negative/noncontractible-acyclic-complex.cas`, refused as invalid
- `tests/spike/negative/noncycle-class.cas`, refused as invalid
- `tests/spike/negative/non-quasi-isomorphic-resolution.cas`, refused as invalid
- `tests/spike/negative/nonfree-resolution.cas`, refused as invalid

Complexes are cohomological: the differential raises the degree by 1.

1. C = (ℤ → ℤ, 2) in degrees 0, 1 has H⁰ = 0 and H¹ = ℤ/2; the class of 1 is not 0, the class of 2 is. The complex (ℤ/4 → ℤ/2), 1 ↦ 1, has H⁰ = {0, 2} and H¹ = 0. Multiplication by 2 on ℤ/4 with 0 on ℤ/2 is not the zero map and induces 0 on H⁰.
2. With D = (ℤ → ℤ, 4): f = (1, 2) : C → D sends the class of 1 to the class of 2 ≠ 0 in ℤ/4, and g = (2, 1) : D → C sends the class of 1 to the class of 1. On H¹, gf is 0 and fg sends 1 to 2. gf = 2 is homotopic to 0 by the identity ℤ → ℤ from degree 1 to degree 0.
3. After reduction modulo 2 the differential of C is 0, and H⁰ and H¹ both have 2 elements. The extension of f is the identity on H⁰ and 0 on H¹.
4. The cone K of f has terms ℤ, ℤ², ℤ in degrees −1, 0, 1. In degree 0 with i the inclusion of the target D and j that of the source: d(j(1)) = i(1) − 2j(1) from degree −1, and in degree 0 d(i(1)) = i(4), d(j(1)) = i(2). The cohomology is 0, 0, ℤ/2. The sequence D → K → C[1] is split in each degree.
5. (ℤ → ℤ, 2) in degrees −1, 0 with the projection to ℤ/2 is a free resolution of ℤ/2; the projection sends the class of 1 to the class of 1. The cone of the augmentation is exact in the degrees −2, −1, 0. After reduction modulo 2 the resolution has cohomology of order 2 in the degrees −1 and 0: Tor₁(ℤ/2, ℤ/2) and ℤ/2 ⊗ ℤ/2.
6. The rejections: two maps with nonzero composite are no differential; two maps that do not commute with the differentials are no cochain map; an element that is not in the kernel has no class; a complex that is exact but not split has no contraction, such as the cone of the augmentation of item 5; ℤ/2 in degree 0 is not free and is no free resolution of itself; an augmentation that is 0 on cohomology is no resolution.
7. New: the complex ℤ → ℤ² → ℤ with t ↦ (−4t, 2t), (a, b) ↦ 2a + 4b in degrees 0, 1, 2. The kernel of the second map is generated by (−2, 1), the image of the first by 2·(−2, 1). So H⁰ = 0, H¹ = ℤ/2, H² = ℤ/2, and the Euler characteristic is 1 − 2 + 1 = 0.

File `tests/fixed/081-complexes-modules/acceptance-v0.cas`:

```cas
let R := ℤ in Rings
let L := FreeModule(R, Fin(1))
let N := FreeModule(R, Fin(2))
let d0 := t ↦ (-4*t, 2*t) in Hom(L, N)
let d1 := (a, b) ↦ 2*a + 4*b in Hom(N, L)
let K := CochainComplex(R, {0 ↦ L, 1 ↦ N, 2 ↦ L}, {0 ↦ d0, 1 ↦ d1})
let Q1 := Cohomology(K, 1)
let z := (-2, 1) in N
let w := (4, -2) in N
test complexes_modules_v0.koszul "2(-4t) + 4(2t) = 0; the torsion comes from gcd(2,4) = 2":
  assert |Cohomology(K, 0).obj()| = 1
  assert |Q1.obj()| = 2
  assert |Cohomology(K, 2).obj()| = 2
  assert Q1.classOfCycle(Cycle(K, 1, z)) ≠ 0 in Q1.obj()
  assert Q1.classOfCycle(Cycle(K, 1, w)) = 0 in Q1.obj()
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/081-complexes-modules/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ComplexesModules.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ComplexesModules.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/081-complexes-modules/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/081-complexes-modules/acceptance-v0.cas` prints `pass tests/fixed/081-complexes-modules/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T150: Seal the statements that close modules with a group action
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T244, T142, T144, 002 T087, lean-categories 016 T30404, lean-categories 016 T30397, lean-categories 016 T30398, lean-categories 016 T30399, lean-categories 016 T39050, lean-categories 016 T30403, lean-categories 016 T30401, T30457
Paths: tests/fixed/084-group-modules/**, tests/checked/GroupModules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 084.object, 084.hom, 084.group-algebra-modules, 084.forget-to-modules, 084.trivial-representation, 084.invariants, 084.coinvariants, 084.tensor, 084.restriction, 084.scalar-change, 084.maschke, 084.averaging, endomorphism-modules.invariants-coinvariants
Category: 084-group-modules
Proves: invariants and coinvariants differ and do not commute with reduction

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/group-modules-v0.cas`
- `tests/spike/negative/invalid-module-action.cas`, refused as invalid
- `tests/spike/negative/non-equivariant-module-map.cas`, refused as invalid

1. ℤ with the sign action of ℤ/2 has invariants 0 and coinvariants ℤ/2: 1 and −1 have the same nonzero class. Over ℚ both are 0.
2. ℤ² with the exchange: t ↦ (t, t) factors through the invariants and (a, b) ↦ a + b through the coinvariants; the composite ℤ → invariants → coinvariants → ℤ is multiplication by 2.
3. U = ℤ/4 with the sign action, V = ℤ/2 with the trivial action, f : U → V, 1 ↦ 1, and g : V → U, 1 ↦ 2. Invariants and coinvariants of U have 2 elements each. On invariants f is 0 and g is an isomorphism; on coinvariants f is an isomorphism and g is 0.
4. The trivial action is left adjoint to invariants and right adjoint to coinvariants. The transposes of f and g are the factors through the projection and the inclusion.
5. The tensor product has the diagonal action. The sign action tensored with itself is trivial, the sign action tensored with the trivial one is the sign action.
6. After reduction modulo 2 the sign action becomes trivial on 𝔽₂, with 1 ≠ 0. The invariants of ℤ reduce to 0, whereas the invariants of the reduction have 2 elements. The comparison is not surjective, because reduction modulo 2 is not exact.
7. The rejections: multiplication by 2 is no action of the nonzero element of ℤ/2, since 2² ≠ 1; the identity is not equivariant from the trivial to the sign action.
8. New: ℤ/3 on ℤ³ by the cyclic shift. The invariants are spanned by (1,1,1), the sum identifies the coinvariants with ℤ, and the composite is multiplication by 3. Over 𝔽₃ the composite is 0, so the invariants have no invariant complement: the averaging argument needs 3 to be invertible.

File `tests/fixed/084-group-modules/acceptance-v0.cas`:

```cas
let k := ZMod(3) in CommutativeRings
let G := ZMod(3) in Groups
let P := FreeModule(k, Fin(3))
let L := FreeModule(k, Fin(1))
let s := (a, b, c) ↦ (c, a, b) in Hom(P, P)
let W := GroupModule(G, P, {0 ↦ id(P), 1 ↦ s, 2 ↦ s ∘ s})
let I := Invariants(W)
let C := Coinvariants(W)
let d := I.factor((t ↦ (t, t, t) in Hom(L, P)))
let q := C.factor(((a, b, c) ↦ a + b + c in Hom(P, L)))
test group_modules_v0.shift "1 + 1 + 1 = 0 in 𝔽₃":
  assert |I.obj()| = 3
  assert |C.obj()| = 3
  assert q(C.projection()((1, 0, 0) in P)) = 1 in L
  assert q(C.projection()(I.inclusion()(d(1 in L)))) = 0 in L
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/084-group-modules/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/GroupModules.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/GroupModules.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/084-group-modules/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/084-group-modules/acceptance-v0.cas` prints `pass tests/fixed/084-group-modules/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T136: Seal the statements that close topological spaces
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T244, 002 T007, 002 T128, lean-categories 016 T30442, lean-categories 016 T30434, lean-categories 016 T30435, lean-categories 016 T30436, lean-categories 016 T30437, lean-categories 016 T39053, lean-categories 016 T30438, lean-categories 016 T30439, T39180
Paths: tests/fixed/082-topological-spaces/**, tests/checked/TopologicalSpaces.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 082.topological-space, 082.generated-topology, 082.continuous-map, 082.forget-to-sets, 082.discrete-and-indiscrete, 082.opens-functor, 082.specialization, 082.limit, 082.colimit, 082.subspace, 082.quotient-space, 082.closure-interior, 082.homeomorphism, 082.is-connected
Category: 082-topological-spaces
Proves: initial and final topologies on finite sets, and both adjoints

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/finite-topology-maps-v0.cas`
- `tests/spike/negative/invalid-finite-topology.cas`, refused as invalid
- `tests/spike/negative/noncontinuous-identity.cas`, refused as invalid
- `tests/spike/negative/non-equalizing-topology-factor.cas`, refused as invalid

S is the space {0, 1} with the open sets ∅, {1}, {0, 1}.

1. S has 3 open sets, the indiscrete space I on two points 2, the discrete space D 4. The identity is continuous D → S → I and not I → S. In S the interior of {0} is empty, and the closure of {1} is S.
2. S × S has 6 open sets. The map (id, c) with c constant 1 has the two components as given.
3. T is {0, 1, 2} with the open sets ∅, {0}, {0,1}, T. Identifying 0 and 1 gives a quotient with 2 points and 3 open sets, through which 0, 1 ↦ 1, 2 ↦ 0 factors to S. The subspace on {0, 1}, labelled by 0 ↦ 1, 1 ↦ 0, is S.
4. S ⊔ I has 4 points and 3 · 2 = 6 open sets.
5. The discrete topology is left adjoint and the indiscrete one right adjoint to the underlying set. The constant map 1 has the transposes D → S and S → I; units, counits, triangles and naturality hold.
6. For a, b : T → S with a = (1, 1, 0), b = (1, 0, 0) on 0, 1, 2, the equalizer is {0, 2} with 3 open sets, isomorphic to S by 0 ↦ 2, 1 ↦ 0. The equalizer of the constant maps 1 and 0 is empty and has one open set. The pullback of a and the constant map 1 of S is {0,1} × S, with 6 open sets, isomorphic to S × S.
7. Gluing S and I along the point 0 of both gives a space with 3 points and 3 open sets. The one-point space has 2 open sets, the empty space 1.
8. The rejections: ∅, {0}, {1}, {0,1,2} is no topology, because {0} ∪ {1} is missing; the identity I → S is not continuous; the identity of S does not factor through the equalizer of the identity and the constant map 1.
9. New: a set with 2 elements has 4 topologies and one with 3 elements 29. Counts of continuous maps: |C(S,S)| = 3, |C(I,S)| = 2, |C(S,I)| = 4, |C(S,D)| = 2. The last holds because S is connected.

File `tests/fixed/082-topological-spaces/acceptance-v0.cas`:

```cas
let X := Fin(2) in Sets
let S := TopologicalSpace(X, {({} in 𝒫(X)), ({1} in 𝒫(X)), ({0,1} in 𝒫(X))})
let I := IndiscreteSpace(X)
let D := DiscreteSpace(X)
test topological_spaces_v0.map_counts "The exchange is not continuous on S; the constants always are":
  assert |Hom(S, S)| = 3
  assert |Hom(I, S)| = 2
  assert |Hom(S, I)| = 4
  assert |Hom(S, D)| = 2
  assert |Iso(S, S)| = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/082-topological-spaces/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/TopologicalSpaces.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/TopologicalSpaces.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/082-topological-spaces/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/082-topological-spaces/acceptance-v0.cas` prints `pass tests/fixed/082-topological-spaces/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T049: Seal the statements that close sums of infinite families
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T244, T136, lean-categories 016 T30457, lean-categories 016 T30454, lean-categories 016 T30456, lean-categories 016 T30197, lean-categories 016 T30198, T30511
Paths: tests/fixed/038-hausdorff-topological-commutative-monoids/**, tests/checked/HausdorffTopologicalCommutativeMonoids.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 038.topological-commutative-monoid, 038.forget-to-commutative-monoids, 038.has-sum, 038.summable-families, 038.sum, 038.associativity, 038.locally-finite-family, 038.power-series-object, power-series-rings.coefficient-and-order, power-series-rings.truncation
Category: 038-hausdorff-topological-commutative-monoids
Proves: summability is a condition on a family; constant families in ℤ[[t]] fail it

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/series.cas`
- `tests/acceptance/extensions/rx09-successor-series.cas`
- `tests/spike/calculus-series.cas`: `spike.E10.truncate`
- `tests/acceptance/extensions/rx09-constant-one-rejection.cas`, refused as invalid

1. In ℤ[[t]] with the t-adic topology the family n²tⁿ is summable; its sum has the coefficients 0, 1, 4, 9, 16 and is t + 4t² + 9t³ + 16t⁴ modulo t⁵.
2. The family (n+1)tⁿ is summable. The coefficient of t^d in the sum is d + 1 for every d: 1, 2, 4, 6 for d = 0, 1, 3, 5.
3. The rejection: the constant family 1 is not summable, because the constant coefficient would be an infinite sum of ones. A sum is asked for only after the summability of the whole family is shown.
4. In a Hausdorff monoid a family has at most one sum. A finite family is always summable, and a sum does not change under a bijection of the index set.
5. New: the family (t + t²)ⁿ is summable, since its n-th term has order n. The coefficients of the sum 1/(1 − t − t²) are 1, 1, 2, 3, 5, 8. The new refusal: the family (1 + t)ⁿ is not summable, because every term has the constant coefficient 1.

File `tests/fixed/038-hausdorff-topological-commutative-monoids/acceptance-v0.cas`:

```cas
let f := ∑_{n ∈ ℕ} (t + t²)^n in ℤ[[t]]
test hausdorff_topological_commutative_monoids_v0.fibonacci "The number of ways to write d as an ordered sum of ones and twos":
  assert [t^0]f = 1
  assert [t^1]f = 1
  assert [t^2]f = 2
  assert [t^3]f = 3
  assert [t^4]f = 5
  assert [t^5]f = 8
```

File `tests/fixed/038-hausdorff-topological-commutative-monoids/refused/acceptance-v0-constant-coefficient.cas`, refused as invalid: every term has the constant coefficient 1.

```cas
let f := ∑_{n ∈ ℕ} (1 + t)^n in ℤ[[t]]
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/038-hausdorff-topological-commutative-monoids/acceptance-v0.cas	pass	default	-
tests/fixed/038-hausdorff-topological-commutative-monoids/refused/acceptance-v0-constant-coefficient.cas	refused:invalid	default	-
tests/acceptance/series.cas	pass	default	-
tests/acceptance/extensions/rx09-successor-series.cas	pass	default	-
tests/acceptance/extensions/rx09-constant-one-rejection.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/HausdorffTopologicalCommutativeMonoids.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/HausdorffTopologicalCommutativeMonoids.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/038-hausdorff-topological-commutative-monoids/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/038-hausdorff-topological-commutative-monoids/acceptance-v0.cas` prints `pass tests/fixed/038-hausdorff-topological-commutative-monoids/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T046: Seal the statements that close schemes
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, T045, T136, lean-categories 016 T30511, lean-categories 016 T30488, lean-categories 016 T30489, lean-categories 016 T30490, lean-categories 016 T30491, lean-categories 016 T30492, lean-categories 016 T30493, T30572
Paths: tests/fixed/036-schemes/**, tests/checked/SchemesInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 036.spec, 036.global-sections, 036.spec-gamma, 036.is-affine, 036.underlying-space, 036.point, 036.functor-of-points, 036.fibre-product, 036.coproduct, 036.reduced, 036.components, 036.dimension
Category: 036-schemes
Proves: Spec is contravariant and full on commutative rings

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/algebras_schemes.cas`: `schemes.affine_line`, `schemes.affine_space`
- `tests/spike/ceiling-recovery.cas`: `ceiling.X15.affine_scheme`, `ceiling.X15.affine_notation`, `ceiling.X15.two_variables`

1. Spec ℚ[x] is the affine line and Spec ℂ[x₀, …, x₉] affine 10-space. Both are schemes; the dimensions are 1 and 10. Spec ℂ[x₀, x₁] has dimension 2.
2. Maps Spec A → Spec B are ring homomorphisms B → A, and the ring of global functions of Spec A is A.
3. New: Spec ℤ/2 → Spec ℤ/6 has one map, Spec ℤ/3 → Spec ℤ/2 none. Spec ℤ/6 is the disjoint union of Spec ℤ/2 and Spec ℤ/3 and has 2 points. Spec ℤ/4 has one point and is not reduced; its reduction is Spec ℤ/2, a closed subscheme with the same space. Spec 0 is empty and is the initial scheme. Spec ℤ is terminal and has dimension 1.
4. New: Spec(A ⊗ B) is the fibre product over Spec ℤ, so Spec ℤ/4 × Spec ℤ/6 = Spec ℤ/2.

File `tests/fixed/036-schemes/acceptance-v0.cas`:

```cas
let A2 := ZMod(2) in CommutativeRings
let A3 := ZMod(3) in CommutativeRings
let A6 := ZMod(6) in CommutativeRings
let Z := ℤ in CommutativeRings
let S2 := Spec A2 in Schemes
let S3 := Spec A3 in Schemes
let S6 := Spec A6 in Schemes
let S := Spec Z in Schemes
test schemes_v0.maps "Ring homomorphisms ℤ/6 → ℤ/2, ℤ/2 → ℤ/3 and ℤ → ℤ/3, with 1 ↦ 1":
  assert |Hom(S2, S6)| = 1
  assert |Hom(S3, S2)| = 0
  assert |Hom(S3, S)| = 1
test schemes_v0.sum "ℤ/6 = ℤ/2 × ℤ/3":
  assert |Iso(Coproduct(S2, S3).obj(), S6)| = 1
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/036-schemes/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SchemesInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SchemesInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/036-schemes/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/036-schemes/acceptance-v0.cas` prints `pass tests/fixed/036-schemes/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T047: Seal the statements that close schemes over a ring
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T244, T046, lean-categories 016 T30505, lean-categories 016 T30500, lean-categories 016 T30501, lean-categories 016 T30502, T30572
Paths: tests/fixed/037-schemes-over-ring/**, tests/checked/SchemesOverRing.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 037.over, 037.forget-base, 037.affine-antiequivalence, 037.affine-space, 037.base-change, 037.spec-base-change, 037.section, 037.fibre
Category: 037-schemes-over-ring
Proves: a scheme over a ring is a scheme with a map to Spec of the ring

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/algebras_schemes.cas`: `schemes.affine_line`, `schemes.affine_space`
- `tests/spike/ceiling-recovery.cas`: `ceiling.X15.affine_scheme`, `ceiling.X15.affine_notation`, `ceiling.X15.affine_map`

1. Spec ℚ[x] is a scheme over ℚ by ℚ → ℚ[x], Spec ℂ[x₀, …, x₉] over ℂ, and affine 2-space over ℚ is Spec ℚ[x, y] over ℚ. Two structures on the same scheme are different objects.
2. The map (x, y, z) ↦ (3x², y³ − z², x² + 3y² + z²) of affine 3-space over ℚ sends (1, 1, 1) to (3, 0, 5) and (1, 2, 0) to (3, 8, 13).
3. Maps over K between affine schemes are homomorphisms of K-algebras in the other direction. The K-points of the affine line are the elements of K.
4. New: Spec ℚ(√2) over ℚ has no ℚ-point and 2 automorphisms over ℚ. The affine line over 𝔽₅ has 5 points over 𝔽₅, and the affine plane 25. After the extension from ℚ to ℚ(√2), Spec ℚ(√2) becomes two copies of the base.

File `tests/fixed/037-schemes-over-ring/acceptance-v0.cas`:

```cas
let K := QuadraticField(2) in Fields
let X := Spec K in Schemes/ℚ
let P := Spec ℚ in Schemes/ℚ
let k := ZMod(5) in CommutativeRings
let B := Spec k in Schemes/k
let A1 := Spec k[x] in Schemes/k
let A2 := Spec k[x, y] in Schemes/k
test schemes_over_ring_v0.points "x² = 2 has no rational root":
  assert |Hom(P, X)| = 0
  assert |Iso(X, X)| = 2
test schemes_over_ring_v0.affine_space "Substitutions x ↦ a with a ∈ 𝔽₅":
  assert |Hom(B, A1)| = 5
  assert |Hom(B, A2)| = 25
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/037-schemes-over-ring/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SchemesOverRing.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SchemesOverRing.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/037-schemes-over-ring/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/037-schemes-over-ring/acceptance-v0.cas` prints `pass tests/fixed/037-schemes-over-ring/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T048: Seal the statements that close infinite sets of numbers, version 4
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T244, 002 T005, 002 T062, lean-categories 016 T30011, lean-categories 016 T39001, lean-categories 016 T30209, lean-categories 016 T30210, T38066
Paths: tests/fixed/001-sets/**, tests/checked/Sets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, FR-010, SC-001
Catalogue items: 001.number-sets, 001.map, 001.compose, 001.equal-maps, 001.image, 001.subset-by-predicate, 001.powerset, 001.powerset-preimage, 001.image-preimage-adjunction, 001.multisets, 001.approximate-real, 001.finite-subsets, 007.meet-join-difference, 007.symmetric-difference, polynomial-rings.roots-with-multiplicity, 023.square-root-branches, effective-reals.comparison, effective-reals.rational-approximation
Category: 001-sets
Scope: v3.263
Proves: equality and membership for infinite sets given by formulas

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/affine-integer-images-v4.cas`
- `tests/acceptance/finite_sets.cas`
- `tests/acceptance/functions.cas`
- `tests/acceptance/ellipses.cas`
- `tests/acceptance/factorization.cas`
- `tests/acceptance/composed.cas`
- `tests/spike/functions.cas`
- `tests/spike/exact-algebraic.cas`
- `tests/spike/polynomials.cas`
- `tests/spike/ceiling-recovery.cas`: `ceiling.X01.mixed_radicals`, `ceiling.X02.nested_radical`, `ceiling.X12.squares`, `ceiling.X12.prime_squares`, `ceiling.X12.nonprime_square`, `ceiling.X12.nonsquare`, `ceiling.X12.two_sided`, `ceiling.X12.two_sided_odd`, `ceiling.X13.outside_bound`, `ceiling.X13.large_bound`, `ceiling.X13.large_power`, `ceiling.X13.unbounded`, `ceiling.X13.constant_integer_guard`, `ceiling.X13.constant_natural_guard`, `ceiling.X16.scaling`

The named files contain the statements; the list gives their answers. A statement that needs a formula recovered from an expression remains a gap until v3.112 supplies the set formula or v3.113 supplies the root or factorization.

1. Images of affine maps of ℤ. {2n} = {−2n}, although n ↦ 2n and n ↦ −2n differ at 1. {2n} ≠ {2n+1}, and 0 lies in the first only. {4n} ⊂ {2n} is proper. The image of {2n} under 2 is {4n}; the preimage of {4n} under 2 is {2n}, that of the odd numbers is ∅. For the constant map 7 the image of {2n} is {7}, the image of ∅ is ∅, the preimage of the odd numbers is ℤ and that of {2n} is ∅.
2. Finite subsets of ℤ. For A = {1,2,3}, B = {3,4,5}: A ∪ B has 5 elements, A ∩ B = {3}, A \ B = {1,2}, A △ B = {1,2,4,5}, |A × B| = 9, |𝒫(A)| = 8. {n ∈ ℤ : n² ≤ 20} = {−4, …, 4} has 9 elements, and {n ∈ ℤ : n² ≤ 4} has 5. {2n : n ∈ ℕ} contains 8 and 10¹², not 9 and not 10¹² + 1, and has ℵ₀ elements. 3·{1,2} = {3,6}.
3. Functions. t² + 1 has the values 1 at 0 and 10 at 3 and is even. (t² ∘ t³)(t) = t⁶, with 64 at 2. On ℤ/5 the functions t + 7 and t + 2 are equal, and t⁵ and t are equal as functions, not as polynomials.
4. Progressions. {0, 1, 2, …} = ℕ, {0, 2, 4, …} = 2ℕ ≠ ℕ, {n : n² even} = 2ℕ. 7 and 13 are prime, 9 and 15 not. {n² : n prime} contains 9 and not 16; 10 is no square; −6 ∈ {2n : n ∈ ℤ}, −5 not. ℕ ⊆ ℤ is proper. 2ℝ = ℝ.
5. Bounds. {n ∈ ℤ : n² ≤ 10¹⁰} has 200001 elements, {n ∈ ℤ : n² ≥ 20} has ℵ₀ and contains 5. The conditions 0·n ≤ 0 and n − n < 0 give everything and nothing. |𝒫(ℤ/5000)| = 2^5000.
6. Factorization. 360 = 2³·3²·5; the exponent of 7 is 0. x³ − 2x + 1 = (x−1)(x²+x−1) over ℚ, with the roots 1, (−1±√5)/2 of sum 0 and product −1; its companion matrix has determinant −1 and trace 0. x⁵ − x⁴ − x³ + x² − 2x + 2 = (x−1)(x²−2)(x²+1) has the complex roots 1, ±√2, ±i, of sum 1 and product −2. x² − 2x + 1 has the root 1 twice; 2x² − 2 has the unit factor 2 over ℚ; −2x − 2 over ℤ has the unit −1 and the factors 2 and x + 1. Over ℤ/8 the polynomial x² − 1 has the roots 1, 3, 5, 7.
7. Radicals. (√2+√5)² = 7 + 2√10, √(1+√2)² = 1 + √2, √8 = 2√2, √(1/2) = √2/2, (1+√2)(1−√2) = −1. √2 ∉ ℚ, 2 + 2i ∉ ℝ. In ℂ the equation z² = −4 has the solutions ±2i, z² = −3 the solutions ±i√3, and z² = 0 the solution 0 twice; the principal root of −4 is 2i.
8. Approximation. |√2 − 1.4142135623| < 10⁻¹⁰. An approximation is a rational number with a bound on the error: it keeps the real number, the requested tolerance and an achieved bound that is at most the tolerance.
9. New: {6n} ∩ {4n} = {12n} and {6n} ∪ {4n} ≠ {2n} in ℤ, while the subgroup that they generate is {2n}. The map n ↦ 3n + 1 has the preimage {2n+1} of {2n}.

File `tests/fixed/001-sets/acceptance-v4.cas`:

```cas
let a : ℤ → ℤ := n ↦ 6n
let b : ℤ → ℤ := n ↦ 4n
let A := {a(n) | n ∈ ℤ}
let B := {b(n) | n ∈ ℤ}
let c : ℤ → ℤ := n ↦ 3n + 1
test sets_v4.lcm "lcm(6,4) = 12, and 2 is a multiple of neither":
  assert A ∩ B = {12n | n ∈ ℤ}
  assert 2 ∉ A ∪ B
  assert A ∪ B ⊆ {2n | n ∈ ℤ}
test sets_v4.preimage "3n + 1 is even exactly for odd n":
  assert InverseImage(c)({2n | n ∈ ℤ}) = {2n + 1 | n ∈ ℤ}
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/001-sets/acceptance-v4.cas	pass	default	-
tests/acceptance/functions.cas	pass	default	-
tests/acceptance/ellipses.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Sets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Sets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/001-sets/.*acceptance-v4' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/001-sets/acceptance-v4.cas` prints `pass tests/fixed/001-sets/acceptance-v4.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T090: Seal the statements that close exact real and complex arithmetic
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T244, 002 T028, 002 T043, lean-categories 016 T30131, lean-categories 016 T39013, lean-categories 016 T30132, lean-categories 016 T30209, lean-categories 016 T30210, T38063
Paths: tests/fixed/020-rings/**, tests/checked/RingsInterface.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 020.numeral, 020.operations, 022.polynomial-ring, 022.evaluation, 022.krull-dimension, 022.square-root, 023.real-and-complex-fields, 023.square-root-branches, 023.algebraic-closure, polynomial-rings.degree, polynomial-rings.roots-with-multiplicity, effective-reals.arithmetic, effective-reals.comparison, effective-reals.complex-parts
Category: 020-rings
Scope: v3.231
Proves: exact arithmetic with algebraic numbers and polynomials over them

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/numbers.cas`
- `tests/acceptance/several_variables.cas`
- `tests/acceptance/factorization.cas`
- `tests/spike/exact-algebraic.cas`
- `tests/spike/polynomials.cas`

The named files contain the statements; the list gives their answers. A statement that needs a formula recovered from an expression is a gap until the scope v3.113.

1. Integers and residues: 2 + 3 = 5 in ℤ and ℚ and 0 in ℤ/5; 2·3 = 1, −2 = 3, 2 − 3 = 4 in ℤ/5; 3(4+5) = 3·4 + 3·5 = 6 in ℤ/7; gcd(84, 30) = 6.
2. The inclusions ℕ ⊆ ℤ ⊆ ℚ ⊆ ℝ ⊆ ℂ hold and none of the converses. There is no injective map ℤ → ℤ/5.
3. For z = 2 + 2i: the real and imaginary part are 2, the conjugate is 2 − 2i, z z̄ = 8, |z| = 2√2.
4. ℂ[x₀, …, x₉] has dimension 10 and contains x₃ and x₉; ℚ[x, y] has dimension 2; xy² + 1 has the total degree 3.
5. The factorizations, roots and radicals of T048, items 6 and 7, as statements in the rings ℤ[x], ℚ[x], ℝ and ℂ. A coefficient map ℤ[x] → ℚ[x] → ℂ[x] preserves degree and values and changes the factorization.
6. New: x⁴ + 1 is irreducible over ℚ, equals (x² + √2x + 1)(x² − √2x + 1) over ℝ, and has 4 simple roots in ℂ. (1 + i)⁸ = 16. √2·√3 = √6, and √2 + √3 is a root of x⁴ − 10x² + 1.

File `tests/fixed/020-rings/acceptance-v2.cas`:

```cas
let s := √2 + √3 in ℝ
let z := 1 + i in ℂ
let w(x) := x^4 + 1 in ℚ[x]
test rings_v2.radicals "(√2+√3)² = 5 + 2√6, and its square is 49 + 20√6":
  assert √2 * √3 = √6 in ℝ
  assert s^4 - 10*s^2 + 1 = 0 in ℝ
test rings_v2.complex "(1+i)² = 2i and (2i)⁴ = 16":
  assert z^8 = 16 in ℂ
test rings_v2.quartic "Four primitive eighth roots of unity":
  assert (x² + √2*x + 1)*(x² - √2*x + 1) = x^4 + 1 in ℝ[x]
  assert (w in ℚ[x] ∖ 0).factors() = {w}
  assert |((map w to ℂ[x]) in ℂ[x] ∖ 0).root_support()| = 4
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/020-rings/acceptance-v2.cas	pass	default	-
tests/acceptance/several_variables.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/RingsInterface.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/RingsInterface.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/020-rings/.*acceptance-v2' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/020-rings/acceptance-v2.cas` prints `pass tests/fixed/020-rings/acceptance-v2.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T091: Seal the statements that close functions of one real variable
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T244, T048, 002 T093, T090, lean-categories 016 T30011, lean-categories 016 T39001, lean-categories 016 T30134, lean-categories 016 T30450, lean-categories 016 T30451, lean-categories 016 T30198, T38127, T38107
Paths: tests/fixed/001-sets/**, tests/checked/Sets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: polynomial-rings.partial-derivative, 022.kahler-differentials, 022.derivation-module, 001.fibre, 001.quotient-map, 028.cyclic-submodule, smooth-maps.derivative, smooth-maps.limit, smooth-maps.integral, smooth-maps.fundamental-theorem, smooth-maps.taylor, smooth-maps.exponential-and-trigonometric, smooth-maps.arctangent, power-series-rings.truncation
Category: 001-sets
Scope: v3.253
Proves: primitives form a coset of the constants; limits exist or not

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/differentials.cas`
- `tests/acceptance/calculus.cas`
- `tests/spike/calculus-series.cas`: `spike.I01.kernel`, `spike.I03.coset`, `spike.I04.cardinality`, `spike.I06.selected_primitive`, `spike.I09.member`, `spike.I09.at_zero`, `spike.I10.selected_primitive`, `spike.I10.at_zero`, `spike.L03.nonconvergence`, `spike.L07.third`, `spike.L07.fifth`, `spike.L07.truncate`, `spike.L09.seventh`, `spike.L09.truncate`
- `tests/spike/ceiling-recovery.cas`: `ceiling.X08.sine`, `ceiling.X08.reciprocal`, `ceiling.X17.arctan`

Limits, integrals of smooth functions and Taylor series use `smooth-maps` in v3.253. Check any remaining gaps against the manifest, then repeat the symbolic cases at v3.301 and v3.302. The polynomial statements stand independently.

1. For f = 3x² + x + 1 in ℚ[x]: the degree is 2, f(2) = 15, f′ = 6x + 1, and df = (6x + 1)dx in the module of differentials.
2. The kernel of d/dx on ℚ[x] is ℚ, so ∫ f dx is the coset x³ + x²/2 + x + ℚ. Adding 7 to the representative does not change the coset, and the coset has ℵ₀ elements. Exactly one primitive is 0 at 0, namely x³ + x²/2 + x, and exactly one is 5 at 0.
3. Limits: sin(t)/t → 1 and arctan(t) → 0 for t → 0; 1/t → 0 for t → ∞; sin t has no limit for t → ∞. Values: sin 0 = 0, and 1/t is 1/2 at 2.
4. Integrals: ∫₀¹ t² dt = 1/3 and ∫₀^π sin t dt = 2.
5. Taylor series at 0: exp has the coefficients 1/6 of t³ and 1/120 of t⁵; sin has −1/5040 of t⁷ and equals t − t³/6 + t⁵/120 − t⁷/5040 modulo t⁸.
6. New: ∫(4x³ − 2x)dx = x⁴ − x² + ℚ. In characteristic 5 the derivative of x⁵ is 0, so the kernel of d/dx on 𝔽₅[x] is larger than the constants, and x⁴ has no primitive in 𝔽₅[x].

File `tests/fixed/001-sets/acceptance-v5.cas`:

```cas
let g := x ↦ 4x³ - 2x in ℚ[x]
let c := {h ∈ ∫ g dx | h(0) = 0} in 𝒫(ℚ[x])
test sets_v5.primitive "The derivative of x⁴ - x² is 4x³ - 2x":
  assert ∫ g dx = x^4 - x² + ℚ
  assert c = {x^4 - x²}
let u := x ↦ x^5 in (ℤ/5)[x]
test sets_v5.characteristic_five "5x⁴ = 0 modulo 5":
  assert (d/dx)(u) = 0 in (ℤ/5)[x]
  assert u.deg() = 5
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/001-sets/acceptance-v5.cas	pass	default	-
tests/acceptance/differentials.cas	pass	default	-
tests/acceptance/calculus.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/Sets.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Sets.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/001-sets/.*acceptance-v5' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/001-sets/acceptance-v5.cas` prints `pass tests/fixed/001-sets/acceptance-v5.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.
