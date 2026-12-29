# Milestone v5.515: Every documented name of Sage has a decision
Deliverable: A table assigns every row of the inventory of the newest Sage release to items of the catalogue or gives the reason why it is not mathematics, and a second reading of 280 rows confirms it.
Inspect: `python3 scripts/sage_parity.py report`; `python3 scripts/sage_parity.py open` prints nothing; `python3 scripts/sage_parity.py compare` prints `0 differences`.
Acceptance: just test-milestone v5.515

Sage documents each of its functions and methods. A list of them is a static fact about the source, and the comparison with this project is a comparison of two texts: no Sage is started. `data/sage-functionality/` has the inventory of Sage 11.0.beta5 with a classification of its 131,904 rows. The catalogue in `specs/012-category-interfaces/` of lean-categories has since assigned the mathematical capabilities behind these rows to its items. With both, the state is:

| Rows of the inventory | Number | State |
| --- | --- | --- |
| operations, by one of 371 capabilities that an item of the catalogue names in its line `from:` | 53,168 | assigned |
| operations of 15 other records whose name begins with `reconnaissance.`: plotting, interfaces, databases, printing, packages | 4,074 | not mathematics |
| methods and classes of the category framework | 2,381 | assigned or excluded in the catalogue |
| names that stand for another row | 24,286 | decided by that row |
| excluded rows | 44,799 | decided |
| public rows without a record, by one line each in `data/sage-functionality/decisions.tsv` | 1,449 | decided |
| rows without a record whose name begins with an underscore, by rule 6 of T397 | 1,747 | decided |

One further capability, `sets.typed-python-carriers`, is excluded in the catalogue as class machinery. The program `scripts/sage_parity.py` computes the state of every row. At 11.0.beta5 it reports 71,315 rows with an item, 60,589 excluded rows and no open row. The 1,449 lines of `decisions.tsv` are:

| Areas | Rows | `item` | `follows` | `excluded` |
| --- | --- | --- | --- | --- |
| `libs` | 450 | 158 | 187 | 105 |
| `rings`, `geometry` | 369 | 205 | 24 | 140 |
| the 28 others | 630 | 217 | 15 | 398 |

The 643 excluded rows are 230 of test modules and test helpers, 236 `infrastructure`, 108 `binding` and 69 `presentation`. The catalogue has 20 items that state the mathematics of rows for which it had no item before, among them `dynamical-systems.cellular-automata`, `artin-groups.cyclic-sliding`, `power-series-rings.tate-groebner-basis` and `modular-forms.weight-one`.

This milestone moves the inventory to the newest release of Sage, gives the rows that the release adds a decision by the same rules, and confirms the table by a second reading.

