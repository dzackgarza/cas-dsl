# Version 4: forms, lattices and research computations

**Depends on:** version 3, [feature 003](../003-version-3/spec.md).

## Purpose

Bilinear and quadratic forms on modules, integral lattices with their genera, and finite quadratic modules. Forms take values in a module, and nondegeneracy, symmetry and integrality are properties that define full subcategories with inclusions.

When the version is released, a reader can write a statement about any object, construction or method of these categories in the language. It is computed where an implementation covers its input, and otherwise reported as a gap that names the operation and the region. The interfaces are the items of the [category catalogue](https://github.com/dzackgarza/lean-categories/blob/main/specs/012-category-interfaces/spec.md).

## What the version delivers

Use the [programme index](../001-categorical-research-language/plan/milestones.tsv) for execution order and [the task list](tasks.md) for the examples and checks. The identifiers in each row locate the work in that scope.

| Scope and milestones | Mathematics |
| --- | --- |
| `V4-FORM-A` · v4.2–v4.10, v4.200, v4.400–v4.406 | Bilinear, quadratic, sesquilinear and symplectic forms with values in a module; radicals, orthogonal sums, change of rings; forms relative to a chosen basis; sums of squares. |
| `V4-FORM-B` · v4.30–v4.45, v4.201–v4.207, v4.407–v4.415 | Integral lattices, duals, discriminant groups with their forms, overlattices, isometries, genera and spinor genera, binary quadratic forms, definite and Lorentzian lattices. |

The following rows include separately specified results and controls.

| Scope and milestones | Mathematics |
| --- | --- |
| `V4-RES-A` · v4.46–v4.47, v4.300–v4.301 | Research computations with groups, ideals, algebras and schemes run as statements. |
| `V4-RES-B` · v4.49–v4.51, v4.302 | Research computations with lattices and modules run as statements. |

## Requirements

- **FR-101 (test)**: For every catalogue item of the version there is a sealed statement of its `test:` fact and a sealed statement that is false or refused. Every item with a value that can be written down has a generated family. The expected values are proved in Lean. The statements are committed before an implementation of the item exists, and they name no implementation.
- **FR-102 (integration)**: Each milestone sets the pinned revisions to those that its milestones in the other repositories published, and adds the statements that pass to `tests/green.txt`. A green statement stays green.
- **FR-103 (integration)**: The audit of each milestone is published. Every pair of a native item and a region is either covered and passing, or listed as open.
- **FR-104 (closing tasks)**: Each earlier task that delivers a version of a category keeps its id and every mathematical statement of its record. It runs after the generated tasks of its category, adds the statements that are missing, and marks that category version as delivered.
- **FR-105**: No generated task and no closing task changes a file below `CasElaborator/`. A new category needs no change of the evaluator.
- **FR-106 (integration)**: The last task of the version publishes `releases/v4.toml` with the revisions, `releases/v4.cells` with the pairs that the version promises, and the tag `v4.0`.

The requirements FR-001, FR-002, FR-003, FR-004, FR-005, FR-006, FR-007, FR-008, FR-009, FR-010, FR-011, FR-012, FR-013, FR-014, FR-015 and the criteria SC-001, SC-002, SC-003, SC-004, SC-005, SC-006, SC-007, SC-008, SC-009, SC-010 of [feature 001](../001-categorical-research-language/spec.md) stay in force; the records of this feature cite them by these ids.

## Success criteria

- **SC-101**: Each item of the version occurs in a sealed test task, and `python3 scripts/check_corpus.py` exits 0.
- **SC-102**: `just accept` ends `result: CONSISTENT` at the end of every milestone.
- **SC-103**: `just audit --require releases/v4.cells` exits 0 at the release.
- **SC-104**: `python3 scripts/check_frozen.py "$(cat frozen.tag)"` prints `frozen: no kernel change` at every milestone of generated tasks.

## Out of scope

An open region at the end of the version is not a defect of the version; it is published in the audit and becomes later implementation work. A catalogue item is not weakened to fit an implementation.
