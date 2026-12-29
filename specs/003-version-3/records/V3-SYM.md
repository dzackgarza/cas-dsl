# Milestone v3.112: Compute with infinite subsets given by formulas
Deliverable: A reader can enumerate progressions and powers and decide inclusions and Boolean operations on predicates over an infinite set.
Inspect: Run the enumeration and inclusion examples, compare the predicate proofs with the actual maps and check the distinction between a finite subset and its ambient Boolean algebra.
Acceptance: just run tests/fixed/046-enumerated-sets/progressions.cas tests/category-versions/object-discovery.cas && just accept

**Infinite sets given by formulas, and metric spaces**

statements about infinite subsets of ℕ and ℤ, their Boolean operations, progressions, and finite metric spaces with exact distances run in the language.

Run `just run tests/fixed/006-subobjects-sets/multiples.cas tests/fixed/083-metric-spaces/path-of-three-points.cas`; both files pass; change 12 to 24 in a copy of the first and see the outcome `false`.

Run `just test-milestone v3.112` for this check.

The original corpus asks questions whose answers are exact symbolic objects: roots, factorizations, primality, primitives, power series and infinite sets that are given by a predicate. The categories are delivered by the generated tasks of the earlier milestones; this scope runs the statements on them. No task changes `CasElaborator/`.

A file passes only when every statement in it passes. When a named file prints a line that begins with `gap`, the line names the item and the region that no leaf claims. The integration role then opens the task for the leaf role by section 4 of [roles.md](../../001-categorical-research-language/architecture/roles.md), and the closing task ends after the region is published. When a file prints `false`, the leaf that answered is wrong, never the file.

An answer of these tasks is a mathematical object and not a printed form. A factorization keeps its unit, its normalized irreducible factors and their multiplicities. The roots of a polynomial form a multiset. An approximation keeps the exact number, the requested bound and a proved bound for its error.

