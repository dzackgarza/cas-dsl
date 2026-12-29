# Milestone v3.115: Run the original questions and four connected calculations in one session
Deliverable: The language answers all 238 applicable questions in the original corpus, including the 145 permanent and 93 further assertions. The four connected calculations preserve the results of earlier steps across all 17 notebook assertions.
Inspect: Run `just run tests/acceptance/composed.cas tests/acceptance/linear_algebra.cas`; open `tests/acceptance/areas.tsv` for the list by area. Then run `just run tests/session/connected/01-selected-arithmetic.cas tests/session/connected/04-presentation-transport.cas`; open `releases/v3-corpus.txt`.
Acceptance: just test-milestone v3.114 && just test-milestone v3.115

**The permanent questions of the original specification**

145 of the 153 permanent assertions hold in the language, sorted by mathematical area.

Run `just run tests/acceptance/composed.cas tests/acceptance/linear_algebra.cas`; open `tests/acceptance/areas.tsv` for the list by area.

Run `just test-milestone v3.114` for this check.

The acceptance corpus of the original specification consists of 153 permanent assertions in the 17 files of `tests/acceptance/` and of 134 further assertions in 14 files of `tests/acceptance/extensions/`; a fifteenth file there, `rx09-constant-one-rejection.cas`, must be refused. No statement, no expected value and no condition of these files is ever changed.

Of these, 145 permanent and 93 further assertions need only the categories of the versions 2 and 3 and are run in this scope. The other 8 permanent assertions, in `lattices.cas`, and 41 further assertions, in `rx08-ordinary-kernel.cas`, `rx-lift-prescribed-stages.cas` and `rx-lift-source-comparison.cas`, are about lattices and modules with a bilinear form. Those categories belong to version 4, and the assertions are run in v4.46. Until then the audit prints them as gaps.

A file passes only when every statement in it passes. When a file prints a line that begins with `gap`, the integration role opens the task for the leaf role by section 4 of [roles.md](../../001-categorical-research-language/architecture/roles.md), and the task that names the file ends after the region is published. When a file prints `false`, the answer is wrong and not the file.

**The further questions and the connected computations**

93 further assertions on orders, automorphisms, comparisons of structures, reindexing and finite fields hold, and the 17 assertions of the original notebook run in one session.

Run `just run tests/session/connected/01-selected-arithmetic.cas tests/session/connected/04-presentation-transport.cas`; open `releases/v3-corpus.txt`.

Run `just test-milestone v3.115` for this check.

The preamble of v3.114 applies. The lists of assertions are complete.

## T252: Add the rows of the acceptance corpus
Role: test
Agent: weaker
Budget: 2.5h
Prerequisites: T363
Paths: tests/expected.tsv, tests/acceptance/areas.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-002, FR-010, SC-003
Catalogue items: none, infrastructure
Proves: every question of the corpus has a row before it is run

### Write
Add to `tests/expected.tsv` one row `FILE<tab>pass<tab>default<tab>-` for each of the 17 files of `tests/acceptance/` and each of the 14 files of `tests/acceptance/extensions/` that contain a test block, and the row `tests/acceptance/extensions/rx09-constant-one-rejection.cas<tab>refused:invalid<tab>default<tab>-`. An existing row stays.

Add rows for the session files that have none:

| File | Outcome | Leaves | After |
| --- | --- | --- | --- |
| `tests/session/warmup.cas` | `pass` | `default` | `-` |
| `tests/session/cardinalities.cas` | `pass` | `default` | `tests/session/warmup.cas` |
| `tests/session/ring-arithmetic.cas` | `pass` | `default` | `-` |
| `tests/session/define-product.cas` | `pass` | `default` | `-` |
| `tests/session/use-product.cas` | `pass` | `default` | `tests/session/define-product.cas` |
| `tests/session/missing-implementation.cas` | `refused:noImplementation` | `tests/session/empty-leaves.json` | `-` |
| `tests/session/implemented.cas` | `pass` | `default` | `-` |
| `tests/session/define-kept-binding.cas` | `pass` | `default` | `-` |
| `tests/session/object-discovery-inert.cas` | `pass` | `default` | `-` |
| `tests/session/object-discovery-inert.cas` | `pass` | `tests/session/empty-leaves.json` | `-` |

The rows of `failed-cell.cas`, `use-kept-binding.cas`, `use-rolled-back-binding.cas` and `object-discovery-missing-evidence.cas` exist since version 1.

Create the sealed table `tests/acceptance/areas.tsv` with the columns `AREA`, `FILE`, `NUMBER`, where `NUMBER` is the number of `test` blocks. The areas and files are:

