# Independent recovery of the original mathematical spike

These source questions supplement, rather than edit, the 32 permanent and
extension files. Their sources are the [original mathematical specification](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb11/SPEC.md),
the [early executable spike](https://github.com/dzackgarza/lean-cas-dsl/blob/a69aeb8/tests/test_e2e.py),
and the [archived spike inventory](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md).
The test IDs identify the corresponding inventory questions. The inventory
is not a source of mathematical authority; the expected relations below
are independent mathematics. The category-version specifications identify
the required interfaces; the [DSL contract](../../specs/001-categorical-research-language/contracts/dsl.md#recovered-spike-notation-and-declared-interfaces)
fixes additional required forms. These files are normative source acceptance
to execute through the eventual common checked runtime, not a report of
already executed behavior.

## Mathematical justification of the supplemental questions

- Arithmetic and factorizations: the Euclidean gcd of 0 and -7 is 7.
  The identities -12 = -1 times 2 squared times 3 and
  360 = 2 cubed times 3 squared times 5 give the normalized integer
  factorizations; 2, 3 and 5 are prime. Negative seven is prime as an integer
  element because it is a unit multiple of 7. Zero and units are not prime
  elements. For the large Mersenne prime, use the independent Lucas–Lehmer
  theorem (Mathlib.NumberTheory.LucasLehmer): for odd prime p, let
  M = 2^p - 1, s_0 = 4 and s_(j+1) = s_j^2 - 2 mod M. M is prime iff
  s_(p-2) = 0. Trial division by 2, 3, 5, 7, 11 proves 127 prime.
  The recurrence for p=127 gives residue 0 (checked by integer modular
  arithmetic independently of the CAS under test). The other arithmetic
  assertions follow by direct integer/rational calculation and reduction
  modulo the selected modulus.
- Finite sets and rankings: extensional equality and subset relations
  follow from their displayed extents; the bounded progression has exactly
  (last-first)/step + 1 elements. One leading term selects step one:
  {1,...,4} is {1,2,3,4}, and {5,...} consists of the naturals from five
  upward. A scalar before a set denotes the image of the set under
  multiplication by the scalar, so 3·{1,2} is {3,6} and 2ℕ omits one.
  Equality of two sets needs the selected inclusion in each direction:
  −1 is an integer and not a natural number, so ℕ = ℤ is false.
  For a finite set of n distinct elements
  a subset is uniquely its n Boolean membership choices. Empty finite
  sums/products use the identities of the *selected* additive/multiplicative
  structures. Countable polynomial sets are countable unions of finite
  powers of the countable coefficient set, with a countably infinite subset
  of constants. Matrix cardinality over Z/3 is 3^4. The selected integer
  and rational rankings use Mathlib Denumerable.ofNat, not arbitrary
  countability or an engine's default ordering. The pinned shared image's
  Mathlib.Data.Rat.Denumerable evaluation returned
  [0,-1,1,-2,2] and [0,-1,-1/2,1,1/2] respectively for indices 0 through 4.
  Their inverses are Mathlib's corresponding rank maps. The atom ℤ carries
  no selected ranking, so the original line ℤ[3] is rejected.
- Exact real and complex values: the stated real radicals are characterized
  by their squares and nonnegativity. The original explicitly selected
  principal complex branch on −4 is retained under its explicit map.
  Under the current owner correction
  ([#28](https://github.com/dzackgarza/cas-dsl/issues/28#issuecomment-7709540510)),
  the unqualified complex root multiset of −4 is {2i,−2i}, and of −3 is
  {i√3,−i√3}, with both roots simple: X²+a=(X−i√a)(X+i√a) in ℂ,
  and the two factors have distinct roots for positive a. The root of
  X² at zero has multiplicity two. The protected
  [real negative radical](negative/negative-real-radical.cas) and
  [unselected scalar complex radical](negative/unselected-complex-radical.cas)
  fail mathematical admission, before dispatch; real totalization or
  silently selecting a branch is not acceptance. The positive
  [algebraic controls](exact-algebraic.cas) retain all earlier real,
  approximation and inclusion continuations. Irrationality of sqrt(2) follows
  from parity in a reduced rational fraction; a nonzero imaginary part
  excludes membership in the included reals. An approximation is a choice
  of rational q with actual error below the selected positive tolerance,
  not a predetermined decimal. Its exact source and rational error bound
  are retained. Density of rationals in reals gives existence; compare
  the actual returned q against the independent inequality.
- Functions, subsets, polynomial arithmetic: the image of doubling is
  the even naturals. Equality of maps is extensional: t^5 and t are
  different polynomials over ℤ/5 and the same function on ℤ/5, since
  a^5 = a for each of its five elements. The displayed finite bounds and constant images follow
  by arithmetic and extensionality. Polynomial identities follow by
  coefficient multiplication. The cubic factors as (x-1)(x^2+x-1),
  the degree-five polynomial as (x-1)(x^2-2)(x^2+1).
  The quadratics have nonsquare discriminants over the rationals; the
  displayed complex roots follow from the quadratic formula. The factor
  and root results retain their respective normalization and multiplicity
  data. In particular the original roots() of (x-1)^2 has two occurrences;
  its distinct support has cardinal one. Equality of the multiset to the
  simple singleton is false. A polynomial unit is a constant
  unit *in the polynomial ring*. With the selected normalization (positive
  integer primes, monic factors over fields and positive leading coefficient
  over the integers), the factorization units of 2x^2-2 over Q and -2x-2
  over Z are 2 and -1.
- Modules: for the actual quotient homomorphism q: Z -> Z/n, the restricted
  regular module is killed by r iff q(r)=0, since applying r to the class
  of one detects q(r). Its annihilator is the principal ideal (n), not
  the scalar n; its carrier has n residue classes. Its rank over ℤ is
  zero, because n kills every element, so no element is linearly
  independent. Set equality compares
  this carrier via the selected underlying-set action. Bare equality
  inserts no functor. A four-element set carries the non-isomorphic group
  structures of ℤ/4 and (ℤ/2)², so it determines no module: the bare
  equality of the module with its set of residues is false, its negation
  is true, and the explicit set comparison is true. Equal objects of one
  category have equal cardinals: ℤ/2 has two elements and ℤ/4 has four,
  so their equality in the cyclic modules is false.
- Linear algebra: the plane W is exactly c=a+b, since its displayed
  generators are independent and span those triples. This proves the
  kernel equality, changed-basis equality, the strict non-equality and
  containment tests. The original subobject ascription
  span_QQ{w₁, w₂} \leq ℚ³ in Mod(QQ) declares the same plane as a
  subobject of ℚ³, of dimension two; QQ-Mod is an alias of Mod(QQ).
  The selected map fh has matrix rows (2,3,1),
  (1,-1,0),(-1,0,3) and determinant -16; its kernel is zero and its
  image is all Q^3. Direct substitution gives its two applications to
  the first basis vector and phi after fh. The other matrix assertions
  follow by multiplication, the determinant formula and the trace and
  characteristic polynomial definitions. These are exact finite-dimensional
  computations, not requirements to enumerate infinite vector spaces.
- Differentiation and series: over a field of characteristic zero, a
  polynomial has zero derivative exactly when every positive-degree
  coefficient is zero.
  Thus the derivative's kernel is the actual constant submodule. The
  displayed primitive differentiates to f; all primitives differ by
  rational constants. Translation identifies that affine coset with Q;
  prescribing its value at zero picks a unique primitive. Sine has
  subsequences with values 1 and -1 at arguments tending to positive
  infinity, so it has no such limit. The Taylor coefficients follow from
  the derivatives of exp and sin at zero divided by factorials; equality
  after truncation means equality of coefficients below the selected degree,
  not equality of entire infinite series. The generating series has
  coefficients n^2 by its definition. The coefficientwise rational-to-real
  map is injective; the constant series sqrt(2) witnesses failure of reverse
  containment.

Containments of number systems and their polynomial or series extensions use
the actual selected inclusions into a common ambient. The image of the
integers in a residue ring is a quotient, not an embedding: every map from
ℤ to the five residue classes sends two of the integers 0,…,5 to one class,
so no monomorphism ℤ → ℤ/5 exists and ℤ ⊆ ℤ/5 is false. Membership of a
subset in a smaller power object uses its direct image under the selected
ambient inclusion. Decide nonmembership and noninclusion from the selected
family of canonical monomorphisms. A missing implementation of a selected
map is not absence of the map.

## Protected negative cells

Run each file in negative/ separately with the real applicable catalogue
and providers. These prescribe admission or selection rejection, not a
mathematical value such as zero or an execution gap in a valid operation.

| File | Expected outcome |
| --- | --- |
| non-generating-cyclic-point.cas | Reject the supplied point as a cyclic generator: multiplication by one and three agree at 2 mod 4 but not at 1. |
| non-descending-cyclic-map.cas | Reject the generator-image map: the relation 2 of the source does not kill the target point 1 mod 4. |
| scalar-as-algebra.cas | Reject the scalar point as an object of the selected category of complex algebras; no chosen algebra structure is specified by that scalar. |
| invalid-finite-topology.cas | Reject the exact family at mathematical admission: the union {0,1} of two declared opens is absent. Do not generate a topology from it. |
| noncontinuous-identity.cas | Reject the proposed continuous arrow: the inverse image of the Sierpiński open singleton is not open in the indiscrete source. |
| non-equalizing-topology-factor.cas | Reject the identity factor of a continuous equalizer: both arrows are continuous but disagree at 0. |
| noninjective-fixed-subset-action.cas | Reject the proposed fixed-cardinality subset action: its map identifies distinct source elements and is not a mono. |
| noninjective-zero-subset-action.cas | Reject the same nonmono at arity zero after both singleton-family assertions succeed; a well-defined map on those families does not admit the supplied source arrow. |
| nonunital-monoid-map.cas | Reject the supplied multiplication-preserving constant map: it sends the selected unit to the absorbing nonunit. |
| monoid-algebra-antipode.cas | Reject the antipode request: the selected absorbing idempotent is group-like but not invertible, so this bialgebra cannot be Hopf. |
| singular-inverse.cas | Rejection of the demanded inverse: the matrix does not admit the required units refinement. |
| vector-product.cas | Rejection of multiplicative fold on the selected ordinary vector-space structure, which has only the relevant additive operation. |
| nonconvergent-limit.cas | The required convergence domain is not admitted; no limit computation returns a real value. |
| core-inverse-endpoints.cas | Reject the inverse with source C rather than B, even though both have two elements. No core map is admitted. |
| core-noninverse-maps.cas | Reject the correctly typed bijections: both composites exchange the two points rather than fix them. No core map is admitted. |
| noncommuting-slice-triangle.cas | Reject the identity of the common carrier as a map between the selected different arrows over B: q ∘ id ≠ p, already at point 0. No slice map is admitted. |
| noncommuting-coslice-triangle.cas | Reject the identity of the common carrier under A: id ∘ i ≠ j at point 1. No coslice map is admitted. |
| non-coequalizing-slice-factor.cas | Reject the identity of the target slice object as a coequalizer factor: its composites with the parallel maps differ at 0. |
| non-equalizing-coslice-factor.cas | Reject the identity of the source coslice object as an equalizer factor: the parallel composites differ at 1. |
| noncommuting-affine-triangle.cas | Reject the carrier identity over Spec ℚ[t]: the two structure arrows have pullbacks t↦x² and t↦x, which disagree in ℚ[x]. No relative scheme map is admitted. |
| nonconstant-quotient-descent.cas | Reject the identity on Fin(4) as a descent through the quotient identifying 0, 1 and 2: id ∘ a ≠ id ∘ b. No factor is admitted. |
| nonpointed-identity.cas | Reject the identity between distinct marked points of the same carrier: id(X) ∘ x ≠ y. No pointed map is admitted. |
| non-coequalizing-pointed-factor.cas | Reject the valid pointed identity as a coequalizing factor: the two nonzero maps disagree at 0, although both preserve the chosen marks. |
| nonstabilizer-point.cas | Admit the ambient permutation (b d) first; reject its lift through the selected stabilizer of b, even though it fixes a. |
| missing-stabilizer-functor.cas | Reject Stab(Xp) at reading: the actual functor parameter U of the generic construction is missing. |
| invalid-metric-triangle.cas | Reject the supplied exact distance: 3>1+1. Do not admit a repaired shortest-path metric. |
| expansive-metric-map.cas | Reject the carrier identity from distance 1 to distance √2; its continuous underlying map is not a nonexpansive arrow. |
| noninjective-metric-subspace.cas | Reject the selected map collapsing two distinct points; the pulled-back distance would not separate them. |
| metric-factor-outside-subspace.cas | Reject the factor of a valid constant nonexpansive map whose image is outside the selected subspace. |
| non-equalizing-metric-factor.cas | Reject the identity factor of a metric equalizer: the source arrows are valid but the cone equation fails at 1. |
| non-coequalizing-action-factor.cas | Reject an equivariant identity that does not identify translation by 2 on the regular C₄ action. |
| non-equivariant-restricted-map.cas | Reject the carrier identity from the restricted trivial to the restricted regular action: 1 acts differently at 0. |
| nonfree-transitive-action.cas | Reject the regular C₂ action restricted along C₄→C₂ as a C₄-torsor: 0 and 2 both fix 0. |
| empty-action-torsor.cas | Reject the empty action as a torsor despite the invertible empty action comparison. |
| non-degree-preserving-map.cas | Reject the linear map sending degree zero into the nonzero degree-one summand. |
| invalid-module-action.cas | Reject the proposed C₂ action whose generator acts by multiplication by two on the integral line. |
| non-equivariant-module-map.cas | Reject the coefficient identity between the trivial and negation actions on the same integral line. |
| non-even-map.cas | Reject the same parity-changing map in the actual ℤ/2-graded category, not the underlying module category. |
| nonfiltered-identity.cas | Reject the underlying identity from the 2ℤ flag to the 4ℤ flag: it does not preserve the selected degree-zero term. |
| invalid-cochain-differential.cas | Reject consecutive identities with nonzero composite. |
| noncommuting-cochain-map.cas | Reject the identity component family between differentials 2 and 4. |
| noncycle-class.cas | Reject 1 as a cycle of integral doubling in degree zero; no quotient-class call. |
| nonfree-resolution.cas | Reject the identity augmentation on the nonfree degree-zero module ℤ/2 as a free resolution. |
| non-quasi-isomorphic-resolution.cas | Reject the zero augmentation of the finite free doubling complex despite its free terms. |
| noncontractible-acyclic-complex.cas | Reject a proposed contraction of the selected acyclic presented augmentation cone: its degree-zero equation would split reduction ℤ→ℤ/2. |
| noncomposable.cas | The selected intermediate objects do not agree; no composite map is formed. |
| outside-domain.cas | The argument is outside the selected finite domain. |
| nonpositive-tolerance.cas | The required positive rational tolerance is not admitted. |
| nonassociative-semigroup.cas | The supplied flip table fails associativity, as proved in the finite algebraic structure section of the DSL contract. |
| unselected-enumeration.cas | Indexing requires a selected ranking; an unordered set literal supplies none. |
| unranked-integers-index.cas | The atom ℤ denotes the integers with no selected ranking, and the numeral 3 is no indeterminate. Reject ℤ[3]; do not select an enumeration. RankedIntegers()[3] in enumeration.cas is the valid question. |
| integer-module-dimension.cas | The restricted regular module is a ℤ-module, and ℤ is not a field. No dim at that receiver; do not answer with the rank 0 or with the cardinal 4. The rank in modules.cas is the valid question. |
| mixed-ambient-union.cas | No selected common ambient with the required inclusions for the integers and their subsets. Reject the untyped union; do not infer a disjoint union or a new ambient. |
| nonprogression-ellipsis.cas | The leading terms 0, 2, 5 have the differences 2 and 3, so they begin no arithmetic progression. Reject the literal; do not select a step. |
| scalar-krull-dimension.cas | The point 3 of ℤ is not a commutative-ring object. No Krull-dimension operation at that receiver; do not fabricate a ring structure. |
| complex-to-real-approximation.cas | The specified nonreal point does not lie in the selected included real line; no real approximation request is admitted. The complex approximation in ceiling-recovery.cas is a separate valid question. |
| negative-real-radical.cas | Reject sqrt(−3) in the real square-root reading: no real y has y²=−3; fail mathematical admission before dispatch, not by totalization to zero. |
| unselected-complex-radical.cas | Reject sqrt(−3) as a scalar complex root: the unqualified radical has the complex root-multiset reading, not a selected principal branch; no scalar admission. |

The existing session controls and extension negative tests remain required.
For well-posed computations use the original actual leaf calls, including
continuations; for negative admission do not dispatch an inadmissible call.
Formal admission must be proved or decided by the accepted declarations,
not by treating an untrusted computational answer as a Lean proof.

The full historical notebooks and tests also specify user-facing display,
canonical-map discovery, diagnostics, session behavior, additional spellings
and extension behavior. Their requirements are retained in the source
language contract and the independent live notebook/extension acceptance.
Do not reintroduce the archived implementation or its local category model.


## Original ceiling recovery

[ceiling-recovery.cas](ceiling-recovery.cas) recovers the mathematical questions
X01–X18 of the original inventory, with the complete result projections where
a former one-line request hid dependent data. The historical refusal itself
does not waive the valid admitted workload. A formal power series over ℤ is
an arbitrary sequence of integer coefficients, so the cardinal of ℤ[[t]] is
ℵ₀^ℵ₀ = 2^ℵ₀. The polynomial map of affine three-space over ℚ is the
morphism over Spec ℚ given by its three components; a rational point maps to
their values at that point. The matrix characteristic
polynomial uses trace 0 and determinant 3 modulo five; x⁵−1 has five distinct
complex roots because its derivative 5x⁴ has no common root with it. The
large square bound counts the closed integer interval [-100000,100000].
A subset of the 5000-element residue set is determined by its 5000 binary
membership choices, so the cardinality is 2^5000 without enumerating subsets.
For the finite series observation the coefficient is (-1)^19/39!, and the
quotient by (t^40) preserves the degree-39 coefficient because every series in
that ideal has zero coefficient below degree 40. The complex approximation is
a selected rational-coordinate point of the fibre, not an exact replacement
of the source; its reported positive rational error bound must satisfy the
independently specified relation. The original mixed-type union example
does not force a union in unrelated ambients: the integer-union reading is
well-typed, whereas a union of a powerset and the original set needs an
actual common ambient and its inclusions.

The [unrealized encoded position](negative/unrealized-encoded-position.cas) must reject index 0 of the selected encoding with image {2,5}; the [noninjective encoding](negative/noninjective-encoding.cas) rejects the duplicate-image graph at mathematical admission. The [positive sparse-position continuation](../category-versions/finite-encoded-positions-v0.cas) checks the actual position image and both inverse equations. Neither rejection is a missing-provider outcome.

The [nonmonotone enumerated map](negative/nonmonotone-enumerated-map.cas) must reject the reversal of an increasing selected ranking before dispatch, although it is an actual all-function EnumeratedSets arrow. The [positive ordered-rankings continuation](../category-versions/ordered-cardinals-ordinals-v0.cas) admits that reversal between opposite rankings, tests the noninjective monotone composite along both carrier routes and applies order type to the actual core comparison.

The [finite linear-order control](../category-versions/finite-linear-orders-v0.cas) admits the empty order and a relabeled chain, preserves a noninjective monotone composite under the actual carrier comparison and duality, and rejects [a nontotal partial order as a linear order](negative/non-total-linear-order.cas). The ordinary finite order controls `negative/invalid-partial-order-table.cas` and `negative/nonmonotone-order-map.cas` must fail mathematical admission, not backend execution: the supplied table is not transitive and the supplied map is not monotone, respectively. Their positive continuation is `../category-versions/finite-partial-orders-v0.cas`. The same continuation exercises the selected induced subposet and distinguishes a bijective monotone map from an order isomorphism; `negative/order-isomorphism-not-reflecting.cas` rejects its inverse as a monotone arrow and `negative/order-factor-outside-image.cas` rejects a factor outside the selected image. The [non-equalizing order factor](negative/non-equalizing-order-factor.cas) rejects a valid monotone map that fails the selected equalizer equation. The [non-coequalizing order factor](negative/non-coequalizing-order-factor.cas) rejects the identity on the four-chain as a proposed quotient factor.

The selected ring localization control `negative/nonunit-localization-factor.cas` must reject the universal factor at mathematical admission: the map ℤ→ℤ/5 sends the inverted 5 to zero in a nonzero ring. Its positive control is `../category-versions/localization-maps-v0.cas`. At @3, `negative/nonunit-prime-localization-factor.cas` must admit both selected primes, projections, the source inverse and the target nonunit assertion, then reject the factor as mathematically invalid at the selected prime (x): x−1 is a unit in the source localization but maps to y² in the target maximal ideal (y). The matching positive contraction and factor use `../category-versions/localization-maps-v3.cas`.

The selected local-trivialization control `negative/nonfree-local-trivialization.cas` must reject the proposed free comparison at mathematical admission: over the dual numbers the residue module has one-dimensional fibre but nonzero annihilator. Its positive and predicate controls are `../category-versions/fitting-ideal-transport-v2.cas`.

The internal Hom control `negative/wrong-internal-hom-endpoint.cas` rejects a precomposition arrow whose target is not the selected Hom source, before dispatch; the positive continuation is `../category-versions/internal-hom-v1.cas`.

The handed-module controls `negative/unbalanced-twisted-tensor.cas` and `negative/non-bimodule-identity.cas` reject, before dispatch, ordinary multiplication as a balanced rule on two conjugate-twisted modules and the carrier identity as an arrow from the twisted to the regular bimodule. The positive continuation in `../category-versions/ordinary-structured-algebra-v0.cas` checks the actual balanced factor and both inverse equations.

The finite group-limit controls `negative/non-equalizing-group-factor.cas` and `negative/noncompatible-group-pullback-factor.cas` reject incompatible factors at mathematical admission. Execute the positive `../category-versions/finite-group-limits-v0.cas` with the same selected maps, including the non-epi pullback and both inverse comparisons.

The finite coset controls `negative/nonnormal-group-quotient.cas` and `negative/noninvariant-coset-factor.cas` reject at mathematical admission the group quotient by a nonnormal subgroup and the set-map factor that separates two elements of the same right coset. Execute the positive `../category-versions/finite-cosets-v0.cas` with both coset sides, double-coset projections and actual factors. The separate `negative/noncoequalizing-group-factor.cas` rejects sign as a factor of the group coequalizer of a transposition subgroup inclusion and the trivial map: sign is nontrivial on the transposition. The coequalizer itself exists and is trivial, as tested in `../category-versions/free-algebraic-constructions-v0.cas`.

The ordinary fixed-value formed quotient must reject [one-sided-formed-quotient.cas](negative/one-sided-formed-quotient.cas): the parallel formed maps are valid but their relation is not in both radicals, so the fixed-value cocone does not exist. The positive [fixed-formed-quotients-v0.cas](../category-versions/fixed-formed-quotients-v0.cas) checks the actual distinct radical inclusions and quotient factors.

The [nonprimitive lattice reduction](negative/nonprimitive-isotropic-reduction.cas) rejects a nonsaturated isotropic embedding at mathematical admission; the literal formed quotient in [isotropic-quotient-v2.cas](../category-versions/isotropic-quotient-v2.cas) retains its order-two radical class. A primitive line of divisibility two still admits lattice reduction.

The [nonannihilating symmetric extension](negative/nonannihilating-symmetric-extension.cas) rejects the proposed linear map from the order-two module to the underlying integral polynomial algebra taking the generator to 1, before extending it to an algebra map. Its positive controls are in [module-powers-v1.cas](../category-versions/module-powers-v1.cas).

The [nonlinear divided-square admission](negative/nonlinear-divided-square.cas) rejects a linear map taking an order-two generator to its order-four universal divided-square point. The positive [module powers control](../category-versions/module-powers-v1.cas) admits the homogeneous point and the actual induced linear degree map instead.

The [nonimage mono factor](negative/nonimage-mono-factor.cas) must reject
at mathematical admission: the supplied injection omits the value 2 of
the map, although its domain has the cardinality of the image. The positive
[finite quotient continuation](../category-versions/finite-quotient-actions-v0.cas)
uses the actual image and both factors of a differently labeled mono.

The [noncommuting subobject square](negative/noncommuting-subobject-square.cas) must reject the two identity components between different singleton inclusions: the square does not commute.

The [noncommuting subquotient span](negative/noncommuting-subquotient-span.cas) must reject: its quotient square commutes, but its ambient component sends an included point outside the selected image.

The [uncountable refinement](negative/uncountable-refinement.cas) must reject countability of the actual real carrier with mathematical negative evidence before leaf dispatch, once the later real-carrier domain is admitted; not a missing-realization or unknown result. The finite countability introduction does not depend on this later real domain.

The [zero source base power-map control](negative/zero-source-base-power-map.cas) admits both input cardinal inequalities but rejects the proposed arrow operation at mathematical admission, not by dispatch: its hypothetical endpoints are 1 and 0. The positive arithmetic and ordinal-to-cardinal arrow continuations are in [ordered-cardinals-ordinals-v0.cas](../category-versions/ordered-cardinals-ordinals-v0.cas).

The [noncomposable singleton cells](negative/noncomposable-singleton-cells.cas) must reject vertical composition of two Id⇒P cells at checked reading, before provider dispatch. Their horizontal composite is valid and has component x↦{{x}}; the [finite endofunctor control](../category-versions/finite-endofunctors-v0.cas) checks that component, the actual pointwise universal maps and the exponential adjunction. The [List control](../category-versions/list-functor-actions-v1.cas) belongs to Endofunctors(Sets)@1 with Sets@2, not the finite frontier.

The [noncoequalizing abelian factor](negative/noncoequalizing-abelian-factor.cas) rejects the identity of the rank-two free abelian target as a factor of the quotient by twice the sum of its selected generators, at mathematical admission. The [mixed quotient control](../category-versions/mixed-abelian-coequalizer-v0.cas) exercises actual descent and inverse comparison to the chosen mixed coproduct at AbelianGroups@0 with Modules@1.

The [nonequalizing mixed abelian factor](negative/non-equalizing-abelian-factor.cas) rejects the identity of C₂⊕ℤ as a factor of two distinct parallel maps to C₄. The [mixed equalizer control](../category-versions/mixed-abelian-equalizer-v0.cas) checks the actual inclusion and inverse comparison with the free summand.


The restored [zero-divisor coefficient root control](polynomials.cas)
follows the archived [August 6 correction](https://github.com/dzackgarza/lean-cas-dsl/commit/97b285a389a7b4c43c0266eb544e58c2360a4004).
In ℤ/8, the four odd classes square to 1; even classes square to 0 or 4.
Each odd root a is simple, since divisibility of the monic degree-two
polynomial X²−1 by (X−a)² would force equality with that monic polynomial,
whose linear coefficient −2a is nonzero modulo 8. Thus the root
multiset has total multiplicity four, not two. For infinite-support
domains the pointwise definition is still meaningful: in ℚ×ℚ, the
nonzero polynomial (1,0)X vanishes at every (0,b). Do not infer finite
support, splitting, or a degree-bound on total root multiplicity merely
from the availability of an integral-domain root API.
