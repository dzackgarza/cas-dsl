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
**Constraints**: Constitution I–VII; no semantic inference in the runtime or leaves;
immutable original corpus; ≤6000 Lean and ≤2000 Python production lines; ≤400 spec+plan
lines. Use released public contract, not the archived package directory.
**Scale/Scope**: Five baseline stories and their complete original acceptance; later
research consumers and broader parity remain separate obligations.

## Constitution Check

- I–III: Lean consumes accepted typed declarations and retains complete selected
  occurrence data; exact operation/input addresses and explicit transports follow
  semantic selection. No printed-metadata parser, guessed family or carrier dispatch.
- IV: Persistent worker owns mathematical context; Python holds opaque context tokens
  and live handles, executes the one closed ANF contract, and commits only on success.
  The contract repository owns cas-computation/2 and the SDK.
- V: The smallest real vertical path starts at sets/cardinals/rings. Repair formal and
  computational gaps at their owners within the story. No all-kernel-first gate.
- VI–VII: Real acceptance and negative controls; small focused test loop, no custom
  audit or timing infrastructure; defer independent full trials/final performance
  until the relevant capabilities exist. Reuse existing engines and standard tools.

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