## T247: Seal the statements that recover symbolic answers
Role: test
Agent: weaker
Budget: 4h
Prerequisites: T30589, lean-categories 001 T633
Paths: tests/fixed/**, tests/checked/Symbolic.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-010, SC-003
Catalogue items: none, infrastructure
Proves: exact answers are independent of the program that finds them

### Write
Write the files of the table below `tests/fixed/`. Each belongs to one closing task of this scope, so that a task can be accepted before the long files of `tests/spike/`, which use several categories at once, pass as a whole.

**`tests/fixed/046-enumerated-sets/progressions.cas`**. The primitives of 4x³ + 2x over ℚ are x⁴ + x² + c, and one of them has the value 3 at 0. The progression 2, 5, …, 3002 has (3002 - 2)/3 + 1 = 1001 terms.

```cas
let Fs := {h ∈ ∫ (4x³ + 2x) dx | h(0) = 3} in 𝒫(ℚ[x])
let E := RankedSingleton(Fs)
test enumerated_sets.symbolic.singleton "The element at position 0 of a set with one element":
  assert E[0] = x^4 + x² + 3 in ℚ[x]
test enumerated_sets.symbolic.progression "Step 3 from 2 to 20":
  assert {2, 5, ..., 20} = {2, 5, 8, 11, 14, 17, 20} in 𝒫(ℤ)
  assert |{2, 5, ..., 3002}| = 1001
```

**`tests/fixed/042-core-subobjects-sets/translated-progression.cas`**. The map n ↦ n + 1 is a bijection of ℤ. It carries the even integers to the odd ones, and its inverse carries them back.

```cas
let T := {2n | n ∈ ℤ}
let U := {n + 1 | n ∈ T}
test core_subobjects.symbolic.translate "The image of the even integers":
  assert U = {2n + 1 | n ∈ ℤ}
  assert {n - 1 | n ∈ U} = T
```

**`tests/fixed/006-subobjects-sets/multiples.cas`**. A natural number is divisible by 4 and by 6 exactly when it is divisible by 12. Every natural number is even or odd.

```cas
let A := {4n | n ∈ ℕ}
let B := {6n | n ∈ ℕ}
test subobjects.symbolic.intersection "lcm(4, 6) = 12":
  assert A ∩ B = {12n | n ∈ ℕ}
test subobjects.symbolic.union "Parity":
  assert {2n | n ∈ ℕ} ∪ {2n + 1 | n ∈ ℕ} = ℕ
```

**`tests/fixed/043-subsets-point-predicates/membership.cas`**. 91 = 7 · 13 and 97 is prime. 4² = 16 ≤ 20 < 25 = 5².

```cas
let P := {n ∈ ℕ | n.is_prime()}
let S := {n ∈ ℤ | n² ≤ 20}
test point_predicates.symbolic.primes "91 = 7 * 13":
  assert 97 ∈ P
  assert 91 ∉ P
test point_predicates.symbolic.squares "The bound separates 4 and 5":
  assert -4 ∈ S
  assert 5 ∉ S
```

**`tests/fixed/044-subsets-subset-predicates/inclusions.cas`**. 6n = 2(3n), and 2 is not a multiple of 6. The even integers with square at most 20 are -4, -2, 0, 2 and 4.

```cas
let A := {6n | n ∈ ℤ}
let B := {2n | n ∈ ℤ}
let S := {n ∈ ℤ | n² ≤ 20}
test subset_predicates.symbolic.inclusion "Multiples of 6 are even":
  assert A ⊆ B
  assert (B ⊆ A) = false
test subset_predicates.symbolic.finite "A bounded set of integers is finite":
  assert S ∩ B = {-4, -2, 0, 2, 4}
```

**`tests/fixed/007-boolean-algebras/progressions.cas`**. The power set of ℕ is an infinite Boolean algebra. The complement of the even numbers is the set of odd numbers; the numbers prime to 6 are those that are neither even nor divisible by 3.

```cas
let N := WholeSubset(ℕ)
let A := {2n | n ∈ ℕ}
let B := {3n | n ∈ ℕ}
test boolean_algebras.symbolic.complement "Odd numbers":
  assert N \ A = {2n + 1 | n ∈ ℕ}
test boolean_algebras.symbolic.de_morgan "Complement of a union":
  assert N \ (A ∪ B) = (N \ A) ∩ (N \ B)
  assert 7 ∈ N \ (A ∪ B)
  assert 9 ∉ N \ (A ∪ B)
```

**`tests/fixed/083-metric-spaces/path-of-three-points.cas`**. The path metric on three points in a row. The open ball of radius 2 around an end point does not contain the other end point, whose distance is exactly 2.

```cas
let X := Fin(3) in Sets
let d := {(0,0) ↦ 0, (0,1) ↦ 1, (0,2) ↦ 2, (1,0) ↦ 1, (1,1) ↦ 0, (1,2) ↦ 1, (2,0) ↦ 2, (2,1) ↦ 1, (2,2) ↦ 0} : X × X → NonnegativeReals
let M := MetricSpace(X, d)
let r := {0 ↦ 2, 1 ↦ 1, 2 ↦ 0} : X → X
let c := {0 ↦ 0, 1 ↦ 1, 2 ↦ 0} : X → X
test metric_spaces.symbolic.balls "Open balls use a strict inequality":
  assert OpenBall(M, 0, 2) = {0, 1}
  assert OpenBall(M, 1, 1) = {1}
  assert OpenBall(M, 1, 2) = {0, 1, 2}
test metric_spaces.symbolic.maps "The reflection is an isometry; the folding map is nonexpansive and not an isometry":
  assert IsIsometry(M, M, r) = true
  assert IsNonexpansive(M, M, c) = true
  assert IsIsometricEmbedding(M, M, c) = false
```

**`tests/fixed/023-fields/radicals.cas`**. (√2 + √3)² = 5 + 2√6 and (√2 + √3)(√3 - √2) = 1. With a = √2 + √3 this gives (a² - 5)² = 24, so a is a root of x⁴ - 10x² + 1. If a were rational, √6 would be rational.

```cas
let a := √2 + √3 in ℝ
let e := approximate(a, 1/1000)
test fields.symbolic.square "The square of a sum of radicals":
  assert a · a = 5 + 2√6 in ℝ
test fields.symbolic.inverse "Rationalize the denominator":
  assert 1/a = √3 - √2 in ℝ
test fields.symbolic.root "A polynomial equation of degree four":
  assert a^4 - 10 · a^2 + 1 = 0 in ℝ
test fields.symbolic.irrational "The square root of 6 is not rational":
  assert a ∉ ℚ
test fields.symbolic.approximation "The returned rational number satisfies the requested bound":
  assert |e.value() - a| < 1/1000
  assert e.source() = a
```

**`tests/fixed/022-commutative-rings/one-polynomial-over-four-rings.cas`**. x⁴ - 5x² + 6 = (x² - 2)(x² - 3). Neither 2 nor 3 is a square in ℚ. Modulo 5 the polynomial is x⁴ + 1 = (x² + 2)(x² + 3), and neither 3 = -2 nor 2 = -3 is a square modulo 5, because the squares are 0, 1 and 4.

```cas
let p(x) := x^4 - 5x² + 6 in ℤ[x]
let pQ := map p to ℚ[x]
let pC := map p to ℂ[x]
let p5(x) := x^4 - 5x² + 6 in (ℤ/5)[x]
test commutative_rings.symbolic.rational "Two irreducible quadratic factors and no root":
  assert (pQ in ℚ[x] ∖ 0).factors() = {x² - 2, x² - 3}
  assert (pQ in ℚ[x] ∖ 0).roots().size() = 0
test commutative_rings.symbolic.complex "Four simple roots":
  assert (pC in ℂ[x] ∖ 0).roots() = {√2, -√2, √3, -√3}
test commutative_rings.symbolic.residues "The same integers define another polynomial modulo 5":
  assert p5 = (x² + 2) · (x² + 3) in (ℤ/5)[x]
  assert (p5 in (ℤ/5)[x] ∖ 0).roots().size() = 0
```

**`tests/fixed/020-rings/geometric-series.cas`**. (1 - t) ∑ tⁿ = 1, the coefficient of tⁿ in (∑ tⁿ)² is n + 1, and (1 - t)³ ∑ n² tⁿ = t + t². The integer 84 is 2² · 3 · 7.

```cas
let f := ∑_{n ∈ ℕ} t^n in ℤ[[t]]
let s := ∑_{n ∈ ℕ} n² · t^n in ℤ[[t]]
test rings.symbolic.inverse "The geometric series is the inverse of 1 - t":
  assert (1 - t) · f = 1 in ℤ[[t]]
test rings.symbolic.square "Six pairs of exponents have the sum 5":
  assert [t^5](f · f) = 6
test rings.symbolic.rational_function "The generating series of the squares":
  assert (1 - t)^3 · s = t + t² in ℤ[[t]]
test rings.symbolic.integer_factors "84 = 2² * 3 * 7":
  assert (84).prime_factors() = {2, 3, 7}
  assert (84).multiplicity(2) = 2
```

**`tests/fixed/049-module-points/primitives.cas`**. The primitives of 4x³ + 2x over ℚ form one coset of the constants. In characteristic 3 the derivative of x³ is 3x² = 0, so there the kernel of the derivative contains polynomials that are not constant.

```cas
let f := x ↦ 4x³ + 2x in ℚ[x]
let g := x ↦ x³ in (ℤ/3)[x]
test module_points.symbolic.coset "Two representatives of one coset":
  assert ∫ f dx = x^4 + x² + ℚ
  assert ∫ f dx = x^4 + x² + 5 + ℚ
test module_points.symbolic.characteristic_three "The derivative of a cube":
  assert (d/dx)(g) = 0 in (ℤ/3)[x]
```

**`tests/fixed/029-core-subobjects-modules-r/two-bases.cas`**. (1, 0, 1) + (0, 1, 1) = (1, 1, 2) and (1, 0, 1) - (0, 1, 1) = (1, -1, 0), and 2 is invertible in ℚ, so both pairs span one plane. Over ℤ the second pair spans a subgroup of index 2, because the change of basis has determinant -2.

```cas
let u₁ := (1, 0, 1) in ℚ³
let u₂ := (0, 1, 1) in ℚ³
let w₁ := (1, 1, 2) in ℚ³
let w₂ := (1, -1, 0) in ℚ³
test core_subobjects_modules.symbolic.same_plane "Two bases of one plane":
  assert span({u₁, u₂}) = span({w₁, w₂})
test core_subobjects_modules.symbolic.derivative "The kernel of the derivative in characteristic zero":
  assert PolynomialDerivativeLinearMap(ℚ).ker() = ConstantPolynomialSubmodule(ℚ)
```

**`tests/fixed/001-sets/families-of-series.cas`**. A family of power series is a map from its index set. The map n ↦ n² tⁿ and the map n ↦ (n² + n) tⁿ differ at n = 1. The function sin takes the values 1 and -1 on two sequences that tend to infinity.

```cas
let a(n) := n² · t^n in ℕ → ℤ[[t]]
let b(n) := (n² + n) · t^n in ℕ → ℤ[[t]]
test sets.symbolic.family "Two families that agree at 0 and not at 1":
  assert a(0) = b(0)
  assert a(1) ≠ b(1)
  assert a ≠ b
test sets.symbolic.no_limit "The sine function has no limit at infinity":
  assert (t ↦ sin(t) in ℝ → ℝ) ∉ ConvergentAtInfinity
```

**`tests/fixed/023-fields/wrong-sum-of-radicals.cas`**, outcome `false`: `assert √2 + √3 = √5 in ℝ`. The square of the left side is 5 + 2√6 and not 5.

**`tests/fixed/001-sets/refused/constant-geometric-series.cas`**, outcome `refused:invalid`: `let s := ∑_{n ∈ ℕ} (1/2)^n in ℚ[[t]]`. A family of power series can be added when for each degree only finitely many members have a nonzero coefficient. Here every member has a nonzero coefficient of degree 0. The sum 2 exists for the topology of ℝ, not for that of ℚ[[t]].

All other files have the outcome `pass`. No surface name is new: every name occurs in a sealed file of `tests/spike/` or `tests/category-versions/`. `tests/checked/Symbolic.lean` proves the closed equations between integers, rational numbers and polynomials with rational coefficients. The comments of the files give the reason for the other values.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake exe cas-elaborator parse tests/fixed/*/*.cas` prints a line that begins with `parsed` for every file.
- `lake env lean tests/checked/Symbolic.lean` exits with status 0 and prints nothing.

## T082: Qualify enumerations of singletons, progressions and powers
Role: integration
Agent: weaker
Budget: 2h
Prerequisites: T247
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: a singleton has one enumeration, and a power is enumerated from the chosen enumeration of its factor

### Write
Pin the published revisions and run the statements on enumerated sets: the enumeration of a set with one element, whose evidence is a proof and not a computed cardinality; bounded and unbounded progressions with their step; `RankedProduct` on powers of the carriers ℤ, ℤ/5 and of the empty power; and `RankedTransport` along the carrier comparison of a based module. The enumeration of a power uses the chosen enumeration of the factor and its inverse. A cardinality alone gives no enumeration, so the enumeration of a based module is that of its coordinates, transported along the comparison.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.enumerated_sets@1` is then delivered.

