# Data Model

| Entity | Fields and relationship |
|---|---|
| Category version | One accepted formal category/family expression and specified supported object, map and port domains; exact versioned input/result interfaces at the actual declaration owners. A version describes implementation availability, never mathematical meaning. |
| Checked context | Session-generation identity, ordered typed bindings, explicit hypotheses and retained selections. A candidate context derives from the actual committed typed Lean state. |
| Binding | Occurrence ID (unique within the session generation), optional source name, formal category and selected point or mapping-object type in the ambient higher category, realization and applicable comparison, declaration parameters, selected structures and active refinements; property evidence is distinct from a selected point of a structure fibre. Equality of Lean expressions never identifies distinct occurrences. |
| Selected structure | Declaration, actual parameters and dependent bindings, selected data/choice and formal evidence; includes morphism endpoints, cone/legs, lift stages, cells and presentations as applicable. Each dependent reference names its actual occurrence. |
| Checked question | Source, checked context, full selected reading, applicability/domain evidence, relation/demand, operation and exact input form when computational. Independent expected relation is not provider-authored. |
| Checked invocation/plan | Typed Lean construction or operation and its upstream derived definition where applicable, parameters, checked arguments and selected route/evidence; each primitive call has its own exact registration and input form. Sequential invocations reference actual public API results and live mathematical bindings. Every target-constructor input is produced by the checked source API expression and actual explicit typed parameters; preserve the executable closure and realization relation of the expression. No saved input packet, construction history, ancestry metadata, derived-name registration or separate host wire format supplies mathematical structure. |
| Computational value | Actual selected mathematical type and parameters (point of the declared set, object of a category, morphism with actual endpoints, or declared dependent construction data); its representation is inline data or an opaque live handle with kernel/owner generation and required captures/fields. Projections refer to the exact parent occurrence and declared port. The leaf's private representation is never a mathematical type or exposed as mathematical meaning. |
| Cell result | Success with actual outcomes and exported bindings or a typed refusal/failure. Formal result, computed result, unknown and invalidity remain distinct. |

## State and validation

A Lean session holds the checked context and live handles as one committed state.
The Lean kernel prepares a successor context and a program, without replacing the current
state. Execution stages values; on complete success the session publishes the pair.
Failure/cancellation discards the candidate and staged handles, not earlier valid data.
Retire abandoned contexts and unused handles when no retained binding/capture needs them.
Session loss invalidates its context and dependent handles; a fresh session does
not replay old calls. Validate references, actual dependent inputs and required output
fields before use. Never recover a missing selection by matching a carrier, name or apex.

## Meaning of retained state

The [functorial transport contract](contracts/functorial-transport.md) governs these entities. A binding holds the actual selected mathematical value; its fields and maps are obtained by declared public operations. Resource captures preserve live object dependencies only. They are never retained constructor arguments for later transport, a hidden structure dictionary, a replay recipe or a substitute for a source-category guarantee. Equality is the declared mathematical operation, not equality of occurrence IDs or representations. T163, T166 and T170 implement and verify these exact constraints, including `Binding.Occurrence ID`, dependent references in `Selected structure`, and `Computational value` owner generation.

The checked program is the existing formal `CheckedComputationDerivation`: ordinary Lean expressions with the exact whole-family type, ordered typed prerequisite slots and equality proof. T161/T163 discover public computational dependencies from those slots and public heads resolved to exact checked references in the same body, expanding transparent helpers and rejecting remaining private/unregistered computational leaves. The current formal validator verifies types, equality and slot use; it does not itself establish complete computational closure or correctness of the actual evaluator. The [runtime correctness contract](contracts/execution.md#generic-evaluator-semantics-and-correctness) fixes the executable fragment, grounded evaluation hypotheses and real session/evaluation proof obligations. No downstream recipe table or residual action packet supplies the missing check.

A computational occurrence preserves its exact tagged `ComputationRef`. A method and functor can resolve to one Lean declaration `Name`; that shared name, type, provider availability or declaration order cannot select an API identity. Use an authoritative unique reference from the typed publication or an applicable upstream identity/comparison for the complete operation; otherwise retain the existing exact-reference typed prerequisite slot. Counting currently loaded matching Names cannot establish that identity, and adding an alias cannot reinterpret an addressed call. An unresolved alias is rejected before invocation. The initial formal010 T008/T011 and contract002 T002 controls use the existing `meth.cardinality` / `fun.sets.cardinality` shared declaration to establish explicitly addressed success and unaddressed alias rejection. This adds no side registry, residual call description or transport payload.
