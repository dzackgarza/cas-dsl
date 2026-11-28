# Quickstart and Validation

Use the current shared Lean/Mathlib closure and the actual public kernel session.
The kernel's source-level tests inspect typed readings, exact prepared calls,
dispatch, reply admission, selected occurrences and later use. Missing implementations
and protocol peers can exercise these without numerical computations. Integration
uses separately registered real leaves. T003 establishes the public acceptance driver
and its test recipes.

## Slice 1: independent session cases

The unchanged corpus is in `tests/acceptance/`. Supplementary source cells in
`tests/session/` preserve the genuine session cases of the removed prototype
without imposing its private Python API. Run them through the actual public session.

| Sequence (each file is one cell) | Independent outcome |
|---|---|
| warmup.cas → cardinalities.cas | Both warmup assertions succeed; all five subsequent assertions succeed in under two seconds after initialization. |
| ring-arithmetic.cas | All eight assertions succeed; numeral, operation and equality obligations follow their declared mathematical route. |
| define-product.cas → use-product.cas | All four subsequent assertions succeed, using the retained object and actual selected structure. |
| missing-implementation.cas with empty-leaves.json | NoImplementation, not an elaboration error. |
| implemented.cas with an implementing registration / empty-leaves.json | Assertion succeeds / assertion fails; discovery never computes the cardinality. |
| define-kept-binding.cas → failed-cell.cas → use-kept-binding.cas → use-rolled-back-binding.cas | Initial definition succeeds, assertion fails, retained binding succeeds, uncommitted binding fails elaboration. |

Also exercise an actual public source expression with genuinely unagreed structural
routes; require AmbiguousRoute before any leaf call. Do not substitute a synthetic
resolver graph or special test endpoint.

## Complete acceptance

Run the seven original named files at US2, the complete lattice/RX01–08/RX-LIFT
files at US3 and all 32 unchanged files at US4. Execute every original fixed
same-question control and independently expected outcome. At US5 execute the live
notebook, connected workflows, lifecycle controls and frozen extension trials.
Complete the full original performance budgets. Source checks alone are not
mathematical acceptance.