## T190: Record the inventory of the newest Sage release and its differences
Role: integration
Agent: weaker
Budget: 3.5h
Prerequisites: 004 T40142
Paths: data/sage-functionality/**, scripts/sage_inventory_consolidate.py
Formal milestone: lean-categories 017 v4.45
Leaves milestone: lean-cas-dsl-leaves 096 v4.45
Requirements: FR-001, FR-010
Catalogue items: none, infrastructure
Proves: the comparison refers to a named release of Sage

### Write
1. The release is the tag with the highest version among those that match `^[0-9]+\.[0-9]+$` in the output of `git ls-remote --tags https://github.com/sagemath/sage`. When this version is lower than 11.0, the snapshot of 11.0.beta5 stays, and steps 2 and 3 are left out.
2. Rebuild the snapshot by the four steps of the section "Regeneration" of `data/sage-functionality/README.md`, with the checkout of Sage at this tag. The revisions of lean-sage-port, sage-stubs and research stay those of `sources.json`; the sources keep their own Sage versions, as the README explains. When the raw observer stops at a file that the new release adds, the file gets the status `parsed` after the correction of the parser call, or `excluded` with the reason in `files.jsonl.gz`; no file is left out without an entry.
3. Build the classification with `uv run --script scripts/sage_classification_consolidate.py build --lsp-repo lean-sage-port --sage-src sage-src`. A row that lean-sage-port does not know gets the disposition `missing-input` by the rules of this program.
4. Write `data/sage-functionality/changes.tsv` with the columns `CHANGE` (`added`, `removed`, `changed`), `ROW`, `FIELDS` from `python3 scripts/sage_inventory_consolidate.py diff OLD.jsonl.gz NEW.jsonl.gz`, where OLD is the snapshot before this task. When the snapshot stays, the file has only its header.
5. Update the numbers, the tag and the commit in `data/sage-functionality/README.md` and `sources.json`.

### Accept
- `just check-sage-inventory` exits with status 0.
- `head -1 data/sage-functionality/changes.tsv` prints the three column names.
- `grep -c "$(git ls-remote --tags https://github.com/sagemath/sage | sed -n 's#.*refs/tags/\([0-9]*\.[0-9]*\)$#\1#p' | sort -V | tail -1)" data/sage-functionality/README.md` prints a number greater than 0 when steps 2 and 3 were carried out.

## T397: Join the inventory with the catalogue
Role: integration
Agent: weaker
Budget: 1.5h
Prerequisites: T190
Paths: scripts/sage_parity.py, data/sage-functionality/decisions.tsv, data/sage-functionality/README.md
Formal milestone: lean-categories 017 v4.45
Leaves milestone: lean-cas-dsl-leaves 096 v4.45
Requirements: FR-001, FR-010
Catalogue items: none, infrastructure
Proves: every row of the inventory has one state that a program computes

### Write
The program `scripts/sage_parity.py` and the table `data/sage-functionality/decisions.tsv` with 1,449 lines are in the repository. The program uses the standard library only. It reads `classification.jsonl.gz`, `decisions.tsv` and the catalogue in the directory given by `--catalogue`; the default is `.lake/packages/lean_categories/specs/012-category-interfaces`. From the catalogue it reads the lines `from:` below each heading `### <item>` of `items/*.md`, and `coverage/*.tsv` with the columns identifier, `moved` or `excluded`, text. In these files the identifier of a capability is `cap:<record>`, of a category row `cat:<module>:<name>` and of an operation of a category `op:<module>:<name>`, where `<module>` is the name of the module after `sage.categories.`.

The state of a row is the first that applies:

1. a line of `decisions.tsv` for the row;
2. `follows`: the state of the first row in its field `targets`; without such a row, `excluded`;
3. `exclusion`: `excluded` with its reason;
4. `operation`: the items of its records. When all records begin with `reconnaissance.`, the state is `excluded`, with the last part of the record (`infrastructure`, `presentation`, `data`, `diagram-presentation`) as the reason;
5. `category` and `category-operation`: the items or the exclusion of its `cat:` or `op:` row;
6. a row whose name begins with an underscore and has no decision: a name with two underscores at both ends has the state of its class, and any other name is `excluded` with the reason `private`. The documentation of Sage does not list names with one leading underscore;
7. otherwise `open`.

`decisions.tsv` has the columns `ROW`, `VERDICT`, `TARGET`, `NOTE`, separated by tabs. The verdict `item` has as its target one or more items `C.k`, joined by commas; `follows` has the identifier of another row; `excluded` has one of the reasons `test`, `binding`, `infrastructure`, `presentation`, `data`; `new` has the category in which an item is to be stated, its note has the mathematical statement, and the row stays open until the item exists. The note of every line ends with its basis: the documentation string, or the code where the row has no such string.

The commands:

- `report` prints one line `<state> <number>` for `item`, `excluded` and `open`, and then for each area (the second part of the module name) the number of open rows;
- `open [--area NAME]` prints the open rows with the source path and line of their documentation;
- `check` requires that every item exists in the catalogue, that every target of `follows` exists and that no chain of `follows` returns to its start, that a reason is one of the five, that no row has two decisions and none has a decision against rules 2 to 5, and prints `sage parity: <n> rows, <k> open`;
- `sample SIZE [--area NAME ...] [--except NAME ...] [--blind]` prints the first SIZE decisions of the areas, or of all areas without the excepted ones, in the order of the SHA-256 of the row, with `--blind` only the rows and their places in the source of Sage;
- `compare [--area NAME ...]` reads `data/sage-functionality/readings.tsv`, a table of the same four columns with the decisions of a second reader, and prints each reading whose state differs from that of the table: another kind, another reason, or no common item;
- `state ROW ...` prints the state of single rows and the number of the rule;
- `--self-test` runs the seven rules, the errors of `check` and the differences of `compare` on a small inventory in a temporary directory.

Do the following:

1. Run `check`. For each line whose row the release has removed, or to which it gives a record, delete the line.
2. Give each row of `open` whose module name ends in `_test`, `.tests` or `.test` a line with `excluded`, `test`: these modules test Sage itself.
3. Write the section "Parity with the catalogue" of `data/sage-functionality/README.md` with the seven rules, the columns and verdicts, the five reasons with one example each from the table, and the commands.

### Accept
- `python3 scripts/sage_parity.py --self-test` prints `sage-parity self-test: 7 rules ok`.
- `python3 scripts/sage_parity.py check` exits with status 0.
- `python3 scripts/sage_parity.py report` prints a line `item` with a number greater than 70,000.
- `grep -c '^## Parity with the catalogue' data/sage-functionality/README.md` prints `1`.

## T191: Verify the decisions on the bindings to external libraries
Role: integration
Agent: weaker
Budget: 2h
Prerequisites: T397
Paths: data/sage-functionality/decisions.tsv, data/sage-functionality/readings.tsv
Formal milestone: lean-categories 017 v4.45
Leaves milestone: lean-cas-dsl-leaves 096 v4.45
Requirements: FR-001, FR-010
Catalogue items: none, infrastructure
Proves: the bindings to libraries have no separate mathematics

### Write
History: this task formerly assigned the 450 rows; their decisions are in the table, and the task now verifies them and decides added rows.

The area `libs` has 450 rows in the table. They are functions and methods by which Sage calls other libraries:

| Modules | Rows | Decision |
| --- | --- | --- |
| `sage.libs.ntl.*`: integers, integers modulo n, finite fields, polynomials over them and matrices | 268 | `follows` the method of the same meaning of the public class for the same ring, or `item` for a function that is no method of such a class; the context classes, conversion and printing are `excluded`, `binding` |
| `sage.libs.symmetrica.*` | 65 | `item` in `symmetric-functions`, `symmetric-group-representations`, `schubert-polynomials`, `integer-partitions` and `young-tableaux` |
| `sage.libs.coxeter3.*` | 52 | `item` in `coxeter-systems`, `coxeter-groups` and `hecke-algebras`; the strings and orders of generators of the library are `binding` |
| `sage.libs.braiding`, `sage.libs.homfly`, `sage.libs.sirocco` | 22 | `follows` the methods of `sage.groups.braid:Braid`, or `item` in `artin-groups`, `knots-links`, `algebraic-curves` |
| `sage.libs.pari.*`, `sage.libs.arb.*`, `sage.libs.gap.*`, `sage.libs.singular.*`, `sage.libs.mpmath.*`, `sage.libs.linkages.*` | 43 | `excluded`, `binding` or `test`; a function that returns a mathematical value from mathematical input has an item or follows a method |

1. **The rows that the release adds.** `python3 scripts/sage_parity.py open --area libs` prints them. Each gets one line in `decisions.tsv` by the following search, in this order: a class of the public interface of Sage that does the same computation, found by the name of the method in the inventory (verdict `follows`); an item of the catalogue, found in the statements of `items/` (verdict `item`); otherwise the verdict `new` with the mathematical statement, its domain and an example with its value. A row that computes nothing is `excluded`. The verdict rests on the documentation string of the row; when the row has none, on the code at its source line. A `new` row becomes an item by the section "Adding an item" of `format.md` in `specs/012-category-interfaces/` of lean-categories; the tasks of its category are then generated by `scripts/plan_versions.py`, the item is in version 5, and the line gets the verdict `item`. When `changes.tsv` has only its header, nothing is printed and this step has no rows.
2. **The second reading.** `python3 scripts/sage_parity.py sample 90 --area libs --blind` prints 90 rows with their places in the source of Sage. Write `data/sage-functionality/readings.tsv` with the header `ROW`, `VERDICT`, `TARGET`, `NOTE`. For each row read the documentation string at its place, or the code where there is none, decide it by the search of step 1 and write the result as a line of `readings.tsv`. The lines of these rows in `decisions.tsv` stay unread until all 90 readings are written.
3. **The comparison.** For each difference that `python3 scripts/sage_parity.py compare --area libs` prints, read the source again and correct the line that is wrong. A corrected decision is also applied to the other rows of its module that have the same target for the same reason. When more than two of the 90 decisions were wrong, read all remaining rows of the modules concerned in the same way and add these readings to `readings.tsv`.

The size of the sample is chosen so that a table with more than 3 percent wrong lines among these 450 rows shows at least one difference with a probability of at least 95 percent.

### Accept
- `python3 scripts/sage_parity.py open --area libs` prints nothing.
- `python3 scripts/sage_parity.py check` exits with status 0.
- `python3 scripts/sage_parity.py compare --area libs` prints a last line that begins with `readings:` and ends in `0 differences`, with a number of rows that is at least 90, and exits with status 0.

## T398: Verify the decisions on rings and geometry
Role: integration
Agent: weaker
Budget: 2h
Prerequisites: T191
Paths: data/sage-functionality/decisions.tsv, data/sage-functionality/readings.tsv
Formal milestone: lean-categories 017 v4.45
Leaves milestone: lean-cas-dsl-leaves 096 v4.45
Requirements: FR-001, FR-010
Catalogue items: none, infrastructure
Proves: the rows on rings and geometry have an item or a reason

### Write
History: this task formerly assigned the 369 rows; their decisions are in the table, and the task now verifies them and decides added rows.

The areas `rings` and `geometry` have 227 and 142 rows in the table:

| Modules | Rows | Decision |
| --- | --- | --- |
| `sage.rings.padics.*_template*`, `padic_relaxed_element`, `relaxed_template`, `polynomial_template`, `real_double_element_gsl`, `qadic_flint_CA` | 121 | `item` in `complete-discretely-valued-fields` and `special-functions`, `follows` for a method of the public class that includes the template; the declarations of templates are `infrastructure` |
| `sage.rings.species` | 34 | `item`: `species.multisort-molecular`, `species.polynomial-ring` |
| `sage.rings.ring_extension_conversion`, `sage.rings.finite_rings.maps_finite_field` | 13 | `infrastructure` for a conversion of representations, `item` for a map between fields |
| `sage.rings.tate_algebra_ideal` | 8 | `item`: `power-series-rings.tate-groebner-basis` |
| `sage.geometry.hyperbolic_space.hyperbolic_coercion` | 41 | `item` in `hyperbolic-spaces`: the isometries between the models of the hyperbolic plane |
| `sage.geometry.integral_points*` | 33 | `item`: `rational-cones.half-open-parallelotope`, `lattice-polytopes.lattice-points`; the stored values of the inner loop are `infrastructure` |
| the others: test modules, and modules with at most five rows | 119 | `test`, or the item of the mathematics of the row |

1. **The rows that the release adds.** `python3 scripts/sage_parity.py open --area rings`; `python3 scripts/sage_parity.py open --area geometry` print them. Each gets one line in `decisions.tsv` by the following search, in this order: a class of the public interface of Sage that does the same computation, found by the name of the method in the inventory (verdict `follows`); an item of the catalogue, found in the statements of `items/` (verdict `item`); otherwise the verdict `new` with the mathematical statement, its domain and an example with its value. A row that computes nothing is `excluded`. The verdict rests on the documentation string of the row; when the row has none, on the code at its source line. A `new` row becomes an item by the section "Adding an item" of `format.md` in `specs/012-category-interfaces/` of lean-categories; the tasks of its category are then generated by `scripts/plan_versions.py`, the item is in version 5, and the line gets the verdict `item`. When `changes.tsv` has only its header, nothing is printed and this step has no rows.
2. **The second reading.** `python3 scripts/sage_parity.py sample 90 --area rings --area geometry --blind` prints 90 rows with their places in the source of Sage. The new readings stand below those that `readings.tsv` has. For each row read the documentation string at its place, or the code where there is none, decide it by the search of step 1 and write the result as a line of `readings.tsv`. The lines of these rows in `decisions.tsv` stay unread until all 90 readings are written.
3. **The comparison.** For each difference that `python3 scripts/sage_parity.py compare --area rings --area geometry` prints, read the source again and correct the line that is wrong. A corrected decision is also applied to the other rows of its module that have the same target for the same reason. When more than two of the 90 decisions were wrong, read all remaining rows of the modules concerned in the same way and add these readings to `readings.tsv`.

The size of the sample is chosen so that a table with more than 3 percent wrong lines among these 369 rows shows at least one difference with a probability of at least 95 percent.

### Accept
- `python3 scripts/sage_parity.py open --area rings`; `python3 scripts/sage_parity.py open --area geometry` print nothing.
- `python3 scripts/sage_parity.py check` exits with status 0.
- `python3 scripts/sage_parity.py compare --area rings --area geometry` prints a last line that begins with `readings:` and ends in `0 differences`, with a number of rows that is at least 90, and exits with status 0.

## T399: Verify the decisions on the other areas
Role: integration
Agent: weaker
Budget: 2.5h
Prerequisites: T398
Paths: data/sage-functionality/decisions.tsv, data/sage-functionality/readings.tsv
Formal milestone: lean-categories 017 v4.45
Leaves milestone: lean-cas-dsl-leaves 096 v4.45
Requirements: FR-001, FR-010
Catalogue items: none, infrastructure
Proves: no public name of Sage is without a decision

### Write
History: this task formerly assigned the 630 rows; their decisions are in the table, and the task now verifies them and decides added rows.

The 28 other areas have 630 rows in the table:

| Areas | Rows | Decision |
| --- | --- | --- |
| `features`, `cli`, `env`, `cpython`, `misc`, `structure`, `data_structures`, `all`, `all_cmdline`, `all_test` | 140 | `infrastructure` or `test`; `item` for the functions on finitely supported vectors (`blas_dict`) and for the enumeration of an abelian group (`gens_py`) |
| `repl`, `interacts`, `interfaces` | 80 | `presentation`, `infrastructure` or `binding` |
| `symbolic` | 66 | `item` in `symbolic-expressions` for series and substitution; the tables of functions of Pynac are `infrastructure`, its functions for doctests `test` |
| `modular` | 81 | `item` in `modular-symbols`, `multiple-zeta-values` and `modular-forms`; 27 rows are tests or `infrastructure` |
| `dynamics` | 75 | `item` in `arithmetic-dynamical-systems`, `dynamical-systems`, `matrix-groups` and `affine-crystals`; printing and drawing of states are `presentation` |
| `groups` | 53 | `item` for canonical forms, automorphism groups and orbits, for ℚ/nℤ (`088.rationals-mod-n`) and for the isometries of finite quadratic modules; the data of the search are `infrastructure` |
| `matrix`, `modules`, `schemes`, `manifolds`, `sandpiles`, `categories`, `sets`, `algebras`, `arith`, `homology`, `stats` | 135 | row by row; the 46 rows of `manifolds` are test modules |

1. **The rows that the release adds.** `python3 scripts/sage_parity.py open` prints them. Each gets one line in `decisions.tsv` by the following search, in this order: a class of the public interface of Sage that does the same computation, found by the name of the method in the inventory (verdict `follows`); an item of the catalogue, found in the statements of `items/` (verdict `item`); otherwise the verdict `new` with the mathematical statement, its domain and an example with its value. A row that computes nothing is `excluded`. The verdict rests on the documentation string of the row; when the row has none, on the code at its source line. A `new` row becomes an item by the section "Adding an item" of `format.md` in `specs/012-category-interfaces/` of lean-categories; the tasks of its category are then generated by `scripts/plan_versions.py`, the item is in version 5, and the line gets the verdict `item`. When `changes.tsv` has only its header, nothing is printed and this step has no rows.
2. **The second reading.** `python3 scripts/sage_parity.py sample 100 --except libs --except rings --except geometry --blind` prints 100 rows with their places in the source of Sage. The new readings stand below those that `readings.tsv` has. For each row read the documentation string at its place, or the code where there is none, decide it by the search of step 1 and write the result as a line of `readings.tsv`. The lines of these rows in `decisions.tsv` stay unread until all 100 readings are written.
3. **The comparison.** For each difference that `python3 scripts/sage_parity.py compare` prints, read the source again and correct the line that is wrong. A corrected decision is also applied to the other rows of its module that have the same target for the same reason. When more than two of the 100 decisions were wrong, read all remaining rows of the modules concerned in the same way and add these readings to `readings.tsv`.

The size of the sample is chosen so that a table with more than 3 percent wrong lines among these 630 rows shows at least one difference with a probability of at least 95 percent.

### Accept
- `python3 scripts/sage_parity.py open` prints nothing.
- `python3 scripts/sage_parity.py check` exits with status 0.
- `python3 scripts/sage_parity.py compare` prints a last line that begins with `readings:` and ends in `0 differences`, with a number of rows that is at least 280, and exits with status 0.

## T192: Place the functorial constructions of Sage in the catalogue
Role: integration
Agent: weaker
Budget: 3h
Prerequisites: T399
Paths: data/sage-functionality/constructions.tsv, data/sage-functionality/README.md, scripts/sage_parity.py
Formal milestone: lean-categories 017 v4.45
Leaves milestone: lean-cas-dsl-leaves 096 v4.45
Requirements: FR-001, FR-004, FR-009
Catalogue items: none, infrastructure
Proves: each construction of Sage is a functor of the catalogue with its maps

### Write
Sage has 17 names for constructions that its categories share. Write `data/sage-functionality/constructions.tsv` with the columns `CONSTRUCTION`, `ITEMS`, `VARIANCE`, `MAPS`, one row for each:

| Construction | Items | Variance | Defining maps |
| --- | --- | --- | --- |
| Algebras | `025.free`, `076.monoid-algebra` | covariant in the set or monoid | the map from the set into the algebra; the factor of a map into a module or algebra |
| CartesianProducts | `001.product` | covariant in each factor | the projections and the pairing |
| DualObjects | `025.dual` | contravariant | the evaluation M ⊗ M* → R |
| Filtered | `079.object`, `filtered-algebras.object` | covariant | the inclusions of the steps |
| Graded | `060.to-families`, `graded-algebras.object` | covariant | the inclusions and projections of the parts |
| Homsets | `001.hom-set`, `categories.hom-functor` | contravariant in the first, covariant in the second argument | evaluation and composition |
| IsomorphicObjects | `002.iso`, `categories.core` | covariant on isomorphisms | the two inverse maps |
| Metric | `083.metric-space` | covariant for maps that do not increase distances | the distance |
| Quotients | `001.quotient`, `073.from-surjection` | covariant for maps that respect the relation | the projection and the descended map |
| Realizations | `002.iso` | covariant on isomorphisms | the isomorphisms between two presentations of one object |
| WithRealizations | `002.iso` | covariant on isomorphisms | the same isomorphisms, for the object with all its presentations |
| SignedTensorProducts | `080.tensor-and-symmetry`, `super-algebras.signed-tensor-product` | covariant in each factor | the inclusions of the factors, with the sign for two odd elements |
| Subobjects | `006.from-mono` | covariant along maps of the ambient object | the inclusion |
| Subquotients | `subquotients-sets.presentation`, `048.subquotient` | covariant for compatible maps | the inclusion of the subobject and the projection to the quotient |
| Super | `080.object`, `super-algebras.object` | covariant for even maps | the two parts and the parity |
| TensorProducts | `025.tensor` | covariant in each factor | the universal bilinear map |
| Topological | `082.topological-space` | covariant for continuous maps | the open sets |

The file `constructions.json` has 89 attachments, that is, places where a class of Sage declares or changes a construction: 35 are operations, 31 operations of categories, 14 excluded, 4 categories and 5 without a decision. The five are the methods `__init__` of `AlgebraFunctor`, `CartesianProductFunctor` and `FunctorialConstructionCategory`, `__call__` of `CovariantFunctorialConstruction`, and `Modules.__classcall_private__`. By rule 6 of T397 they have the states of their classes: the first four are excluded, and the last has the item `025.from-action` of the class `sage.categories.modules:Modules`. Of the 31 classes that are candidates for a construction, 21 belong to the 17 names, and the 10 others are decided by their own rows.

Add to `python3 scripts/sage_parity.py check` that `constructions.tsv` has a row for each of the 17 names, that every item exists, that the names are those of `constructions.json`, and that each attachment has a state that is not `open`. A construction that a newer release adds has a row of its own.

### Accept
- `python3 scripts/sage_parity.py check` prints a line that ends in `0 open` and exits with status 0.
- `tail -n +2 data/sage-functionality/constructions.tsv | wc -l` prints a number that is at least `17`.

## T400: Close the milestone of the inventory
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T192
Paths: scripts/milestones/**
Formal milestone: lean-categories 017 v4.45
Leaves milestone: lean-cas-dsl-leaves 096 v4.45
Requirements: FR-010
Catalogue items: none, infrastructure
Proves: the inventory and its decisions are checked again by one command

### Write
Write `scripts/milestones/v5.515.txt` with the four commands `$ just check-sage-inventory`, `$ python3 scripts/sage_parity.py --self-test`, `$ python3 scripts/sage_parity.py check` and `$ python3 scripts/sage_parity.py compare`. Below each command stands its output.

### Accept
- `just test-milestone v5.515` ends with `milestone v5.515 holds`.

# Milestone v5.516: Every capability of Sage has a test that passes
Deliverable: Each mathematical capability of Sage is connected with passing tests, and the questions of the former implementation are answered.
Inspect: open `data/sage-functionality/capabilities.tsv`; `just run tests/category-versions/sage-parity/constructions.cas`.
Acceptance: just test-milestone v5.516

An item in the catalogue is a statement; parity means that this statement is also computed. This milestone connects each capability of Sage with a test that passes and closes the list of questions of the former implementation: 14 groups, K1 to K14, whose table is the section on the historical B0 denominator in `../../001-categorical-research-language/category-versions.md`.

The categories of version 5 are complete when this milestone starts. The test of an item `C.k` is `tests/fixed/C/k.cas`.

## T255: Seal the remaining questions of the former implementation
Role: test
Agent: weaker
Budget: 3.5h
Prerequisites: T400, T50057, T50088, T50150, T50294, T50365, T50446, T50471, T50609, T50511, T50700, T50559
Paths: tests/category-versions/b0-remaining.cas, tests/category-versions/b0-questions.tsv, tests/category-versions/sage-parity/**, tests/checked/RouteControls.lean, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-001, FR-002, FR-005, FR-006, SC-002
Catalogue items: none, infrastructure
Proves: the questions of the former implementation and the constructions of Sage have fixed answers

### Write
1. **The list of questions.** `tests/category-versions/b0-questions.tsv` has the columns `GROUP`, `QUESTION`, `FILE`. The rows are all names of the groups K1, K2, K4 to K9 and K13 in the table named above, with the file below `tests/acceptance/` that contains the test, and all names of the 13 tests of `b0-required-positives.cas` (K3) and the 5 tests of `b0-formed-positives.cas` (K14). K13 has the 26 names `calculus.integral_sine`; `composed.root_sum`, `.root_product`, `.charpoly`, `.det`, `.trace`; `differentials.degree`, `.differential`; `integration.primitives`; `factorization.over_complexes`; `finite_sets.card`; `lattices.rank.a1`, `.a2`, `.a3`; `lattices.card.a2`, `.a0`; `subspaces.dim`, `.kernel`; `polynomials.degree`, `.factors`, `.degree_over_rationals`, `.at_sqrt2`, `.no_rational_roots`; `sets.apply.rev`, `.rev_rev`; `several_variables.total_degree`. None is represented by another.

2. **`tests/category-versions/b0-remaining.cas`** has the positive statements for K10 to K12, which were controls of the former program and had no question of their own:

   | Name | Statement | Value |
   | --- | --- | --- |
   | `b0.routes.ring_card` | the number of elements of ℤ/6, as a ring, as its additive group and as a set | 6, three times |
   | `b0.routes.ring_card_equal` | the three underlying sets are the same set: the identity between them is accepted without a named route | true |
   | `b0.routes.units_card` | the number of elements of the group of units of ℤ/6 | 2 |
   | `b0.routes.algebra_card` | the algebra 𝔽₂ × 𝔽₂ over 𝔽₂ has 4 elements, computed as a module over 𝔽₂, as a ring and as a set | 4, three times |
   | `b0.closure.long_route` | the matrix ring of 2 × 2 matrices over 𝔽₂ as an algebra: the number of elements of its underlying set, over the longest chain of forgetful functors that the registry has from algebras to sets | 16 |
   | `b0.cells.product_map` | for the isomorphism of rings φ : ℤ/6 → ℤ/2 × ℤ/3, x ↦ (x mod 2, x mod 3), the map id × φ of sets `Fin(2)` × ℤ/6 → `Fin(2)` × (ℤ/2 × ℤ/3) and the same with φ⁻¹ are inverse to each other | true, both composites |
   | `b0.cells.naturality` | the second projection after id × φ is φ after the second projection | true |
   | `b0.cells.function_set` | composition with φ is a bijection from the maps `Fin(2)` → ℤ/6 to the maps `Fin(2)` → ℤ/2 × ℤ/3; number of elements of both | true; 36 and 36 |

3. **`tests/checked/RouteControls.lean`** has the negative controls for K10 and K11, on the functions `routeClasses` and `pairAnswer` of lean-categories. For the state of the registry: the number of classes from the commutative rings to the sets is 1. For a copy of the state without the invertible cells between the routes from rings to sets: the number is greater than 1, and `pairAnswer` for two of the classes is `unanswered`. For a registry of 40 categories in a chain, each with a structural functor to the next: the route from the first to the last has length 39 and is found; the search has no bound on the length that is given as a number.

4. **`tests/category-versions/sage-parity/constructions.cas`** has one test for each construction of Sage:

   | Construction | Statement | Value |
   | --- | --- | --- |
   | Algebras | in ℚ[`Sym(3)`] with s = (0 1): (1 + s)²; dimension; dimension of the center | 2(1 + s); 6; 3 |
   | CartesianProducts | `Fin(2)` × `Fin(3)`: number of elements; the pairing of its two projections | 6; the identity |
   | DualObjects | the dual of the map ℚ² → ℚ, (a,b) ↦ 2a + 3b, sends the dual basis vector to | (2, 3) |
   | Filtered | ℚ² with F₀ = ℚ(1,0) and F₁ = ℚ²: dimensions of the two graded parts | 1, 1 |
   | Graded | M with M₀ = ℚ and M₁ = ℚ²: dimensions of the parts 0, 1, 2 of M ⊗ M | 1, 4, 4 |
   | Homsets | maps `Fin(2)` → `Fin(3)`; homomorphisms ℤ/4 → `Sym(4)` | 9; 16 |
   | IsomorphicObjects | ℤ/6 → ℤ/2 × ℤ/3 and its inverse: both composites | the identities |
   | Metric | ℤ with the distance of the real line: number of points of distance at most 2 from 0 | 5 |
   | Quotients | `Fin(6)` modulo the relation x ≡ y mod 2: number of classes; the class of 4 is the class of 0 | 2; true |
   | Realizations | polynomials of degree at most 2 in the bases 1, x, x² and 1, x − 1, (x − 1)²: x² in the second basis | (1, 2, 1) |
   | WithRealizations | the change to the second basis and back | the identity |
   | SignedTensorProducts | ℚ[a]/(a²) and ℚ[b]/(b²) with a, b odd: (1 ⊗ b)(a ⊗ 1); (a ⊗ 1 + 1 ⊗ b)² | −(a ⊗ b); 0 |
   | Subobjects | the image of `Fin(2)` → `Fin(3)`, x ↦ 2x, with its inclusion | {0, 2}, a monomorphism |
   | Subquotients | 2ℤ/6ℤ: number of elements; the class of 8 is the class of 2 | 3; true |
   | Super | the tensor square of ℚ^(1\|1): dimensions of the even and the odd part | 2, 2 |
   | TensorProducts | ℤ/4 ⊗ ℤ/6 | ℤ/2 |
   | Topological | {0,1} with the open sets ∅, {1}, {0,1}: number of continuous maps to itself | 3 |

   The spelling is that of the files `tests/fixed/C/k.cas` of the items in `data/sage-functionality/constructions.tsv`.

### Accept
- `python3 scripts/check_corpus.py` exits with status 0.
- `awk -F'\t' '$1=="K13"' tests/category-versions/b0-questions.tsv | wc -l` prints `26`.
- `while IFS=$'\t' read g q f; do [ "$g" = GROUP ] || grep -qF "$q" "$f" || echo "$q"; done < tests/category-versions/b0-questions.tsv` prints nothing.
- `just test-file tests/checked/RouteControls.lean` exits with status 0.
- `grep -c '^test ' tests/category-versions/b0-remaining.cas tests/category-versions/sage-parity/constructions.cas` prints `8` and `17` behind the two names.

## T401: Connect each capability of Sage with a passing test
Role: integration
Agent: weaker
Budget: 3.5h
Prerequisites: T255
Paths: scripts/sage_parity.py, data/sage-functionality/capabilities.tsv, data/sage-functionality/README.md
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-001, FR-010, SC-002
Catalogue items: none, infrastructure
Proves: the coverage of Sage is a statement about tests that pass

### Write
Add the command `tests` to `scripts/sage_parity.py`. It writes `data/sage-functionality/capabilities.tsv` with the columns `CAPABILITY`, `ROWS`, `ITEMS`, `TESTS`, `STATE`: the capability, the number of rows of the inventory that it has, the items that name it, the files `tests/fixed/C/k.cas` of these items, and the state.

- `green`: each of its items has at least one file in `tests/green.txt`.
- `partial`: at least one item has none. The items without a green file are listed in a sixth column `OPEN`.
- `excluded`: the capability is excluded in the catalogue.

The command `check` compares the table with a new computation. The report gets the lines `capabilities green <n>`, `capabilities partial <n>`, `capabilities excluded <n>`, and the sum of the rows of the inventory below the first two.

A capability with `partial` has an item whose statement is sealed and whose computation is a gap or has failed. For each such item the integration role opens the task for the leaf role by section 4 of `../../001-categorical-research-language/architecture/roles.md`, with the test file as its acceptance; version 5 is published when the table has no `partial`. The state says nothing about a region that no test reaches: the README states this in one sentence next to the table.

### Accept
- `python3 scripts/sage_parity.py tests && git diff --exit-code data/sage-functionality/capabilities.tsv` exits with status 0.
- `tail -n +2 data/sage-functionality/capabilities.tsv | wc -l` prints a number that is at least `372`.
- `cut -f5 data/sage-functionality/capabilities.tsv | sort -u` prints `STATE`, `excluded` and `green`.

## T193: Answer the remaining questions and the constructions of Sage
Role: integration
Agent: weaker
Budget: 3.5h
Prerequisites: T401
Paths: tests/green.txt, lake-manifest.json, leaves.pin, releases/v5.cells, specs/001-categorical-research-language/category-versions.md
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-001, FR-002, FR-005, FR-006
Catalogue items: none, infrastructure
Proves: no question of the former implementation is left open

### Write
1. Run `b0-remaining.cas` and `sage-parity/constructions.cas`. When a file prints a line that begins with `gap`, the integration role opens the task for the leaf role; a line `false` is an error of the answering leaf and not of the file.
2. Run the files of all rows of `tests/category-versions/b0-questions.tsv` with `--trace`. Each question of the groups K1 and K13 has at least one completed call of a leaf on the statement itself or on one of the definitions that it uses; a statement of these groups that the kernel proves without a call is reported as an error of the registration, because these groups ask for a computation.
3. Run `tests/spike/negative/` and all rows of `tests/expected.tsv` with `refused:invalid` that belong to K2: a wrong inverse is refused, and a missing implementation is not reported as a wrong inverse. K2 has one entry without a name, the whole of `tests/acceptance/inverses.cas`; its row of `tests/expected.tsv` is this entry.
4. In the table of the groups K1 to K14 of `category-versions.md` add the column "State" with the file that answers each group: the files of the acceptance corpus for K1, K2, K4 to K9 and K13, the two files with 13 and 5 tests for K3 and K14, `tests/checked/RouteControls.lean` and `b0-remaining.cas` for K10 to K12. The rows and their text do not change.

### Accept
- `just run tests/category-versions/b0-required-positives.cas tests/category-versions/b0-formed-positives.cas tests/category-versions/b0-remaining.cas tests/category-versions/sage-parity/constructions.cas` prints four `pass` lines.
- `cut -f3 tests/category-versions/b0-questions.tsv | tail -n +2 | sort -u | xargs -n1 just test-file | grep -vc '^ok '` prints `0`.
- `just accept` ends with `result: CONSISTENT`.

## T402: Close the milestone of Sage parity
Role: integration
Agent: weaker
Budget: 1h
Prerequisites: T193
Paths: scripts/milestones/**
Formal milestone: lean-categories 018 v5.497
Leaves milestone: lean-cas-dsl-leaves 097 v5.497
Requirements: FR-010, SC-002
Catalogue items: none, infrastructure
Proves: the comparison with Sage is checked again by one command

### Write
Write `scripts/milestones/v5.516.txt`. For each file it contains the command `$ just test-file FILE` followed by the lines `ok FILE [LEAVES]` that the command prints. The files are `tests/category-versions/b0-required-positives.cas`, `tests/category-versions/b0-formed-positives.cas`, `tests/category-versions/b0-remaining.cas`, and `tests/category-versions/sage-parity/constructions.cas`. The last two commands are `$ just test-file tests/checked/RouteControls.lean` and `$ python3 scripts/sage_parity.py check`, each with its output.

### Accept
- `just test-milestone v5.516` ends with `milestone v5.516 holds`.
- `python3 scripts/check_frozen.py "$(cat frozen.tag)"` prints `frozen: no kernel change`.