### Accept
- `just run tests/fixed/046-enumerated-sets/progressions.cas tests/category-versions/object-discovery.cas` prints two `pass` lines.
- `just run tests/spike/negative/unranked-integers-index.cas` prints a line that begins with `refused invalid`.
- `just accept` ends with `result: CONSISTENT`.

## T095: Qualify predicates on points of subsets given by a formula
Role: integration
Agent: weaker
Budget: 1.5h
Prerequisites: T247
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: membership in an infinite set is a computation on the predicate

### Write
Run the statements on membership of a point in a subset that a predicate defines: primality, a bound for the square, solutions of a polynomial equation, and membership in the image of an affine map of ℤ. The set of the points with a property is an object; it is not listed. The equality of the extent and the predicate for the integer images of `affine-integer-images-v4.cas` is part of this task, together with the action of the power object on them.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.subsets.point_predicates@1` is then delivered.

### Accept
- `just run tests/fixed/043-subsets-point-predicates/membership.cas tests/category-versions/affine-integer-images-v4.cas` prints two `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

## T096: Qualify inclusions of subsets given by formulas
Role: integration
Agent: weaker
Budget: 1.5h
Prerequisites: T095
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: an inclusion of infinite sets is decided from their predicates, not from samples

### Write
Run the statements on inclusion and equality of subsets of ℕ and ℤ that linear congruences and quadratic bounds define. A false inclusion is shown by a point; a true one follows from the predicates. Two descriptions of one subset are equal, because a subset is its extent.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.subsets.subset_predicates@1` is then delivered.

### Accept
- `just run tests/fixed/044-subsets-subset-predicates/inclusions.cas tests/category-versions/affine-integer-images-v4.cas` prints two `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

