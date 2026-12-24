# Version 2: the ordinary categories: sets, orders, groups, rings, modules

**Depends on:** version 1, [feature 001](../001-categorical-research-language/spec.md).

## Purpose

The categories on which all later mathematics is built: sets, ordered sets, magmas up to groups, semirings up to fields, and modules with all the classes of modules in daily use. Each category has all sets, all groups or all modules over the ring as its objects. A restriction such as finiteness is a condition on a statement with a reason, never part of the category, unless the category is named after it.

When the version is released, a reader can write a statement about any object, construction or method of these categories in the language. It is computed where an implementation covers its input, and otherwise reported as a gap that names the operation and the region. The interfaces are the items of the [category catalogue](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/spec.md).

## What the version delivers

| Milestones | Mathematics |
| --- | --- |
| v2.28–v2.32 | All sets and all maps: composition, equality, products, coproducts, equalizers, coequalizers, fibre products, pushouts, limits and colimits of small diagrams, exponentials, images; the category of arrows. |
| v2.33–v2.38 | Isomorphisms of sets; cardinals with sum, product and power; operations that need finiteness; subobjects, their Boolean operations, and predicates on points and on subsets. |
| v2.39–v2.41 | Sets over and under a fixed set, pointed sets and their adjunctions, sets with an endomorphism. |
| v2.42–v2.45 | The order of cardinalities; countable sets, where an enumeration exists; enumerated and listed sets, where one is chosen; maps that preserve positions. |
| v2.46–v2.48 | Quotients by relations, injective maps, relations, partial maps, diagrams of sets. |
| v2.49–v2.56 | Preorders, partial and linear orders, well-orders with ordinal arithmetic, Boolean algebras. |
| v2.57–v2.63 | Magmas, semigroups and monoids, written multiplicatively and additively; free monoids and presentations. |
| v2.64–v2.70 | Groups and abelian groups; subgroups, normal subgroups and quotients; actions, orbits, stabilizers and torsors; arrows of groups. |
| v2.71–v2.76 | Semirings, rings, commutative rings, division rings and fields; units, characteristic, localization, the ring of integers. |
| v2.77 | Ideals and their operations; ideals with chosen generators; Gröbner bases for a chosen monomial order; finite fields. |
| v2.78–v2.85 | All modules over a ring and all linear maps: kernels, cokernels, direct sums and products, Hom and tensor product, change of rings; free modules on a set with their universal property. |
| v2.86–v2.92 | Modules with a chosen basis, coordinates, free and finitely generated modules, matrices relative to chosen bases, normal forms, decompositions over a principal ideal domain. |
| v2.93–v2.105 | Submodules and quotient modules with their lattice operations; isomorphisms of modules and their invariants; modules with a point; finitely presented modules and presentations; endomorphisms and their normal forms; vector spaces. |

Further milestones have no catalogue categories:

| Milestones | Mathematics |
| --- | --- |
| v2.1–v2.17 | The decisions on dependencies and enumerations of the former implementations are recorded, and the timings of the check recipes are published. |
| v2.18 | Every form of statement and expression of the language is read and evaluated. |

## Requirements

- **FR-101 (test)**: For every catalogue item of the version there is a sealed statement of its `test:` fact and a sealed statement that is false or refused. Every item with a value that can be written down has a generated family. The expected values are proved in Lean. The statements are committed before an implementation of the item exists, and they name no implementation.
- **FR-102 (integration)**: Each milestone sets the pinned revisions to those that its milestones in the other repositories published, and adds the statements that pass to `tests/green.txt`. A green statement stays green.
- **FR-103 (integration)**: The audit of each milestone is published. Every pair of a native item and a region is either covered and passing, or listed as open.
- **FR-104 (closing tasks)**: Each earlier task that delivers a version of a category keeps its id and every mathematical statement of its record. It runs after the generated tasks of its category, adds the statements that are missing, and marks that category version as delivered.
- **FR-105**: No generated task and no closing task changes a file below `CasElaborator/`. A new category needs no change of the evaluator.
- **FR-106 (integration)**: The last task of the version publishes `releases/v2.toml` with the revisions, `releases/v2.cells` with the pairs that the version promises, and the tag `v2.0`.

The requirements FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015 and the criteria SC-001, SC-002, SC-003, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009, SC-010 of [feature 001](../001-categorical-research-language/spec.md) stay in force; the records of this feature cite them by these ids.

## Success criteria

- **SC-101**: Each item of the version occurs in a sealed test task, and `python3 scripts/check_corpus.py` exits 0.
- **SC-102**: `just accept` ends `result: CONSISTENT` at the end of every milestone.
- **SC-103**: `just audit --require releases/v2.cells` exits 0 at the release.
- **SC-104**: `python3 scripts/check_frozen.py "$(cat frozen.tag)"` prints `frozen: no kernel change` at every milestone of generated tasks.

## Out of scope

An open region at the end of the version is not a defect of the version; it is published in the audit and becomes later implementation work. A catalogue item is not weakened to fit an implementation.
