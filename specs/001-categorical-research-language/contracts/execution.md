# Kernel–leaf contract and typed runtime

## Boundary to freeze first

Use the existing [leaf contract owner](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts),
not a new VM or a duplicate protocol. A leaf implements one category or
parameterized category family at a stated version of its declared interface.
A registration addresses one port of that leaf. One executable can serve many
category interfaces; a backend is not a category. The selected typed
lean-categories catalogue gives every operation, input form, dependent
argument/result signature, functor action and formal admission rule.

The initial architecture is entirely Lean on the kernel side. Import
`CasContract.Registration`, `CasContract.Port` and `CasContract.Failure` as a
direct Lake dependency. Use the existing length-framed stdio transport and
Lean process handles. The contract owner publishes the checked Lean binding and canonical schema,
with usable language bindings for actual engines. Rust/Serde is an optional
native binding; no leaf is required to use it. Reuse the existing SDK where
it supplies the exact released protocol.
No Python core, Python SDK copy, independent JSON ANF protocol or Lean–Rust
host is needed. The protocol and its category interfaces remain language-neutral for all leaves.
The boundary must make direct wiring to existing CAS operations straightforward,
without an intervening private mathematical object model or mandatory host language.

Complete cas-computation/2 or release the minimal compatible successor at the
contract owner before relying on it. The published f3f351e revision contains
Lean connection/framing and partial computational structures; it is not a
verified complete v2 freeze. The published wire format, Lean codecs and actual provider bindings
must agree, including all the following logical data. Use the owner's
existing field names and concrete representation, correcting any omissions
there once. No second hand-authored schema.

| Boundary type | Required information and behavior |
|---|---|
| Category interface | Catalogue category/family and parameters, declared interface version, exact declared constructors, input/result forms, operations, morphisms, functor actions, mandatory fields and dependent signatures. |
| Registration | Admitted category implementation/version, exact operation/input-form address, concrete executable registration, admitted explicit route designation if applicable. One process may serve several categories. |
| Handshake | Protocol version, backend identity and session generation; verify it against the selected registration. |
| Call | Unique request identity, exact kernel-selected operation and input form, complete checked arguments and selected data, target registration; no ordered fallback candidates. |
| Reply | Same request identity; successful typed inline value or scoped handle/declared structured output; or distinct unsupported, unknown, cancellation, failure or malformed outcomes. Validate mandatory fields and owner generation before use. |
| Lifetime | Explicit live connection, capture/handle ownership, disposal, close, suspended/deferred calls and resume; no implicit retry/replay or acceptance of stale handles. |

The exact versioned wire contract is frozen by the first real Lean client ↔
Sage-backed Sets/Cardinals leaf execution: handshake, construction of a finite symbolic set,
cardinality, retained handle use, empty manifest, malformed reply, process
failure and close/restart. Pin the tested contract commit and compatible shared
Lean/Mathlib tuple. Freeze the public data/protocol interface, not a permanently
fixed list of categories. New declarations and leaf versions use that interface.
No seals, separate approval service or bookkeeping gate.

## Implementing a category through the public interface

The contract owner publishes an implementor-facing view of each category
version: native-decodable argument/result signatures, constructors, methods,
morphisms and immediate functor actions, and the registration addresses.
A reusable binding in the provider's language supplies framing, request
dispatch, data codecs, handle storage and release, and error replies. Use
the existing bindings and public protocol; the provider need not know the
kernel's internal term or session representation.

A category implementation supplies its engine imports and the mapping from
those declared ports to native engine routines. A handler receives the
declared inputs (or resolves their supplied live handles), converts to
native values when necessary, calls the existing routine and returns the
complete declared result through the binding. Keep native results available
for subsequent requests. Register the supported category version and its
implemented ports together. Existing leaf code and compatible external
providers are reused in the same way. Generic wire and lifecycle handling
belongs to the reusable binding, not to each category handler.

For Sets@0, use Sage's actual `Set(points)`, membership, equality and
`cardinality()` on the decoded exact atoms. Use the existing contract's
`serve` and value encoders, completing their actual typed signatures at
the contract owner. The remaining adapter-specific work is the conversion
between the declared symbol/extent/inclusion data and Sage's native set,
and encoding the selected finite cardinal. These are the actual intended
engine calls, not a new protocol example or a claim that the current
versioned category registration is already implemented.

## Direct Lean session API

The first consumer is a typed Lean invocation, not a DSL parser. A persistent
session holds the actual checked formal environment, typed context, admitted
registrations, distinct binding occurrences, selected structures and live
computational handles. It accepts a checked construction/operation with its
actual declaration, parameters, formal arguments and dependent selected data;
resolves the mathematical routes and the exact realization; issues its checked
call; admits the reply; and returns/retains the selected result. This may be an
unpretty Lean function or command invoked by `lake env lean`. Do not require
serialization between kernel components. Use the upstream typed registry,
route and comparison APIs.

Source elaboration subsequently supplies the same checked invocation and
context; it does not duplicate dispatch or execution. Only Lean selects
mathematical meanings, comparisons, proof procedures and the exact
realization. An absent registration produces NoImplementation; unagreed
mathematical routes produce AmbiguousRoute before dispatch. Multiple eligible
realizations without a licensed selection produce implementation ambiguity.

A checked plan can contain binding, formal discharge, declared invocation,
projection, abstraction with captures and assertion. Represent it with Lean
types; a separate serialized ANF instruction set is not required. For
`MonoLift`, invoke the actual declared sequence of ports with retained earlier
outputs and the declared factorization; never encode a category-specific
algorithm in the executor. The same principle applies to registered limits,
comparisons, binders and other dependent operations.

Publish checked context and actual outputs together after successful completion.
A failed or cancelled cell does not advance either. Inspection/discovery is
inert; equality and predicates use the formal or declared computed relation,
not serialization, host-language equality or shape matching. No core component
computes a declared leaf operation. Leaves retain private engine representations;
only the published computational data cross their boundary.

Kernel mechanism tests may use a peer to observe actual checked calls and reply
admission. Mathematical acceptance uses real leaves and independently fixed
mathematical statements. All prescribed lifecycle, same-question and extension
controls remain due.
