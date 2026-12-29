# Version 3: algebras, presented groups, commutative algebra, topology, geometry

**Depends on:** version 2, [feature 002](../002-version-2/spec.md).

## Purpose

The categories that are built on modules and rings, the first categories of spaces, and the first geometric objects. A choice that a computation needs, such as generators, a presentation, a basis or an embedding, is part of the object of its own category with a functor that forgets it.

When the version is released, a reader can write a statement about any object, construction or method of these categories in the language. It is computed where an implementation covers its input, and otherwise reported as a gap that names the operation and the region. The interfaces are the items of the [category catalogue](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/spec.md).

## What the version delivers

Use the [programme index](../001-categorical-research-language/plan/milestones.tsv) for execution order and [the task list](tasks.md) for the examples and checks. The identifiers in each row locate the work in that scope.

| Scope and milestones | Mathematics |
| --- | --- |
| `V3-SET` · v3.3–v3.11, v3.200–v3.214, v3.263, v3.400–v3.405 | Constructions on sets, orders, cardinals and monoids that version 2 does not need: ordinal functions beyond the basic arithmetic, dualities and completions of ordered sets, list and polynomial functors, finite selections, free magmas, images and preimages of affine integer maps. |
| `V3-GRP` · v3.12–v3.22, v3.215–v3.219, v3.406–v3.411 | Groups given by generators, permutations, matrices, presentations or polycyclic data; group extensions; crossed modules; free products with amalgamation, special subgroups and classifications of actions. |
| `V3-RNG` · v3.23–v3.42, v3.220–v3.222, v3.224–v3.234, v3.412–v3.426 | The classes of integral domains from unique factorization to Euclidean; local and Noetherian rings; polynomial and power series rings; number fields and function fields; ordered and valued fields; real numbers with enclosures. |
| `V3-MOD` · v3.43–v3.53, v3.235–v3.239, v3.241–v3.242, v3.427–v3.442 | Classes of modules and what distinguishes them: chain conditions, simple and semisimple modules, projective, injective and flat modules; tensor, symmetric, exterior and divided powers; Ext and Tor; localization and completion; extension of scalars as a fibration. |
| `V3-ALG-A` · v3.54–v3.62, v3.443–v3.447 | Algebras over a commutative ring, commutative and associative algebras, structure constants for a chosen basis, bimodules. |
| `V3-ALG-B` · v3.63–v3.74, v3.244–v3.245, v3.247–v3.249, v3.448–v3.455 | Bialgebras, Hopf algebras and coalgebras; graded, filtered and super modules; complexes and homology; modules over a group. |
| `V3-CAT` · v3.75–v3.77, v3.251, v3.456–v3.458 | Categories, functors, natural transformations and adjunctions as objects of computation. |
| `V3-TOP` · v3.78–v3.85, v3.253–v3.258, v3.459–v3.462 | Topological, Hausdorff, compact, metric, complete and uniform spaces; topological commutative monoids; infinite sums. |
| `V3-GEO` · v3.87–v3.94, v3.259–v3.262, v3.463–v3.465 | Schemes, schemes over a ring, affine and projective schemes with chosen equations, varieties, quasi-coherent sheaves, divisors and line bundles. |

The following rows include separately specified results and controls.

| Scope and milestones | Mathematics |
| --- | --- |
| `V3-SYM` · v3.112–v3.113, v3.300–v3.302 | Statements that recover symbolic answers: roots, factorizations, primality, power series. |
| `V3-ACC` · v3.115 | The questions of the original acceptance corpus run as sealed statements. |
| `V3-BASE` · v3.116, v3.118, v3.303 | One published set of revisions passes the baseline, and constructions contributed independently pass on it. |
| `V3-NB` · v3.119 | A notebook evaluates sessions. |

## Requirements

- **FR-101 (test)**: For every catalogue item of the version there is a sealed statement of its `test:` fact and a sealed statement that is false or refused. Every item with a value that can be written down has a generated family. The expected values are proved in Lean. The statements are committed before an implementation of the item exists, and they name no implementation.
- **FR-102 (integration)**: Each milestone sets the pinned revisions to those that its milestones in the other repositories published, and adds the statements that pass to `tests/green.txt`. A green statement stays green.
- **FR-103 (integration)**: The audit of each milestone is published. Every pair of a native item and a region is either covered and passing, or listed as open.
- **FR-104 (closing tasks)**: Each earlier task that delivers a version of a category keeps its id and every mathematical statement of its record. It runs after the generated tasks of its category, adds the statements that are missing, and marks that category version as delivered.
- **FR-105**: No generated task and no closing task changes a file below `CasElaborator/`. A new category needs no change of the evaluator.
- **FR-106 (integration)**: The last task of the version publishes `releases/v3.toml` with the revisions, `releases/v3.cells` with the pairs that the version promises, and the tag `v3.0`.

The requirements FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015 and the criteria SC-001, SC-002, SC-003, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009, SC-010 of [feature 001](../001-categorical-research-language/spec.md) stay in force; the records of this feature cite them by these ids.

## Success criteria

- **SC-101**: Each item of the version occurs in a sealed test task, and `python3 scripts/check_corpus.py` exits 0.
- **SC-102**: `just accept` ends `result: CONSISTENT` at the end of every milestone.
- **SC-103**: `just audit --require releases/v3.cells` exits 0 at the release.
- **SC-104**: `python3 scripts/check_frozen.py "$(cat frozen.tag)"` prints `frozen: no kernel change` at every milestone of generated tasks.

## Out of scope

An open region at the end of the version is not a defect of the version; it is published in the audit and becomes later implementation work. A catalogue item is not weakened to fit an implementation.
