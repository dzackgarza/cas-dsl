# Data Model

| Entity | Fields and relationship |
|---|---|
| Checked context | Worker-generation identity, ordered typed bindings, explicit hypotheses and retained selections. Each committed context has an opaque token; a candidate context derives from exactly one committed context. |
| Binding | Occurrence ID (unique within the worker generation), optional source name, formal category and type, declaration parameters, selected structures and active refinements. Equality of Lean expressions never identifies distinct occurrences. |
| Selected structure | Declaration, actual parameters and dependent bindings, selected data/choice and formal evidence; includes morphism endpoints, cone/legs, lift stages, cells and presentations as applicable. Each dependent reference names its actual occurrence. |
| Checked question | Source, checked context, full selected reading, applicability/domain evidence, relation/demand, operation and exact input form when computational. Independent expected relation is not provider-authored. |
| ANF program | Ordered instructions and exported occurrence IDs. Each instruction has exactly one discriminant and may reference only earlier outputs or live input bindings. A call retains the precise operation/input-form pair, arguments and kernel-selected realization. |
| Computational value | Inline data or opaque live handle with kernel/owner generation and required captures/fields; projections refer to exact parent occurrence and declared port. The leaf's private representation is never a mathematical type or required by the bridge. |
| Cell result | Success with actual outcomes and exported bindings or a typed refusal/failure. Formal result, computed result, unknown and invalidity remain distinct. |

## State and validation

A session holds the current context token and live handles as one committed state.
The Lean kernel prepares a successor context and a program, without replacing the current
state. Execution stages values; on complete success the session publishes the pair.
Failure/cancellation discards the candidate and staged handles, not earlier valid data.
Retire candidate tokens and unused handles when no retained binding/capture needs them.
Kernel loss invalidates its context tokens and dependent handles; a fresh session does
not replay old calls. Validate references, actual dependent inputs and required output
fields before use. Never recover a missing selection by matching a carrier, name or apex.
