# Tasks: Categorical Mathematical Research Language

**Input**: [spec](spec.md), [plan](plan.md), [research](research.md),
[data model](data-model.md), [execution contract](contracts/execution.md).
**Tests**: Use actual public source and independent expectations; reproduce defects
before fixing them. Keep the fixed corpus unchanged.
**Organization**: Each story delivers a usable vertical capability. T001 and SDK
provisioning in T002 are support; the acceptance driver infrastructure in T003 is
support, while its mathematical assertions are product. Subsequent story tasks
are product-directed; classify any support code separately, irrespective of task
title. At each phase checkpoint invoke speckit-delivery-review using actual Git
and public outcomes; also invoke it when the daily or drift threshold is reached.
All tasks remain open until their actual behavior holds.

## Format: `[ID] [P?] [Story] Description`

Paths are relative to cas-dsl unless an owning sibling repository is named.

## Phase 1: Setup (Shared Infrastructure)

- [ ] T001 Align `lean-toolchain`, `lake-manifest.json`, `lakefile.lean` and `justfile` with the current single shared sage-research dependency tuple (sage#13, issue #2 TOOLCHAIN); build without the archived checkout.

## Phase 2: Foundational (Prerequisites for the first real story)

- [ ] T002 Reconcile the released `lean-cas-dsl-leaf-contracts/python/cas_port.py` and leaf registrations with the shared environment; remove the second SDK owner at `src/cas_port.py`, use the actual contract from `src/cas_runtime/leaf_client.py` and verify its handshake and a real registered call. Repair any missing input in its owning repository, not a local shim.

## Phase 3: User Story 1 - Sets, cardinals and rings (Priority: P1) — MVP

**Goal**: #2, actual source-to-engine arithmetic and cardinality with correct authority.
**Independent Test**: Both positive computations, missing registration, source-level C6 refusal, retained bindings and warm feedback (SC-001).

- [ ] T003 [US1] Add the selective public .cas acceptance driver in `tests/python/test_acceptance.py` and its `justfile` recipe; exercise the original cardinal/ring source, empty-manifest and genuine source ambiguity controls, with independent expected outcomes. Retain and strengthen `tests/python/test_slice1_mvp.py`; no synthetic probe substitutes for a public assertion.
- [ ] T004 [US1] Implement the actual upstream Lean catalogue/environment and source-dependent admission/evaluation in `CasElaborator/Main.lean`, `Catalogue.lean` and `Elaborate.lean`; replace printed-metadata parsing and hard-coded mathematical spellings with typed declaration-derived reading. Complete needed upstream formal declarations at lean-categories (FR-001/002).
- [ ] T005 [US1] Implement complete first-binding structural route resolution, whole-family comparison and permitted explicit designation in `CasElaborator/RouteCheck.lean` and `Elaborate.lean`. Preserve actual constructor-functor transport, numeral maps, selected operation and exact input form; refuse unagreed source readings before dispatch. No local mathematical tables or candidate fallback (FR-003/005, #2 ROUTE).
- [ ] T006 [US1] Implement the single closed ANF schema and checked selected-context/occurrence model in `CasElaborator/Anf.lean`, `Main.lean`, `src/cas_runtime/models.py`, `session.py`, `vm.py` and clients. Commit opaque context and handles atomically; validate full replies, distinguish error strata and perform declared equality instead of Python mathematical inference. Prove behavior through a failed cell and subsequent successful reuse (FR-004/005/007, #2 WIRE/STATE).
- [ ] T007 [US1] Complete real category implementations from sets through rings in lean-cas-dsl-leaves, including the actual selected constructor, cardinality, numeral, multiplication and equality route; use mature engines. Run all US1 source tests in `tests/python/test_acceptance.py` and the focused suite; establish both required positive computations, negative strata and warm <2 s (SC-001).

**Checkpoint**: US1 is a usable mathematical session, not a protocol-peer observation.

## Phase 4: User Story 2 - Maps, universal objects and linear algebra (Priority: P2)

**Goal**: #3, actual maps and retained universal data in subsequent computations.
**Independent Test**: The seven complete named .cas files (SC-002).

- [ ] T008 [US2] Extend `tests/python/test_acceptance.py` with the independent seven-file source suite and selected-occurrence, dependent endpoint, admission and wrong-domain regressions.
- [ ] T009 [US2] Extend `CasElaborator/Elaborate.lean` and the selected-context model for graph literals, maps, inclusions, actual application/composition, dependent parameters and constrained admission; use upstream evidence and actual endpoints, never shape matching.
- [ ] T010 [US2] Extend `CasElaborator/Anf.lean`, elaboration and `src/cas_runtime/vm.py` for selected products/coproducts, pullbacks, cones/cocones, actual legs, mediators and later use; validate mandatory fields and the exact parent occurrence.
- [ ] T011 [US2] Supply all needed set/function, fraction, inverse, module and matrix realizations in lean-cas-dsl-leaves from the published contracts and mature engines. Run all seven files in `tests/acceptance/` through the public driver; retain every result and refusal (FR-004–006, SC-002).

## Phase 5: User Story 3 - Classifiers, transport, lifts and lattices (Priority: P3)

**Goal**: #4, actual selected refinements, comparisons, lifts and formed lattices.
**Independent Test**: lattices.cas, RX01–RX08 and both full RX-LIFT files (SC-002).

- [ ] T012 [US3] Add the unchanged RX01–08, RX-LIFT and lattice cases to `tests/python/test_acceptance.py`; include unresolved comparisons, distinct equal-carrier selections, nonzero factors and all 22 retained bindings.
- [ ] T013 [US3] Implement classifier evidence, true/false/unknown properties and simultaneous retained refinements in `CasElaborator/Elaborate.lean` and the typed context; propagate actual functor/cell components, fibration maps and nonidentity presentation comparisons through the common route mechanism.
- [ ] T014 [US3] Implement complete prescribed MonoLift stages and factorization with exact retained earlier outputs in `CasElaborator/Anf.lean`, elaboration and `src/cas_runtime/vm.py`; preserve actual selected arrows and module forms, not only apices or tags.
- [ ] T015 [US3] Complete the relevant group, classifier, formed-module and lattice implementations in lean-cas-dsl-leaves using Sage/GAP and existing sage-extensions routines. Execute all named files under `tests/acceptance/`, all prescribed transports and positive/negative lift outcomes (FR-003–006, SC-002).

## Phase 6: User Story 4 - Full mathematical language (Priority: P4)

**Goal**: #5, all 32 unchanged fixed source files.
**Independent Test**: Every original question, positive result and protected refusal (SC-003).

- [ ] T016 [US4] Extend `tests/python/test_acceptance.py` to all fixed files and original RX09/RX10 outcome and provider controls; retain exact source questions and independently authored expected relations.
- [ ] T017 [US4] Extend `CasElaborator/Elaborate.lean` and the generic typed reader for polynomial and multivariable constructions, factorizations, schemes and differentials; implement corresponding category leaves in lean-cas-dsl-leaves using existing libraries.
- [ ] T018 [US4] Extend typed elaboration/ANF and `src/cas_runtime/vm.py` for registered binders, exact/approximate calculus, series, progressions and callable/indexed lazy families; implement the corresponding real category leaves. Discharge only registered evidence; no evaluation merely to construct or inspect.
- [ ] T019 [US4] Execute every fixed `tests/acceptance/` file, including original read-time rejection, composed operations and all fixed same-question execution controls. Repair actual gaps at their owner until SC-003 holds; preserve earlier stories.

## Phase 7: User Story 5 - Live notebook and generic extension (Priority: P5)

**Goal**: #6, a usable research session with independent extension.
**Independent Test**: Actual connected notebooks, lifecycle/inspection controls and frozen trials (SC-004).

- [ ] T020 [US5] Exercise the real multi-cell notebook path and prescribed lifecycle, cancellation, inspection and extension scenarios in `tests/python/` and lean-jupyter-kernel's integration tests, with original fixed expectations and independent trial inputs.
- [ ] T021 [US5] Integrate the public `src/cas_runtime/session.py` session and Lean worker with lean-jupyter-kernel; deliver actual mathematical rendering, inert discovery and inspection, selected context/provenance and available/unavailable implementation information.
- [ ] T022 [US5] Complete owner-generation, capture, deferred result, session close/restart, cancellation and failure behavior in `src/cas_runtime/session.py`, `vm.py` and clients; enforce complete reply admission, no stale dispatch, no implicit replay and atomic publication.
- [ ] T023 [US5] Execute all original connected research workflows and the live notebook, including the 17 original connected assertions across the required areas. Reuse actual intermediate values and maps; all original lifecycle and inert queries hold (FR-007/008).
- [ ] T024 [US5] Freeze the applicable baseline (mathematics, kernel, contract, objects, leaves, consumer and expectations); run every prescribed independently selected extension/replacement trial through the public interfaces. Repair the general mechanism and refreeze if a trial exposes a defect, never accommodate its concrete example (FR-009, SC-004).

## Phase 8: Complete baseline acceptance

- [ ] T025 Establish and verify the original separate complete-reading/meaning-invariance, conditional generic preservation and independent actual-delivery obligations (FR-010, SC-005) against `CasElaborator/`, `src/cas_runtime/` and real leaves; use the full historical independent controls referenced in spec.md, not finite controls in place of the general argument.
- [ ] T026 Meet SC-006 on the full original inputs (99-root 3×3 kernel and full 22-binding RX-LIFT), with recorded phase timings and the correct shared environment; run the complete baseline and `just test` in both cas-dsl and lean-cas-dsl-leaves. Repair the responsible mechanism, not the budget or the workload.

## Dependencies & Execution Order

T001–T002 establish the necessary environment/contract; T003–T007 deliver US1.
Then US2 → US3 → US4 → US5 → full baseline acceptance. Within a story,
test the actual behavior, implement the required mechanism and execute its full
exit; follow dependency changes to their actual owner and return. No future story's
unrelated proof or infrastructure work blocks the present story. Independent
source/engine work may run concurrently when dependencies permit, but no two
agents should rewrite the common reader or VM concurrently.

## Implementation Strategy

Use speckit-implement and speckit-converge repeatedly, starting with the first
unfinished story. A convergence finding must identify a missing original
requirement or a real defect, not create a separate procedural prerequisite.
Keep the original acceptance and all five exits intact. Later full-B0/parity
and recovered research-consumer issues #7–#9 remain separate as specified.
