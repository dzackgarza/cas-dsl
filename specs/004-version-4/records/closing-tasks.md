# Closing tasks of version 4

Each section closes one version of a mathematical category. The category version is delivered when the integration task of its milestone has run and every statement that the section names prints `pass`, or prints `gap` because the release manifest declares its region as not yet covered. The sections state the mathematics in words; the files state it in the surface language. The mathematical sentence is binding.

The generated tasks of a category contain a statement for every catalogue item. The statements here are the ones that several items answer together, with their maps, their factors and the counterexamples that distinguish similar notions. The requirement ids are those of [spec.md](../../001-categorical-research-language/spec.md). The rules for test files are in [tests.md](../../001-categorical-research-language/architecture/tests.md), the terms in [kernel-conventions.md](../../001-categorical-research-language/kernel-conventions.md).

The entry of a task in [tasks.md](../tasks.md) names its milestone and the milestones of the formalization and of the leaves whose results it uses.

## T039: Seal the statements that close bilinear forms with values in a module
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T248, 003 T091, 003 T118, lean-categories 017 T40008, lean-categories 017 T40001, lean-categories 017 T40003, lean-categories 017 T40002, lean-categories 017 T40004, lean-categories 017 T49001, lean-categories 017 T40007, lean-categories 017 T40009, lean-categories 017 T40012, lean-categories 017 T40013, lean-categories 017 T40011, T40019
Paths: tests/fixed/031-bil-wform/**, tests/checked/BilWform.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 031.formed, 031.hom, 031.isomorphism, 031.carrier, 031.value, 031.zero-form, 031.pairing, 031.transpose, 031.left-radical, 031.kernel, 032.form, 032.rational-diagonal, 032.degenerate-plane, 032.kernel-restriction
Category: 031-bil-wform
Proves: a morphism consists of a map of modules and a map of value modules

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx08-ordinary-kernel.cas`
- `tests/acceptance/extensions/rx-lift-prescribed-stages.cas`: `reconstructed_extensions_20261024.complete.lift.formed_arrow_action`, `reconstructed_extensions_20261024.complete.lift.whole_formed_equation`
- `tests/category-versions/b0-formed-positives.cas`

An object is a module M, a module W and a bilinear map M × M → W. A morphism is a pair of linear maps (f, α) with α(b(x, y)) = b′(f x, f y).

1. On ℤ² the form b((a,b),(c,d)) = ad + bc has the value 5 at ((2,−1),(3,4)), and 3b has the value 15. The carrier ℤ² has ℵ₀ elements, the carrier of the form on ℤ⁰ one.
2. The form diag(2,3) on ℚ² restricted to the kernel of (a, b) ↦ a is b(s,t) = 3st in the coordinate t ↦ (0, t). The kernel has dimension 1, and the projection composed with the inclusion is 0. The projection is a linear map and no morphism of forms: the statement about the kernel concerns modules, and the form is restricted afterwards.
3. On ℚ² with the form ((a,b),(c,d)) ↦ 2(a+b)(c+d) the map f(a, b) = (a+b, 0) to ℚ² with the form 2ac + 5bd satisfies b′(f v, f w) = b(v, w) for all v, w.
4. New: for the form b((a,b),(c,d)) = ad on ℤ², b(e₁,e₂) = 1 and b(e₂,e₁) = 0. The left radical is spanned by e₂, the right one by e₁; the exchange of the coordinates is an isomorphism to the transposed form. The pair (2, 4) is an endomorphism, since b(2x, 2y) = 4b(x, y). The new refusal: the pair (2, 2) is not.

File `tests/fixed/031-bil-wform/acceptance-v0.cas`:

```cas
let R := RegularModule(ℤ)
let M := Vec(ℤ, 2)
let beta := ((a, b), (c, d)) ↦ a*d in BilinearMaps(ℤ, M, M, R)
let gamma := ((a, b), (c, d)) ↦ b*c in BilinearMaps(ℤ, M, M, R)
let X := FormedModule(ℤ, M, R, beta)
let Y := FormedModule(ℤ, M, R, gamma)
let dbl := (a, b) ↦ (2*a, 2*b) in Hom(M, M)
let sw := (a, b) ↦ (b, a) in Hom(M, M)
let f := FormedMap(X, X, dbl, (t ↦ 4*t in Hom(R, R)))
let g := FormedMap(X, Y, sw, id(R))
let p := formed_pairing(ℤ, X)
test bil_wform_v0.order "The form is not symmetric":
  assert p((1, 0), (0, 1)) = 1
  assert p((0, 1), (1, 0)) = 0
test bil_wform_v0.maps "4·ad = (2a)(2d), and the exchange turns ad into bc":
  assert CarrierMap(f)((1, 3)) = (2, 6) in M
  assert ValueMap(f)(1) = 4 in R
  assert g.is_isomorphism()
  assert f.is_isomorphism() = false
```

File `tests/fixed/031-bil-wform/refused/acceptance-v0-value.cas`, refused as invalid: b(2x, 2y) = 4b(x, y), not 2b(x, y).

```cas
let R := RegularModule(ℤ)
let M := Vec(ℤ, 2)
let beta := ((a, b), (c, d)) ↦ a*d in BilinearMaps(ℤ, M, M, R)
let X := FormedModule(ℤ, M, R, beta)
let f := FormedMap(X, X, ((a, b) ↦ (2*a, 2*b) in Hom(M, M)), (t ↦ 2*t in Hom(R, R)))
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/031-bil-wform/acceptance-v0.cas	pass	default	-
tests/fixed/031-bil-wform/refused/acceptance-v0-value.cas	refused:invalid	default	-
tests/acceptance/extensions/rx-lift-prescribed-stages.cas	pass	default	-
tests/category-versions/b0-formed-positives.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/BilWform.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/BilWform.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/031-bil-wform/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/031-bil-wform/acceptance-v0.cas` prints `pass tests/fixed/031-bil-wform/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T040: Seal the statements that close bilinear forms with fixed values
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T248, T039, lean-categories 017 T40019, lean-categories 017 T40009, lean-categories 017 T40010, lean-categories 017 T49002, lean-categories 017 T40012, lean-categories 017 T40013, lean-categories 017 T40015, lean-categories 017 T40017, lean-categories 017 T40003, lean-categories 017 T40004, T40019
Paths: tests/fixed/032-bilin-module/**, tests/checked/BilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 032.form, 032.hom, 032.forget, 032.fixed-value, 032.restriction, 032.symmetric, 032.radicals, 032.orthogonal-sum, 032.orthogonal-complement, 032.perfect-splitting, 032.quotient-descent, 032.coequalizer, 032.adjoint-endomorphism, 031.left-adjoint-map, 031.right-adjoint-map
Category: 032-bilin-module
Proves: a form descends to a quotient exactly by elements of both radicals

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/fixed-formed-quotients-v0.cas`
- `tests/acceptance/extensions/rx08-ordinary-kernel.cas`
- `tests/spike/negative/one-sided-formed-quotient.cas`, refused as invalid

1. On ℚ³ the form ((a,b,c),(d,e,f)) ↦ ae has the left radical {(0, s, t)} and the right radical {(s, 0, t)}, both of dimension 2 and different.
2. The quotient by the line of (0,0,1), which lies in both radicals, has dimension 2 and the values v(ā, c̄) = 1, v(c̄, ā) = 0 for the classes of e₁, e₂. The value module and the map on it are unchanged. The maps (a,b,c) ↦ (a,b) and ↦ (−a,−b) to ℚ² with the form ad descend to two different isomorphisms.
3. The rejection: for the form ((a,b),(c,d)) ↦ ad on ℚ² the vector e₁ lies in the right radical only; its line gives no quotient with the same value module.
4. New: on ℚ² with the form ac − bd the line of (1,1) is its own orthogonal complement, whereas the line of (1,0) has the complement spanned by (0,1), and the plane is their orthogonal sum. For the form ac + 2bd the adjoint of (a,b) ↦ (b,0) is (a,b) ↦ (0, a/2).

File `tests/fixed/032-bilin-module/acceptance-v0.cas`:

```cas
let R := RegularModule(ℚ)
let V := Vec(ℚ, 2)
let beta := ((a, b), (c, d)) ↦ a*c - b*d in BilinearMaps(ℚ, V, V, R)
let B := BilinearForm(ℚ, V, R, beta)
let D := span({((1, 1) in V)})
let E := span({((1, 0) in V)})
test bilin_module_v0.complements "(x,y)·(1,1) = x - y and (x,y)·(1,0) = x":
  assert OrthogonalComplement(B, D) = D
  assert OrthogonalComplement(B, E) = span({((0, 1) in V)})
  assert E + OrthogonalComplement(B, E) = WholeSubmodule(V)
let gamma := ((a, b), (c, d)) ↦ a*c + 2*b*d in BilinearMaps(ℚ, V, V, R)
let n := (a, b) ↦ (b, 0) in Hom(V, V)
let m := (a, b) ↦ (0, (1/2)*a) in Hom(V, V)
let left((v, w)) := gamma(n(v), w) in (V in Sets) × (V in Sets) → (ℚ in Sets)
let right((v, w)) := gamma(v, m(w)) in (V in Sets) × (V in Sets) → (ℚ in Sets)
test bilin_module_v0.adjoint "Both sides are b·c for v = (a,b), w = (c,d)":
  assert left = right
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/032-bilin-module/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/BilinModule.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/BilinModule.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/032-bilin-module/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/032-bilin-module/acceptance-v0.cas` prints `pass tests/fixed/032-bilin-module/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T041: Seal the statements that close arrows of forms
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T248, T040, lean-categories 017 T40023, lean-categories 017 T40020, lean-categories 017 T40021, lean-categories 017 T40022, lean-categories 017 T40011, lean-categories 017 T40015, T40019
Paths: tests/fixed/033-arrows-bilin-module/**, tests/checked/ArrowsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 033.arrow, 033.source, 033.target, 033.to-module-arrows, 033.kernel-lift, 033.image-factorization, 033.carrier-comparison, 032.kernel-restriction, 032.quotient-descent
Category: 033-arrows-bilin-module
Proves: kernel, image and coimage of a map of forms over a field

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx08-ordinary-kernel.cas`
- `tests/category-versions/fixed-formed-quotients-v0.cas`

1. For the projection p(a, b) = a on ℚ² with the form diag(2,3): the restricted form on ker p, the inclusion, and the coordinate t ↦ (0, t) with b(t, t′) = 3tt′. The restriction uses the linear map p only.
2. For an isometric map f : B → C the kernel lies in both radicals of B, so the form on it is 0; B/ker f with the descended form is isomorphic to the image with the restricted form.
3. The two factors u, w of the quotient in T040 satisfy u ∘ q = f and w ∘ q = −f, with f(a,b,c) = (a,b), and determine these maps.
4. New: f(a,b,c) = (a,b) from ℚ³ with the form ad + be to ℚ² with the form ac + bd. The kernel is the radical, of dimension 1, the image has dimension 2, and the comparison of the coimage with the image is an isomorphism. The restriction of the form of ℚ² to the line of (1,1) is 2st.

File `tests/fixed/033-arrows-bilin-module/acceptance-v0.cas`:

```cas
let R := RegularModule(ℚ)
let M := Vec(ℚ, 3)
let N := Vec(ℚ, 2)
let B := BilinearForm(ℚ, M, R, (((a, b, c), (d, e, f)) ↦ a*d + b*e in BilinearMaps(ℚ, M, M, R)))
let T := BilinearForm(ℚ, N, R, (((a, b), (c, d)) ↦ a*c + b*d in BilinearMaps(ℚ, N, N, R)))
let S := BilinearForm(ℚ, R, R, ((s, t) ↦ 0 in BilinearMaps(ℚ, R, R, R)))
let D := BilinearForm(ℚ, R, R, ((s, t) ↦ 2*s*t in BilinearMaps(ℚ, R, R, R)))
let f := (a, b, c) ↦ (a, b) in Hom(B, T)
let i := t ↦ (0, 0, t) in Hom(S, B)
let o := t ↦ (0, 0, 0) in Hom(S, B)
let Q := Coequalizer(i, o)
let u := Q.factor(f)
let g := t ↦ (t, t) in Hom(D, T)
test arrows_bilin_module_v0.factorization "The quotient by the radical is the image":
  assert LeftRadical(B).obj().rank() = 1
  assert f ∘ i = f ∘ o
  assert u ∘ Q.leg(1) = f
  assert u.is_isomorphism()
test arrows_bilin_module_v0.line "1·1 + 1·1 = 2":
  assert g(1) = (1, 1) in N
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/033-arrows-bilin-module/acceptance-v0.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ArrowsBilinModule.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ArrowsBilinModule.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/033-arrows-bilin-module/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/033-arrows-bilin-module/acceptance-v0.cas` prints `pass tests/fixed/033-arrows-bilin-module/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T042: Seal the statements that close integral lattices
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T248, T041, lean-categories 017 T40100, lean-categories 017 T40062, lean-categories 017 T40063, lean-categories 017 T40064, lean-categories 017 T40066, lean-categories 017 T40071, lean-categories 017 T40067, T40108
Paths: tests/fixed/034-integral-lattice/**, tests/checked/IntegralLattice.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 034.lattice, 034.forget-form, 034.rank, 034.underlying-cardinality, 034.norm, 034.even, 034.determinant, 034.unimodular, 034.root-lattice, 034.even-unimodular, 034.scaling, 034.orthogonal-sum
Category: 034-integral-lattice
Proves: rank, determinant and parity of the root lattices

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/lattices.cas`: `lattices.rank.a1`, `lattices.rank.a2`, `lattices.rank.a3`, `lattices.card.a2`, `lattices.card.a0`

`A(n)` is the root lattice with the negative of the Cartan matrix, so roots have the norm −2.

1. A(1), A(2), A(3) have the ranks 1, 2, 3. A(2) has ℵ₀ elements. A(0) is the zero lattice with 1 element.
2. The determinant of the Cartan matrix of type A_n is n + 1. The lattice is even.
3. E₈ has rank 8. Its Cartan matrix has determinant 1 and even diagonal, so the lattice is even and unimodular; it is definite. An even unimodular definite lattice has a rank divisible by 8.
4. New: A(4) has rank 4 and the determinant of its Cartan matrix is 5. A lattice of rank 1 with form nxy has determinant n; it is even exactly for n even. The orthogonal sum adds ranks and multiplies determinants: the block sum of the Cartan matrices of A₁ and A₂ has determinant 2 · 3 = 6, and the lattice A(1) ⊥ A(2), of rank 3 with the opposite form, has determinant −6.

File `tests/fixed/034-integral-lattice/acceptance-v0.cas`:

```cas
let A4 := [2,-1,0,0; -1,2,-1,0; 0,-1,2,-1; 0,0,-1,2] in RectangularMatrices(4, 4, ℤ)
let E := [2,0,-1,0,0,0,0,0; 0,2,0,-1,0,0,0,0; -1,0,2,-1,0,0,0,0; 0,-1,-1,2,-1,0,0,0; 0,0,0,-1,2,-1,0,0; 0,0,0,0,-1,2,-1,0; 0,0,0,0,0,-1,2,-1; 0,0,0,0,0,0,-1,2] in RectangularMatrices(8, 8, ℤ)
let S := [2,0,0; 0,2,-1; 0,-1,2] in RectangularMatrices(3, 3, ℤ)
test integral_lattice_v0.ranks "Four simple roots":
  assert A(4).rank() = 4
  assert |A(4)| = ℵ₀
test integral_lattice_v0.determinants "n + 1 for A_n, 1 for E_8, 2·3 for A_1 + A_2":
  assert A4.det() = 5
  assert E.det() = 1
  assert S.det() = 6
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/034-integral-lattice/acceptance-v0.cas	pass	default	-
tests/acceptance/lattices.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/IntegralLattice.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/IntegralLattice.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/034-integral-lattice/.*acceptance-v0' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/034-integral-lattice/acceptance-v0.cas` prints `pass tests/fixed/034-integral-lattice/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T066: Seal the statements that close subobjects of modules with a form
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T248, T041, lean-categories 017 T40050, lean-categories 017 T40048, lean-categories 017 T40049, lean-categories 017 T40021, T40051
Paths: tests/fixed/050-subobjects-bilin-module/**, tests/checked/SubobjectsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 050.subobject, 050.domain, 050.inclusion, 050.domain-comparison, 050.to-module-subobjects, 050.meet-join, 050.orthogonal-lift, 050.isotropic, 033.lift-mono
Category: 050-subobjects-bilin-module
Proves: every submodule has exactly one form that makes its inclusion isometric

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx08-ordinary-kernel.cas`
- `tests/acceptance/extensions/rx-lift-prescribed-stages.cas`: `reconstructed_extensions_20261024.complete.lift.first_inverse_on_carrier`, `reconstructed_extensions_20261024.complete.lift.first_inverse_on_scalar`, `reconstructed_extensions_20261024.complete.lift.first_defining_map`, `reconstructed_extensions_20261024.complete.lift.first_backward_action`, `reconstructed_extensions_20261024.complete.lift.first_nonidentity_coordinate`, `reconstructed_extensions_20261024.complete.lift.first_full_pairing`

1. For i₀ : ℚ → ℚ², t ↦ (2t, −2t), and the form 2(a+b)(c+d): the lift is a module with a form X₁, an inclusion i₁ and an isomorphism α : X₁ → ℚ of modules with inverse β, such that i₁ = i₀ ∘ α and i₁ ∘ β = i₀. The vector (4, −4) has the coordinate α = 2. The form of X₁ is 0, because a + b = 0 on the image.
2. The subobject is the image of i₀; the scale 2 belongs to the coordinate, not to the subobject. The map t ↦ (t, −t) has the same image over ℚ.
3. For the form diag(2,3) the kernel line of T041 has the restricted form 3st.
4. New: in ℚ² with the form ad + bc the lines of (1,0) and (0,1) are isotropic, and their sum is not. The restricted form on the line of (1,1) is 2st. The new refusal: with the zero form on ℚ the map t ↦ (t, t) is not isometric.

File `tests/fixed/050-subobjects-bilin-module/acceptance-v0.cas`:

```cas
let R := RegularModule(ℚ)
let V := Vec(ℚ, 2)
let H := BilinearForm(ℚ, V, R, (((a, b), (c, d)) ↦ a*d + b*c in BilinearMaps(ℚ, V, V, R)))
let S := BilinearForm(ℚ, R, R, ((s, t) ↦ 0 in BilinearMaps(ℚ, R, R, R)))
let T := BilinearForm(ℚ, R, R, ((s, t) ↦ 2*s*t in BilinearMaps(ℚ, R, R, R)))
let i := t ↦ (t, 0) in Hom(S, H)
let j := t ↦ (0, t) in Hom(S, H)
let g := t ↦ (t, t) in Hom(T, H)
let v := formed_pairing(ℚ, FixedValue(H))
test subobjects_bilin_module_v0.lines "1·0 + 0·1 = 0 and 1·1 + 1·1 = 2":
  assert v(i(1), i(1)) = 0
  assert v(j(1), j(1)) = 0
  assert v(i(1), j(1)) = 1
  assert v(g(1), g(1)) = 2
```

File `tests/fixed/050-subobjects-bilin-module/refused/acceptance-v0-isometric.cas`, refused as invalid: the form at ((1,1),(1,1)) is 2, not 0.

```cas
let R := RegularModule(ℚ)
let V := Vec(ℚ, 2)
let H := BilinearForm(ℚ, V, R, (((a, b), (c, d)) ↦ a*d + b*c in BilinearMaps(ℚ, V, V, R)))
let S := BilinearForm(ℚ, R, R, ((s, t) ↦ 0 in BilinearMaps(ℚ, R, R, R)))
let g := t ↦ (t, t) in Hom(S, H)
```

Work:

1. Write the new files. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/050-subobjects-bilin-module/acceptance-v0.cas	pass	default	-
tests/fixed/050-subobjects-bilin-module/refused/acceptance-v0-isometric.cas	refused:invalid	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SubobjectsBilinModule.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SubobjectsBilinModule.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/050-subobjects-bilin-module/.*acceptance-v0' tests/expected.tsv` prints `2`.
- After the integration task of the milestone, `just run tests/fixed/050-subobjects-bilin-module/acceptance-v0.cas` prints `pass tests/fixed/050-subobjects-bilin-module/acceptance-v0.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T074: Seal the statements that close cokernels of maps of forms
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T248, T042, 002 T089, lean-categories 017 T40008, lean-categories 017 T40007, lean-categories 017 T40001, lean-categories 017 T40005, lean-categories 017 T40003, lean-categories 017 T40066, lean-categories 017 T40065, lean-categories 017 T40071, T48013
Paths: tests/fixed/031-bil-wform/**, tests/checked/BilWform.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-003, FR-004, FR-005, FR-006, FR-007, FR-009, SC-001
Catalogue items: 031.cokernel, 031.colimit, 031.hom, 031.change-value, 031.pairing, 034.discriminant-form-arrows, 034.metric-dual, 034.discriminant-bilinear-form, 034.root-a-dual
Category: 031-bil-wform
Scope: v4.206
Proves: the cokernel divides the values by all pairings with the relations

### Write
The statements already exist in the files below, except those marked as new.

- `tests/category-versions/formed-cokernel-v1.cas`
- `tests/acceptance/lattices.cas`: `lattices.discriminant.a1`, `lattices.discriminant.a2`, `lattices.discriminant.a3`
- `tests/acceptance/extensions/rx-lift-prescribed-stages.cas`

For a map of forms (f, α) : (M, W, b) → (M′, W′, b′) the cokernel has the carrier M′/f(M) and the value module W′/(α(W) + b′(f(M), M′) + b′(M′, f(M))).

1. The inclusion of A(2) into its dual has a cokernel with 3 elements. With v = (−2/3, −1/3) in simple roots its class a has order 3, the values lie in ℚ/ℤ, and b(a, a) = −2/3 ≠ 2/3 modulo ℤ. The sign −1 of the dual induces a map of the cokernel with a ↦ −a ≠ a, of order 2; the quotient map induces the identity.
2. The cokernels for A(1), A(2), A(3) have the orders 2, 3, 4.
3. For the form ad + bc on ℤ² and the map s ↦ (s, 0) from ℤ with the zero form the values become 0, because b((1,0),(0,1)) = 1 is a relation, although the map on the value modules is 0. The class of (1,0) is 0, the class of (0,1) is not.
4. New: with s ↦ (2s, 0) instead, the value module is ℤ/2, the class of (1,0) has order 2, and its pairing with the class of (0,1) is 1 ≠ 0.

File `tests/fixed/031-bil-wform/acceptance-v1.cas`:

```cas
let R := RegularModule(ℤ)
let M := Vec(ℤ, 2)
let S := FormedModule(ℤ, R, R, ((s, t) ↦ 0 in BilinearMaps(ℤ, R, R, R)))
let H := FormedModule(ℤ, M, R, (((a, b), (c, d)) ↦ a*d + b*c in BilinearMaps(ℤ, M, M, R)))
let z := s ↦ 0 in Hom(R, R)
let F := FormedMap(S, H, (s ↦ (2*s, 0) in Hom(R, M)), z)
let Z := FormedMap(S, H, (s ↦ (0, 0) in Hom(R, M)), z)
let D := Coequalizer(F, Z)
let p := D.leg(1)
let b := formed_pairing(ℤ, D.obj())
let x := CarrierMap(p)((1, 0))
let y := CarrierMap(p)((0, 1))
test bil_wform_v1.values "The relations are b((2,0),(c,d)) = 2d":
  assert |FormedValue(D.obj())| = 2
  assert x ≠ 0 in FormedCarrier(D.obj())
  assert 2*x = 0 in FormedCarrier(D.obj())
  assert b(x, y) ≠ 0 in FormedValue(D.obj())
  assert b(x, x) = 0 in FormedValue(D.obj())
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/031-bil-wform/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/BilWform.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/BilWform.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/031-bil-wform/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/031-bil-wform/acceptance-v1.cas` prints `pass tests/fixed/031-bil-wform/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T075: Seal the statements that close change of the value module
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T248, T040, T072, lean-categories 017 T40019, lean-categories 017 T40013, lean-categories 017 T40014, lean-categories 017 T40010, lean-categories 017 T40022, lean-categories 017 T40023, T48013
Paths: tests/fixed/032-bilin-module/**, tests/checked/BilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 032.change-value, 032.degenerate-plane, 032.pulled-back, 032.restriction, 033.lift-change-value, 033.lift-composition, 033.lift-transport
Category: 032-bilin-module
Scope: v4.206
Proves: a second form on the same module survives the restriction to a kernel

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx-lift-prescribed-stages.cas`
- `tests/acceptance/extensions/rx-lift-source-comparison.cas`

X is ℚ² with the form 2(a+b)(c+d), and X⁺ is ℚ² with values in ℚ × ℚ, the pair of this form and ac + bd. The first projection ℚ × ℚ → ℚ changes X⁺ into X.

1. The line i₀(t) = (2t, −2t), lifted through X to X₁ and then through X⁺ to X₂, has the form (0, 8st) in the coordinate t: the first component vanishes, the second has the value 8 at (1, 1).
2. The composite of the two lifts has the inclusion of the second step; its forward comparison is the first comparison after the second, its backward comparison the second after the first, in both cases with inverse compositions equal to the identity. The coordinate 3/2 gives (3, −3).
3. With g(a, b) = (3/2)a − b, the cone i₀ ∘ g from ℚ² with the zero form factors through X₁ by h₁, and the cone with the paired form through X₂ by h₂. In both cases the coordinate of the factor is g; (2, 1) goes to (4, −4) and (1, 3) to (−3, 3).
4. The source of the cone changed along the projection is isomorphic to the source of the first cone, by two mutually inverse maps. Through this isomorphism the first factor is compatible with the second step, and the factor of the second step alone equals the factor of the composite. The two sources have the same module and are different objects.
5. New: the paired form ((a+b)(c+d), ac + bd) at ((1,0),(0,1)) is (1, 0), at ((1,1),(1,1)) it is (4, 2), at ((2,−2),(2,−2)) it is (0, 8). Changing the values along the second projection instead gives the form ac + bd, whose restriction to the line is 8st.

File `tests/fixed/032-bilin-module/acceptance-v1.cas`:

```cas
let R := RegularModule(ℚ)
let V := Vec(ℚ, 2)
let beta := ((a, b), (c, d)) ↦ ((a + b)*(c + d), a*c + b*d) in BilinearMaps(ℚ, V, V, V)
let X := FormedModule(ℚ, V, V, beta)
let p := formed_pairing(ℚ, X)
let Y := FormedModule(ℚ, V, R, (((a, b), (c, d)) ↦ a*c + b*d in BilinearMaps(ℚ, V, V, R)))
let w := FormedMap(X, Y, id(V), ((s, t) ↦ t in Hom(V, R)))
test bilin_module_v1.paired "(1+0)(0+1) = 1, 2·2 = 4 with 1+1 = 2, 0·0 = 0 with 4+4 = 8":
  assert p((1, 0), (0, 1)) = (1, 0) in V
  assert p((1, 1), (1, 1)) = (4, 2) in V
  assert p((2, -2), (2, -2)) = (0, 8) in V
test bilin_module_v1.projection "The second projection keeps the dot product":
  assert ValueMap(w)(p((2, -2), (2, -2))) = 8 in R
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/032-bilin-module/acceptance-v1.cas	pass	default	-
tests/acceptance/extensions/rx-lift-source-comparison.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/BilinModule.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/BilinModule.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/032-bilin-module/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/032-bilin-module/acceptance-v1.cas` prints `pass tests/fixed/032-bilin-module/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T072: Seal the statements that close lifts of maps of forms
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T248, T041, T066, lean-categories 017 T40023, lean-categories 017 T40021, lean-categories 017 T40022, lean-categories 017 T40013, T48013
Paths: tests/fixed/033-arrows-bilin-module/**, tests/checked/ArrowsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 033.lift-mono, 033.lift-change-value, 033.lift-composition, 033.lift-transport, 033.change-functors, 033.to-module-arrows, 033.kernel-lift, 032.degenerate-plane
Category: 033-arrows-bilin-module
Scope: v4.206
Proves: maps into a restricted form are maps whose image lies in the submodule

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx-lift-prescribed-stages.cas`
- `tests/acceptance/extensions/rx-lift-source-comparison.cas`

1. For f(a, b) = (a+b, 0) from ℚ² with the form 2(a+b)(c+d) to ℚ² with the form 2ac + 5bd: the underlying map of f is f, and the forms agree on all pairs of vectors. The kernel of f is the image of i₀(t) = (2t, −2t).
2. A map of forms g : Z → X whose underlying map is i₀ ∘ u factors in one way as i₁ ∘ h through the lift X₁ of i₀, and α ∘ h = u on modules. For u = g₀, the row (3/2, −1): i₁(h₁(2, 1)) = (4, −4) and i₁(h₁(1, 3)) = (−3, 3).
3. Lifts compose. For the two stages of T075: i₂ ∘ h₂ is the given cone, α₂ ∘ h₂ = g₀ on modules, α₂ is α₁ after the second forward map, and β₂ is the second backward map after β₁. The factor through the composite is the composite of the factors, once the sources of the two cones are compared by their isomorphism.
4. A factor is determined by its composite with the inclusion, because the inclusion is injective.
5. New: the same f from the form (a+b)(c+d) to the form ac. With u the row (1/2, 3) the cone sends (2, 1) to (8, −8) and (1, 3) to (19, −19). The composite f ∘ i₀ is 0, and i₀ is injective of rank 1.

File `tests/fixed/033-arrows-bilin-module/acceptance-v1.cas`:

```cas
let R := RegularModule(ℚ)
let V := Vec(ℚ, 2)
let X := BilinearForm(ℚ, V, R, (((a, b), (c, d)) ↦ (a + b)*(c + d) in BilinearMaps(ℚ, V, V, R)))
let Y := BilinearForm(ℚ, V, R, (((a, b), (c, d)) ↦ a*c in BilinearMaps(ℚ, V, V, R)))
let S := BilinearForm(ℚ, R, R, ((s, t) ↦ 0 in BilinearMaps(ℚ, R, R, R)))
let Z := BilinearForm(ℚ, V, R, (((a, b), (c, d)) ↦ 0 in BilinearMaps(ℚ, V, V, R)))
let f := (a, b) ↦ (a + b, 0) in Hom(X, Y)
let i0 := t ↦ (2*t, -2*t) in Hom(S, X)
let u := (a, b) ↦ (1/2)*a + 3*b in Hom(Z, S)
test arrows_bilin_module_v1.cone "u(2,1) = 4 and u(1,3) = 19/2":
  assert (i0 ∘ u)((2, 1)) = (8, -8) in V
  assert (i0 ∘ u)((1, 3)) = (19, -19) in V
  assert (f ∘ i0)(1) = (0, 0) in V
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/033-arrows-bilin-module/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/ArrowsBilinModule.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ArrowsBilinModule.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/033-arrows-bilin-module/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/033-arrows-bilin-module/acceptance-v1.cas` prints `pass tests/fixed/033-arrows-bilin-module/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T084: Seal the statements that close dual lattices and discriminant groups
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T248, T042, T074, lean-categories 017 T40100, lean-categories 017 T40065, lean-categories 017 T40066, lean-categories 017 T40071, lean-categories 017 T40068, lean-categories 017 T40072, T48014
Paths: tests/fixed/034-integral-lattice/**, tests/checked/IntegralLattice.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 034.metric-dual, 034.dual-comparison, 034.discriminant-group, 034.discriminant-bilinear-form, 034.discriminant-quadratic-form, 034.discriminant-form-arrows, 034.root-lattice, 034.root-a-dual, 034.determinant, 034.unimodular, 034.hyperbolic-plane, 034.discriminant-representation
Category: 034-integral-lattice
Scope: v4.207
Proves: the dual lattice, its quotient and the form on the quotient

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/lattices.cas`
- `tests/category-versions/formed-cokernel-v1.cas`: `formed.cokernel.a2`, `formed.cokernel.descent`
- `tests/category-versions/b0-formed-positives.cas`

1. The cokernel of A(n) → A(n)^♯ is cyclic of order n + 1: 2, 3, 4 for n = 1, 2, 3.
2. For A(2) with form −Cartan the dual is generated by the fundamental weights; the class a of (−2/3, −1/3) has b(a, a) = −2/3 modulo ℤ, and −2/3 ≠ 2/3 there, so the sign of the form is visible in the quotient. The map −1 of the lattice acts on the quotient as −1, which is not the identity.
3. The hyperbolic plane ad + bc on ℤ² is unimodular; at ((2,−1),(3,4)) the form is 5. Three times this form has the value 15 there and a discriminant group with 9 elements. The zero lattice has one element.
4. New, for A(3): the class a of (3/4, 1/2, 1/4) has order 4, b(a, a) = −3/4 modulo ℤ and b(2a, 2a) = −3 = 0 modulo ℤ. The quadratic form with values in ℚ/2ℤ has the value −3 = 1 ≠ 0 modulo 2 on 2a, so 2a is not isotropic for it, and the lattice has no even overlattice of index 2. The order for A(4) is 5.

File `tests/fixed/034-integral-lattice/acceptance-v1.cas`:

```cas
let i := to_dual(3)
let X := i.source()
let Y := i.target()
let zc := (a, b, c) ↦ (0, 0, 0) in Hom(FormedCarrier(X), FormedCarrier(Y))
let zv := a ↦ 0 in Hom(FormedValue(X), FormedValue(Y))
let z := FormedMap(X, Y, zc, zv)
let C := Coequalizer(i, z)
let q := C.leg(1)
let a := CarrierMap(q)((3/4, 1/2, 1/4))
let t := ValueMap(q)
let b := formed_pairing(ℤ, C.obj())
test integral_lattice_v1.a3 "For the form −Cartan the first fundamental weight of A_3 has norm −3/4":
  assert |FormedCarrier(C.obj())| = 4
  assert 2*a ≠ 0 in FormedCarrier(C.obj())
  assert 4*a = 0 in FormedCarrier(C.obj())
  assert b(a, a) = t(-3/4)
  assert b(2*a, 2*a) = 0 in FormedValue(C.obj())
test integral_lattice_v1.a4 "The determinant of A_4 is 5":
  assert |cokernel(to_dual(4))| = 5
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/034-integral-lattice/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/IntegralLattice.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/IntegralLattice.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/034-integral-lattice/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/034-integral-lattice/acceptance-v1.cas` prints `pass tests/fixed/034-integral-lattice/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.

## T092: Seal the statements that close chains of subobjects with forms
Role: test
Agent: weaker
Budget: 1h
Prerequisites: T248, T066, T075, T084, lean-categories 017 T40050, lean-categories 017 T40048, lean-categories 017 T40049, lean-categories 017 T49009, lean-categories 017 T40069, T48014
Paths: tests/fixed/050-subobjects-bilin-module/**, tests/checked/SubobjectsBilinModule.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009, SC-001
Catalogue items: 050.subobject, 050.inclusion, 050.domain-comparison, 050.change-lifts, 050.to-module-subobjects, 050.inverse-image, 050.saturation, 050.meet-join, 034.primitive, 034.overlattice
Category: 050-subobjects-bilin-module
Scope: v4.207
Proves: successive restrictions of a form equal the restriction to the composite

### Write
The statements already exist in the files below, except those marked as new.

- `tests/acceptance/extensions/rx-lift-prescribed-stages.cas`
- `tests/acceptance/extensions/rx-lift-source-comparison.cas`

1. In the chain of T075 the second inclusion is defined on the subobject X₂ of X⁺, and its composite with the first coordinate is i₀. The underlying submodule is the line of (1, −1) in both steps, and the forms are 0 and (0, 8st).
2. The two factorizations of the paired cone, through the composite lift and through the second lift with the compared first factor, are equal.
3. Restriction is transitive: for N ⊆ N′ ⊆ M the form of M restricted to N equals the form of N′ restricted to N. Changing the value module commutes with restriction.
4. New: over ℚ the lines spanned by (2,−2) and (1,−1) are equal as subobjects. Over ℤ they are not: the first has index 2 in the second, which is its saturation. The restricted forms of ac + bd on the generators are 8st and 2st, and 8 = 2²·2 by the index.

File `tests/fixed/050-subobjects-bilin-module/acceptance-v1.cas`:

```cas
let V := FreeModule(ℚ in CommutativeRings, Fin(2))
let M := FreeModule(ℤ in CommutativeRings, Fin(2))
test subobjects_bilin_module_v1.lines "2 is invertible in ℚ and not in ℤ":
  assert span({((2, -2) in V)}) = span({((1, -1) in V)})
  assert span({((2, -2) in M)}) ≠ span({((1, -1) in M)})
  assert span({((2, -2) in M)}).saturation() = span({((1, -1) in M)})
let R := RegularModule(ℤ)
let D := BilinearForm(ℤ, M, R, (((a, b), (c, d)) ↦ a*c + b*d in BilinearMaps(ℤ, M, M, R)))
let S := BilinearForm(ℤ, R, R, ((s, t) ↦ 2*s*t in BilinearMaps(ℤ, R, R, R)))
let T := BilinearForm(ℤ, R, R, ((s, t) ↦ 8*s*t in BilinearMaps(ℤ, R, R, R)))
let g := t ↦ (t, -t) in Hom(S, D)
let h := t ↦ 2*t in Hom(T, S)
let k := t ↦ (2*t, -2*t) in Hom(T, D)
test subobjects_bilin_module_v1.transitive "2·(2s)(2t) = 8st":
  assert g ∘ h = k
```

Work:

1. Write the new file. The sentences above are binding; where [dsl.md](../../001-categorical-research-language/contracts/dsl.md) gives an operation another surface name, use that name.
2. Append these rows to `tests/expected.tsv`, except a row whose file already has one:

```text
tests/fixed/050-subobjects-bilin-module/acceptance-v1.cas	pass	default	-
```

3. For each value that a new test asserts, add one `example` to `tests/checked/SubobjectsBilinModule.lean` with the assertion quoted in a comment. Append the hashes of the new files to `tests/sealed.sha256` and raise the second number of `tests/SUITE` by one.
4. A statement above that neither passes nor is a declared gap after the integration task of the milestone has run is reported as an issue `contract-defect: <item id>: <one line>`, as [roles.md](../../001-categorical-research-language/architecture/roles.md) describes. The statement is not changed.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/SubobjectsBilinModule.lean` exits with status 0 and prints nothing.
- `grep -c '^tests/fixed/050-subobjects-bilin-module/.*acceptance-v1' tests/expected.tsv` prints `1`.
- After the integration task of the milestone, `just run tests/fixed/050-subobjects-bilin-module/acceptance-v1.cas` prints `pass tests/fixed/050-subobjects-bilin-module/acceptance-v1.cas`, or one `gap` line for each statement whose region has no claim yet; no line begins with `false`.
