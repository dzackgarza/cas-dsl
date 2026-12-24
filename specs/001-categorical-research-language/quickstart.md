# Quickstart and Validation

## First required execution

Start with version 1 of the [roadmap](roadmap.md) and the [finite witness](contracts/functorial-transport.md#required-acceptance). Formal laws are checked at lean-categories, and native primitives by the conformance checks of their leaves. The fixed cases C01–C15 and the cases C16 and C17, which are chosen after the freeze of v1.17, run through the checked runtime and the public session. No category outside version 1 is started before v1.18 is complete. [owner-tasks.md](owner-tasks.md) lists the milestones of the other repositories and their order.

The tracked sources do not yet contain the kernel. The `.cas` files are independent requirements. The first milestone that evaluates a statement is v1.2; from then on every statement is run in the same two ways:

```text
just run FILE...            # prints pass, false or refused and the reason for each file
just test-file FILE         # compares the outcome of FILE with its row in tests/expected.tsv
just accept                 # runs the tagged suite tests/SUITE and prints the summary
just audit                  # prints what the released leaves claim and what is left; runs no leaf
```

The source tests of the kernel inspect typed readings, exact prepared calls, dispatch, reply admission, selected occurrences and later use. Missing implementations and protocol peers exercise these without a numerical computation. Integration uses separately registered real leaves. The [fixed validation cases](#fixed-acceptance-and-focused-checks) state inputs and expected values; the task records state the file and the command. A case is complete only when its command was run at the pinned revisions.

## Development feedback

[#16](https://github.com/dzackgarza/cas-dsl/issues/16) owns the
implementation and acceptance of the agent development loop, coordinated
with [lean-categories#248](https://github.com/dzackgarza/lean-categories/issues/248).
The checks have four tiers. Their recipes are maintained in the shared recipe
repository ai-review-ci, and the justfile of this repository only delegates to
them.

| Tier | When | What it checks |
| --- | --- | --- |
| `just test-file FILE` | after an edit | one Lean file or one statement, with the diagnostics of the changed declarations |
| `just test-commit` | before a commit | the affected modules and statements; it stops after 60 seconds and then answers "No result", which does not block the commit and is never evidence |
| `just test-push` | at the end of a milestone | the importers of the changed modules, the affected integrations and the sealed hashes |
| `just test-ci` | on the pushed revision | the full build, the tagged suite and the formal checks from a clean checkout |

Errors, `sorry`, deprecated names and lint warnings of changed files stop a
commit and a push. A warning is repaired at its cause.

- Inspect declarations, signatures, references and unresolved obligations with
  the diagnostics of the synchronized document. Use Beam's position-bound
  speculation, which changes no file, for candidate terms and commands; then
  apply the edit, synchronize, checkpoint and refresh the affected importers.
- A Lean language server in an editor may be used as well, for the same
  diagnostics. No task requires one, and none of the four tiers depends on it.
- Use focused Lean and Lake checks together with the affected public statement
  and its refused neighbour. A checkpoint is not an independent build. After an
  edit of the kernel, rebuild and refresh the running executable; an old worker
  cannot test changed code. Observe the native call, typed admission, result and
  later use. Do not run an external build against a live Beam workspace.
- Lean compiles incrementally: after an edit only the changed declarations and the
  modules that import them are checked again. Keep a declaration that takes long in
  a module of its own, and do not start a complete build after each edit.
- The Mathlib linter is part of `just test-commit`. A linter warning in a changed
  module is an error of the commit.
- Use Lake's import analysis, profiler, linter and focused negative diagnostics
  instead of maintaining a second feedback system. Use compatible caches and
  stable import boundaries; keep provisioning, broad suites and profiling out of
  ordinary edits. The bounds for focused checks, the bound for a warm cell and
  the budgets of the complete workloads remain acceptance conditions.

## Minimal real witness and later category versions

Milestones v1.2 to v1.5 produce the checked interfaces, the contract binding and the leaves of finite and pointed sets, and execute the object and arrow actions, the selected products and the cardinality regression on the core of finite sets through the public session. v1.15 fixes the first baseline and the session lifecycle. v1.16 and v1.17 run the second engine and the extensions on that baseline. v1.18 fixes the final revisions of all repositories and runs the constructions that are chosen after the freeze.

The finite cardinality controls preserve both inverse equations, the refused noncommuting maps and continued use of the result. They do not close the complete Sets@0 or Core(Sets)@0 domains. The sources sets-v0.cas, sets-maps-v0.cas and sets-v1.cas belong to version 2. The complete domain and continuation requirements remain in [category-versions.md](category-versions.md). The research of each category selects the native calls and the language of the engine.

## Original set/cardinal/ring session cases

The unchanged corpus is in `tests/acceptance/`. Supplementary source cells in
`tests/session/` preserve the genuine session cases of the removed prototype
without imposing its private Python API. Run them through the actual public session.

| Sequence (each file is one cell) | Independent outcome |
|---|---|
| warmup.cas → cardinalities.cas | Both warmup assertions succeed; all five subsequent assertions succeed in under two seconds after initialization. |
| ring-arithmetic.cas | All eight assertions succeed; numeral, operation and equality obligations follow their declared mathematical route. |
| define-product.cas → use-product.cas | All four subsequent assertions succeed, using the retained object and actual selected structure. |
| missing-implementation.cas with empty-leaves.json | `refused noImplementation`, not an elaboration error. |
| implemented.cas with an implementing registration / empty-leaves.json | Assertion succeeds / assertion fails; discovery never computes the cardinality. |
| define-kept-binding.cas → failed-cell.cas → use-kept-binding.cas → use-rolled-back-binding.cas | Initial definition succeeds, assertion fails, retained binding succeeds, uncommitted binding fails elaboration. |

Also exercise an actual public source expression with genuinely unagreed structural
routes; require `refused semanticAmbiguity` before any leaf call. Do not substitute a synthetic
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

## Original connected notebook sources

T055 and notebook002 T006 preserve the exact original statements at [lean-cas-dsl db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43](https://github.com/dzackgarza/lean-cas-dsl/tree/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1):

| Original source | Named assertions |
|---|---:|
| [01-selected-arithmetic.cas](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1/01-selected-arithmetic.cas) | 8 |
| [02-finite-pullback.cas](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1/02-finite-pullback.cas) | 2 |
| [03-matrix-iteration.cas](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1/03-matrix-iteration.cas) | 3 |
| [04-presentation-transport.cas](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/examples/kernel-v1/04-presentation-transport.cas) | 4 |

The [original six-cell notebook](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/notebooks/kernel-v1.ipynb) identifies those four workflows. Its [checker](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/scripts/run_kernel_v1_demo.py) requires each of the 17 named results exactly once and holding, with an actual completed backend dispatch in each workflow. Preserve these independent questions, selected intermediate values, maps and results through the current public session and live multi-cell notebook acceptance. The historical manifest, installer and adapter spellings are not the new execution architecture. Do not substitute the separate demo.ipynb or regard stored output, an unavailable result or an unexecuted dependent suffix as acceptance. The notebook's old examples/kernel-v1.md and mathematical-review.md links are absent at that revision; the exact statement files above, rather than those stale links, are the source.

T176 is the complete direct checked/public-session producer of these sources; notebook002 T006 consumes its published tuple for the actual installed notebook. The stable result identities are fixed by those original files:

| Workflow | Exact original result identities |
|---|---|
| Selected arithmetic | `v1.additional.arithmetic.integer`, `v1.additional.arithmetic.integer_reuse`, `v1.additional.arithmetic.quotient`, `v1.additional.arithmetic.rational_reuse`, `v1.additional.arithmetic.exact_rescaling`, `v1.additional.arithmetic.selected_modulus`, `v1.additional.arithmetic.modular_reuse`, `v1.additional.arithmetic.modular_rescaling` |
| Finite pullback and later product | `v1.finite.pullback`, `v1.finite.result_reuse` |
| Three matrix applications | `v1.additional.matrix.first_application`, `v1.additional.matrix.second_application`, `v1.additional.matrix.third_application` |
| Chosen F9 comparison and later use | `v1.transport.forward`, `v1.transport.computed_square`, `v1.transport.computed_return`, `v1.transport.source_square` |

The first focused arithmetic case is literally `let arithmetic_integer := 17 - 29 in ℤ` followed by `assert arithmetic_integer = -12 in ℤ` (the original file blob is7937e97364a205d236903a4205037a447acb5008). All remaining expressions, selected inputs and expected relations come unchanged from their linked original sources. A source author cannot replace the finite continuation, omit either later matrix application, or treat the inverse F9 comparison as a field-inversion requirement. [The receiving map](owner-tasks.md#original-notebook-workflow-producers) names the real formal/native phases before each complete workflow.

### Complete applicable baseline and independent trials

Notebook002 T006 publishes the complete installed workflow/lifecycle result after T176 and the T008→CAS T173→notebook T001–T005 chain. CAS T178 then actually qualifies and freezes the complete original applicable V1 baseline B on one published compatible tuple, consuming T052/T053/T054's full original fixed-corpus/source-reading/control results and that installed notebook. It establishes the required generic behavior on B under T003's semantic contract without waiting for the broader aggregate T003 or all 149 category releases. B fixes the kernel, contract/API, mathematical inputs, registrations/profile, old objects/leaves/consumer, source/runtime configuration and unchanged questions/expected relations.

Only after T178 do the independent formal005 T373–T391 and native090 authors choose and implement the original new contributions E. CAS T177 owns their complete original trial execution through the existing FullExtensionAcceptance check owner; notebook002 T007 independently qualifies the supplied trials through the actual installed session. T055/T056 retain the full original final assessment. Preserve every original independence, complete-reading, continuation, provider-replacement, zero-accommodation and negative-control requirement in db211fb's FR-015/023/024/031/032 and SC-005/008, original T076/T078–T082/T108 and [the clarified source/freeze rules](https://github.com/dzackgarza/lean-cas-dsl/issues/24#issuecomment-6586827500). The historical ci_kernel_candidate.py produces engineering records and supplies no dedicated independent-trial acceptance command.

The exact complete baseline argv is `lake env lean --run tests/checked/FullExtensionAcceptance.lean baseline`; its focused form appends `v1.additional.arithmetic.integer`. The exact complete trial argv is `lake env lean --run tests/checked/FullExtensionAcceptance.lean trials`; it covers all nine original mechanisms, both growth directions, all original replacement/removal/ambiguity controls and the complete required negative/continuation inventory. The `new-construction` mode is one focused question fixed by the independent author, and cannot close that complete trial. These are required future modes at the same CAS acceptance owner. The existing no-argument T056 command retains the broader whole-product/FR-012 assessment; it is not an incoming dependency of the baseline or trial delivery.

Complete CAS T181 supplies the independent protected source fixation after T178 and the completed formal005 definition/statement children T373/T375/T377/T379/T381/T383/T385/T387/T389. The independent source author fixes all nine mechanisms' complete questions, dependent inputs, exact mathematical judgements and continued observations, together with the independently selected replacement interface and all original controls, before affected native implementation. The full `lake env lean --run tests/checked/FullExtensionAcceptance.lean source-check` mode rejects omitted obligations, mismatched source/declaration identities, ill-typed inputs/endpoints, unsupported expectations and changed relations; its focused form appends `new-construction`. This is source validation without candidate native execution or later trial closure. Affected native authors receive only the completed fixation identity and their permitted public inputs, never protected questions or expected answers. T001 and T002 remain independent, full T391 remains before nativeT003, and T177 executes these same immutable protected sources after publication. The kernel/consumer implementer cannot choose or weaken them. The formal owner fixes the complete dependent API and laws and the native owner implements only actual new primitive obligations. New derived operations execute with unchanged old primitive registrations. Reuse valid earlier trial evidence only if every relevant source and hypothesis is unchanged; affected changes require the prescribed refreeze, genuinely new independent choice and rerun. This does not demand a duplicate example inventory for unchanged mechanisms, and finite C10–C12 never replace the full original trials.


## Fixed acceptance and focused checks

This section fixes inputs, mathematical expectations, propositions and checked
files of the core cases before they are implemented. The task records in
`records/` name the milestone, the file and the command of each case. The test
role writes the sources; they are sealed when they are accepted, and no later
implementation changes them. An implementer cannot replace a literal assertion,
a domain or a refused case by a snapshot of its own output. The complete version
interfaces and general laws remain required.

## First-use commands

A Lean check is run with `just test-file tests/checked/CoreInterfaces.lean`; the
direct command `lake env lean tests/checked/CoreInterfaces.lean` is equivalent.
`tests/checked/CoreAdmission.lean` is checked in the same way.
`lake env lean --run tests/checked/CoreInvocation.lean` runs the public binding.
`lake env lean --run tests/checked/CoreSession.lean` runs the action schedule of the
session cases C13 and prints `ok`. `just test-file tests/core-transport/C05.cas`
runs a case and compares its outcome with the row in `tests/expected.tsv`. The
inputs of C16 and C17 are fixed only after the freeze of v1.17. The implementer of a runner chooses no
case, expected result, general law or refused outcome.

| Cases | Milestone | Content |
| --- | --- | --- |
| C01–C09, C14 | v1.5 | free pointing and forgetting on objects and arrows, products, refusals, agreeing and competing routes |
| C13 | v1.15 | sessions, rollback, cancellation and lifetime |
| C10, C15 | v1.16 | the same statements with a second engine and with two engines |
| C11, C12 | v1.17 | the diagonal and the arrow category of pointed sets, added without a kernel change |
| C16, C17 | v1.18 | two constructions chosen after the freeze by an independent author |

## Core checked propositions and fixed cases

### T160

The planned `tests/checked/CoreInterfaces.lean` imports the real formal
`Foundation/PublicTransportChecks.lean` and the public typed catalogue. Check the
owner's `publicFiniteInputs` and `initialPublication` groups. The literal typed
positive examples are the public empty finite object, singleton and selected
binary sum. The canonical checked pointed constructor accepts `(X,h : 1 → X)`.
Its element presentation `(X,x : X)` uses the checked public composite
`const_X(x) : 1 → X`. The inverse public operation is
`ev_X(h) = app(h,unitElt)`, with both inverse laws and naturality fixed in the
formal owner's [core obligations](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport/core-obligations.md).
Here `unitElt : 1` is the unique carrier element and `star : 1 → 1` with `star = id_1` is
the global point arrow; they have distinct types. Check both presentations and
their public equivalence, without another constructor ID, primitive or private
conversion. A pointed arrow constructor accepts
`(P,Q,f : U(P) → U(Q), f ∘ point(P) = point(Q))`; evaluation gives the
corresponding element equation. Its public inputs include the actual endpoints
of f. Fixed negatives: the empty set has no
point argument; a point of Y cannot be used as a point of an unrelated X; a map
with codomain Y cannot be installed at the selected endpoint Z without the
declared comparison. Use Lean's ordinary typed examples and expected-error
checks, not string/name-presence tests. Check the existing
`LeanCategories/Catalogue/Registry/ComputationProbes.lean` at the formal owner for
the exact ObjectId/ComputationRef publication obligations.

### T161

The planned `tests/checked/CoreAdmission.lean` fixes acceptance of the actual
whole-family free-pointing, forgetting, composite and product definitions and
their proved laws from formal `PublicTransportChecks` (`chosenCoproductLaws`,
`pointedConstructors`, `freePointingLaws`, `forgettingCompositeLaws`,
`chosenProductLaws`, `parallelRouteComparisons`, `domainAndIdentityControls`).
Their exact terms are the equations in the accepted transport contract. The
same admission accepts a public composition on an object returned by another
public constructor. It rejects a FinSet action needing a total point selector,
an unregistered computational head, a body with a remaining private native call,
and an unresolved `meth.cardinality`/`fun.sets.cardinality` shared-Name alias
before native invocation. Explicitly tagged references retain their original
meaning before and after the alias is published. The generic evaluator must also
execute the admitted bodies at T163; checking these statements alone does not
complete execution. The independent source author transcribes the fixed cases
below into the literal DSL; that author does not choose their expected answers.

### T162

The planned `CoreInvocation.lean` uses the actual candidate cas-computation/3
binding and leaves089 T001–T003. Construct Fin(0), Fin(1), X={a,b}, Y={0,1,2},
and f=[a↦0,b↦1] through their public constructors. Apply the returned f to a and b
and obtain 0 and 1; pass f into the public sum-map constructor and apply that
returned arrow to both injections. Wrong dependent endpoints are rejected before
invocation. With no realization the same valid call gives `refused noImplementation`;
two unselected competing realizations retain the existing ambiguity result.
An invalid point-preservation obligation remains an admission error irrespective
of provider availability. Protocol peers cannot satisfy these real-call cases.

### C01–C04 and C07–C12/C14–C15

The transport contract fixes C01's empty/two-point sets, C02's X,Y,Z,f,g and
every image including the added points, C03's swapped f′, C07's different marks,
C08's unavailable total selector, C09's unchanged mathematical question, and
C14's complete coslice diagram and separating endomorphism. Use those exact
inputs and outcomes. In C04 use the C02 f and g under U∘F, then pair U(F(f))
with itself; the two projections each recover U(F(f)) at the previously selected
endpoints. C07 uses X={a,b}, P=(X,a), Q=(X,b): identity_X is not P→Q, whereas
the swap gives a valid pointed arrow σ:P→Q. Construct its reverse τ:Q→P
with the same underlying permutation; τ∘σ=id_P and σ∘τ=id_Q by extensional
equality on the two-point carrier. C09 removes only the selected realization of σ. C10 preserves C01–C09 and C14 unchanged, including the compared set routes and
the pre-dispatch pointed ambiguity, under the independently supplied representation; its fixed [mixed-engine map continuation](contracts/functorial-transport.md#c10-mixed-engine-map-continuation) exercises the actual Sage→CAP/GAP→Sage use of returned values. C11's pointed
diagonal and C12's Arrow(FinPointed) source/domain-functor trials are independently
authored after the recorded freeze, with the exact accepted general definitions;
their independent author and zero-accommodating-change conditions remain binding.
C15's fixed product across the Sage and the GAP/CAP backend and inverse-comparison continuation is specified in the transport contract; T169 executes it on the two actual candidate implementations, while C11/C12 remain fixed disclosed controls and do not supply independent-choice evidence.

### C05: literal universal continuation

Here and in C06/C13, displayed marks are carrier elements: `Pointed.make(X,a)`
elaborates through the canonical global-point constructor and `const_X(a)`.
Evaluation of a pointed map h at a carrier element t means `app(U(h),t)`;
pointed-map composition remains in the pointed category.

Let P=({0,1},0), Q=({a,b,c},a), W=({s,t,u},s). Use the public pointed
constructors and maps h(s)=0,h(t)=h(u)=1 and
k(s)=a,k(t)=b,k(u)=c. Select the pointed product cone with apex Ppt(P,Q) once. Its underlying
carrier is B(U(P),U(Q)). The public pointed pairing
ℓ=⟨h,k⟩ has underlying evaluations (0,a),(1,b),(1,c), in that order.
The target product has global mark const((0,a)).
Its projections satisfy p₀ℓ=h and p₁ℓ=k on all three points. The formal
uniqueness assertion quantifies over every pointed m:W→Ppt(P,Q): these two
equations imply m=ℓ. Public evaluation distinguishes ℓ from the constant map
to (0,a). Apply U to ℓ, the actual selected pointed projections p₀,p₁, and h,k;
verify U(p₀)∘U(ℓ)=U(h) and U(p₁)∘U(ℓ)=U(k) at their exact carrier endpoints. No projection is recovered from a
plain carrier's construction history. Product/map/uniqueness laws on the full
admitted domain remain required independently of this finite example.

### C06: literal construction independence

Create P=({a,b},b) directly with Pointed.make, without using F. Forget P and
obtain exactly {a,b}; forgetting its swap arrow P→({a,b},a) gives the swap.
Separately create A=B({0,1},{a,b,c}) as a public product, pass only its actual
finite object to F, and obtain seven elements with a fresh disjoint basepoint.
For r(0)=r(1)=1, pass the actual product map B(r,id) to F: (0,a) and (1,a)
both map to the selected original (1,a), while the added point maps to the
added point. Do this after dropping the caller's construction variables and
with a native-produced object satisfying the same public interface. No saved
product arguments, ancestry or layout permutation is available to the action.

### C13: literal session and lifetime sequence

Use one real public session and these distinct cells/control actions:

1. Construct C05's P,Q,W,h,k and selected cone B; bind ℓ=⟨h,k⟩ and alias aliasMap=ℓ.
   Commit. In a second cell bind the actual returned carrier element r=app(U(aliasMap),t)=(1,b) and
   commit it. In a later cell apply the actual projection to that retained r:
   app(U(p₀),r)=1 and app(U(p₁),r)=b are two actual committed result occurrences from that one
   successful cell. Their stable identities are C13.output.first_projection and
   C13.output.second_projection. The owner supplies these verbatim cell sources and
   control actions; each original cell/request ID is dispatched exactly once,
   with all legitimate nested native observations retained.
2. Bind temporary=P and then assert app(U(aliasMap),t)=(0,a), which is false. The cell fails.
   In the next cell app(U(aliasMap),t) is still (1,b), and temporary is unbound.
3. Request both declared projections twice from the actual retained cone; each
   pair is mathematically equal, and composing them with ℓ still gives h,k. Fresh
   resource handles are not an equality test.
4. Construct the deferred public map d(w)=app(U(ℓ),w) through typed function
   composition/capture, commit, drop the caller alias aliasMap, and call d(u)=(1,c).
   The captured value is the actual typed ℓ, without its constructor arguments.
5. Begin a cell defining canceled=P, cancel before commit through the public
   cancellation operation, drain, then require canceled unbound and d(t)=(1,b).
6. Close the session. Access through its old result reference is rejected as a
   closed/stale resource. Restart the worker/session: old references remain
   rejected, d is unbound, and no prior constructor or map call is replayed.
   A newly submitted ordinary source cell may construct fresh P,Q,ℓ normally.

The implementation must exercise its actual public failure/cancellation/lifetime
mechanisms and actual native call observations. A mock of the session or a
pre-filled result table cannot satisfy this sequence.

The test role writes the following source files and the action schedule in `tests/checked/CoreSession.lean` before the affected runtime implementation. Each source is a literal translation of the corresponding fixed cells above through the accepted DSL, with unchanged values, equations and rejection strata.

| Stable case identity | CAS source fixture under `tests/core-transport/C13/` | Fixed observable result |
|---|---|---|
| `C13.retained-map` | `retained-map.cas`, `use-retained-map.cas`, `use-retained-point.cas` | Commit the actual selected cone/map and alias, then commit r=app(U(aliasMap),t)=(1,b), then apply U(p₀)/U(p₁) by public app to that retained element in one later successful cell, returning the two actual committed outputs 1 and b. The owner supplies the complete source/action/output schedule. |
| `C13.failed-cell-rollback` | `failed-cell.cas`, `use-temporary-binding.cas`, `use-retained-map.cas` | The fixed false assertion aborts the candidate; a later aliasing reference to temporary fails as unbound, while the earlier map still gives(1,b). |
| `C13.selected-projections` | `projection-reuse.cas` | Repeated actual cone projections are mathematically equal and their composites with ℓ are h,k; fresh handle IDs do not change the result. |
| `C13.deferred-capture` | `deferred-map.cas`, `use-deferred-map.cas` | After the real caller releases its alias, the retained deferred public map still gives d(u)=(1,c) and d(t)=(1,b). |
| `C13.cancel-before-commit` | `canceled-cell.cas`, `use-canceled-binding.cas`, `use-deferred-map.cas` | The canceled cell supplies only the real binding canceled=P; cancellation and drain leave that binding unbound and preserve the committed deferred result. |
| `C13.close-restart` | `use-lost-binding.cas`, `retained-map.cas`, plus the actual previously returned references held by the caller | Public use of an old reference is refused after close/restart; the fresh session has no d, performs no replay, and accepts a newly submitted ordinary construction. |

The negative binding fixtures are ordinary aliasing references to the fixed absent names, so they need no new mathematical operation or artificial delay syntax. Milestone v1.15 publishes the direct-session sources, actions and typed mathematical results.

### Installed notebook use of C13

In version 3, T173 qualifies the same cells and two-output publication through the real CAS plugin and publishes the complete run-only source/action/output schedule for notebook002 T002/T003/T005. The independent CAS acceptance author fixes the complete MIME expectations for the two known mathematical outputs before the affected adapter implementation. At these post-core adapter/display checks, the one successful projection cell publishes exactly two complete display bundles; duplicate delivery or refresh publishes no new message and runs no computation, and a failed/canceled candidate publishes no result. The notebook owner's existing generic001 T007/T008 scheduling/drain test support supplies real transport barriers for queued cancellation, commit/cancel races, forced owner loss, stale snapshots, duplicate requests and lost replies after actual effects, with the exact protocol outcomes fixed at that owner. It consumes these real CAS sources and returned values; arbitrary Lean IO, a testing-only CAS plugin, fabricated slow mathematics or a session mock cannot substitute. The unchanged existing `tests/session/{define-kept-binding,failed-cell,use-kept-binding,use-rolled-back-binding}.cas` sequence remains the independent Fin(3)/Fin(5) rollback regression; its false cardinality99 does not replace the C13 selected-map sequence.


## Downstream primitive prerequisites

T174 checks the selected finite mono/Arrow/Over interface before the full
category versions. Fixed control: X=Fin(4), A=Fin(1), m(0)=1. Retain the actual
mono m, its domain/codomain/underlying map, identity square, and the square to
identity_X with components m and identity_X. The square equation is literal.
Replacing its bottom component by the constant-zero map makes the square fail
and must be rejected. General source/target, composition and mono laws are the
formal005 T192–T194 acceptance, not merely this example.

T175 checks the complete selected finite cone/cocone/image/factor interface:
use the fixed f:Fin(4)→Fin(3), f=[0,0,1,1], m:Fin(1)→Fin(4), m(0)=1,
and j:Fin(2)→Fin(3), j=[2,0] of the existing finite-subobject source. The image
of f∘m is {0}, its corestriction sends 0 to that image point, and its unique
factor through j sends 0 to1. A proposed factor sending0 to0 fails the equation.
The general selected finite limit/colimit and image/factor laws are formal001
T434–T436; its public native conformance is leaves001 T022–T024.
Both tasks require version 1; T175 additionally requires T174. Their protected CAS
checks consume the completed native release, never the reverse. Full Subobjects@0,
Slice@0 and Quotients@0 consume these primitives; full Sets@1's adjunction
continuation follows full Subobjects@0. None is marked complete by these children.

## Core and complete-delivery task checks

### T163

C04 runs through the checked evaluator. Every admitted definition body is executed, typed slots are exact, an unresolved private head is rejected, and the controls with and without a grounded alternative are run. A derived composite that is added independently is executed without an edit of a consumer.

### T164

C06, C01, C02 and the cardinality transport on the core of finite sets run through the first real leaf. A returned map remains callable after public construction.

### T165

All of C01–C04 run through the object action and the arrow action, with all images of points, identities, composition and distinguishability.

### T166

C06–C09 and C14 run with every first route, the stop at an arity mismatch, exact references, a wrong selected point, a missing source method, an absent provider and an ambiguity that is refused before dispatch. The controls for eligibility, for the recorded preference and for the absence of a fallback are included.

### T167

The literal C05 below runs together with the product, map and uniqueness laws that the formal owner proves, at the selected endpoints.

### T168

The unchanged sources C01–C09 and C14 run through the public session, and every typed reading and result is compared with the direct interface. Inspection performs no computation. This is the first baseline of the kernel.

### T170

Every ordered cell and control action of C13 below runs through the session with real native resources.

### T169

C10 and C15 run on the baseline with the second engine and with both engines in one session, including the [mixed-engine map continuation](contracts/functorial-transport.md#c10-mixed-engine-map-continuation): the finite-sum values of Sage and the pointed results of CAP are retained together, the underlying map of the returned value is evaluated by Sage with the stated public comparisons, the three fixed images are verified, and both native call boundaries are observed. Two separate runs with one engine each do not satisfy this. The second engine satisfies the full domain that the first one claims. C11 and C12 run as additions to the same baseline, without an edit of the kernel, the contract or an existing leaf. Their choice was fixed before the freeze, so they do not replace C16 and C17.

### T180

The test role writes `tests/core-transport/C11.cas` after the baseline and before the implementation of C11, from the published statement of the diagonal. Use the already admitted C07 two-point pointed object, here named X, and its actual selected public Ppt(X,X), π₁ and π₂. Obtain the returned δ_X:X→Ppt(X,X); require δ_X≫π₁=id_X and δ_X≫π₂=id_X at those selected endpoints. Apply δ_X to each existing a,b and continue with both projections of each actual returned point; both recover the same original point. The universal equations follow from T009's general `diagonalLaws`; this finite source does not narrow that law.

### T179

A separate current consumer is initialized and refreshed against a changed formal repository. The refreshed session runs C11, with its two equations and the projections of a returned point. Source-located diagnostics are current, and a failed, stale or incomplete refresh is rejected instead of answering from the old result. The formal refresh keeps its 60 second limit, and the initialized cell keeps the limit of 2 seconds. The baseline of v1.15 is not changed by this check.

### T171

After a real edit of the formal source and a refresh of its dependents, the fixed C02 source runs on the refreshed revisions within 2 seconds after initialization. A failed refresh rejects stale work.

### T182–T184

T182 fixes the final revisions of all repositories, checks C01–C15 and the imports of the correctness theorems (`lake env lean tests/checked/CoreCorrectness.lean`). C16 and C17 are chosen only after this. T183: an author who has seen neither the kernel nor the leaves writes C16 and C17 as sources with their expected values, and the fixed driver validates their types, inputs, expected relations and continuations before an implementation exists. T184 runs both on the fixed revisions with only the additive declarations and leaf primitives that they name. The transport contract fixes their scope, the maps they must define, their proof obligations and the rule for a new choice when one is invalid.

### T172

Every case C01–C17 runs through the direct and the public form on the final revisions, together with the cardinality regression on the core of finite sets, the full conformance of the claimed regions, the imports of the correctness theorems and the mixed-engine continuation.

### T174

Run the fixed selected-mono positive/negative square below and consume the full formal005 T192–T194 propositions and leaves006 T010–T012 public release. The command is in the record of the task.

### T175

Run the fixed image/factor positive/negative below and consume all formal001 T434–T436 and leaves001 T022–T024 cone/cocone/image/factor requirements. The command is in the record of the task.

### T153

Inertly inspect the directly constructed C06 pointed P and the C05 selected cone. Expose exactly their checked applicable public methods/constructors, source domains, routes and actual realizations. Inspection performs zero native computations and invents no projection on a plain pointed carrier. The command is in the record of the task.

### T173

Compile the actual CasElaborator/Notebook.lean against the separately published notebook002 T008 tuple; the real Worker.Cell plugin registers startup/begin/close and active-cell prepare/commit/cancel/force/drain. Then run C13 through that adapter, preserving every expected state transition and value. The command is in the record of the task.

### T176

Run all 17 original result identities above through the real direct checked/public session, with every original continuation and a completed backend dispatch per workflow; publish those run-only inputs to notebook002 T006. The exact focused command in tasks.md selects the original 17−29=−12 case, not a substitute source.

### T178

Qualify and publish the complete applicable V1 B described above, including all fixed-corpus, source-reading, control, required continuation, original budget and same-tuple installed-notebook requirements before any independent E choice. Its focused arithmetic check does not close the complete baseline.

### T177

Execute every original independently chosen formal/native contribution and replacement trial against B, with the formal owner's complete public APIs and checked laws, actual native implementations and unchanged old consumers. Supply the exact trial sources, fixed independent expectations, frozen-source comparison and independent assessor result to notebook002 T007. The original T108 reuse/refreeze conditions apply at final assessment.

### T055

Execute all 17 original connected notebook assertions at their exact quickstart source revision, plus actual public inspection, rendering, completion and the original full notebook lifecycle/latency requirements. The existing generic notebook acceptance and actual CAS adapter remain mandatory. The command is in the record of the task.

### T052

Execute the seven named original source files in the unchanged task, including every assertion and full-input budget. The focused sets.cas command is only the first regression; it cannot close the whole task. The command is in the record of the task.

### T053

Execute the complete original lattice/RX01–08/RX-LIFT sources and all22 lift bindings with their actual intermediate maps and budget. The focused lattices.cas command does not replace the other files. The command is in the record of the task.

### T054

Execute all32 unchanged original files, fixed same-question positives/negatives, B0 and original parity/domain obligations. RX10 is the first focused invariant, not the whole acceptance. The command is in the record of the task.

### T056

Execute the entire original full-domain independent frozen-extension and meaning-invariance trials, the full remaining formal adequacy/universe obligations and completed shared feedback delivery. Preserve its original baseline, non-accommodation and independent-selection rules; early finite C10–C12 do not close it. The command is in the record of the task.

### T001

The planned CompleteCatalogue.lean imports all 149 fullDomainPublication proposition groups and the core initial/extension publication groups; every original declaration/domain/general-law requirement in the unchanged task must be kernel checked at its formal owner. The command is in the record of the task.

### T002

The planned CompleteInvocation.lean runs the actual contract001 complete typed-form/domain/admission/failure/lifetime controls through the public binding, after their owner tasks. Core candidate release acceptance does not imply complete original contract coverage. The command is in the record of the task.

### T003

The planned CompleteKernel.lean executes the full unchanged source corpus, prescribed typed forms, natural-cell/lifting/deferred continuations and session behavior through the same generic evaluator; all original kernel caps and full-domain obligations remain. The command is in the record of the task.
