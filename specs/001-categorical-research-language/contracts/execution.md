# Kernel–leaf contract and typed runtime

## Boundary to freeze first

The [public-API transport contract](functorial-transport.md) is normative. Mathematical transport evaluates source operations and target constructors; physical wire arguments and resource handles do not authorize inheritance, saved constructor packets or remembered provenance. Core tasks T160–T172 and their real receiving tasks precede broad category delivery.

Use the existing [leaf contract owner](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts),
not a new VM or a duplicate protocol. A leaf implements one category or
parameterized category family at a stated version of its declared interface.
A registration addresses one primitive computational port of that leaf.
One executable can serve many category interfaces; a backend is not a category. The selected typed
lean-categories catalogue gives every operation, input form, dependent
argument/result signature, functor action and formal admission rule.

The initial architecture is entirely Lean on the kernel side. Import
`CasContract.Registration`, `CasContract.Interface`, `CasContract.Port` and `CasContract.Failure` as a
direct Lake dependency. Use the existing length-framed stdio transport and
Lean process handles. The contract owner publishes the checked Lean binding and canonical schema,
with usable language bindings for actual engines. Rust/Serde is an optional
native binding; no leaf is required to use it. Reuse the existing SDK where
it supplies the exact released protocol.
No Python core, Python SDK copy, independent JSON ANF protocol or Lean–Rust
host is needed. The protocol and its category interfaces remain language-neutral for all leaves.
The boundary must make direct wiring to existing CAS operations straightforward,
without an intervening private mathematical object model or mandatory host language.

The core candidate and final release use the sole `cas-computation/3` contract at the contract owner. The existing v2 residual-action request form conflicts with public functional evaluation; removing it is the breaking change governed by that owner's RC8/RC10 version and coordinated-release rules. Both public endpoints migrate together, with no v2 fallback. The published f3f351e revision contains
Lean connection/framing and partial computational structures; it is not a
verified complete v2 freeze. T162 consumes the corrected v3 candidate, and T172 pins the published compatible v3 tuple. The published wire format, Lean codecs and actual provider bindings
must agree, including all the following logical data. Use the owner's
existing field names and concrete representation, correcting any omissions
there once. The candidate uses protocol 3 in ready/hello/ack and every frame that already has a protocol field; a v1/v2 peer is unavailable with `incompatible_protocol` before computation. Replies without that field do not gain one. Calls contain only the selected primitive operation, input form and actual checked arguments; the kernel evaluates public compositions instead of sending a residual route for the provider to execute. Unchanged facility names `scoped-values/2`, `deferred/2`, `suspend-resume/2` and `export-capture-frames/2` remain at their existing versions. These are implementation requirements, not claims that the current endpoints have migrated. No second hand-authored schema.

| Boundary type | Required information and behavior |
|---|---|
| Category interface | Catalogue category/family and parameters, declared interface version, exact declared constructors, input/result forms, operations, morphisms, functor actions, mandatory fields and dependent signatures. |
| Registration | Admitted category implementation/version, exact operation/input-form address, concrete executable registration, admitted explicit route designation if applicable. One process may serve several categories. |
| Handshake | Protocol version, backend identity and session generation; verify it against the selected registration. |
| Call | Unique request identity, exact kernel-selected operation and input form, complete checked arguments and selected data, target registration; no ordered fallback candidates. |
| Reply | Same request identity; successful typed inline value or scoped handle/declared structured output; or distinct unsupported, unknown, cancellation, failure or malformed outcomes. Validate mandatory fields and owner generation before use. |
| Lifetime | Explicit live connection, capture/handle ownership, disposal, close, suspended/deferred calls and resume; no implicit retry/replay or acceptance of stale handles. |