## T094: Qualify subobjects of infinite sets
Role: integration
Agent: weaker
Budget: 2h
Prerequisites: T096
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: images, intersections and unions of infinite subsets keep their inclusion maps

### Write
Run the statements on subobjects of ℕ and ℤ: intersections and unions of progressions, images and inverse images along affine maps, and the comparison of a subobject with the subset of its points. The inclusion map is part of a subobject. The extent of an image, its predicate and the element of the power object that it defines agree; `affine-integer-images-v4.cas` states this for six affine maps of ℤ.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.subobjects_sets@2` is then delivered.

### Accept
- `just run tests/fixed/006-subobjects-sets/multiples.cas tests/category-versions/affine-integer-images-v4.cas` prints two `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

## T081: Qualify isomorphisms of subobjects of infinite sets
Role: integration
Agent: weaker
Budget: 1.5h
Prerequisites: T094
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: two injective maps with one image are related by a unique isomorphism over the ambient set

### Write
Run the statements on isomorphisms between subobjects: the translation of the even integers onto the odd ones and back, and the comparison over the fixed ambient set ℤ in `affine-integer-images-v4.cas`, where two different injective maps have the same image and are related by one isomorphism that commutes with both inclusions.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.core_subobjects_sets@1` is then delivered.

### Accept
- `just run tests/fixed/042-core-subobjects-sets/translated-progression.cas tests/category-versions/affine-integer-images-v4.cas` prints two `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

