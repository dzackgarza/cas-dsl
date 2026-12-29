The section below is the sealing task of version 4 that belongs to categories with generated tasks. It gives the files that are sealed since version 1 their rows. The scopes v4.47 and v4.51 have sealing tasks of their own in the records of the same names.

## T248: Add the expected outcomes of the existing files of version 4
Role: test
Agent: weaker
Budget: 1h
Prerequisites: 003 T30590, lean-categories 017 T40008, T40007
Paths: tests/expected.tsv
Formal milestone: lean-categories 017 v4.3
Leaves milestone: lean-cas-dsl-leaves 096 v4.3
Requirements: FR-001, FR-010, SC-001
Catalogue items: none, infrastructure
Category: 031-bil-wform
Proves: the statements that existed before version 1 decide the acceptance of version 4

### Write
Add one row `FILE<tab>OUTCOME<tab>default<tab>-` to `tests/expected.tsv` for each file of the table that has none. The outcome is `pass` for the files of the second column and `refused:invalid` for the files of the third. In the table, `cv/` stands for `tests/category-versions/` and `neg/` for `tests/spike/negative/`; the rows contain the full paths. The scope names the milestone whose tasks make the rows pass.

| Scope | Files with outcome `pass` | Files with outcome `refused:invalid` |
| --- | --- | --- |
| v4.10 | cv/fixed-formed-quotients-v0.cas | neg/one-sided-formed-quotient.cas |
| v4.45 | cv/formed-cokernel-v1.cas | none |
| v4.47 | cv/affine-fibre-maps-v1.cas | neg/noncommuting-affine-triangle.cas |
| v4.51 | cv/fitting-ideal-transport-v2.cas, cv/isotropic-quotient-v2.cas, cv/localization-maps-v3.cas | neg/nonunit-prime-localization-factor.cas, neg/nonfree-local-trivialization.cas, neg/nonprimitive-isotropic-reduction.cas |

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `cut -f1 tests/expected.tsv | grep -c 'fixed-formed-quotients-v0\|formed-cokernel-v1\|affine-fibre-maps-v1\|localization-maps-v3\|fitting-ideal-transport-v2\|isotropic-quotient-v2'` prints `6`.

## Tests that need no separate task

| Task | Subject | Where its work is done |
| --- | --- | --- |
| T249 | integral lattices, discriminant forms and subobjects of modules with a form | T248 adds the rows of the existing files; the generated tests of `034-integral-lattice`, `050-subobjects-bilin-module`, `lattice-genera` and `finite-quadratic-modules` contain a statement for every item |
