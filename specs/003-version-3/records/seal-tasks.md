The section below is the sealing task of version 3 that belongs to categories with generated tasks. It gives the files that are sealed since version 1 their rows. The other sealing tasks of the earlier task list are absorbed, as the table at the end records. The scopes v3.113, v3.115, v3.118 and v3.119 have sealing tasks of their own in the records of the same names.

## T244: Add the expected outcomes of the existing files of version 3
Role: test
Agent: weaker
Budget: 2h
Prerequisites: 002 T20488, lean-categories 016 T30001, T30001
Paths: tests/expected.tsv
Formal milestone: lean-categories 016 v3.3
Leaves milestone: lean-cas-dsl-leaves 095 v3.3
Requirements: FR-001, FR-010, SC-001
Catalogue items: none, infrastructure
Category: infinite-sets
Scope: v3.11
Proves: the statements that existed before version 1 decide the acceptance of version 3

### Write
Add one row `FILE<tab>OUTCOME<tab>default<tab>-` to `tests/expected.tsv` for each file of the table that has none. The outcome is `pass` for the files of the second column and `refused:invalid` for the files of the third. In the table, `cv/` stands for `tests/category-versions/`, `sp/` for `tests/spike/` and `neg/` for `tests/spike/negative/`; the rows contain the full paths. The scope names the milestone whose closing tasks make the rows pass. Until then the audit prints a gap for a line that needs a region without a claim.

| Scope | Files with outcome `pass` | Files with outcome `refused:invalid` |
| --- | --- | --- |
| v3.53 | cv/scalar-change-v1.cas, cv/module-powers-v1.cas | neg/nonlinear-divided-square.cas |
| v3.62 | none | neg/scalar-as-algebra.cas, neg/scalar-krull-dimension.cas, neg/non-bimodule-identity.cas, neg/nonannihilating-symmetric-extension.cas, neg/unbalanced-twisted-tensor.cas |
| v3.74 | cv/complex-cones-v0.cas, cv/complexes-v0.cas, cv/graded-filtered-v0.cas, cv/group-algebra-v0.cas, cv/group-modules-v0.cas, cv/monoid-algebra-v0.cas, cv/ordinary-structured-algebra-v0.cas | neg/invalid-cochain-differential.cas, neg/invalid-module-action.cas, neg/monoid-algebra-antipode.cas, neg/non-degree-preserving-map.cas, neg/non-equivariant-module-map.cas, neg/non-even-map.cas, neg/non-quasi-isomorphic-resolution.cas, neg/noncommuting-cochain-map.cas, neg/noncontractible-acyclic-complex.cas, neg/noncycle-class.cas, neg/nonfiltered-identity.cas, neg/nonfree-resolution.cas, neg/nonunital-monoid-map.cas |
| v3.85 | cv/finite-topology-maps-v0.cas | neg/invalid-finite-topology.cas, neg/non-equalizing-topology-factor.cas, neg/noncontinuous-identity.cas |
| v3.94 | cv/affine-integer-images-v4.cas | none |
| v3.113 | cv/finite-topology-v0.cas, cv/finite-metric-maps-v0.cas, sp/finite-sets.cas, sp/functions.cas, sp/polynomials.cas, sp/exact-algebraic.cas, sp/calculus-series.cas | neg/negative-real-radical.cas, neg/unselected-complex-radical.cas, neg/complex-to-real-approximation.cas, neg/nonpositive-tolerance.cas, neg/nonconvergent-limit.cas, neg/expansive-metric-map.cas, neg/invalid-metric-triangle.cas, neg/metric-factor-outside-subspace.cas, neg/non-equalizing-metric-factor.cas, neg/noninjective-metric-subspace.cas |

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `awk -F'\t' '$1 ~ /^tests\/spike\/negative/ && $2 != "refused:invalid"' tests/expected.tsv | wc -l` prints `0`.

## Tests that need no separate task

| Task | Subject | Where its work is done |
| --- | --- | --- |
| T245 | graded, filtered and super modules, complexes, group modules, bialgebras | T244 adds the rows of the existing files; the generated tests of `076-bialgebras-and-hopf-algebras`, `078-graded-modules` to `081-complexes-modules` and `084-group-modules` contain a statement for every item |
| T246 | schemes, schemes over a ring, Hausdorff topological commutative monoids | T244; generated tests of `036-schemes`, `037-schemes-over-ring` and `038-hausdorff-topological-commutative-monoids` |
| T273 | topological spaces of finite sets | T244; generated tests of `082-topological-spaces` |
