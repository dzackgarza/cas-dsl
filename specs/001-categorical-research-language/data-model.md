# Data Model

| Entity | Fields and relationship |
|---|---|
| Category version | One accepted formal category/family expression and specified supported object, map and port domains; exact versioned input/result interfaces at the actual declaration owners. A version describes implementation availability, never mathematical meaning. |
| Checked context | Session-generation identity, ordered typed bindings, explicit hypotheses and retained selections. A candidate context derives from the actual committed typed Lean state. |
| Binding | Occurrence ID (unique within the session generation), optional source name, formal category and selected point or mapping-object type in the ambient higher category, realization and applicable comparison, declaration parameters, selected structures and active refinements. Equality of Lean expressions never identifies distinct occurrences. |
| Selected structure | Declaration, actual parameters and dependent bindings, selected data/choice and formal evidence; includes morphism endpoints, cone/legs, lift stages, cells and presentations as applicable. Each dependent reference names its actual occurrence. |
| Checked question | Source, checked context, full selected reading, applicability/domain evidence, relation/demand, operation and exact input form when computational. Independent expected relation is not provider-authored. |
| Checked invocation/plan | Typed Lean construction or operation and its upstream derived definition where applicable, parameters, checked arguments and selected route/evidence; each primitive call has its own exact registration and input form. Sequential invocations reference actual earlier results and live input bindings. No registration for a derived name and no separate host wire format. |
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
