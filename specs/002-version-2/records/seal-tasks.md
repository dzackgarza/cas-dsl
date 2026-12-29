The sections below are sealing and closing tasks of version 2 that belong to a category with generated tasks. The line `Category:` names the category. A sealing task is run before the leaf task of its category; its file names the statements that the generated tasks of the category do not contain, because each of them uses several constructions together. The other sealing tasks of the earlier task list are absorbed, as the table at the end records.

The common rules are those of [tests.md](../../001-categorical-research-language/architecture/tests.md): the test task raises the second number in `tests/SUITE` by one, adds the hashes to `tests/sealed.sha256` and the rows to `tests/expected.tsv`, and never changes an existing file. The generated integration task of the category tags the suite and adds the passing rows to `tests/green.txt`.

## T234: Add the expected outcomes of the existing files of version 2
Role: test
Agent: weaker
Budget: 3h
Prerequisites: T361, lean-categories 015 T20013, T20014
Paths: tests/expected.tsv
Formal milestone: lean-categories 015 v2.32
Leaves milestone: lean-cas-dsl-leaves 094 v2.32
Requirements: FR-001, FR-010, SC-001
Catalogue items: none, infrastructure
Category: 001-sets
Proves: the statements that existed before version 1 decide the acceptance of version 2

### Write
The files below are sealed since version 1 and have no row in `tests/expected.tsv` yet, except where version 1 already uses them; an existing row stays as it is. Add one row `FILE<tab>OUTCOME<tab>default<tab>-` per file. The outcome is `pass` for a file below `tests/category-versions/` and for a file directly below `tests/spike/`. It is `refused:invalid` for every file below `tests/spike/negative/`: each of them contains a term or an arrow that does not exist for a mathematical reason, which `tests/spike/README.md` states. The kernel refuses it before a leaf is called.

The scope after each group names the milestone whose closing tasks make the rows pass. Until then the audit prints a gap for a line that needs a region without a claim. In the table, `cv/` stands for `tests/category-versions/`, `sp/` for `tests/spike/` and `neg/` for `tests/spike/negative/`; the rows contain the full paths.

| Scope | Files with outcome `pass` | Files with outcome `refused:invalid` |
| --- | --- | --- |
| v2.32 | cv/sets-v0.cas, cv/sets-v1.cas, cv/sets-maps-v0.cas, cv/finite-diagrams-v1.cas | neg/noncomposable.cas, neg/outside-domain.cas |
| v2.38 | cv/finite-boolean-algebra-v0.cas, cv/finite-subobject-actions-v0.cas, cv/sets-defining-maps-v1.cas | neg/noncommuting-subobject-square.cas, neg/mixed-ambient-union.cas, neg/noninjective-fixed-subset-action.cas, neg/core-inverse-endpoints.cas, neg/core-noninverse-maps.cas, neg/nonprogression-ellipsis.cas |
| v2.41 | cv/finite-endofunctors-v0.cas, cv/finite-functor-actions-v1.cas, cv/finite-slice-base-change-v0.cas, cv/finite-structured-maps-v0.cas | neg/non-coequalizing-pointed-factor.cas, neg/nonpointed-identity.cas, neg/non-coequalizing-slice-factor.cas, neg/non-equalizing-coslice-factor.cas, neg/noncommuting-coslice-triangle.cas, neg/noncommuting-slice-triangle.cas, neg/noncomposable-singleton-cells.cas, neg/noninjective-zero-subset-action.cas |
| v2.45 | cv/countable-actions-v0.cas, cv/finite-encoded-positions-v0.cas, cv/list-functor-actions-v1.cas, cv/mixed-products-v2.cas | neg/noninjective-encoding.cas, neg/unrealized-encoded-position.cas, neg/unranked-integers-index.cas, neg/unselected-enumeration.cas, neg/uncountable-refinement.cas, neg/zero-source-base-power-map.cas |
| v2.48 | cv/finite-quotient-actions-v0.cas | neg/noncommuting-subquotient-span.cas, neg/nonconstant-quotient-descent.cas, neg/nonimage-mono-factor.cas |
| v2.56 | cv/finite-linear-orders-v0.cas, cv/finite-partial-orders-v0.cas, cv/ordered-cardinals-ordinals-v0.cas | neg/invalid-partial-order-table.cas, neg/non-coequalizing-order-factor.cas, neg/non-equalizing-order-factor.cas, neg/non-total-linear-order.cas, neg/nonmonotone-enumerated-map.cas, neg/nonmonotone-order-map.cas, neg/order-factor-outside-image.cas, neg/order-isomorphism-not-reflecting.cas |
| v2.63 | cv/algebra-v0.cas | neg/nonassociative-semigroup.cas |
| v2.70 | cv/finite-group-limits-v0.cas, cv/free-algebraic-constructions-v0.cas, cv/mixed-abelian-coequalizer-v0.cas, cv/mixed-abelian-equalizer-v0.cas, cv/finite-cosets-v0.cas, cv/group-actions-v0.cas, cv/finite-action-diagrams-v0.cas, cv/finite-action-restriction-v0.cas, cv/pointed-stabilizers-v0.cas, sp/enumeration.cas | neg/non-equalizing-abelian-factor.cas, neg/non-equalizing-group-factor.cas, neg/noncoequalizing-abelian-factor.cas, neg/noncoequalizing-group-factor.cas, neg/noncompatible-group-pullback-factor.cas, neg/noninvariant-coset-factor.cas, neg/nonnormal-group-quotient.cas, neg/empty-action-torsor.cas, neg/nonfree-transitive-action.cas, neg/non-coequalizing-action-factor.cas, neg/non-equivariant-restricted-map.cas, neg/missing-stabilizer-functor.cas, neg/nonstabilizer-point.cas |
| v2.76 | cv/localization-maps-v0.cas, sp/arithmetic.cas, sp/ceiling-recovery.cas | neg/nonunit-localization-factor.cas |
| v2.77 | cv/ideal-generators-v0.cas | none |
| v2.85 | cv/ideal-cover-v0.cas, cv/scalar-change-v0.cas, cv/module-universal-v1.cas, sp/linear-algebra.cas, sp/modules.cas | neg/non-descending-cyclic-map.cas, neg/non-generating-cyclic-point.cas, neg/integer-module-dimension.cas, neg/singular-inverse.cas, neg/vector-product.cas |
| v2.92 | cv/fitting-ideal-transport-v1.cas, cv/invariant-factors-v1.cas, cv/object-discovery.cas | none |
| v2.105 | cv/internal-hom-v1.cas | neg/wrong-internal-hom-endpoint.cas |

