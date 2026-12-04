# Quickstart and Validation

Use the current shared Lean/Mathlib closure and the actual public kernel session.
The kernel's source-level tests inspect typed readings, exact prepared calls,
dispatch, reply admission, selected occurrences and later use. Missing implementations
and protocol peers can exercise these without numerical computations. Integration
uses separately registered real leaves. T003 establishes the public acceptance driver
and its test recipes.

## Development feedback

[#16](https://github.com/dzackgarza/cas-dsl/issues/16) owns the
implementation and acceptance of the agent development loop, coordinated
with [lean-categories#248](https://github.com/dzackgarza/lean-categories/issues/248).
The workflows below are required behavior, not a claim that the
current justfile implements them. Reuse the actual supported native
toolchain and shared recipes.

- Inspect actual declarations/signatures/references and unresolved
  obligations; sync the exact edited document and obtain current
  structured diagnostics. Use Beam's non-mutating position-bound
  speculation for candidate terms/commands; apply the selected source
  edit, sync, checkpoint and refresh affected importers when supported.
- Use focused native Lean/Lake checks and the exact affected public
  mathematical positive/negative case. A development checkpoint is not
  an independent batch build. After a real kernel edit rebuild and
  refresh the running CAS executable; an old warm worker cannot test
  changed code. Observe the actual native call, typed admission, result
  and later use. Do not race external builds with live Beam workspaces.
- The progressively stronger public/private justfile workflows in #16
  separate one declaration/case from commit, push and independent CI
  checks: focused checks of changed declarations and the exact real case;
  commit checks of affected code and regressions; push verification of
  affected importers and integrations; independent ordinary CI build,
  full applicable mathematical acceptance and appropriate formal checks.
  Public recipes expose these useful actions; private recipes handle
  container, cache, transport and process mechanics. Use upstream
  Lake import analysis, profiling, lint and focused negative diagnostics
  rather than maintaining another compiler-feedback subsystem.
  Use compatible caches and stable semantic import boundaries;
  keep provisioning, broad suites and profiling out of ordinary edits.
  Measure paired real edit-to-diagnostics and edit-to-result intervals,
  actual rebuild fanout, setup and contention. Preserve the existing
  warm-cell and full-workload acceptance budgets.

## First real category versions

Co-develop the initial checked Lean session and real finite category
implementations with the typed contract (T002/T003). Exercise the
[initial finite computation and cardinality transport](category-versions.md#a-finite-mathematical-interface)
directly through Lean, including the selected core arrow and both invalid
inverse controls, membership, retained results and connection/failure cases.
No surface parser or previously released contract is a prerequisite.
Release and pin the jointly verified contract revision in T002.

Once the reader exists, run tests/category-versions/sets-v0.cas and
sets-maps-v0.cas through the same API. These are the literal independent
mathematical acceptance of the initial finite release slice,
not examples to hard-code or completion of every @0 obligation. Run sets-v1.cas at the subsequent Sets@1
frontier; the complete version obligations remain in the milestone table.
The category-local research selects existing native CAS calls and the
engine's own provider language.

## Original set/cardinal/ring session cases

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

Run each category version's complete source cases as its actual dependencies
become available. Execute every positive and negative source file in
[tests/spike](../../tests/spike/README.md) in addition to the fixed corpus.
Use each negative cell independently with its prescribed outcome. Retain the original integration exits: the seven named files,
all lattice/RX01–08/RX-LIFT files, all 32 unchanged files, every original fixed
same-question control and independently expected outcome. Execute the live
notebook, connected workflows, lifecycle controls and frozen extension trials.
Complete the full original performance budgets. Source checks alone are not
mathematical acceptance.
