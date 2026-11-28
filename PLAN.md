# Vertical Slice Plan & Acceptance Gates

The roadmap is [#1](https://github.com/dzackgarza/cas-dsl/issues/1); the type-system model is `PLAN-cas-dsl-type-system-prepass` in the project agent-memory vault. The owner approved a clean replacement on 2026-11-28 after the audit in AGY session `6e712ac1-6d4f-4076-b3e8-d12b6bf13fc3`. The archived [lean-cas-dsl](https://github.com/dzackgarza/lean-cas-dsl) is a reference, not an active implementation plan. Retain its [worked mathematical model](https://github.com/dzackgarza/lean-cas-dsl/blob/main/specs/architecture.md) and immutable acceptance corpus; reuse established categorical engine implementations from sage-categories.

The reset changes the implementation and delivery model, not the mathematics: the Lean elaborator preserves typed occurrences and emits closed ANF; the Python VM performs only execution and leaf I/O. Do not restore the old reconstruction kernel, Custodian, per-task Spec Kit bureaucracy or tracked telemetry. Resolve missing formal declarations or computational leaves at their respective owners during the same vertical slice, rather than blocking on role handoffs.

Resume the first open slice from its issue (currently [#2](https://github.com/dzackgarza/cas-dsl/issues/2)). The recovered Slice 1 prototype is not an acceptance claim. The issue records the implementation gaps and environment constraints; do not relax SPEC.md or the slice gates to fit the prototype.

## Hard Engineering Caps (Enforced by `just test`)

- Repository design docs (`SPEC.md` + `PLAN.md`): **≤ 400 lines total** (zero Spec Kit trees).
- `CasElaborator` (Lean 4 production LoC): **≤ 6,000 lines** (zero `Expr.mdata` smuggling).
- `cas_runtime` (Python production LoC): **≤ 2,000 lines** (zero `lean-categories` tables or Python class inference).
- Tracked runtime logs / timing JSONL in git: **0 files**.

## End-to-End Vertical Slices

1. **Slice 1 — Sets, Cardinals & Rings Core (`< 2s` warm loop)**
   - `.cas` parser (`Syntax.lean`), `ContextTelescope` (`BindingId`), structural route & C6 ambiguity solver (`Routes.lean`), persistent JSON-line `cas-elaborator`, Python ANF VM (`cas_runtime`), and `leaves.json` stdio client (`cas-computation/2`).
   - **Gate:** `|(ℤ/4)^3| = 64`, `2 * 3 = 6 in ℤ`, negative test for `NoImplementation` on empty manifest, and negative test for `AmbiguousRoute` refusal.

2. **Slice 2 — Morphisms, Universal Cones/Limits & Linear Algebra**
   - Graph literals, map composition/application, `InclusionEntry` chains, `LimitEntry` cones/cocones with `BindingId`-retained leg projections (`π₁`, `π₂`, pullback legs, universal mediators), `ObjectEntry` constrained admission (`Mat₂(ℚ)ˣ`), and module/matrix leaves.
   - **Gate:** `sets.cas`, `finite_sets.cas`, `numbers.cas`, `fractions.cas`, `functions.cas`, `inverses.cas`, and `linear_algebra.cas` pass 100% end-to-end.

3. **Slice 3 — Classifier Refinements, `MonoLift` & Formed/Toric Lattices**
   - Classifier property queries & active binding refinements (`FiniteSets`), `PresentationComparisonEntry` (`F₉` non-identity translation), `CellEntry` components, fibration cartesian/cocartesian maps, `MonoLift` (`#obj`, `#hom`, `#forward`, `#backward`, `#factor`), and GAP/Sage group & bilinear-form leaves.
   - **Gate:** `lattices.cas`, `rx01`–`rx08`, `rx-lift-prescribed-stages.cas`, and `rx-lift-source-comparison.cas` pass 100% end-to-end.

4. **Slice 4 — Polynomials, Factorization, Differentials, Calculus, Series & Ellipses**
   - Univariate/multivariate polynomials (`R[x]`, `R[x_0, ..., x_n]`), `Spec`, algebras/schemes formal membership, Kähler differentials, `BinderEntry` (`∑`, `∏`, `∫`, `lim`), formal power series (`R[[t]]`), ellipses/progressions, and read-time admission rejection (`rx09-constant-one-rejection.cas`).
   - **Gate:** All **17 permanent `.cas` files** (`153` assertions) and all **15 `RX` extension `.cas` files** pass (with negative `.cas` probes rejected at their declared stratum).

5. **Slice 5 — Live Jupyter Kernel Integration & Frozen Extension Trial**
   - Wire `cas-elaborator` + `cas_runtime` into `lean-jupyter-kernel` session protocol, execute a live multi-cell `.ipynb` notebook with cell rollback verification, and verify that loading `extension-ports` + `RX` `.cas` files requires **zero** edits to `CasElaborator` or `cas_runtime`.
   - **Gate:** Live notebook execution + blind extension trial + `just test` green across `cas-dsl` and `lean-cas-dsl-leaves`.