## T076: Qualify Boolean algebras of subsets of infinite sets
Role: integration
Agent: weaker
Budget: 2h
Prerequisites: T081
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: a finite subset of an infinite set does not make its Boolean algebra finite

### Write
Run the statements on the Boolean algebras 𝒫(ℕ) and 𝒫(ℤ) for subsets that are finite or given by a predicate: union, intersection, difference, symmetric difference, complement and inclusion. An expression uses only predicates whose operations are closed under the Boolean operations. The Boolean algebra of the finite subsets of a named infinite set has no greatest element and is not used in place of 𝒫(ℕ). A scalar before a set denotes the image of the set under multiplication, and a progression with one leading term has the step 1.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.boolean_algebras@1` is then delivered.

### Accept
- `just run tests/fixed/007-boolean-algebras/progressions.cas tests/spike/finite-sets.cas tests/spike/functions.cas` prints three `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

# Milestone v3.300: Check distances and recognize nonexpansive maps
Deliverable: The same finite set with different metrics can have one topology. The examples distinguish a nonexpansive map from a merely continuous one.
Inspect: Run the three-point path in `tests/fixed/083-metric-spaces/path-of-three-points.cas` and compare the distances before and after the map. Recheck all symbolic controls.
Acceptance: just test-milestone v3.112

## T151: Qualify metric spaces with nonexpansive maps
Role: integration
Agent: weaker
Budget: 3h
Prerequisites: T247, T30544
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: a metric is data of the object, and its topology forgets part of it

### Write
Run the statements on finite metric spaces with exact real distances and nonexpansive maps:

