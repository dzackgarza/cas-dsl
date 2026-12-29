# Version 2: the ordinary categories: sets, orders, groups, rings, modules

**Depends on:** version 1, [feature 001](../001-categorical-research-language/spec.md).

## Purpose

The categories on which all later mathematics is built: sets, ordered sets, magmas up to groups, semirings up to fields, and modules with all the classes of modules in daily use. Each category has all sets, all groups or all modules over the ring as its objects. A restriction such as finiteness is a condition on a statement with a reason, never part of the category, unless the category is named after it.

When the version is released, a reader can write a statement about any object, construction or method of these categories in the language. It is computed where an implementation covers its input, and otherwise reported as a gap that names the operation and the region. The interfaces are the items of the [category catalogue](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/spec.md).

## What the version delivers

Use the [programme index](../001-categorical-research-language/plan/milestones.tsv) for execution order and [the task list](tasks.md) for the examples and checks. The identifiers in each row locate the work in that scope.

| Scope and milestones | Mathematics |
| --- | --- |
| `V2-SETS-A` · v2.30–v2.32, v2.200, v2.400–v2.406 | All sets and all maps: composition, equality, products, coproducts, equalizers, coequalizers, fibre products, pushouts, limits and colimits of small diagrams, exponentials, images; the category of arrows. |
| `V2-SETS-B` · v2.34–v2.38, v2.201–v2.202, v2.204, v2.407 | Isomorphisms of sets; cardinals with sum, product and power; operations that need finiteness; subobjects, their Boolean operations, and predicates on points and on subsets. |
| `V2-SETS-C` · v2.39–v2.41, v2.205–v2.206, v2.408 | Sets over and under a fixed set, pointed sets and their adjunctions, sets with an endomorphism. |
| `V2-SETS-D` · v2.42–v2.44, v2.207, v2.409–v2.410 | The order of cardinalities; countable sets, where an enumeration exists; enumerated and listed sets, where one is chosen; maps that preserve positions. |
| `V2-SETS-E` · v2.46–v2.48, v2.208–v2.210, v2.411 | Quotients by relations, injective maps, relations, partial maps, diagrams of sets. |
| `V2-ORD-A` · v2.50–v2.56, v2.212–v2.214, v2.412–v2.413 | Preorders, partial and linear orders, well-orders with ordinal arithmetic, Boolean algebras. |
| `V2-GRP-A` · v2.57–v2.63, v2.215, v2.414–v2.416, v2.420 | Magmas, semigroups and monoids, written multiplicatively and additively; free monoids and presentations. |
| `V2-GRP-B` · v2.64–v2.70, v2.216–v2.219, v2.417–v2.419 | Groups and abelian groups; subgroups, normal subgroups and quotients; actions, orbits, stabilizers and torsors; arrows of groups. |
| `V2-RNG-A` · v2.72–v2.76, v2.221, v2.421–v2.425 | Semirings, rings, commutative rings, division rings and fields; units, characteristic, localization, the ring of integers. |
| `V2-RNG-B` · v2.224 | Ideals and their operations; ideals with chosen generators; Gröbner bases for a chosen monomial order; finite fields. |
| `V2-MOD-A` · v2.78–v2.80, v2.82, v2.84, v2.225–v2.226, v2.228, v2.426–v2.435 | All modules over a ring and all linear maps: kernels, cokernels, direct sums and products, Hom and tensor product, change of rings; free modules on a set with their universal property. |
| `V2-MOD-B` · v2.86–v2.92, v2.229–v2.231, v2.436–v2.442 | Modules with a chosen basis, coordinates, free and finitely generated modules, matrices relative to chosen bases, normal forms, decompositions over a principal ideal domain. |
| `V2-MOD-C` · v2.93–v2.105, v2.232–v2.237, v2.239–v2.241, v2.443–v2.448 | Submodules and quotient modules with their lattice operations; isomorphisms of modules and their invariants; modules with a point; finitely presented modules and presentations; endomorphisms and their normal forms; vector spaces. |

The following rows include separately specified results and controls.

| Scope and milestones | Mathematics |
| --- | --- |
| `V2-M00` · v2.1–v2.2 | The decisions on dependencies and enumerations of the former implementations are recorded, and the timings of the check recipes are published. |
| `V2-M01` · v2.18 | Every form of statement and expression of the language is read and evaluated. |

## Requirements

- **FR-107** A maintainer can reproduce a catalogue delivery and its independent inputs without turning the authoring steps into publication points. Regeneration preserves approved changes and refuses unknown outcomes.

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
