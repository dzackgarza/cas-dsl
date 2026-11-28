# Implementation Plan: Categorical Mathematical Research Language

**Branch**: `main` | **Date**: 2026-11-28 | **Spec**: [spec.md](spec.md)

**Input**: The five delivery slices in [#1](https://github.com/dzackgarza/cas-dsl/issues/1)
and the original fixed mathematical acceptance, as preserved in the specification.

## Summary

Build a persistent Lean elaborator against the actual upstream mathematical declarations
and a small Python executor for closed, typed, occurrence-indexed ANF. Deliver one
real mathematical story at a time, from source to actual engines and checked results.
The prototype at `55ca799` is a starting point, not the design authority.

## Technical Context

**Language/Version**: Lean and Mathlib at the single current shared research-image tuple;
Python 3.12+ compatible with the contract SDK and configured engines.
**Primary Dependencies**: lean-categories, lean-cas-dsl-leaf-contracts, lean-cas-dsl-leaves,
lean-jupyter-kernel, mature Sage/GAP/Catlab/PARI/Singular/SymPy routines.
**Storage**: In-memory typed session/occurrence state and backend handles; existing source,
manifest and independent acceptance files; durable compact logs outside Git.
**Testing**: Public session and .cas assertions, targeted Lean/pytest tests, real leaf
execution, original independent/frozen trials and live notebook.
**Target Platform**: Linux sage-research container; no per-checkout Lean/Mathlib fork.
**Project Type**: Mathematical language elaborator, session runtime and notebook integration.
**Performance Goals**: SC-001/006; explicit initialization, lazy construction, focused
feedback, final full-input performance budgets.
**Constraints**: Current engineering choices are a Lean elaborator (≤6000 production
lines), a Python executor (≤2000 production lines), no Expr.mdata occurrence side
channel, and an active spec+plan of ≤400 lines. Keep raw runtime logs and timing
JSONL out of Git; retain compact durable timing records with the repository and
associated results. Use the shared research container and released public contract,
not the archived package directory. These are plan constraints, not mathematical
axioms or constitutional completion conditions. The original acceptance remains fixed.
**Scale/Scope**: Five baseline stories and their complete original acceptance; later
research consumers and broader parity remain separate obligations.

## Constitution Check

- I–III: Deliver real mathematical computations; use independently accepted typed
  declarations and retain complete selected occurrence data. No printed-metadata
  parser, guessed family or carrier dispatch.
- IV–V: The Lean worker owns mathematical context; Python holds opaque context tokens
  and live handles, executes the one closed ANF contract, and commits only on success.
  Use the contract-owned SDK. Formal discharge, generic preservation and real
  computation each establish their own claim; no proxy acceptance.
- VI–VII: Start with sets/cardinals/rings, fix actual source-owner dependencies,
  and extend through the real vertical stories. Maintain focused public regression
  feedback, lightweight timing and actual independent trials/final workload checks
  when the applicable capabilities exist. Reuse existing engines and standard tools.

## Project Structure

### Documentation (this feature)

`spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/execution.md`,
`quickstart.md`, `tasks.md`, `checklists/requirements.md`.

### Source Code (repository root)

```text
CasElaborator/       syntax, typed context/selection, upstream bridge, ANF, worker
src/cas_runtime/    wire decoding, exact dispatch, handles, session transaction
tests/python/       public-session and boundary regressions
tests/acceptance/   original independent .cas files (unchanged)
```

**Structure Decision**: Keep semantic elaboration in Lean and execution in Python.
Separate pure reader/route algorithms from the persistent imported environment.
Generated formal exports may be derived indexes, not substitutes for typed authority.
Use the released leaf contract SDK; do not maintain a second copy here.
Notebook changes belong in lean-jupyter-kernel. Category declarations and implementations
belong to lean-categories and lean-cas-dsl-leaves respectively.

## Delivery order

| Story | Issue | Vertical capability / exit |
|---|---|---|
| US1 | #2 | Sets, cardinals, rings, actual constructor transport; both real computations and refusal cases, warm <2 s |
| US2 | #3 | Graphs, maps, cones/legs/mediators, inclusions and matrices; seven full named files |
| US3 | #4 | Classifiers, retained cells/reindexing/presentations, MonoLift and lattices; RX01–08 and both full RX-LIFT files |
| US4 | #5 | Polynomial, scheme, calculus, differentials, series and indexed objects; every original .cas outcome |
| US5 | #6 | Live notebook, lifecycle/discovery and independent frozen extension; full original connected workloads |

Implement and converge each story before moving on. If a category, operation, proof,
port or engine routine is missing, complete the necessary source-owner change and
return to the story. Use the smallest representative test for an edit; at each story
exit run its complete public acceptance and preserve earlier stories. Final independent
arguments/trials and performance are part of baseline completion, not preconditions to
building unrelated functionality. See [quickstart](quickstart.md) for validation.

## Complexity Tracking

No constitutional exception is proposed. Current implementation violations are defects
to repair in US1, not exceptions. The original #2 audit identifies toolchain, wire,
selected input-form and state ownership gaps; [research](research.md) and
[execution contract](contracts/execution.md) settle their design, [tasks](tasks.md)
assign the actual remediation. Preserve all prior mathematical obligations and
the later issue-owned delivery scopes in the specification.
