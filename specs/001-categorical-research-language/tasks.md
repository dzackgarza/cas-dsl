# Tasks: Categorical Mathematical Research Language

**Input**: [spec](spec.md), [plan](plan.md), [research](research.md),
[data model](data-model.md), [execution contract](contracts/execution.md).
**Tests**: Use actual public source and independent expectations; reproduce defects
before fixing them. Keep the fixed corpus unchanged.
**Organization**: All implementation tasks below belong to the generic kernel.
Story names identify integration consumers, not source-module names. Mathematical
declarations, protocol changes and [computational realizations](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/8) are work in their
own repositories. Do not add category-specific cases, leaves or engine dependencies
here. Test the kernel's actual reading and dispatch without requiring computed
answers; execute each complete story with real registered leaves at its integration
exit. All original acceptance requirements remain due.

## Format: `[ID] [P?] [Story] Description`

Paths and implementation assignments are local to cas-dsl. External repositories supply inputs through their published interfaces.

## Phase 1: Setup (Shared Infrastructure)

- [ ] T001 Align `lean-toolchain`, `lake-manifest.json`, `lakefile.lean` and `justfile` with the current single shared sage-research dependency tuple (sage#13, issue #2 TOOLCHAIN); build without the archived checkout.

## Phase 2: Foundational (Prerequisites for the first real story)

- [ ] T002 Use the released language-neutral leaf contract and actual registrations in the shared environment. Select the smallest compatible host/interop mechanism if needed; verify the real handshake and registered call without a local SDK copy or dependency on a leaf's language. A missing contract feature belongs to lean-cas-dsl-leaf-contracts, not a local shim.

## Phase 3: Generic reading, route selection and execution (US1 integration)

**Goal**: #2, actual source-to-engine arithmetic and cardinality with correct authority.
**Independent Test**: Both positive computations, missing registration, source-level C6 refusal, retained bindings and warm feedback (SC-001).

- [ ] T003 [US1] Add the public .cas acceptance driver and `justfile` acceptance/test recipes; exercise the original cardinal/ring source, empty-manifest and genuine source ambiguity controls, with independent expected outcomes. Retain all independent session cases in [the validation guide](quickstart.md) through the actual public session; no synthetic probe substitutes for a public assertion.
- [ ] T004 [US1] Load the actual upstream typed Lean catalogue and implement generic source reading, admission and registered formal evaluation; derive entries and readings from typed declarations, not printed metadata or local mathematical spelling tables. Use upstream declarations; implement any missing formal declaration at its upstream owner, not locally (FR-001/002).
- [ ] T005 [US1] Implement complete generic first-binding structural route resolution, whole-family comparison and permitted explicit designation. Preserve actual constructor-functor transport, all registered literal maps, selected operation and exact input form; refuse unagreed source readings before dispatch. No local mathematical tables or candidate fallback (FR-003/005, #2 ROUTE).
- [ ] T006 [US1] Implement the single closed ANF schema and checked selected-context/occurrence model in the Lean kernel and its necessary mechanical execution interface. Commit opaque context and handles atomically; validate full replies, distinguish error strata and perform declared equality instead of host-language mathematical inference. Prove behavior through a failed cell and subsequent successful reuse (FR-004/005/007, #2 WIRE/STATE).
- [ ] T007 [US1] Run all US1 source tests against independently implemented leaves through the public-session acceptance driver and focused suite; establish both required positive computations, negative strata and warm <2 s (SC-001).

**Checkpoint**: US1 is a usable mathematical session, not a protocol-peer observation.

## Phase 4: Generic dependent morphisms and selected constructions (US2 integration)

**Goal**: #3, actual maps and retained universal data in subsequent computations.
**Independent Test**: The seven complete named .cas files (SC-002).

- [ ] T008 [US2] Extend the public-session acceptance driver with the independent seven-file source suite and selected-occurrence, dependent endpoint, admission and wrong-domain regressions.
- [ ] T009 [US2] Extend the generic registered literal, morphism, application, composition, dependent-parameter and admission mechanisms; use upstream evidence and actual endpoints, never shape matching.
- [ ] T010 [US2] Extend generic execution and retained selected-construction data for all declared limits, colimits, fields and universal maps; validate mandatory fields and the exact parent occurrence.
- [ ] T011 [US2] Run all seven files in `tests/acceptance/` through the public driver against independent registered leaves; retain every result and refusal (FR-004–006, SC-002).

## Phase 5: Generic refinements, coherence and transport (US3 integration)

**Goal**: #4, actual selected refinements, comparisons, lifts and formed lattices.
**Independent Test**: lattices.cas, RX01–RX08 and both full RX-LIFT files (SC-002).

- [ ] T012 [US3] Add the unchanged RX01–08, RX-LIFT and lattice cases to the public-session acceptance driver; include unresolved comparisons, distinct equal-carrier selections, nonzero factors and all 22 retained bindings.
- [ ] T013 [US3] Implement classifier evidence, true/false/unknown properties and simultaneous retained refinements in `CasElaborator/Elaborate.lean` and the typed context; propagate actual functor/cell components, fibration maps and nonidentity presentation comparisons through the common route mechanism.
- [ ] T014 [US3] Implement complete prescribed MonoLift stages and factorization with exact retained earlier outputs in `CasElaborator/Anf.lean`, elaboration and mechanical execution; preserve actual selected arrows and module forms, not only apices or tags.
- [ ] T015 [US3] Execute all named files under `tests/acceptance/` with independent registered leaves, all prescribed transports and positive/negative lift outcomes (FR-003–006, SC-002).

## Phase 6: Generic parameterized operations, binders and deferred values (US4 integration)

**Goal**: #5, all 32 unchanged fixed source files.
**Independent Test**: Every original question, positive result and protected refusal (SC-003).

- [ ] T016 [US4] Extend the public-session acceptance driver to all fixed files and original RX09/RX10 outcome and provider controls; retain exact source questions and independently authored expected relations.
- [ ] T017 [US4] Extend the generic typed reader to compose registered parameterized construction, operation and morphism entries. Exercise the prescribed polynomial, multivariable, scheme and differential consumers; all concrete definitions and computations remain external.
- [ ] T018 [US4] Extend generic typed elaboration, deferred execution and retained context for registered binders, exact/approximate requests and callable/indexed lazy families. Exercise the prescribed calculus, series and progression consumers using external declarations and realizations. Discharge only registered evidence; no evaluation merely to construct or inspect.
- [ ] T019 [US4] Execute every fixed `tests/acceptance/` file, including original read-time rejection, composed operations and all fixed same-question execution controls. Repair actual gaps at their owner until SC-003 holds; preserve earlier stories.

## Phase 7: User Story 5 - Live notebook and generic extension (Priority: P5)

**Goal**: #6, a usable research session with independent extension.
**Independent Test**: Actual connected notebooks, lifecycle/inspection controls and frozen trials (SC-004).

- [ ] T020 [US5] Exercise the real multi-cell notebook path and prescribed lifecycle, cancellation, inspection and extension scenarios in public-session tests and lean-jupyter-kernel's integration tests, with original fixed expectations and independent trial inputs.
- [ ] T021 [US5] Integrate the public Lean-kernel session with lean-jupyter-kernel; deliver actual mathematical rendering, inert discovery and inspection, selected context/provenance and available/unavailable implementation information.
- [ ] T022 [US5] Complete owner-generation, capture, deferred result, session close/restart, cancellation and failure behavior in the Lean kernel and session/transport mechanics; enforce complete reply admission, no stale dispatch, no implicit replay and atomic publication.
- [ ] T023 [US5] Execute all original connected research workflows and the live notebook, including the 17 original connected assertions across the required areas. Reuse actual intermediate values and maps; all original lifecycle and inert queries hold (FR-007/008).
- [ ] T024 [US5] Freeze the applicable baseline (mathematics, kernel, contract, objects, leaves, consumer and expectations); run every prescribed independently selected extension/replacement trial through the public interfaces. Repair the general mechanism and refreeze if a trial exposes a defect, never accommodate its concrete example (FR-009, SC-004).

## Phase 8: Complete baseline acceptance

- [ ] T025 Establish and verify the original separate complete-reading/meaning-invariance, conditional generic preservation and independent actual-delivery obligations (FR-010, SC-005) against the Lean kernel, any mechanical bridge and real leaves; use the full historical independent controls referenced in spec.md, not finite controls in place of the general argument.
- [ ] T026 Meet SC-006 on the full original inputs (99-root 3×3 kernel and full 22-binding RX-LIFT), with recorded phase timings and the correct shared environment; run the complete baseline and `just test` in both cas-dsl and lean-cas-dsl-leaves. Repair the responsible mechanism, not the budget or the workload.

## Dependencies & Execution Order

T001–T002 establish the necessary environment/contract; T003–T007 deliver US1.
Then US2 → US3 → US4 → US5 → full baseline acceptance. Within a story,
test the generic kernel behavior, implement the required mechanism and execute the full
integration exit. The same implementation must consume other admitted declarations
without accommodating edits; never implement a mathematical subject in the kernel. No future story's
unrelated proof or infrastructure work blocks the present story. Independent
source/engine work may run concurrently when dependencies permit, but no two
agents should rewrite the common reader or execution mechanism concurrently.

## Implementation Strategy

Use speckit-implement and speckit-converge on the generic kernel mechanisms needed
by the first unfinished integration story. A convergence finding must identify a missing original
requirement or a real defect, not create a separate procedural prerequisite.
Keep the original acceptance and all five exits intact. Later full-B0/parity
and recovered research-consumer issues #7–#9 remain separate as specified.