- the four axioms of a metric: zero on the diagonal, positive off it, symmetry and the triangle inequality;
- the product with the maximum distance, its projections and the pairing map; the product of no factors is one point with distance zero;
- a subspace given by an injective map that is not the identity: the restricted distance d(j(x), j(y)), the inclusion, and the factor of a map with image in the subspace;
- equalizers and fibre products, whose carriers are those of sets and whose distance is restricted from the product;
- the induced topology as a functor: it keeps the maps, and two different metrics can induce the same topology;
- three different properties of a map: nonexpansive, isometric embedding, isometry.

The five files of refused statements contain a map that expands a distance, a table that violates the triangle inequality, a factor through a subspace that does not contain the image, a pair of maps that is not equalized, and a subspace given by a map that is not injective. They are refused before a leaf is called.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `MetricSpaces@0` is then delivered.

### Accept
- `just run tests/fixed/083-metric-spaces/path-of-three-points.cas tests/category-versions/finite-metric-maps-v0.cas tests/category-versions/finite-topology-v0.cas` prints three `pass` lines.
- `just run` on `tests/spike/negative/expansive-metric-map.cas`, `invalid-metric-triangle.cas`, `metric-factor-outside-subspace.cas`, `non-equalizing-metric-factor.cas` and `noninjective-metric-subspace.cas` prints five lines that begin with `refused invalid`.
- `just accept` ends with `result: CONSISTENT`.