- `sets`: `sets.cas`, `finite_sets.cas` (38 assertions)
- `numbers-and-matrices`: `numbers.cas`, `fractions.cas`, `inverses.cas`, `linear_algebra.cas` (41)
- `functions-and-polynomials`: `functions.cas`, `ellipses.cas`, `polynomials.cas`, `factorization.cas`, `several_variables.cas`, `composed.cas` (41)
- `analysis-and-schemes`: `calculus.cas`, `differentials.cas`, `series.cas`, `algebras_schemes.cas` (25)
- `orders-and-automorphisms`: `extensions/rx01-selected-orders.cas`, `extensions/rx02-two-subsets.cas`, `extensions/rx02-complete-core-action.cas`, `extensions/rx03-cyclic-automorphisms.cas`, `extensions/rx03-complete-automorphism-arrows.cas`, `extensions/rx04-square-bound.cas` (46)
- `structures-and-reindexing`: `extensions/rx05-carrier-diamond.cas`, `extensions/rx06-reindexing.cas`, `extensions/rx07-f9-transport.cas`, `extensions/rx10-fixed-execution-question.cas`, `extensions/rx09-successor-series.cas`, `extensions/rx09-constant-one-rejection.cas` (47)
- `forms-and-lattices`: `lattices.cas` (8), `extensions/rx08-ordinary-kernel.cas` (7), `extensions/rx-lift-prescribed-stages.cas` (26), `extensions/rx-lift-source-comparison.cas` (8)

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `awk -F'\t' 'NR>1 && $2 !~ /^extensions/ {s+=$3} END {print s}' tests/acceptance/areas.tsv` prints `153`; with the condition `$2 ~ /^extensions/` it prints `134`.
- `grep -h '^test ' tests/acceptance/*.cas | wc -l` prints `153`, and `grep -h '^test ' tests/acceptance/extensions/*.cas | wc -l` prints `134`.