The exact versioned wire contract is frozen by the real constructor-bearing finite free-pointing/forget/product witness, including nonidentity arrow composition and public-result continuation, plus the existing finite Sets/Core(Sets)/Cardinals execution: handshake, finite symbolic
set construction, cardinality and the selected isomorphism/cardinality
transport in [frontier A](../category-versions.md#a-finite-mathematical-interface),
retained handle use, empty manifest, malformed reply, process
failure and close/restart. Pin the tested contract commit and compatible shared
Lean/Mathlib tuple. Freeze the public data/protocol interface, not a permanently
fixed list of categories. New declarations and leaf versions use that interface.
No seals, separate approval service or bookkeeping gate.

## Category versions and mathematical interface composition

The [category-owned mathematical API specifications](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs)
identify the actual categorical signatures and introduction versions.
The mathematical universe is the (∞,2)-categorical foundation of
lean-categories. The selected ordinary realization interprets a point
h_X:*→C by its actual object of C and h_f:*→Map_C(X,Y) by its actual
morphism; a point of a concrete underlying set uses the registered
singleton realization. Preserve the selected classifiers, higher
comparisons and dependent parameters needed by the declared interface.
The released contract derives its types from the accepted declarations
and applicable adequacy comparisons, not from the native representation.

The full mathematical API includes operations available by transport and derived definitions that
are not ports. An independently accepted derived definition belongs to
lean-categories: the common Lean runtime interprets its actual typed
construction through existing primitive calls, with actual intermediate
results, maps and choices. Do not require another backend registration,
method, adapter or special case merely to name or compose those operations.
For the two directions of extension in FR-009, a new structural functor
makes old applicable operations available to the new domain, and a new
derived definition makes new mathematics available on old eligible
objects with their existing registrations. A fused native operation, when
admitted by its formal comparison, is optional; absence of that shortcut
is not a missing implementation of the composite.

An operation retains the actual arity/index object and selected
coherent action. A fixed binary map is not implicitly variadic;
an admitted finite-family operation is evaluated on its specified
family. In the ordinary model a fused engine calculation of such an
operation must satisfy its actual composite and comparison laws.
For ideal generation retain the actual regular-module image and
inclusion, and any demanded free cover or generator lift. A principal
generator is a point of the selected generator fibre, not the ideal
itself. Rank is a cardinal object, including rank of a matrix's image.
A finite numerical engine result represents its finite cardinal via
the declared comparison. A point of ℕ is a different observation
obtained by the admitted inverse finite-cardinal comparison.
All encodings preserve their actual mathematical denotation and
complete dependent data.

The category-version interface identifies the actual accepted category/family,
the selected parameters and supported mathematical input forms and port
domains. Private storage and wire encoding do not define mathematical
admissibility. A chosen mathematical
presentation, basis, or comparison is a point of its declared classifier
fibre over the object; existence alone does not select it. An operation
requiring a Smith decomposition, for example, consumes the actual
declared decomposition and comparison maps, regardless of how the leaf
computed or stores the module. If the intrinsic admitted module
interface promises that choice, every implementation must supply it
without consumers knowing its storage. A category of modules with
selected decomposition maps is a different mathematical domain from
the property of admitting a decomposition. A port's dependent types
identify the actual source/owner,
dependent argument types, hypotheses and result types; an object or map
action of a functor uses its declared source and target. A surface method's
receiver can differ from the computational functor's source. In particular,
the cardinality method of Sets uses Core(Sets) -> Cardinals, and the
annihilator method of Modules uses Core(Modules_R) -> Ideals(R).
Register the computed action at its declared interface; include the
target's declared interface and actual subsequently demanded operations in
the compatible workload. Do not move a Sets-owned parameterized morphism to
Rings merely because its input involves a ring.

The common Lean boundary is the implemented CasContract.Interface module:
wrap each actual resolved callable, its checked input restriction and dependent
result/codec layout in InterfacePort, retaining its category expression,
version, operation and input. Manifest.admit checks the exact quadruple and
returns those same checked payloads, using the existing route resolver for
preferred routes. The contract owner exports the accepted typed mathematical declarations
directly, before a kernel exists. Establish the first concrete typed port
descriptions at the contract boundary, shared by the direct Lean client.
The checked publication probe then projects these same resolved ports
through InterfacePort.publication; it supplies the actual signature/layout
data to the contract owner's exporter. A source-only declaration snapshot
contains no asserted executable versions. Neither the formal snapshot nor
the checked publication is an independent mathematical registry.
Never infer a pair from independent lists of operation and input names, or
read exported JSON into the semantic kernel. The cardinality operation is
fun.sets.cardinality at its actual Core(Sets) source, not a duplicate
registration of the Sets receiver's meth.cardinality spelling. A finite
extent port must accept the actual finite presentation or checked finite
restriction, not all points of the full Sets category. For example the
finite-subset data is a point of Finset Symbols, whose actual subtype
extent and inclusion are retained; Symbols itself is infinite. A version
label is not a proof of finiteness and cannot narrow a broader input type.
Publish an entire version only with its specified domain and continuations.
Actual overlapping providers are ambiguous without a designation permitted
by the mathematical reading; a larger version is not preferred.

A category version is not a new ontology or provider-specific type system.
Admission/selection uses the full accepted mathematical interface whether
or not a provider implements the particular input. The selected concrete
registration states which admitted mathematical forms it realizes. A
category implementation is complete for a version only when every required
primitive obligation on its admitted domain and the full resulting
interface are usable. A purely formal construction, derived composition
or comparison has no separate computational registration requirement.
One native engine value can support several category interfaces via the
actual declared structural maps; the binding preserves its selected
occurrence, representation and owner. If two engines are involved, compute the target constructor arguments by the same declared public source operations and invoke that public constructor. The shared binding may encode those actual typed values; it cannot add a retained transport packet, private cross-engine conversion or new mathematical premise.

The first contract release exercises the finite extent, actual inclusion,
finite graph map, membership/equality predicate and finite cardinal
interfaces, including composition on retained results. It establishes
the same reusable data and lifetime machinery for the early ring/module
ports. Add subsequent typed result forms (factorization with multiplicity,
chosen rankings, ideals/quotients, exact algebraic and lazy series data)
at the public owner as required by their declared interfaces. A new
category interface or supported domain can extend a compatible protocol;
a necessary incompatible correction is a deliberate contract version
change. There is no per-category wire dialect.

## Implementing a category through the public interface

The contract owner publishes an implementor-facing view of each category
version: native-decodable argument/result signatures, constructors, methods,
morphisms and immediate functor actions, and the registration addresses.
A reusable binding in the provider's language supplies framing, request
dispatch, data codecs, handle storage and release, and error replies. Use
the existing bindings and public protocol; the provider need not know the
kernel's internal term or session representation.

A category implementation supplies its engine imports and the mapping from
the declared primitive ports to native engine routines. It is a black-box
implementation of that category: its author uses the published interface,
not the ancestry of an engine class or the kernel's internal state.
Use the same target consumers for two independent conforming
implementations, including actual output maps, without special dispatch
for the originating representation. It does not
reimplement transported or formally derived operations, inspect the category
resolution machinery, or choose the mathematical domain from native
storage. A handler receives the
declared inputs (or resolves their supplied live handles), converts to
native values when necessary, calls the existing routine and returns the
complete declared result through the binding. Keep native results available
for subsequent requests. Register the supported category version and its
implemented ports together. Existing leaf code and compatible external
providers are reused in the same way. Generic wire and lifecycle handling
belongs to the reusable binding, not to each category handler.

For a concrete example, see the [Sets implementation specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/001-sets/spec.md)
and its category-local engine research. Native API choices and data conversion
details are owned there; the common contract carries their declared inputs,
outputs and lifetime behavior.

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

## Owner-local implementation tasks

The contract changes are [feature 002 T001–T006](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/01d9b76fc29102b190defccb104893fbb43543b3/specs/002-core-functorial-transport/tasks.md), and the actual minimal native bindings are [leaves feature 089 T001–T006](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/089-core-transport-witnesses/tasks.md). Each has a separate implementing worker. cas-dsl consumes candidate interfaces for joint checks, then pins the published compatible tuple at T172. Creating these task links is not implementation or release evidence. Later full-version tasks remain independently due at their owners.
