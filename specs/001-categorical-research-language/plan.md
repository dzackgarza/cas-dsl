# Implementation Plan: Categorical Mathematical Research Language

**Branch**: main | **Spec**: [spec.md](spec.md) | **Roadmap**: [#1](https://github.com/dzackgarza/cas-dsl/issues/1)

## Architecture and stack

**Kernel**: Lean, using the current shared Lean/Mathlib tuple and actual typed
`LeanCategories.Catalogue` declarations, not an export interpreter. Build a persistent
Lean session whose checked invocation API can be used directly from Lean.
Reuse `CasContract.Registration`, `CasContract.Port` and `CasContract.Failure` from
lean-cas-dsl-leaf-contracts; add the released contract as a direct Lake dependency.
Select the existing `Conn`, frame codecs and Lean `IO.Process.spawn` for
initial transport. Use ordinary typed Lean calls, not a second VM or host wire
protocol. The [runtime decision and alternatives](research.md#runtime-placement)
record why a separate Rust host is not selected, including lean-rs, lean-rs-host
and Telltale. If native hosting becomes necessary, use compatible existing
bindings to the same checked Lean API; no second mathematical runtime.

**Leaf implementation**: import the released category interface and an existing
CAS/library in the engine's natural language. Bind its constructors, maps,
operations and structural actions to native engine calls, using reusable
argument/result codecs, handle storage, registration and invocation from the
contract binding. Retain native objects and actual dependent results. One
engine process may implement multiple category interfaces.

Select installed SageMath for initial Sets/Core(Sets)/Cardinals, based on the
[comparative engine evaluation](research.md#comparative-engine-selection). Reuse the existing
Sage adapters and `Set`, membership, extensional equality and `cardinality()`;
then its Cartesian products, tagged disjoint unions, subsets, maps and named
domains. Use the existing Python binding directly. Reuse SymPy's native
symbolic set constructions for the later image/condition-set ports where
the declared domain matches. Other categories reuse
Sage/GAP/SymPy/FLINT/PARI/Singular/Julia/Catlab/Oscar and other existing
computational implementations. Rust/Serde and PyO3 are options for native
adapters where useful. Compose available engine routines for missing
computations. The [execution contract](contracts/execution.md#implementing-a-category-through-the-public-interface)
describes the author-facing interface; the [engine selection](research.md#computational-library-selection)
records actual APIs and alternatives.

**Notebook**: lean-jupyter-kernel consumes the same session; no separate
mathematical interpreter. Build/test in the existing shared research environment;
no archived checkout or separate Lean/Mathlib installation.

## First work: specify and freeze the public interfaces

1. Fix the [literal mathematical DSL](contracts/dsl.md), all 32 original .cas files,
   and the supplemental category-version source cases. These are independently true
   mathematical questions (plus explicitly designated negative controls). Define
   their meaning before building code; preserve their assertions.
2. Finish and release the kernel–leaf contract at its owning repository: one
   versioned typed category interface and wire protocol, actual data shapes,
   request/reply/error/handle/capture/lifetime semantics, exact input form and
   selected realization. Retain published cas-computation/2 if it suffices; do not
   invent a competing protocol. Fix the shared dependency tuple. Verify the real
   Lean client ↔ actual Sage-backed leaf handshake and complete request/reply/error/handle path
   using the actual first category. Pin the tested contract commit/version. This is
   the first implementation task, not a claimed existing freeze. The freeze is
   ordinary versioned API compatibility, not credential isolation or a seal.
   Subsequent new categories add mathematical interfaces through the same contract.
3. Use the checked Lean invocation API directly with the first real leaf. The
   unpretty interface is acceptable: give actual formal declarations, parameters,
   checked arguments and selected operations to the runtime. No .cas parser or
   pretty printer is a prerequisite. Observe the actual mathematical result, not a
   synthetic substitute. Then implement generic elaboration of the frozen source
   syntax. Run the same literal .cas cases through the public session; never change
   the questions to fit the implementation.

## Milestones: category versions, not kernel subsystems

The [category version table](category-versions.md) fixes each category's required
upstream interface, structural dependencies, chosen engine and mathematical
acceptance cases. Implement the initial finite symbolic Sets and Cardinals
versions immediately after the boundary is available. Other category versions may
proceed in parallel as their actual categorical prerequisites become available.
A leaf is not an operation, subject-area bundle or an engine; every version is an
implementation of a category's declared interface. Multiple category versions may
share one engine process. Generic kernel implementation evolves with these real
consumers and must work unchanged with further admitted declarations.

Before implementing a category version, its actual Lean definitions, domains,
constructors, operation signatures, structural functor actions, laws and
computational obligations must exist at lean-categories, checked at the selected
dependency revision. Correct a missing formal declaration there, not in the
kernel or leaf. Use the published concrete contract to implement the category at
lean-cas-dsl-leaves (implementation issue [#8](https://github.com/dzackgarza/lean-cas-dsl-leaves/issues/8)).
For every version: perform the selected computations via the real leaf, then
execute the specified literal DSL cases through the same kernel. A finite version
has a stated supported domain, not falsely complete Sets. Missing operations
outside it remain missing implementations, not type errors.

The public DSL implementation follows the direct runtime path, rather than
blocking category work on parser completeness. Add the generic reader, dependent
selection, proof discharge, declared transport, and session mechanics as needed by
the already fixed source cases. The old five user stories remain full integration
requirements, not five sequential source-module tasks. All 153 permanent and 134
positive extension assertions, all protected controls, live notebook, frozen
extension trials, 99-root and full RX-LIFT budgets remain due. Preserve the broader
B0/parity and research-consumer requirements in spec.md.

## Verification and limits

Separate typed kernel reading/dispatch evidence, correctness of the independently
specified category computation and whole-product delivery. A peer proves the
first only; real registered leaves prove actual execution, and independent
mathematics fixes the expected results. Keep the initial feedback under the
existing warm budget. No hand-authored mathematical ID tables, metadata parsing,
truncated agreement search, host equality, alternate input fallback, stale
context reconstruction or test-only endpoints. Reuse the typed upstream registry
and its route/comparison APIs. Keep kernel source ≤6000 lines, any necessary
mechanical bridge ≤2000, active spec+plan ≤400; no Expr.mdata side channels or
tracked raw runtime logs. These limits are engineering choices, not evidence
of correctness. Use existing Spec Kit implement/converge and Frontier Simplify
reviews; no additional administration.
