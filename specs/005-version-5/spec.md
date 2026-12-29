# Version 5: the Sage families, comparison and closing obligations

**Depends on:** version 4, [feature 004](../004-version-4/spec.md).

## Purpose

The remaining families of the catalogue: the mathematics that is documented as classes and categories in Sage and has no place in an earlier version. Each family is a category with its morphisms and its functors to the categories of versions 2 to 4, and combinatorial models are objects with a stated isomorphism to what they model.

When the version is released, a reader can write a statement about any object, construction or method of these categories in the language. It is computed where an implementation covers its input, and otherwise reported as a gap that names the operation and the region. The interfaces are the items of the [category catalogue](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/spec.md).

## What the version delivers

Use the [programme index](../001-categorical-research-language/plan/milestones.tsv) for execution order and [the task list](tasks.md) for the examples and checks. The identifiers in each row locate the work in that scope.

| Scope and milestones | Mathematics |
| --- | --- |
| `V5-FAM-ORD` · v5.1–v5.10, v5.520–v5.522, v5.1000–v5.1005 | Semilattices and lattices in the sense of order theory, frames, graded and locally finite posets. |
| `V5-FAM-SGP` · v5.11–v5.15, v5.523, v5.1006 | Inverse, finite and generated semigroups, quasigroups, ordered monoids. |
| `V5-FAM-ALG` · v5.16–v5.26, v5.524–v5.531, v5.1007–v5.1009 | Finite-dimensional, semisimple, quaternion, cluster, Jordan, diagram and differential graded algebras; Hopf algebras of combinatorics. |
| `V5-FAM-LIE` · v5.28–v5.53, v5.532–v5.542, v5.1010–v5.1018 | Root systems, Weyl and Coxeter groups, Lie and Kac–Moody algebras, Hecke algebras, quantum groups, crystals and representations. |
| `V5-FAM-GRA` · v5.55–v5.66, v5.543–v5.546, v5.548–v5.553, v5.1019–v5.1025 | Graphs, networks, matroids, designs, codes, automata, games, propositional formulas. |
| `V5-FAM-TAB` · v5.67–v5.81, v5.554–v5.562, v5.1026–v5.1028 | Partitions, compositions, words, tableaux, trees, symmetric functions, species. |
| `V5-FAM-CVX` · v5.82–v5.85, v5.563–v5.565, v5.1029 | Polyhedra, cones, fans, lattice polytopes, linear and conic programs. |
| `V5-FAM-ALGGEO` · v5.472–v5.480, v5.582–v5.583, v5.1037–v5.1039 | Curves, surfaces, abelian and toric varieties, vector bundles, stacks, Hodge structures. |
| `V5-FAM-NUM` · v5.86–v5.91, v5.566–v5.573, v5.1030–v5.1031 | Elliptic curves, modular forms and symbols, L-functions, Drinfeld modules, Dirichlet characters. |
| `V5-FAM-TOP` · v5.481–v5.497, v5.584–v5.589, v5.1040–v5.1046 | Simplicial sets and complexes, CW complexes, knots, manifolds, smooth maps, Lie groups. |
| `V5-FAM-ANA` · v5.92–v5.99, v5.574–v5.581, v5.1032–v5.1036 | Special functions, differential equations, transforms, probability, symbolic expressions. |

The following rows include separately specified results and controls.

| Scope and milestones | Mathematics |
| --- | --- |
| `V5-PAR` · v5.515–v5.516 | The documented Sage methods are compared with the catalogue. |
| `V5-END` · v5.517–v5.518, v5.620–v5.623 | Logging, the client and one complete research session; every requirement of the project is closed. |

## Requirements

- **FR-101 (test)**: For every catalogue item of the version there is a sealed statement of its `test:` fact and a sealed statement that is false or refused. Every item with a value that can be written down has a generated family. The expected values are proved in Lean. The statements are committed before an implementation of the item exists, and they name no implementation.
- **FR-102 (integration)**: Each milestone sets the pinned revisions to those that its milestones in the other repositories published, and adds the statements that pass to `tests/green.txt`. A green statement stays green.
- **FR-103 (integration)**: The audit of each milestone is published. Every pair of a native item and a region is either covered and passing, or listed as open.
- **FR-104 (closing tasks)**: Each earlier task that delivers a version of a category keeps its id and every mathematical statement of its record. It runs after the generated tasks of its category, adds the statements that are missing, and marks that category version as delivered.
- **FR-105**: No generated task and no closing task changes a file below `CasElaborator/`. A new category needs no change of the evaluator.
- **FR-106 (integration)**: The last task of the version publishes `releases/v5.toml` with the revisions, `releases/v5.cells` with the pairs that the version promises, and the tag `v5.0`.

The requirements FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015 and the criteria SC-001, SC-002, SC-003, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009, SC-010 of [feature 001](../001-categorical-research-language/spec.md) stay in force; the records of this feature cite them by these ids.

## Success criteria

- **SC-101**: Each item of the version occurs in a sealed test task, and `python3 scripts/check_corpus.py` exits 0.
- **SC-102**: `just accept` ends `result: CONSISTENT` at the end of every milestone.
- **SC-103**: `just audit --require releases/v5.cells` exits 0 at the release.
- **SC-104**: `python3 scripts/check_frozen.py "$(cat frozen.tag)"` prints `frozen: no kernel change` at every milestone of generated tasks.

## Out of scope

An open region at the end of the version is not a defect of the version; it is published in the audit and becomes later implementation work. A catalogue item is not weakened to fit an implementation.