`cv/algebra-v0.cas` ends with a context that contains the question `P.is_commutative()` for an operation table with a variable entry. Its value is `unknown` before the assumption `hP` and true after it; an expression that stands alone and has the value `unknown` does not make the file fail.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `awk -F'\t' '{print $1}' tests/expected.tsv | xargs ls > /dev/null` exits with status 0.
- `awk -F'\t' '$1 ~ /^tests\/spike\/negative/ && $2 != "refused:invalid"' tests/expected.tsv | wc -l` prints `0`.

## T360: Seal the square of a finite injective map
Role: test
Agent: weaker
Budget: 1.5h
Prerequisites: T234, lean-categories 015 T20016, lean-categories 015 T20014, lean-categories 015 T20015, T28001
Paths: tests/fixed/041-arrows-sets/**, tests/checked/ArrowsSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 015 v2.200
Leaves milestone: lean-cas-dsl-leaves 094 v2.200
Requirements: FR-001, FR-004, SC-001
Catalogue items: 041.arrow, 041.square, 041.arrow-map, 041.domain, 041.codomain
Category: 041-arrows-sets
Proves: an arrow of the arrow category keeps both of its components

### Write
`tests/fixed/041-arrows-sets/selected-mono-square.cas`. The map m : Fin(1) → Fin(4) with m(0) = 1 is injective. The pair (m, id) is a morphism from m to the identity of Fin(4), because id ∘ m = id ∘ m; the pair (id, id) is the identity of m.

```cas
let A := Fin(1) in Sets
let X := Fin(4) in Sets
let m := {0 ↦ 1} : A → X
let S := m in Subobjects(Sets)
let I := id(X) in Subobjects(Sets)
let e := ArrowMap(m, m, id(A), id(X)) in Hom(S, S)
let s := ArrowMap(m, id(X), m, id(X)) in Hom(S, I)
test arrows_sets.selected_mono_square "The square from m to the identity of its codomain keeps both components":
  assert e = id(S)
  assert s.left() = m
  assert s.right() = id(X)
  assert s ∘ e = s
  assert s.left()(0) = 1 in X
```

`tests/fixed/041-arrows-sets/refused/noncommuting-bottom.cas` has the first five lines above and then

```cas
let zero := {0 ↦ 0, 1 ↦ 0, 2 ↦ 0, 3 ↦ 0} : X → X
let bad := ArrowMap(m, id(X), m, zero) in Hom(S, I)
```

The square requires id(m(0)) = zero(m(0)), which is 1 = 0 in Fin(4). Outcome `refused:invalid`.

`tests/checked/ArrowsSets.lean` proves the five equations for functions between `Fin n` by `decide`, one `example` per assertion with the assertion in its comment. It imports lean-categories only.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/ArrowsSets.lean` exits with status 0 and prints nothing.

## T174: Qualify the arrow category of finite injective maps
Role: integration
Agent: weaker
Budget: 2h
Prerequisites: T360, T28001, T20019
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt
Formal milestone: lean-categories 015 v2.200
Leaves milestone: lean-cas-dsl-leaves 094 v2.200
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Category: 041-arrows-sets
Proves: a square is a value with two component maps and a proved equation

### Write
Pin the revisions that the generated tasks of `041-arrows-sets` publish. The interface of the arrow category is generated: the objects are maps, a morphism is a pair of maps with an equation between two composites, and composition and equality are those of the components. No leaf registers an operation for it. A leaf computes only composites and equalities of maps of sets.

Run, through the public session:

- `tests/fixed/041-arrows-sets/selected-mono-square.cas`: the square from m to the identity of Fin(4) keeps the component m on the domains and the identity on the codomains;
- `tests/fixed/041-arrows-sets/refused/noncommuting-bottom.cas`: the square with the constant map 0 as bottom component does not commute and is refused before a leaf is called.

Append the two rows to `tests/green.txt`. The kernel does not change. A statement that is refused although the manifest claims its region is a defect of the leaf or of the contract; report it as described in [roles.md](../../001-categorical-research-language/architecture/roles.md).

### Accept
- `just run tests/fixed/041-arrows-sets/selected-mono-square.cas` prints `pass tests/fixed/041-arrows-sets/selected-mono-square.cas`.
- `just run tests/fixed/041-arrows-sets/refused/noncommuting-bottom.cas` prints a line that begins with `refused invalid tests/fixed/041-arrows-sets/refused/noncommuting-bottom.cas:`.
- `lake exe cas-elaborator route tests/fixed/041-arrows-sets/selected-mono-square.cas | grep -c 'primitive op.arrows'` prints `0`.
- `just accept` ends with `result: CONSISTENT`.

## T266: Seal finite limits and colimits of sets with their maps
Role: test
Agent: weaker
Budget: 2.5h
Prerequisites: T234, lean-categories 015 T20013, lean-categories 015 T20003, lean-categories 015 T29005, T20014
Paths: tests/fixed/001-sets/**, tests/checked/Sets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 015 v2.32
Leaves milestone: lean-cas-dsl-leaves 094 v2.32
Requirements: FR-001, FR-004, SC-001
Catalogue items: 001.pullback, 001.equalizer, 001.pushout, 001.coequalizer, 001.image, 001.factor-through-mono
Category: 001-sets
Proves: a universal construction returns its maps, and a wrong factor is refused

### Write
The legs of a finite diagram are numbered as in `contracts/dsl.md`: for a fibre product and a pushout of two maps the legs 0 and 2 belong to the two outer objects and the leg 1 to the middle object; for an equalizer the leg 0 is the inclusion; for a coequalizer the leg 1 is the projection.

**`tests/fixed/001-sets/finite-limits.cas`**. The pairs (x, y) with f(x) = g(y) are those with f(x) = 1, so x ∈ {1, 2} and y ∈ {0, 1}: four pairs. The maps g and t agree nowhere.

```cas
let X := Fin(3) in Sets
let Y := Fin(2) in Sets
let B := Fin(2) in Sets
let O := Fin(1) in Sets
let f := {0 ↦ 0, 1 ↦ 1, 2 ↦ 1} : X → B
let g := {0 ↦ 1, 1 ↦ 1} : Y → B
let t := {0 ↦ 0, 1 ↦ 0} : Y → B
let P := Pullback(f, g)
let E := Equalizer(g, t)
let a := {0 ↦ 1} : O → X
let b := {0 ↦ 0} : O → Y
let m := P.factor(a, b)
test sets.pullback.card "Two choices of x and two of y":
  assert |P.obj()| = 4
test sets.pullback.square "The square commutes":
  assert f ∘ P.leg(0) = g ∘ P.leg(2)
test sets.pullback.factor "The factor of a commuting pair has the given components":
  assert P.leg(0) ∘ m = a
  assert P.leg(2) ∘ m = b
test sets.equalizer.empty "g and t agree nowhere":
  assert |E.obj()| = 0
```

**`tests/fixed/001-sets/finite-colimits.cas`**. Gluing along u and v identifies u(0) with v(0) and u(1) with v(1), and v(0) = v(1): the classes are {0, 1 of X, 0 of Y}, {2 of X}, {1 of Y}. The maps u and s generate 0 ~ 0 and 1 ~ 2.

```cas
let A := Fin(2) in Sets
let X := Fin(3) in Sets
let Y := Fin(2) in Sets
let Z := Fin(2) in Sets
let u := {0 ↦ 0, 1 ↦ 1} : A → X
let v := {0 ↦ 0, 1 ↦ 0} : A → Y
let Q := Pushout(u, v)
let s := {0 ↦ 0, 1 ↦ 2} : A → X
let C := Coequalizer(u, s)
let k := {0 ↦ 1, 1 ↦ 0, 2 ↦ 0} : X → Z
test sets.pushout.card "Three classes":
  assert |Q.obj()| = 3
test sets.pushout.square "The square commutes":
  assert Q.leg(0) ∘ u = Q.leg(2) ∘ v
test sets.pushout.identified "The two points of X in the image of A become equal, the third does not":
  assert Q.leg(0)(0) = Q.leg(0)(1)
  assert Q.leg(0)(0) ≠ Q.leg(0)(2)
test sets.coequalizer.card "Two classes":
  assert |C.obj()| = 2
test sets.coequalizer.descent "A map that is constant on classes factors through the quotient":
  assert C.factor(k) ∘ C.leg(1) = k
```

**`tests/fixed/001-sets/refused/pullback-noncommuting-factor.cas`** has the lines of the first file up to `let P := …`, then `let a2 := {0 ↦ 0} : O → X`, `let b := {0 ↦ 0} : O → Y`, `let m := P.factor(a2, b)`. Here f(a2(0)) = 0 and g(b(0)) = 1. Outcome `refused:invalid`.

**`tests/fixed/001-sets/image-factor.cas`**. With f = [0, 0, 1, 1] and m(0) = 1 the composite f ∘ m sends 0 to 0, so its image is {0}. The injective map j = [2, 0] takes the value 0 at 1 only.

```cas
let X := Fin(4) in Sets
let Y := Fin(3) in Sets
let f := {0 ↦ 0, 1 ↦ 0, 2 ↦ 1, 3 ↦ 1} : X → Y
let m := {0 ↦ 1} : Fin(1) → X
let j := {0 ↦ 2, 1 ↦ 0} : Fin(2) → Y
let F := ImageFactorization(f ∘ m)
let u := FactorThroughMono(j, F.inclusion())
let w := FactorThroughMono(j, f ∘ m)
test sets.image_factor "The image {0} factors through j by the position 1":
  assert |F.obj()| = 1
  assert F.inclusion() ∘ F.projection() = f ∘ m
  assert F.inclusion()(F.projection()(0)) = 0 in Y
  assert w(0) = 1 in Fin(2)
  assert u ∘ F.projection() = w
  assert j ∘ w = f ∘ m
```

**`tests/fixed/001-sets/wrong-image-factor.cas`** has the bindings X, Y, f, m and j of the previous file, then `let c := {0 ↦ 0} : Fin(1) → Fin(2)` and `assert j ∘ c = f ∘ m`. Here j(c(0)) = 2 and f(m(0)) = 0. Outcome `false`.

`tests/checked/Sets.lean` proves the equations by `decide`; append to the file if the generated tasks have created it.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Sets.lean` exits with status 0 and prints nothing.

## T175: Qualify cones, cocones, images and factors of finite sets
Role: integration
Agent: weaker
Budget: 2.5h
Prerequisites: T174, T266, lean-categories 001 T436, T28001, T20019
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt
Formal milestone: lean-categories 015 v2.200
Leaves milestone: lean-cas-dsl-leaves 094 v2.200
Requirements: FR-001, FR-004, FR-005, FR-006, FR-009
Catalogue items: none, infrastructure
Category: 001-sets
Proves: finite limits, colimits, images and factors return maps that later statements use

### Write
Pin the revision of lean-categories that contains feature 001 T434, T435 and T436 (finite limits and colimits of sets with their legs and factors, images with their corestriction, factors through an injective map, and the uniqueness of each factor) and the leaves revision that the generated tasks of `001-sets` publish. Run and append to `tests/green.txt` the rows of

- `tests/fixed/001-sets/finite-limits.cas`, `tests/fixed/001-sets/finite-colimits.cas`, `tests/fixed/001-sets/image-factor.cas` (`pass`);
- `tests/fixed/001-sets/wrong-image-factor.cas` (`false`);
- `tests/fixed/001-sets/refused/pullback-noncommuting-factor.cas` and `tests/spike/negative/noncomposable.cas` (`refused:invalid`);
- `tests/category-versions/finite-diagrams-v1.cas` and `tests/category-versions/sets-maps-v0.cas` (`pass`).

The refusals occur before a leaf is called: `lake exe cas-elaborator check FILE`, which starts no leaf, prints the same `refused invalid` line.

### Accept
- `just run tests/fixed/001-sets/finite-limits.cas tests/fixed/001-sets/finite-colimits.cas tests/fixed/001-sets/image-factor.cas` prints three `pass` lines.
- `just run tests/fixed/001-sets/wrong-image-factor.cas` prints a line that begins with `false tests/fixed/001-sets/wrong-image-factor.cas:`.
- `lake exe cas-elaborator check tests/fixed/001-sets/refused/pullback-noncommuting-factor.cas` prints a line that begins with `refused invalid`.
- `just accept` ends with `result: CONSISTENT`.

## T267: Seal the enumeration of pairs with an infinite factor and a countable quotient
Role: test
Agent: weaker
Budget: 2h
Prerequisites: T29067
Paths: tests/fixed/046-enumerated-sets/**, tests/fixed/045-countable-sets/**, tests/checked/EnumeratedSets.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 015 v2.409
Leaves milestone: lean-cas-dsl-leaves 094 v2.409
Requirements: FR-001, FR-004, SC-001
Catalogue items: 046.product-traversal
Category: 046-enumerated-sets
Proves: one traversal enumerates products with finite and infinite factors

### Write
**`tests/fixed/046-enumerated-sets/ranked-pairs.cas`**. `RankedPair(E, F)` is the surface name of the enumeration of a product of two factors in the item `046.product-traversal`. For two finite factors the pairs are listed lexicographically, the last coordinate fastest. When a factor is infinite they are listed by the sum of the two positions, and lexicographically among pairs with the same sum. The chosen enumeration of ℤ is 0, -1, 1, -2, 2, ….

For Fin(3) and ℤ the sums 0, 1 and 2 use 1 + 2 + 3 = 6 pairs, so the sum 3 begins at position 6 with the positions (0, 3), (1, 2), (2, 1); position 7 is (1, 2), which is the pair (1, 1), and position 9 is (0, 4), which is (0, 2). For ℤ and Fin(3) the sum 3 has the positions (1, 2), (2, 1), (3, 0) and the sum 4 begins with (2, 2); position 7 is the pair (1, 1) and position 9 the pair (1, 2). For ℤ and ℤ position 4 has the positions (1, 1), which is the pair (-1, -1).

```cas
let Z := RankedIntegers()
let T := RankedFin(3)
let ZS := ℤ in Sets
let F3 := Fin(3) in Sets
let F2 := Fin(2) in Sets
let A := RankedPair(T, Z)
let B := RankedPair(Z, T)
let C := RankedPair(RankedFin(2), T)
let D := RankedPair(Z, Z)
let PA := Product(F3, ZS)
let PB := Product(ZS, F3)
let PC := Product(F2, F3)
let PD := Product(ZS, ZS)
test enumerated_sets.pair.finite_first "The pairs with sum 3 begin at position 6":
  assert A[7] = (1, 1) in PA.obj()
  assert A[9] = (0, 2) in PA.obj()
test enumerated_sets.pair.finite_second "The other order of the factors":
  assert B[7] = (1, 1) in PB.obj()
  assert B[9] = (1, 2) in PB.obj()
test enumerated_sets.pair.finite "Two finite factors: 4 = 1 * 3 + 1":
  assert C[4] = (1, 1) in PC.obj()
test enumerated_sets.pair.infinite "Two infinite factors":
  assert D[4] = (-1, -1) in PD.obj()
test enumerated_sets.pair.round_trip "Every pair has a position":
  assert A[A.indexOf((2, -50) in PA.obj())] = (2, -50) in PA.obj()
```

**`tests/fixed/045-countable-sets/quotient-by-sign.cas`**. The classes are {0} and {n, -n} for n ≥ 1, so the quotient is countably infinite. Whether two integers have the same class is decidable, because a class has at most two elements.

```cas
let ZS := ℤ in Sets
let neg := n ↦ -n in Hom(ZS, ZS)
let Q := Coequalizer(id(ZS), neg)
let q := Q.leg(1)
test countable_sets.quotient.identified "5 and -5 have the same class":
  assert q(5) = q(-5)
test countable_sets.quotient.separated "3 and 4 have different classes":
  assert q(3) ≠ q(4)
test countable_sets.quotient.card "The quotient is countably infinite":
  assert |Q.obj()| = ℵ₀
```

**`tests/fixed/046-enumerated-sets/refused/infinite-power.cas`** with the outcome `refused:invalid`: `let N := RankedProduct(RankedFin(2), ℵ₀)`. The set of all functions ℕ → Fin(2) is uncountable, so it has no enumeration; the exponent of `RankedProduct` is a natural number.

`tests/checked/EnumeratedSets.lean` proves the values at the positions 4, 7 and 9 by evaluation of the definitions of lean-categories.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/EnumeratedSets.lean` exits with status 0 and prints nothing.

## T268: Seal a linear extension of a divisibility order
Role: test
Agent: weaker
Budget: 1h
Prerequisites: lean-categories 015 T20118, lean-categories 015 T20122, lean-categories 015 T20110, T28022
Paths: tests/fixed/008-partial-orders/**, tests/checked/PartialOrders.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 015 v2.212
Leaves milestone: lean-cas-dsl-leaves 094 v2.212
Requirements: FR-001, SC-001
Catalogue items: linear-extensions.linear-extension, 008.maximal-elements, 008.supremum
Category: 008-partial-orders
Proves: a linear extension is a choice, and only its forced positions are asserted

### Write
`tests/fixed/008-partial-orders/linear-extension.cas`. In every linear extension of the divisors of 6 the element 1 is first and 6 is last. The positions of 2 and 3 depend on the choice and are not asserted. The method `linear_extension` is the item `linear-extensions.linear-extension`; its value is an enumerated set whose positions follow the chosen linear order. `minimal_elements` and `join` are the items `008.maximal-elements` (for the opposite order) and `008.supremum`.

```cas
let X := {1, 2, 3, 6}
let D := PartialOrder(X, {(1,1), (1,2), (1,3), (1,6), (2,2), (2,6), (3,3), (3,6), (6,6)})
let L := D.linear_extension()
test partial_orders.extension.first "1 divides every element":
  assert L.indexOf(1) = 0
test partial_orders.extension.last "Every element divides 6":
  assert L.indexOf(6) = 3
test partial_orders.extension.chosen "2 and 3 take the two middle positions in some order":
  assert {L.indexOf(2), L.indexOf(3)} = {1, 2}
test partial_orders.minimal "1 is the least element":
  assert D.minimal_elements() = {1}
test partial_orders.join "The least common multiple of 2 and 3 is 6":
  assert D.join(2, 3) = 6
```

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/PartialOrders.lean` exits with status 0 and prints nothing.

## T269: Seal the algorithms that depend only on an operation
Role: test
Agent: weaker
Budget: 1h
Prerequisites: lean-categories 015 T20153, lean-categories 015 T20152, lean-categories 015 T20129, lean-categories 015 T20185, T29082
Paths: tests/fixed/010-magmas/**, tests/fixed/013-groups/**, tests/checked/Magmas.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 015 v2.417
Leaves milestone: lean-cas-dsl-leaves 094 v2.417
Requirements: FR-001, SC-001
Catalogue items: 010.is-commutative, 010.is-associative, 013.element-order
Category: 010-magmas
Proves: a decision about an operation table belongs to magmas, not to groups

### Write
`tests/fixed/010-magmas/magma-algorithms.cas`. The first operation is addition modulo 3. The second is x ∗ y = x, which is associative and not commutative. The third is x ∗ y = -x - y modulo 3, which is commutative and not associative: (0 ∗ 0) ∗ 1 = 2 and 0 ∗ (0 ∗ 1) = 1.

```cas
let X := Fin(3) in Sets
let add := {(0,0) ↦ 0, (0,1) ↦ 1, (0,2) ↦ 2, (1,0) ↦ 1, (1,1) ↦ 2, (1,2) ↦ 0, (2,0) ↦ 2, (2,1) ↦ 0, (2,2) ↦ 1} : X × X → X
let left := {(0,0) ↦ 0, (0,1) ↦ 0, (0,2) ↦ 0, (1,0) ↦ 1, (1,1) ↦ 1, (1,2) ↦ 1, (2,0) ↦ 2, (2,1) ↦ 2, (2,2) ↦ 2} : X × X → X
let neg := {(0,0) ↦ 0, (0,1) ↦ 2, (0,2) ↦ 1, (1,0) ↦ 2, (1,1) ↦ 1, (1,2) ↦ 0, (2,0) ↦ 1, (2,1) ↦ 0, (2,2) ↦ 2} : X × X → X
let M := Magma(X, add)
let N := Magma(X, left)
let K := Magma(X, neg)
test magmas.addition "Addition modulo 3":
  assert M.is_commutative()
  assert M.is_associative()
test magmas.left_projection "x * y = x":
  assert N.is_commutative() = false
  assert N.is_associative()
test magmas.commutative_not_associative "x * y = -x - y modulo 3":
  assert K.is_commutative()
  assert K.is_associative() = false
  assert (0 · 0) · 1 = 2 in K
  assert 0 · (0 · 1) = 1 in K
```

`tests/fixed/013-groups/cyclic-powers.cas`. `ZMod(6) in Groups` is the residue group with 6 elements; its group operation is addition of residues and is written `·`, and g is the class of 1. The method `order` of an element is the item `013.element-order`. The element g⁴ has the order 6 / gcd(6, 4) = 3, and g² generates a subgroup with 3 elements.

```cas
let G := ZMod(6) in Groups
let g := 1 in G
let H := GeneratedSubgroup(G, {g · g in G})
test groups.cyclic_powers "Orders in a cyclic group of order 6":
  assert (g^4 in G).order() = 3
  assert |H| = 3
  assert |G| = 6
```

The second file needs groups; its row passes with v2.70.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Magmas.lean` exits with status 0 and prints nothing.

## T270: Seal a reduced Gröbner basis and its consequences
Role: test
Agent: weaker
Budget: 1h
Prerequisites: lean-categories 015 T20302, lean-categories 015 T20250, lean-categories 015 T20249, T28054
Paths: tests/fixed/groebner-ideals/**, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 015 v2.228
Leaves milestone: lean-cas-dsl-leaves 094 v2.228
Requirements: FR-001, SC-001
Catalogue items: groebner-ideals.groebner-basis, groebner-ideals.normal-form, groebner-ideals.named-orders
Category: groebner-ideals
Proves: the ideal is the object, and a Gröbner basis depends on a chosen order

### Write
`tests/fixed/groebner-ideals/circle-and-line.cas`. Modulo x - y the polynomial x² + y² - 1 becomes 2y² - 1. For the lexicographic order with x > y the reduced basis is {x - y, y² - 1/2}. `Lex(R)` is the lexicographic order of the monomials with the variables in their written order (`groebner-ideals.named-orders`), `reduced_groebner_basis(m)` the item `groebner-ideals.groebner-basis` and `normal_form(p, m)` the item `groebner-ideals.normal-form`. Then x²y → y³ → (1/2)y, and x² - y² = (x - y)(x + y), and the normal form y of x is not 0.

```cas
let R := ℚ[x, y]
let m := Lex(R)
let I := GeneratedIdeal(R, (x² + y² - 1, x - y) in R^2)
let G := I.reduced_groebner_basis(m)
test groebner.basis "The reduced basis for the lexicographic order with x > y":
  assert G.values() = {x - y, y² - 1/2}
test groebner.normal_form "x²y reduces to y³ and then to (1/2)y":
  assert I.normal_form(x² * y, m) = (1/2) * y in R
test groebner.membership "x² - y² lies in the ideal, x does not":
  assert (x² - y²) ∈ I
  assert x ∉ I
test groebner.generators "Two families of generators give one ideal":
  assert GeneratedIdeal(R, (x - y, 2 * y² - 1) in R^2) = I
test groebner.quotient "x and y are equal in the quotient ring":
  assert I.normal_form(x, m) = I.normal_form(y, m)
```

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- The five values agree with a computation by an engine that is not used by the leaf, recorded in the comment of the file with the name of the engine and its command.

## T271: Seal the module that a ring action defines
Role: test
Agent: weaker
Budget: 1h
Prerequisites: lean-categories 015 T20282, lean-categories 015 T20255, lean-categories 015 T20257, T20338
Paths: tests/fixed/025-modules-r/**, tests/checked/Modules.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 015 v2.226
Leaves milestone: lean-cas-dsl-leaves 094 v2.226
Requirements: FR-001, FR-004, SC-001
Catalogue items: 025.from-action, 025.scalar-action
Category: 025-modules-r
Proves: an abelian group is a module over ℤ in exactly one way

### Write
`tests/fixed/025-modules-r/module-from-action.cas`. A module over R is an abelian group with a ring homomorphism from R to its endomorphism ring. For R = ℤ there is exactly one such homomorphism, so the module that it defines on the additive group of ℤ² is the module ℤ² of vectors. The equality `M = V` is the comparison of two constructions of one module over ℤ, given by that uniqueness; it is not a comparison of the two actions element by element.

```cas
let R := ℤ in CommutativeRings
let Q := PowerRing(R, 2)
let G := Q in AbelianGroups
let rho := IntegerAction(G)
let M := ModuleFromAction(G, rho)
let V := Vec(R, 2) in Modules(R)
test modules.action.scalar "The action of 3 is repeated addition":
  assert 3 • ((1, 2) in M) = (3, 6) in M
test modules.action.negative "The action of -1 is negation":
  assert (-1) • ((1, 2) in M) = (-1, -2) in M
test modules.action.same_set "The module has the underlying set of the group":
  assert (M in Sets) = (G in Sets)
test modules.action.same_module "It is the module of vectors":
  assert M = V
```

`IntegerAction(G)` is the unique ring homomorphism from ℤ to the endomorphism ring of the abelian group G, and `ModuleFromAction(G, rho)` the module that rho defines. `ModuleFromAction` is the surface name of the item `025.from-action` in its general form, for every ring and every abelian group. Version 1 has the case of a power of a commutative ring that acts on tuples by matrices, under the name `ModuleFromPowerAction`. This file uses the general form only.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `lake env lean tests/checked/Modules.lean` exits with status 0 and prints nothing.

## Tests that need no separate task

The tasks in this table are absorbed. Their work was to add the rows of existing files, which T234 does for the whole version, and to write statements for category versions without a file, which the generated test tasks do for every item of the category. They contain no statement beyond these.

| Task | Subject | Where its work is done |
| --- | --- | --- |
| T235 | core of sets, cardinals, finite sets, Boolean algebras | T234; generated tests of `002-core-sets`, `003-cardinals`, `005-finite-sets`, `007-boolean-algebras` |
| T236 | slices, coslices, pointed sets, endofunctors | T234; generated tests of `060-slice-sets` to `064-endofunctors-sets` |
| T237 | well-orders, ordinals, quotients | T234; generated tests of `065-well-ordered-sets`, `066-core-well-ordered-sets`, `067-enumerated-monotone-sets`, `068-ordinals`, `073-quotients-sets` |
| T238 | cardinalities, countable and enumerated sets, orders | T234, T267; generated tests of `004-cardinalities`, `045-countable-sets`, `046-enumerated-sets`, `008-partial-orders`, `009-linear-orders` |
| T239 | magmas to groups, additive forms | T234, T269; generated tests of `010-magmas` to `018-additive-commutative-monoids` and `088-abelian-groups` |
| T240 | rings and fields | T234; generated tests of `019-semirings` to `023-fields` and `069-magmas-with-two-operations` |
| T241 | modules, ideals, free covers | T234, T271; generated tests of `025-modules-r` to `027-arrows-modules-r`, `047-ideals-r`, `051-free-cover-indexed`, `052-free-cover` |
| T242 | arrows and subobjects of groups | T234; generated tests of `024-core-groups`, `039-arrows-groups`, `040-subobjects-groups` |
| T243 | modules with bases, free and finitely generated modules | T234; generated tests of `053-based-module-indexed` to `059-finite-rank-modules` |
| T272 | quotients by relations | T234, T267; generated tests of `073-quotients-sets` |
| T274, T275 | finite orders with a chosen extension, ordinals | T234, T268; generated tests of `linear-extensions`, `finite-posets`, `068-ordinals` |
| T276, T277 | ideals with generators, elimination | T234, T270; generated tests of `generated-ideals`, `groebner-ideals` |
| T278 | presentations and finitely presented modules | T234; generated tests of `presentations-r`, `finitely-presented-modules-r` |
