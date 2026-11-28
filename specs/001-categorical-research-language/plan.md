# Implementation Plan: Categorical Mathematical Research Language

**Branch**: `main` | **Date**: 2026-11-28 | **Spec**: [spec.md](spec.md)

**Input**: The five delivery slices in [#1](https://github.com/dzackgarza/cas-dsl/issues/1)
and the original fixed mathematical acceptance, as preserved in the specification.

## Summary

Build the mathematical kernel in Lean against actual upstream declarations.
Execute its closed typed, occurrence-indexed plans through the language-neutral leaf
contract; use a minimal mechanical bridge only where needed. Deliver one
real mathematical story at a time, from source to actual engines and checked results.
Implement afresh against the authoritative declarations and execution contract.

## Technical Context

**Language/Version**: Lean and Mathlib at the single current shared research-image tuple.
There is no prescribed bridge or leaf implementation language. Reuse the simplest established
Lean interoperability mechanism compatible with the shared toolchain.
**Core Dependencies**: lean-categories and lean-cas-dsl-leaf-contracts.
**Integration**: lean-jupyter-kernel and registered leaves. Sage/GAP/Catlab/PARI/
Singular/SymPy or native libraries are leaf dependencies, not core dependencies.
**Storage**: In-memory typed session/occurrence state and backend handles; existing source,
manifest and independent acceptance files; durable compact logs outside Git.
**Testing**: Public session and .cas assertions, targeted Lean and public-session tests, real leaf
execution, original independent/frozen trials and live notebook.
**Target Platform**: Linux sage-research container; no per-checkout Lean/Mathlib fork.
**Project Type**: Mathematical language elaborator, session runtime and notebook integration.
**Performance Goals**: SC-001/006; explicit initialization, lazy construction, focused
feedback, final full-input performance budgets.
**Constraints**: Current engineering choices are a Lean elaborator (≤6000 production
lines), any necessary mechanical bridge (≤2000 production lines regardless of language), no Expr.mdata occurrence side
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
- IV–V: The Lean kernel owns mathematical context, resolution and selected plans.
  Any bridge holds opaque tokens and handles and performs only mechanical execution
  and atomic publication. Use the released language-neutral contract. Formal discharge, generic preservation and real
  computation each establish their own claim; no proxy acceptance.
- VI–VII: Develop generic mechanisms using the first integration story as a consumer.
  Test actual prepared requests, admission and selected-data preservation separately
  from their numerical answers. Fix missing declarations and realizations only at
  their owners; run the complete integration story against real leaves. Keep feedback
  focused and preserve the independent trials and final workload checks.

## Project Structure

### Documentation (this feature)

`spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/execution.md`,
`quickstart.md`, `tasks.md`, `checklists/requirements.md`.

### Source Code (repository root)

```text
CasElaborator/       syntax, typed context/selection, upstream bridge, ANF, worker
mechanical bridge   only necessary I/O, exact dispatch, handles and session mechanics
tests/              public-session and boundary regressions
tests/acceptance/   original independent .cas files (unchanged)
```

**Structure Decision**: Keep the whole mathematical kernel in Lean; do not create a
second language-specific core. Separate pure reader/route algorithms from the imported
environment. Use the released leaf contract directly or its appropriate binding.
A closed ANF is a typed execution plan, not a requirement for a separate VM or JSON
transport. Prefer existing Lean integration to hand-rolled interop; select a bridge
implementation using the actual shared environment in T001–T002, not leaf libraries.
Notebook changes belong in lean-jupyter-kernel. Category declarations and implementations
belong to lean-categories and lean-cas-dsl-leaves respectively.

## Delivery order

These are integration milestones for the whole product, not kernel implementation
packages. In cas-dsl the implementation tasks concern only generic mechanisms
(e.g. reading registered constructors and composing typed functor actions).
Category-specific definitions are upstream; computational work is owned by [lean-cas-dsl-leaves#8](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/8).
A kernel test may inspect a selected request with a protocol peer without a
real engine implementation. An integration milestone requires real results.

| Story | Issue | Vertical capability / exit |
|---|---|---|
| US1 | #2 | Sets, cardinals, rings, actual constructor transport; both real computations and refusal cases, warm <2 s |
| US2 | #3 | Graphs, maps, cones/legs/mediators, inclusions and matrices; seven full named files |
| US3 | #4 | Classifiers, retained cells/reindexing/presentations, MonoLift and lattices; RX01–08 and both full RX-LIFT files |
| US4 | #5 | Polynomial, scheme, calculus, differentials, series and indexed objects; every original .cas outcome |
| US5 | #6 | Live notebook, lifecycle/discovery and independent frozen extension; full original connected workloads |

Implement and converge the generic mechanisms needed by each story, then run its
integration acceptance. Missing category/operation declarations or proof procedures
are lean-categories work; missing protocol features are leaf-contract work;
missing computations are leaf work. Do not implement any of these in the kernel.
A contributor may switch to the owning repository to resolve the dependency, then
return to the consumer. An absent leaf does not prevent testing the generic reading
and dispatch mechanism. Use the smallest representative test for an edit; at each story
exit run its complete public acceptance and preserve earlier stories. Final independent
arguments/trials and performance are part of baseline completion, not preconditions to
building unrelated functionality. See [quickstart](quickstart.md) for validation.

## Complexity Tracking

No constitutional exception is proposed. US1 must satisfy the actual mathematical
and execution contracts from its first implementation. The original #2 audit
identifies toolchain, wire, selected input-form and state ownership gaps; [research](research.md) and
[execution contract](contracts/execution.md) settle their design, [tasks](tasks.md)
assign the actual remediation. Preserve all prior mathematical obligations and
the later issue-owned delivery scopes in the specification.