## T362: Close the milestone on infinite sets and metric spaces
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T082, T076, T151
Paths: scripts/milestones/**, README.md
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-010, SC-003
Catalogue items: none, infrastructure
Proves: the milestone is one command

### Write
Write `scripts/milestones/v3.112.txt`. For each file it contains the command `$ just test-file FILE` followed by the lines `ok FILE [LEAVES]` that the command prints. The files are `tests/fixed/046-enumerated-sets/progressions.cas`, `tests/fixed/043-subsets-point-predicates/membership.cas`, `tests/fixed/044-subsets-subset-predicates/inclusions.cas`, `tests/fixed/006-subobjects-sets/multiples.cas`, `tests/fixed/042-core-subobjects-sets/translated-progression.cas`, `tests/fixed/007-boolean-algebras/progressions.cas`, `tests/fixed/083-metric-spaces/path-of-three-points.cas`, `tests/spike/finite-sets.cas`, `tests/spike/functions.cas`, `tests/category-versions/affine-integer-images-v4.cas`, `tests/category-versions/finite-metric-maps-v0.cas`, `tests/category-versions/finite-topology-v0.cas`. Add to `README.md`, in the list of what the language computes, the sentence "Subsets of ℕ and ℤ that are given by a formula are objects: `{4n | n ∈ ℕ} ∩ {6n | n ∈ ℕ} = {12n | n ∈ ℕ}` is an assertion."

### Accept
- `just test-milestone v3.112` ends with `milestone v3.112 holds`.

# Milestone v3.113: Compute roots over different rings and bound their approximations
Deliverable: A reader can compare roots and factorizations of one polynomial across rings, then request a certified approximation to an exact radical.
Inspect: Compare the exact answer with the reported bound and compare all four coefficient rings.
Acceptance: just run tests/fixed/023-fields/radicals.cas tests/fixed/022-commutative-rings/one-polynomial-over-four-rings.cas && just accept

**Exact roots, factorizations, primitives and power series**

statements that recover exact radicals, roots, factorizations, primitives, Taylor coefficients and infinite formal sums run in the language.

Run `just run tests/fixed/022-commutative-rings/one-polynomial-over-four-rings.cas tests/fixed/020-rings/geometric-series.cas`; both files pass; run `just run tests/fixed/001-sets/refused/constant-geometric-series.cas` and see `refused invalid`.

Run `just test-milestone v3.113` for this check.

The rule on gaps and on wrong answers of milestone v3.112 applies here as well.

## T083: Qualify exact radicals and their approximations
Role: integration
Agent: weaker
Budget: 2.5h
Prerequisites: T362, T30258
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: a real number stays exact, and an approximation is a separate object with a proved bound

### Write
Run the statements on ℝ and ℂ with exact algebraic numbers: the nonnegative square root of a nonnegative real number; products, inverses and absolute values of radicals; conjugation, real and imaginary part; the two square roots of a nonzero complex number as a multiset of two elements; the double root 0 of x²; `principal_complex_sqrt` as an explicitly named map; membership in ℚ and ℝ through the inclusions of the number systems; and `approximate(a, e)`, whose value has a distance less than e from a and which keeps a, e and a proved bound.

Five expressions are refused as `invalid` before a leaf is called: the square root of a negative number in ℝ, the square root of a negative number in ℂ taken as one number without a selection, a map from ℂ to approximations of ℝ, a tolerance that is not positive, and the limit of a function without a limit.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.fields@2` is then delivered.

### Accept
- `just run tests/fixed/023-fields/radicals.cas tests/spike/exact-algebraic.cas` prints two `pass` lines.
- `just run tests/fixed/023-fields/wrong-sum-of-radicals.cas` prints a line that begins with `false`.
- `just run` on `tests/spike/negative/negative-real-radical.cas`, `unselected-complex-radical.cas`, `complex-to-real-approximation.cas`, `nonpositive-tolerance.cas` and `nonconvergent-limit.cas` prints five lines that begin with `refused invalid`.
- `just accept` ends with `result: CONSISTENT`.

## T077: Qualify roots and factorizations of polynomials
Role: integration
Agent: weaker
Budget: 3h
Prerequisites: T083
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: the same polynomial has different roots and factors over different rings

### Write
Run the statements on polynomial rings in one variable over ℤ, ℚ, ℂ, ℤ/5 and ℤ/8: evaluation, substitution, degree, change of coefficients, factorization with unit and multiplicities, and the multiset of roots. The factorization is normalized: factors over a field are monic, irreducible factors over ℤ have a positive leading coefficient, and a constant factor that is not a unit is kept over ℤ. The product of the unit and the factors with their multiplicities is the polynomial. Over ℤ/8, which has zero divisors, the multiplicity of a root a is the largest k such that (x - a)ᵏ divides the polynomial; x² - 1 has the four simple roots 1, 3, 5 and 7 there.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.commutative_rings@2` is then delivered.

### Accept
- `just run tests/fixed/022-commutative-rings/one-polynomial-over-four-rings.cas tests/spike/polynomials.cas` prints two `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

# Milestone v3.301: Recognize a coset independently of its representative and basis
Deliverable: A reader can describe all primitives of a differential as a coset, and test equality of the submodules given by two bases.
Inspect: Compare two choices of primitive and two generating sets for the same submodule in the checked examples.
Acceptance: just run tests/fixed/049-module-points/primitives.cas tests/fixed/029-core-subobjects-modules-r/two-bases.cas && just accept

## T086: Qualify cosets of primitives
Role: integration
Agent: weaker
Budget: 2h
Prerequisites: T077
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: an indefinite integral is a coset, not one function

### Write
Run the statements on primitives of polynomials. The derivative is a ℚ-linear map from ℚ[x] to ℚ[x]; its kernel is the submodule of the constants, because ℚ has characteristic zero. The primitives of f form a coset of this kernel: two representatives that differ by a constant give the same coset, the coset is countably infinite, and exactly one element has a given value at 0. The derivative as a map into the differentials, d(f) = f′ dx, and the derivation f ↦ f′ are two maps that the isomorphism of the differentials with the free module on dx relates.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.module_points@1` is then delivered.

### Accept
- `just run tests/fixed/049-module-points/primitives.cas tests/acceptance/differentials.cas` prints two `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

## T080: Qualify equality of submodules with different generators
Role: integration
Agent: weaker
Budget: 1.5h
Prerequisites: T086
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: a submodule does not depend on the vectors that present it

### Write
Run the statements on equal submodules with different generators: the plane in ℚ³ with two bases, the kernel of the derivative with the submodule of constants, and the kernel of a matrix with a span. The equality is equality of subobjects of the fixed ambient module. An isomorphism between two submodules is a different statement and is given by a map.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.core_subobjects_modules_r@1` is then delivered.

### Accept
- `just run tests/fixed/029-core-subobjects-modules-r/two-bases.cas tests/spike/linear-algebra.cas` prints two `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

# Milestone v3.302: Distinguish formal coefficients from convergence of a series
Deliverable: The language computes coefficients of a formal power series and separately accepts a sum only with the required summability evidence.
Inspect: Run `tests/fixed/020-rings/geometric-series.cas` and `tests/fixed/001-sets/families-of-series.cas`. Compare a formal coefficient with the result of a justified limit and repeat the factorization controls.
Acceptance: just test-milestone v3.113

## T050: Qualify power series rings and the factorization of integers
Role: integration
Agent: weaker
Budget: 2.5h
Prerequisites: T080
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: an infinite formal sum is a ring element with computable coefficients

### Write
Run the statements on ℤ[[t]] and on the ring ℤ: the element that a summable family defines, its coefficients, sums and products, the inverse of 1 - t, the truncation modulo tᵏ as a ring homomorphism, and the factorization of integers with multiplicities. Equality after truncation is equality of the coefficients below the degree, not equality of the series. The family n ↦ (n + 1)tⁿ of `rx09-successor-series.cas` is added as a whole; its coefficient of degree d is d + 1 for every d.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.rings@3` is then delivered.

### Accept
- `just run tests/fixed/020-rings/geometric-series.cas tests/acceptance/series.cas tests/acceptance/extensions/rx09-successor-series.cas` prints three `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

## T051: Qualify families of functions, Taylor series and limits
Role: integration
Agent: weaker
Budget: 2.5h
Prerequisites: T050
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Proves: a sum is formed only for a family that is proved summable

### Write
Run the statements on maps between function sets: a family of power series as a map from its index set, the Taylor expansion of exp and sin at 0 with the coefficients 1/n! and those of the sine series, the truncations of these series, limits of functions at a point and at infinity, and the inclusion ℚ[[t]] ⊆ ℝ[[t]], which is strict because the constant series √2 is not in ℚ[[t]].

Two families are refused as `invalid`, because they are not summable: the constant family 1 in ℤ[[t]] and the family (1/2)ⁿ in ℚ[[t]]. The refusal comes from the missing hypothesis and occurs before a sum is requested; it is neither the value 0 nor a gap.

Append the rows of the named files to `tests/green.txt`, and the pairs of obligation and region that they use to `releases/v3.cells`. `cat.sets@6` is then delivered.

### Accept
- `just run tests/fixed/001-sets/families-of-series.cas tests/spike/calculus-series.cas` prints two `pass` lines.
- `just run tests/fixed/001-sets/refused/constant-geometric-series.cas tests/acceptance/extensions/rx09-constant-one-rejection.cas` prints two lines that begin with `refused invalid`.
- `just accept` ends with `result: CONSISTENT`.

## T363: Close the milestone on roots, factorizations and series
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T051
Paths: scripts/milestones/**, README.md
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-010, SC-003
Catalogue items: none, infrastructure
Proves: the milestone is one command

### Write
Write `scripts/milestones/v3.113.txt`. For each file it contains the command `$ just test-file FILE` followed by the lines `ok FILE [LEAVES]` that the command prints. The files are `tests/fixed/023-fields/radicals.cas`, `tests/fixed/022-commutative-rings/one-polynomial-over-four-rings.cas`, `tests/fixed/049-module-points/primitives.cas`, `tests/fixed/029-core-subobjects-modules-r/two-bases.cas`, `tests/fixed/020-rings/geometric-series.cas`, `tests/fixed/001-sets/families-of-series.cas`, `tests/spike/exact-algebraic.cas`, `tests/spike/polynomials.cas`, `tests/spike/linear-algebra.cas`, `tests/spike/calculus-series.cas`, `tests/fixed/001-sets/refused/constant-geometric-series.cas`, `tests/fixed/023-fields/wrong-sum-of-radicals.cas`. Add to `README.md`, in the list of what the language computes, the sentence "Roots, factorizations and power series are exact: `(1 - t)^3 · ∑_{n ∈ ℕ} n² · t^n = t + t²` is an assertion in ℤ[[t]]."

### Accept
- `just test-milestone v3.113` ends with `milestone v3.113 holds`.
