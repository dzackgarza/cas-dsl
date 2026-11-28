# Public Session and Execution Contract

## Mathematical source

The public cell is the unchanged .cas language and its independent mathematical
interpretation, defined by [the original corpus](../../../tests/acceptance/) and
[the formal source](https://github.com/dzackgarza/lean-categories). The session exposes
cell execution, inert inspection and close; the notebook adapter uses that session.
No surface spelling, domain, comparison or fallback route is defined by a leaf.

## Lean kernel ↔ mechanical execution

The mathematical kernel loads the accepted formal environment once. It alone
checks source and context, selects routes and realizations and prepares closed
typed execution plans. If an external bridge is used, its logical interface
includes `elaborate_cell` (source, committed context token, execution profile)
and inert inspection. Initialization supplies an empty token. Successful
elaboration returns a closed program and candidate context token; failure returns
its stratum and diagnostic. The kernel owns typed context and validates its
tokens/generations. Any bridge holds tokens as opaque data. Publish the new context
and actual exports only after successful execution; discard the candidate and staged
values otherwise. No independent worker state advances on failure.

Use one closed instruction algebra with ordered bindings (distinct IDs) and named
exports; arguments reference prior bindings or live inputs. References and literal
data are disjoint. If serialized, use the single tagged schema below; the logical
interface also permits direct typed calls. No mandatory JSON-line worker boundary,
separate VM or host language follows from this contract. Only the Lean kernel
produces mathematical instructions and selects the realization; mechanical execution
cannot reinterpret them.

| op | Required payload and effect |
|---|---|
| value | Structured descriptor/literal, no I/O or semantic evaluation. |
| formal_true / formal_false | Upstream-settled proposition, no leaf call. |
| call | `operation`, `input_form`, `args` and the exact kernel-selected realization under the explicit profile. Mechanical execution dispatches only that selection. |
| project | Parent binding and declared field/leg index; no search for equivalent objects. |
| lift_sequence | Four exact prescribed port calls with earlier output refs; a later factor call uses the complete retained lift. No named-mathematics algorithm in the bridge. |
| lambda | Callable handle and explicit captured bindings. |
| assert_eq / assert_bool | Reference to a formally discharged or computed predicate result; enforce expected truth, not host-language equality or coercion. Unknown stays unknown. |

For cardinality of the named residue power, the source-selected realization can be the
manifest pair `meth.cardinality`, `obj.sets.integers_mod_power`, not a guessed
`cat.sets` registration. When a packet crosses an interface, its encoder and decoder must agree on the
single schema above; do not maintain a second handwritten packet grammar. A missing
registration reports NoImplementation; an unresolved mathematical ambiguity produces
no program/dispatch. Multiple eligible realizations without an admitted selection
produce realization ambiguity, not a new mathematical reading.

## Kernel dispatch ↔ computational leaf

Use the released [cas-computation/2 contract](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts)
and its language-appropriate interface, including exact operation/input/backend registration, framing, negotiation,
typed argument/result data, mandatory fields, error/unknown outcomes, suspension/resume
and lifetime. Leaves are arbitrary conforming executables, not Python plugins.
Neither the kernel nor any bridge imports their engine libraries to perform the
obligation. Mechanical execution neither interprets carrier types nor tries a different
registration after a failed dispatch. Leaf output is data, never a proof or new
declaration. Validate the complete reply and ownership before staging. Formal
admission/interpretation is performed only under independently supplied procedures.

Protocol peers cover missing/malformed/unavailable/wrong replies and lifecycle
controls. Actual successful mathematical acceptance uses real engines and independent
expectations. Preserve the full original fixed-context and extension controls.
