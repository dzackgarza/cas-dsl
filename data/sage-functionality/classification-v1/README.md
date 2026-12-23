# Sage parity classification (v1)

This directory owns the canonical mathematical and construction classification
for the pinned snapshot `sage-11.0.beta5-de9e0b233fe5` under the existing
[#19 parity programme](https://github.com/dzackgarza/cas-dsl/issues/19),
[#21](https://github.com/dzackgarza/cas-dsl/issues/21) and
[#23](https://github.com/dzackgarza/cas-dsl/issues/23). It consumes the raw
inventory facts in `../sage-11.0.beta5-de9e0b233fe5/` and never imports the
retired research correspondence manifests or PR branches.

## Artifacts

- `rulings.json`: curated mathematical rulings with statement, hypotheses,
  source/target/parameters/result/next use, accepted declarations at the
  pinned `lean-categories` revision (`ec1ca96e…`), precise missing formal
  questions, and pinned Sage source/observation evidence. Covers #21
  cardinality, morphism index vs enumeration/relative index, Aut/Isom
  bitorsor and codomain-side transporter, underlying forgetful functors,
  forms/lattices (nondegenerate vs unimodular, ordered-basis Gram matrix,
  isometry group = Aut), properties vs chosen presentations, wrong-operation
  defect rule, and #23 `C.Algebras(R)` / monoid-algebra recognition with its
  disconnected-ring counterexample, classifier lifts, module neighbourhood and
  exact hosts/re-observations.
- `formal-questions.json`: precise missing formal inputs assigned to their
  owner (`lean-categories` or `cas-dsl`). Every retained ruling claim either
  cites an accepted declaration or references one of these questions; no
  missing formal statement is represented as accepted.
- `callable-correspondences.json`: versioned many-to-many relation from
  accepted mathematical operations to source rows addressed by stable SHA-256
  inventory IDs and source coordinates. Relations carry the supported input
  fragment and disposition; name equality never merges rows and no category
  bijection is asserted.
- `constructions-classification.json`: mathematical classification of all 17
  loaded functorial construction families (hypotheses, source/target,
  parameters, variance, result data, next use, accepted declarations/formal
  questions) plus every enumerated source class candidate and source
  attachment/receiver variant, each with a disposition (`classified`,
  `classified-framework`, `classified-receiver-variant`,
  `compatibility-only`, `excluded`, or `unresolved-formal-input`). The
  accounting reports 100% disposition coverage of the pinned construction
  surface; framework/docstring-only candidates are explicitly excluded with
  reasons, and pushout `construction()` methods are compatibility-only
  descriptors, not mathematical construction results.
- `observations.json`: re-observed values on the pinned Sage 11.0.beta5 tuple
  for module neighbourhood (`Modules(QQ) is VectorSpaces(QQ)` while
  `Modules(QQ, dispatch=False)` names Bimodules, `VectorSpaces(QQ)` keeps
  `QQ`, noncommutative `FreeAlgebra`/`MatrixSpace` with `rs != sr`, twisted
  nonsymmetric `QQ(i)` right action with `i·1 = i != 1·i = -i`), cardinality
  (`Set(GF(2)) = 2`, `Set(VectorSpace(GF(2),3)) = 8 = 2^3`, finite modules),
  index (`N.index_in(N)=1`, diag(2,3) image index 6, `A2_in_A1=12/7`,
  `A1_in_A2=7/12`, proper field subspace `+Infinity`, enumeration rank
  re-observation), forms/lattices, Aut/Isom asymmetric fixture, and exact
  construction hosts/re-observations (`Cellular`, `Stratified`,
  `Supercocommutative`, `Supercommutative`, `WellGenerated`,
  `UnitalAlgebras` vs `Algebras`, `FunctionFields`, `Groupoid`,
  `KahlerAlgebras`, `MatrixAlgebras`, `DivisionRings`, distributive hosts,
  `FiniteDimensional` dotted receiver evidence).
- `fixtures.json`: explicit assertions over `observations.json` plus the
  mathematical specimens (F_2 underlying-set cardinality, asymmetric Aut/Isom
  actions, and the monoid-algebra connected-base counterexample proof).
- `accounting.json`: exact inventory counts, classification coverage, the
  construction-surface accounting and the remaining gaps. It records explicitly
  that full per-row classification of every source-observed row is not
  claimed, that unresolved inventory files/bindings remain completeness
  blockers, and that #22 execution is not delivered.

## Monoid-algebra clarification

The monoid-algebra functor `R[-] : Mon -> Bialg_R`, its left adjoint and its
evaluation counit exist generally for a commutative ring `R`. The stronger
essential-image recognition via the group-like adjunction/counit requires a
nonzero connected coefficient ring (no nontrivial idempotents), with the
integral-domain hypothesis as a Mathlib-covered specialization. Over
`R = F_2 × F_2` and `M = C_2 = {1, t}`, with `e=(1,0)`, `f=(0,1)`,
`x = e[1] + f[t]` is group-like and not a basis element, and
`[x] - e[[1]] - f[[t]]` lies in `ker c_B`, so `R[M]` is in the essential
image while the counit is not an isomorphism. Functor/adjunction existence is
not conflated with recognition, and arbitrary commutative rings are not
restricted to integral domains for monoid-algebra computation. The exact
formal obligation is `FQ-MONOID-ALGEBRA-RECOGNITION`.

## Historical construction anchors

The historical Sage 10.9 census regression anchors from #20 are 17
functorial-construction classes, 193 related rows, 148 attachments and 74
categories in its separate research enumeration. This pinned Sage 11.0.beta5
snapshot has 17 loaded functorial-construction classes (anchor preserved);
its raw observer deliberately uses its own source/class/attachment extraction
(31 source class candidates, 89 source attachments, 99 `category_sample()`
instances) and does not import the retired 10.9 research manifest. The
difference is version drift plus the explicit raw-observation boundary, and
all 17 loaded families, every 11.0 source candidate and every attachment are
disposed in `constructions-classification.json`.

## Coverage and remaining gaps

- Construction classification coverage is complete for the pinned
  construction surface as accounted above.
- Named #21/#23 mathematical rulings and their callables are classified with
  accepted declarations or formal questions and pinned evidence.
- Classification of every remaining source-observed inventory row is **not**
  claimed; `accounting.json` reports the explicit unclassified backlog.
- Inventory completeness is governed by the snapshot's `counts.json`
  `completeness.blockers` (unknown parser files/runtime modules and
  unreconciled runtime bindings remain blockers where present), never by
  ignoring them.
- #22 execution, full B0 K1–K14 execution and Sage computation provenance are
  **not delivered or claimed** here. The full original #19–#23 scope remains
  owned by those issues.

## Regeneration and checks

```sh
PYTHONPATH=scripts python3 scripts/build_sage_classification.py \
  --snapshot data/sage-functionality/sage-11.0.beta5-de9e0b233fe5
PYTHONPATH=scripts python3 scripts/check_sage_parity.py --self-test
```

`build_sage_classification.py` fails loudly if an inventory row or
construction candidate is missing; `check_sage_parity.py` validates the
artifacts, fixtures, exact-host observations and negative controls.
