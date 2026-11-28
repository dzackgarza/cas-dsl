# Public Session and Execution Contract

## Mathematical source

The public cell is the unchanged .cas language and its independent mathematical
interpretation, defined by [the original corpus](../../../tests/acceptance/) and
[the formal source](https://github.com/dzackgarza/lean-categories). The session exposes
cell execution, inert inspection and close; the notebook adapter uses that session.
No surface spelling, domain, comparison or fallback route is defined by a leaf.

## Lean worker ↔ Python runtime

The persistent worker loads the accepted formal environment once. JSON-line requests
include `elaborate_cell` (source, committed context token, execution profile as needed
for exact realization selection) and inert inspection. Worker initialization supplies
an empty token. A successful elaboration returns `status: ok`, the closed `program`
and a candidate context token; an error returns `status: error`, stratum and diagnostic.
The worker owns typed context data and validates tokens/generations. The runtime holds
the token as opaque data. The session selects the new token and exports only on
successful execution; discard unselected contexts and staged values. No separate
mutable worker "current" state can advance on a failed runtime cell.

Use one top-level instruction discriminator, `op`. A program has ordered
`bindings` (instructions with distinct `id`) and `exports` (named binding IDs).
All references are explicit BindingIds; JSON data vs references are disjoint tagged
forms. The worker alone produces instructions, with closed arguments and prior refs.

| op | Required payload and effect |
|---|---|
| value | Structured descriptor/literal, no I/O or semantic evaluation. |
| formal_true / formal_false | Upstream-settled proposition, no leaf call. |
| call | `operation`, `input_form`, `args`: exact declared address and selected arguments. Dispatch only the registered realization under the explicit profile. |
| project | Parent binding and declared field/leg index; no search for equivalent objects. |
| lift_sequence | Four exact prescribed port calls with earlier output refs; a later factor call uses the complete retained lift. No named-mathematics algorithm in Python. |
| lambda | Callable handle and explicit captured bindings. |
| assert_eq / assert_bool | Reference to a formally discharged or computed predicate result; enforce expected truth, not Python mathematical equality or coercion. Unknown stays unknown. |

For cardinality of the named residue power, the source-selected realization can be the
manifest pair `meth.cardinality`, `obj.sets.integers_mod_power`, not a guessed
`cat.sets` registration. A real emitted packet and its decoder must agree on the
single schema above; do not maintain a second handwritten packet grammar. A missing
registration reports NoImplementation; an unresolved mathematical ambiguity produces
no program/dispatch. A realization ambiguity is separate from mathematical ambiguity.

## Runtime ↔ computational leaf

Use the released [cas-computation/2 contract](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts)
and its SDK, including exact operation/input/backend registration, framing, negotiation,
typed argument/result data, mandatory fields, error/unknown outcomes, suspension/resume
and lifetime. The runtime neither interprets carrier types nor tries a different
registration after a failed dispatch. Leaf output is data, never a proof or new
declaration. Validate the complete reply and ownership before staging. Formal
admission/interpretation is performed only under independently supplied procedures.

Protocol peers cover missing/malformed/unavailable/wrong replies and lifecycle
controls. Actual successful mathematical acceptance uses real engines and independent
expectations. Preserve the full original fixed-context and extension controls.