## T364: Seal the four connected computations of the original notebook
Role: test
Agent: weaker
Budget: 1.5h
Prerequisites: T252
Paths: tests/session/connected/**, tests/checked/ConnectedComputations.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-007, FR-008, SC-004
Catalogue items: none, infrastructure
Proves: a later step uses the value that an earlier step returned

### Write
Write the four files with exactly the following content. They come from [the original notebook sources](https://github.com/dzackgarza/lean-cas-dsl/tree/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1); compare the committed files with `git show db211fb:examples/kernel-v1/<name>.cas` in a clone of that repository. Together they have 17 assertions. Each row has the outcome `pass` and the manifest `default`.

**`tests/session/connected/01-selected-arithmetic.cas`**

```cas
-- New independent pre-execution demo; not a permanent acceptance assertion.
-- Exact expectations and public source provenance: mathematical-review.md.
-- The arithmetic chain calls no registered gcd operation.

let arithmetic_integer := 17 - 29 in ℤ

test v1.additional.arithmetic.integer "17-29=-12 in the selected integer ring":
  assert arithmetic_integer = -12 in ℤ

let arithmetic_square := arithmetic_integer · arithmetic_integer in ℤ

test v1.additional.arithmetic.integer_reuse "The retained integer -12 has square 144":
  assert arithmetic_square = 144 in ℤ

let arithmetic_quotient := arithmetic_square/35 in ℚ

test v1.additional.arithmetic.quotient "The retained integer square gives the exact rational 144/35":
  assert arithmetic_quotient = 144/35

let arithmetic_shifted := arithmetic_quotient - 9/7 in ℚ

test v1.additional.arithmetic.rational_reuse "144/35-9/7=(144-45)/35=99/35":
  assert arithmetic_shifted = 99/35

let arithmetic_rescaled := arithmetic_shifted · (35/33) in ℚ

test v1.additional.arithmetic.exact_rescaling "(99/35)*(35/33)=3":
  assert arithmetic_rescaled = 3 in ℚ

let arithmetic_modular := 17 - 29 in ℤ/5

test v1.additional.arithmetic.selected_modulus "17-29=-12 is the residue 3 modulo five":
  assert arithmetic_modular = 3 in ℤ/5

let arithmetic_modular_square := arithmetic_modular · arithmetic_modular in ℤ/5

test v1.additional.arithmetic.modular_reuse "The retained residue 3 has square 4 modulo five":
  assert arithmetic_modular_square = 4 in ℤ/5

let arithmetic_modular_shifted := arithmetic_modular_square + 2 in ℤ/5

test v1.additional.arithmetic.modular_rescaling "The retained residue 4 plus 2 is 1 modulo five":
  assert arithmetic_modular_shifted = 1 in ℤ/5
```

**`tests/session/connected/02-finite-pullback.cas`**

```cas
-- 2. A nontrivial finite-set pullback, reused as a constructed object.
let pb_f := {0 ↦ 0, 1 ↦ 1, 2 ↦ 1} : (Fin(3) in FiniteSets) → (Fin(2) in FiniteSets)

let pb_g := {0 ↦ 1, 1 ↦ 0} : (Fin(2) in FiniteSets) → (Fin(2) in FiniteSets)

let pb_P := pullback(pb_f, pb_g)

test v1.finite.pullback "The pullback consists of (0,1),(1,0),(2,0), with both coordinate projections":
  assert |pb_P| = 3

let pb_square := pb_P × pb_P in Sets

test v1.finite.result_reuse "The product of the retained three-element pullback with itself has nine elements":
  assert |pb_square| = 9
```

**`tests/session/connected/03-matrix-iteration.cas`**

```cas
-- New independent pre-execution demo; not a permanent acceptance assertion.
-- The exact three-step linear recurrence is derived in mathematical-review.md.

let repeated_M := [1, 2, -1; 0, 1, 3; 2, -1, 1] in Mat₃(ℚ)

let repeated_v0 := (2, -1, 3) in ℚ³

let repeated_v1 := repeated_M(repeated_v0)

test v1.additional.matrix.first_application "The three row sums are 2-2-3, -1+9, and 4+1+3":
  assert repeated_v1 = (-3, 8, 8) in ℚ³

let repeated_v2 := repeated_M(repeated_v1)

test v1.additional.matrix.second_application "Reuse of (-3,8,8) gives (-3+16-8,8+24,-6-8+8)":
  assert repeated_v2 = (5, 32, -6) in ℚ³

let repeated_v3 := repeated_M(repeated_v2)

test v1.additional.matrix.third_application "Reuse of (5,32,-6) gives (5+64+6,32-18,10-32-6)":
  assert repeated_v3 = (75, 14, -28) in ℚ³
```

**`tests/session/connected/04-presentation-transport.cas`**

```cas
-- 6. Nonidentity presentation transport, then computation and reverse transport.
let transport_X := F9x

let transport_Y := F9y

let transport_a := 1 + 2 · generator(transport_X)

let transport_b := map transport_a along F9translation

let transport_square := transport_b · transport_b

let transport_return := map transport_square back along F9translation

test v1.transport.forward "The selected map sends x to y+2, hence 1+2x to 2+2y in characteristic three":
  assert transport_b = 2 + 2 · generator(transport_Y)

test v1.transport.computed_square "In the target y^2=2y+1, so (2+2y)^2=y+2":
  assert transport_square = generator(transport_Y) + 2

test v1.transport.computed_return "The inverse of the selected comparison sends y+2 back to x":
  assert transport_return = generator(transport_X)

test v1.transport.source_square "In the source x^2=2, so (1+2x)^2=x":
  assert transport_a · transport_a = generator(transport_X)
```

`pullback(f, g)` is the fibre product of two maps of finite sets. `F9x` is the field with 9 elements that is generated by x with x² = 2, and `F9y` the one that is generated by y with y² = 2y + 1; `F9translation` is the isomorphism of the first with the second that sends x to y + 2. It is well defined because (y + 2)² = y² + 4y + 4 = 6y + 5 = 2 modulo 3. The last operation of the fourth file applies the inverse of this isomorphism; it does not invert an element of a field.

`tests/checked/ConnectedComputations.lean` contains one `example` per assertion, for the arithmetic by `norm_num` and `decide`, for the fibre product by `decide`, for the matrices by `norm_num [Matrix.mulVec]`, and for the fields with 9 elements as identities of polynomials modulo x² - 2 and y² - 2y - 1 over ℤ/3.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `cat tests/session/connected/*.cas | grep -c '^test '` prints `17`.
- `lake env lean tests/checked/ConnectedComputations.lean` exits with status 0 and prints nothing.

## T052: Run the questions on sets, finite sets and sessions
Role: integration
Agent: weaker
Budget: 3h
Prerequisites: T364
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-003, FR-007, SC-001, SC-002
Catalogue items: none, infrastructure
Proves: the first questions of the original specification hold in a session with memory

### Write
Run the 38 assertions of the area `sets`:

| File | Number | Assertions |
| --- | --- | --- |
| `sets.cas` | 18 | `sets.card.z4_cubed`, `sets.card.z7`, `sets.card.z5_empty_power`, `sets.card.integers`, `sets.card.naturals`, `sets.card.fin2_times_z3`, `sets.finite.integers`, `sets.finite.fin2_times_z3`, `sets.implemented.card_fin`, `sets.card.square`, `sets.card.fin2_sqcup_fin3`, `sets.finite.fin2_sqcup_fin3`, `sets.eq.rev_rev`, `sets.limit.pullback.card`, `finite_sets.card.three`, `finite_sets.limit.pullback.card`, `sets.apply.rev`, `sets.apply.rev_rev` |
| `finite_sets.cas` | 20 | `finite_sets.union`, `finite_sets.intersection`, `finite_sets.difference`, `finite_sets.symmetric_difference`, `finite_sets.card`, `finite_sets.card_product`, `finite_sets.card_power_set`, `finite_sets.member`, `finite_sets.not_member`, `finite_sets.subset_union`, `finite_sets.intersection_subset`, `comprehension.typed`, `comprehension.elements`, `comprehension.card`, `comprehension.image_typed`, `comprehension.even_member`, `comprehension.odd_not_member`, `comprehension.even_card`, `comprehension.image_apply`, `comprehension.image_method` |

Run the session files in one process per row, in the order that the column `AFTER` states, and see that

- `warmup.cas` gives two true assertions and `cardinalities.cas` five, the second file in less than two seconds of elapsed time after the first has loaded the environment;
- `ring-arithmetic.cas` gives eight true assertions, among them 2 + 3 = 0, 2 · 3 = 1 and -2 = 3 in ℤ/5;
- `define-product.cas` and then `use-product.cas` use one binding: the product has 6 elements, its square 36, and it is finite, while ℤ is not;
- `missing-implementation.cas` with the empty manifest is refused as `noImplementation`, and `implemented.cas` passes with the default manifest;
- `define-kept-binding.cas`, `failed-cell.cas` and `use-kept-binding.cas` keep the binding of the first file, and `use-rolled-back-binding.cas` is refused, because a failed file leaves no binding;
- `object-discovery-inert.cas` gives the same mathematical answers with the default and with the empty manifest and starts no leaf;
- an expression with two different routes and no selection is refused as `semanticAmbiguity` before a leaf is started: `tests/fixed/020-rings/refused/magma-of-ring.cas`.

Append the rows to `tests/green.txt` and the used pairs of obligation and region to `releases/v3.cells`.

### Accept
- `just run tests/acceptance/sets.cas tests/acceptance/finite_sets.cas` prints two `pass` lines.
- `just run tests/session/warmup.cas tests/session/cardinalities.cas` prints two `pass` lines.
- `just run --leaves tests/session/empty-leaves.json tests/session/missing-implementation.cas` prints a line that begins with `refused noImplementation` or `gap`.
- `just run tests/fixed/020-rings/refused/magma-of-ring.cas` prints a line that begins with `refused semanticAmbiguity`.
- `just accept` ends with `result: CONSISTENT`.

## T365: Run the questions on numbers, fractions and matrices
Role: integration
Agent: weaker
Budget: 2.5h
Prerequisites: T052
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-005, SC-002, SC-003
Catalogue items: none, infrastructure
Proves: number systems are related by chosen inclusions, not by equality

### Write
Run the 41 assertions of the area `numbers-and-matrices`:

| File | Number | Assertions |
| --- | --- | --- |
| `numbers.cas` | 18 | `numbers.integers.sum`, `numbers.zmod5.sum`, `numbers.zmod5.product`, `numbers.zmod5.negation`, `numbers.zmod5.difference`, `numbers.zmod7.distributive`, `numbers.zmod7.value`, `numbers.rationals.sum`, `numbers.containments`, `numbers.containments.transitive`, `numbers.membership.zmod`, `numbers.membership.negative`, `numbers.gcd`, `numbers.complex.re`, `numbers.complex.im`, `numbers.complex.bar`, `numbers.complex.norm`, `numbers.complex.abs` |
| `fractions.cas` | 6 | `fractions.member`, `fractions.halves`, `fractions.cancel`, `fractions.lowest_terms`, `fractions.sqrt_member`, `fractions.modulus` |
| `inverses.cas` | 5 | `inverses.value`, `inverses.solve`, `inverses.left`, `inverses.right`, `inverses.det` |
| `linear_algebra.cas` | 12 | `matrices.product`, `matrices.juxtaposition`, `matrices.application`, `matrices.det`, `matrices.rank`, `matrices.kernel`, `matrices.trace`, `matrices.charpoly`, `subspaces.dim`, `subspaces.member`, `subspaces.not_member`, `subspaces.kernel` |

A statement about ℤ ⊆ ℚ uses the chosen inclusion of the number systems. The kernel of a matrix is a submodule of its domain, and its equality with a span is equality of subobjects of ℚ³. An application `M v` of a matrix is the application of the linear map that the matrix gives for the standard bases.

Append the rows to `tests/green.txt` and the used pairs of obligation and region to `releases/v3.cells`.

### Accept
- `just run tests/acceptance/numbers.cas tests/acceptance/fractions.cas tests/acceptance/inverses.cas tests/acceptance/linear_algebra.cas` prints four `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

## T366: Run the questions on functions, polynomials and compositions
Role: integration
Agent: weaker
Budget: 3h
Prerequisites: T365
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-005, SC-002, SC-003
Catalogue items: none, infrastructure
Proves: a result of one construction is the input of the next

### Write
Run the 41 assertions of the area `functions-and-polynomials`:

| File | Number | Assertions |
| --- | --- | --- |
| `functions.cas` | 4 | `functions.extensional`, `functions.at_zero`, `functions.at_three`, `functions.even` |
| `ellipses.cas` | 8 | `ellipses.naturals`, `ellipses.evens`, `ellipses.multiples`, `ellipses.even_square`, `ellipses.odd_square`, `ellipses.squares_even`, `ellipses.prime`, `ellipses.not_prime` |
| `polynomials.cas` | 10 | `polynomials.variable`, `polynomials.member`, `polynomials.degree`, `polynomials.root`, `polynomials.factors`, `polynomials.degree_over_rationals`, `polynomials.at_sqrt2`, `polynomials.at_minus_sqrt2`, `polynomials.no_rational_roots`, `polynomials.irrational_roots` |
| `factorization.cas` | 6 | `factorization.prime_factors`, `factorization.multiplicity_two`, `factorization.multiplicity_three`, `factorization.multiplicity_seven`, `factorization.over_complexes`, `factorization.approximation` |
| `several_variables.cas` | 5 | `several_variables.dimension`, `several_variables.variable`, `several_variables.last_variable`, `several_variables.total_degree`, `several_variables.plane` |
| `composed.cas` | 8 | `composed.root_count`, `composed.root_one`, `composed.root_sum`, `composed.root_product`, `composed.charpoly`, `composed.det`, `composed.trace`, `composed.composition` |

The composed questions pass a result on: the multiset of the complex roots of x³ - 2x + 1 to a sum and a product, with the values 0 and -1, and the companion matrix of the same polynomial to its characteristic polynomial, its determinant -1 and its trace 0. The set {0, 2, 4, …} equals the set of the natural numbers whose square is even. Sums and products over a finite set or a multiset use the one mechanism for binders of the kernel; a binder that is missing there is a defect of the core and gets a core task.

Append the rows to `tests/green.txt` and the used pairs of obligation and region to `releases/v3.cells`.

### Accept
- `just run tests/acceptance/functions.cas tests/acceptance/ellipses.cas tests/acceptance/polynomials.cas tests/acceptance/factorization.cas tests/acceptance/several_variables.cas tests/acceptance/composed.cas` prints six `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

## T367: Run the questions on analysis, differentials, series and schemes
Role: integration
Agent: weaker
Budget: 2.5h
Prerequisites: T366
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-005, SC-003
Catalogue items: none, infrastructure
Proves: limits, integrals and formal sums keep the variable that they bind

### Write
Run the 25 assertions of the area `analysis-and-schemes`:

| File | Number | Assertions |
| --- | --- | --- |
| `calculus.cas` | 6 | `calculus.limit_sinc`, `calculus.limit_infinity`, `calculus.integral_square`, `calculus.integral_sine`, `calculus.taylor_exp`, `calculus.taylor_sin` |
| `differentials.cas` | 11 | `differentials.member`, `differentials.degree`, `differentials.at_two`, `differentials.differential`, `differentials.derivative`, `integration.primitives`, `integration.normalized_count`, `integration.normalized`, `integration.differential`, `integration.derivative`, `integration.at_zero` |
| `series.cas` | 4 | `series.coefficient_two`, `series.coefficient_three`, `series.coefficient_zero`, `series.coefficient_four` |
| `algebras_schemes.cas` | 4 | `algebras.polynomials_several`, `algebras.polynomials`, `schemes.affine_line`, `schemes.affine_space` |

A limit, an integral and a sum over ℕ are binders: the bound map, its domain and the proof that the limit or the sum exists are part of the request. The primitives of f form a coset of the constants, and exactly one of them vanishes at 0. Placements such as `Spec ℚ[x] in Schemes/ℚ` keep the structure map to the base.

Append the rows to `tests/green.txt` and the used pairs of obligation and region to `releases/v3.cells`.

### Accept
- `just run tests/acceptance/calculus.cas tests/acceptance/differentials.cas tests/acceptance/series.cas tests/acceptance/algebras_schemes.cas` prints four `pass` lines.
- `just accept` ends with `result: CONSISTENT`.

## T368: Close the milestone on the permanent questions
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T367
Paths: scripts/milestones/**
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-010, SC-002, SC-003
Catalogue items: none, infrastructure
Proves: 145 permanent assertions hold on one combination of revisions

### Write
Write `scripts/milestones/v3.114.txt`. For each file it contains the command `$ just test-file FILE` followed by the lines `ok FILE [LEAVES]` that the command prints. The files are the 16 files of `tests/acceptance/` other than `lattices.cas`, then `tests/session/cardinalities.cas`, `tests/session/ring-arithmetic.cas`, `tests/session/use-product.cas`, `tests/session/missing-implementation.cas`.

### Accept
- `just test-milestone v3.114` ends with `milestone v3.114 holds`.

## T053: Run the questions on orders, actions of isomorphisms and automorphisms
Role: integration
Agent: weaker
Budget: 3h
Prerequisites: T368
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-003, FR-004, SC-002
Catalogue items: none, infrastructure
Proves: two different structures on one set stay different

### Write
Run the 46 assertions of the area `orders-and-automorphisms`. In the files the names have the prefix `reconstructed_extensions_20261024.complete.`, and those of `rx02-complete-core-action.cas` and other files that were added later the prefix `reconstructed_extensions_20261024.addition.`:

| File | Number | Assertions |
| --- | --- | --- |
| `extensions/rx01-selected-orders.cas` | 4 | `rx01.ordinary_cardinality`, `rx01.reverse_cardinality`, `rx01.ordinary_relation`, `rx01.reverse_relation` |
| `extensions/rx02-two-subsets.cas` | 2 | `rx02.cardinality`, `rx02.singleton_excluded` |
| `extensions/rx02-complete-core-action.cas` | 7 | `rx02.actual_forward`, `rx02.actual_backward`, `rx02.nonidentity_input`, `rx02.core_map_composition`, `rx02.core_identity_action`, `rx02.full_inverse_action`, `rx02.whole_direct_image` |
| `extensions/rx03-cyclic-automorphisms.cas` | 12 | `rx03.cardinality`, `rx03.presentation_left_inverse`, `rx03.presentation_right_inverse`, `rx03.aut_map_left_inverse`, `rx03.aut_map_right_inverse`, `rx03.inverse`, `rx03.inverse_product`, `rx03.product_inverse`, `rx03.fourth_power`, `rx03.second_power_nonidentity`, `rx03.conjugation_retains_inverse`, `rx03.conjugated_value_reuse` |
| `extensions/rx03-complete-automorphism-arrows.cas` | 14 | `rx03.actual_inverse_arrow`, `rx03.arrow_inverse_left`, `rx03.arrow_inverse_right`, `rx03.complete_double_coordinates`, `rx03.complete_triple_coordinates`, `rx03.complete_conjugation`, `rx03.complete_inverse_conjugation`, `rx03.conjugated_double_action`, `rx03.conjugated_triple_action`, `rx03.all_integer_classes_double`, `rx03.all_integer_classes_triple`, `rx03.double_class_one`, `rx03.double_class_three`, `rx03.triple_class_two` |
| `extensions/rx04-square-bound.cas` | 7 | `rx04.cardinality`, `rx04.finite_classifier`, `rx04.forgotten_refinement_cardinality`, `rx04.exact_predicate`, `rx04.exact_members`, `rx04.ambient_not_finite`, `rx04.admission_retains_subset` |

What the files establish: two orders on one set are two objects with the same cardinality; an isomorphism of sets acts on the subsets with two elements, and this action respects composition and identities; the automorphisms of a cyclic group of order 5 are transported along an isomorphism of the group by conjugation; and a subset of ℤ that a bound for the square defines is finite because a proof says so, while the ambient set is not.

Run also `tests/category-versions/algebra-v0.cas`. Its last block has a table with a variable entry t. The question `P.is_commutative()` has the value `unknown` there, which is different from `false` and from a gap. After the line `assume hP : P.is_commutative()` it is true, and `inspect P` shows the same object with the same set and the same table. The three displayed results are compared in the notebook by T055. A property that is learned about an object changes neither the object nor its other structure.

Append the rows to `tests/green.txt` and the used pairs of obligation and region to `releases/v3.cells`.

### Accept
- `just run tests/acceptance/extensions/rx01-selected-orders.cas tests/acceptance/extensions/rx02-two-subsets.cas tests/acceptance/extensions/rx02-complete-core-action.cas tests/acceptance/extensions/rx03-cyclic-automorphisms.cas tests/acceptance/extensions/rx03-complete-automorphism-arrows.cas tests/acceptance/extensions/rx04-square-bound.cas` prints six `pass` lines.
- `just run tests/category-versions/algebra-v0.cas` prints one `pass` line.
- `just accept` ends with `result: CONSISTENT`.

## T369: Run the questions on underlying structures, reindexing and finite fields
Role: integration
Agent: weaker
Budget: 3h
Prerequisites: T053
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-003, FR-004, SC-002, SC-003
Catalogue items: none, infrastructure
Proves: the comparison of two routes is a map with an inverse that later statements use

### Write
Run the 47 assertions of the area `structures-and-reindexing` and the refused file:

| File | Number | Assertions |
| --- | --- | --- |
| `extensions/rx05-carrier-diamond.cas` | 13 | `rx05.inherited_cardinality`, `rx05.multiplicative_cardinality`, `rx05.additive_cardinality`, `rx05.complete_component`, `rx05.complete_inverse_component`, `rx05.component_left_inverse`, `rx05.component_right_inverse`, `rx05.addition`, `rx05.multiplication`, `rx05.operations_distinct`, `rx05.whole_map_naturality`, `rx05.multiplicative_map_sample`, `rx05.additive_map_sample` |
| `extensions/rx06-reindexing.cas` | 10 | `rx06.original_dimension`, `rx06.restricted_cardinality`, `rx06.named_restricted_cardinality`, `rx06.cartesian_whole_carrier`, `rx06.action_two_three`, `rx06.action_five_one`, `rx06.action_negative_one_two`, `rx06.whole_reindexed_map`, `rx06.reindexed_map_sample`, `rx06.whole_scalar_action` |
| `extensions/rx07-f9-transport.cas` | 17 | `rx07.generator_forward`, `rx07.generator_backward`, `rx07.generator_nonidentity`, `rx07.left_inverse`, `rx07.right_inverse`, `rx07.coefficients_forward`, `rx07.coefficients_backward`, `rx07.successive_value`, `rx07.successive_square`, `rx07.successive_back`, `rx07.full_forward_map`, `rx07.full_square_map`, `rx07.full_backward_map`, `rx07.full_map_inverse`, `rx07.map_sample_forward`, `rx07.map_sample_square`, `rx07.map_sample_backward` |
| `extensions/rx10-fixed-execution-question.cas` | 1 | `rx10.fixed_question` |
| `extensions/rx09-successor-series.cas` | 6 | `rx09.full_family`, `rx09.full_coefficients`, `rx09.degree_zero`, `rx09.degree_one`, `rx09.degree_three`, `rx09.degree_five` |
| `extensions/rx09-constant-one-rejection.cas` | 0 | none; the file is refused |

What the files establish: a ring has an additive and a multiplicative underlying monoid, and the comparison of their underlying sets is a natural isomorphism with both composites equal to identities; a module over ℤ/5 restricted along ℤ → ℤ/5 keeps its elements, and the restricted map is the image of the original map; two presentations of the field with 9 elements are related by the isomorphism x ↦ y + 2 and its inverse; and the family n ↦ (n + 1)tⁿ is summable in ℤ[[t]], while the constant family 1 is not.

Append the rows to `tests/green.txt` and the used pairs of obligation and region to `releases/v3.cells`.

### Accept
- `just run tests/acceptance/extensions/rx05-carrier-diamond.cas tests/acceptance/extensions/rx06-reindexing.cas tests/acceptance/extensions/rx07-f9-transport.cas tests/acceptance/extensions/rx10-fixed-execution-question.cas tests/acceptance/extensions/rx09-successor-series.cas` prints five `pass` lines.
- `just run tests/acceptance/extensions/rx09-constant-one-rejection.cas` prints a line that begins with `refused invalid`.
- `just accept` ends with `result: CONSISTENT`.

## T176: Run the four connected computations in one session
Role: integration
Agent: weaker
Budget: 2.5h
Prerequisites: T369
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells, releases/connected-computations.txt
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-007, FR-008, SC-004
Catalogue items: none, infrastructure
Proves: every returned value can be used in the next cell

### Write
Run the four files of `tests/session/connected/` in one session. Their results are

| File | Results in order |
| --- | --- |
| `01-selected-arithmetic.cas` | -12, 144, 144/35, 99/35, 3, then 3, 4 and 1 in ℤ/5 |
| `02-finite-pullback.cas` | 3 elements, then 9 elements in the product of the fibre product with itself |
| `03-matrix-iteration.cas` | (-3, 8, 8), (5, 32, -6), (75, 14, -28) |
| `04-presentation-transport.cas` | 2 + 2y, y + 2, x, x |

Every name of the 17 assertions occurs exactly once in the output. Each file needs at least one completed call of a leaf; `just run --trace .tmp/trace.tsv FILE` writes one line for each call into the named file, with the operation, the input and the backend. A later line uses the stored value of an earlier one and does not compute it again: the trace of the second file contains one call for the fibre product. Record the four commands, their outputs, their traces and the 17 names with `holds` in `releases/connected-computations.txt`; the notebook of v3.119 runs the same files.

Append the rows to `tests/green.txt` and the used pairs of obligation and region to `releases/v3.cells`.

### Accept
- `just run tests/session/connected/01-selected-arithmetic.cas tests/session/connected/02-finite-pullback.cas tests/session/connected/03-matrix-iteration.cas tests/session/connected/04-presentation-transport.cas` prints four `pass` lines.
- `grep -c 'v1\.' releases/connected-computations.txt` prints a number of at least 17.
- `just accept` ends with `result: CONSISTENT`.

## T054: Run the complete corpus of versions 2 and 3
Role: integration
Agent: weaker
Budget: 3h
Prerequisites: T176
Paths: lake-manifest.json, lakefile.lean, leaves.pin, tests/green.txt, releases/v3.cells, releases/v3-corpus.txt
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-001, FR-002, FR-010, SC-003
Catalogue items: none, infrastructure
Proves: one combination of revisions answers all questions, and no question was changed

### Write
Run in one invocation all files whose area in `tests/acceptance/areas.tsv` is not `forms-and-lattices`, all files directly below `tests/spike/`, and all files below `tests/spike/negative/` except `one-sided-formed-quotient.cas`, `noncommuting-affine-triangle.cas`, `nonunit-prime-localization-factor.cas`, `nonfree-local-trivialization.cas` and `nonprimitive-isotropic-reduction.cas`, which belong to version 4. The result is 145 permanent and 93 further assertions that hold, and one refusal for every negative file.

Three further conditions are checked:

1. No sealed file differs from its first commit: `git log --format=%H --follow -- FILE | wc -l` prints `1` for every file of `tests/acceptance/`, or the later commits change the path only (`git log --diff-filter=M --follow -- FILE` prints nothing).
2. The statements with ∑, ∏, ∫ and lim use the one route for binders: `python3 scripts/check_kernel_generic.py` prints `kernel is generic: <n> files` as its last line, so no file of `CasElaborator/` names a single binder.
3. The inclusions of number systems, the progressions with one leading term, a scalar before a set, a submodule stated with ≤ and the polynomial maps of affine space are read as `contracts/dsl.md` states them.

Write `releases/v3-corpus.txt` with the summary lines of the run and the list of the 49 assertions that stay open until v4.46.

Append the rows to `tests/green.txt` and the used pairs of obligation and region to `releases/v3.cells`.

### Accept
- `just run tests/acceptance/extensions/rx10-fixed-execution-question.cas` prints one `pass` line.
- `grep -c '^pass ' releases/v3-corpus.txt` prints a number of at least 37.
- `python3 scripts/check_kernel_generic.py` prints `kernel is generic: <n> files` as its last line.
- `just accept` ends with `result: CONSISTENT`.

## T370: Close the milestone on the further questions
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T054
Paths: scripts/milestones/**, README.md
Formal milestone: lean-categories 016 v3.262
Leaves milestone: lean-cas-dsl-leaves 095 v3.262
Requirements: FR-010, SC-003
Catalogue items: none, infrastructure
Proves: the corpus is one command

### Write
Write `scripts/milestones/v3.115.txt`. For each file it contains the command `$ just test-file FILE` followed by the lines `ok FILE [LEAVES]` that the command prints. The files are the 12 files of the areas `orders-and-automorphisms` and `structures-and-reindexing`, the four files of `tests/session/connected/`, and `tests/category-versions/algebra-v0.cas`. Add to `README.md` the sentence "Of the 287 assertions of the original acceptance corpus, 238 hold; the other 49 are about lattices and forms and are open in version 3."

### Accept
- `just test-milestone v3.115` ends with `milestone v3.115 holds`.
