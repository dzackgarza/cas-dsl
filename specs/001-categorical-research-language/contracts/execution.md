# Kernel–leaf contract and typed runtime

## Boundary to freeze first

The [public-API transport contract](functorial-transport.md) is normative. Mathematical transport evaluates source operations and target constructors; physical wire arguments and resource handles do not authorize inheritance, saved constructor packets or remembered provenance. Version 1 of the [roadmap](../roadmap.md) precedes broad category delivery.

Use the existing [leaf contract owner](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts),
not a new VM or a duplicate protocol. A leaf provides obligations of one
category or parameterized category family on the regions that its claims name.
A claim addresses one primitive computational port of that leaf.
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

## Claims, residuals and dispatch

The manifest of a leaf is a list of claims (obligation, region, class of maps,
backend, value forms), marks for work in progress, uses of extensions, and answers
for parallel routes that have no published answer, in the format that
lean-cas-dsl-leaf-contracts publishes as `CasContract.Manifest`, version 3.
[claims.md](claims.md) names the documents that own these rules; the
[contract language](../architecture/contract-language.md) explains them. Where this
document says *registration*, a claim is meant.

1. At start the kernel reads the manifests and computes the residual of every
   obligation from the formal registry, the manifests and the contract
   vocabulary. It never reads the source of a leaf.
2. The meaning of a statement is fixed first. Where an expression can be read along
   two routes, the published answer applies, then the answer of the manifest. With
   neither, or with an answer that gives both routes a name, an expression without
   a name is refused as `semanticAmbiguity`
   ([ambiguity.md](../architecture/ambiguity.md#5-what-the-kernel-does)). A
   statement without a mathematical meaning is refused as `invalid` before the
   leaf that would compute the value is started. If a hypothesis of an operation is
   itself computed by a claimed obligation of kind `decision`, such as the
   injectivity of a map, this decision is asked first, and its answer no gives
   `invalid`.
3. A request is dispatched only to a claim whose region contains the object or
   the map of the request. A region is a property of objects with a class of maps:
   a map is contained if its source and target have the property and the map
   belongs to the class. Membership is established by a registered fact about
   the form of the object, by evidence that the object carries, or by a decision
   operation of the registry. A trial call never decides it.
4. A request outside every claim is refused as `noImplementation` before a
   process is started, with the obligation, the region and the mark if there is
   one. If two claims contain it and no rule selects one, it is refused as
   `ambiguousRealization`.
5. A claim is a declaration. The kernel does not verify it and does not say that
   it does. A wrong answer is found by the suite, which prints the claim as
   failing.
6. The only errors of a running statement are a failure of a claimed operation, a
   reply that does not have its declared form, an unavailable process, and a
   limit of time or memory; each names the claim. Everything else was known
   before the statement ran.

| Command | Prints | Exit status |
| --- | --- | --- |
| `cas-elaborator audit [--leaves FILE] [--category ID] [--claimed] [--states FILE]` | for every obligation of the published interface, claimed or not, and every region: unclaimed, in progress, claimed and failing, claimed and not reached by a test, or claimed with no counterexample in N tests; the answers of the manifest for parallel routes; and the share of the interface that is covered. `--claimed` leaves out the obligations that the manifest does not mention | 0 |
| `cas-elaborator audit --strict` | the same | 1 when a claim is failing |
| `cas-elaborator audit --require FILE` | the same, compared with the promised regions in FILE | 1 when a promised region is not covered or is failing |
| `cas-elaborator gaps [--leaves FILE] [EXPR]` | the residual, of all obligations or of those that EXPR reaches | 0 |
| `cas-elaborator routes FUNCTOR` | the pairs of parallel routes and their recorded answers | 0 |
| `cas-elaborator route [--leaves FILE] FILE...` | for each `#explain_route` in the files the steps of the evaluation, with the functors, the definitions and the backend of each call | 1 when a file is refused |

`just audit` runs the first with the same options. None of these commands starts
a leaf; the test states come from the last recorded run of the suite. The commands
that evaluate statements are `run`, with the options `--separate`, `--trace FILE`,
`--states FILE` and `--summary`, `session` and, from version 3 on, `notebook`. Their
input and output are defined in
[kernel-conventions.md](../kernel-conventions.md#the-kernel-command).

The kernel is developed and tested against the pinned revision of the leaves in
built form. It starts the programs that the manifest names and uses nothing else of
that repository.

## Category versions and mathematical interface composition

The [category-owned mathematical API specifications](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs)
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
fibre over the object; existence alone does not select it. The required intrinsic invariant-factor construction on the admitted
finitely generated PID-module domain takes the actual module and returns
its invariant data, selected direct-sum object and actual comparison
isomorphism with inverse, without requiring its caller to supply native
storage or a presentation. Existence of a decomposition does not select
one. A selected presentation and its coordinate matrix are separate
mathematical data; Smith diagonalization on that matrix is a separate
operation with its full invertible transformations. For the selected
presentation R^m --A--> R^n --> M, PAQ=D induces the cokernel comparison
by P and its inverse by P⁻¹, since im(D)=P im(A). Retain these actual
comparisons whenever the selected construction requires them. Every
provider of the admitted intrinsic operation must realize it regardless
of native storage. The accepted mathematical types and supported domains
are supplied by the formal/category owners; no requirement to compute
all PID domains is inferred from the abstract theorem. A port's dependent types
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
storage. A backend function receives the
declared inputs (or resolves their supplied live handles), converts to
native values when necessary, calls the existing routine and returns the
complete declared result through the binding. Keep native results available
for subsequent requests. State the claims with the ports they cover. Existing leaf code and compatible external
providers are reused in the same way. Generic wire and lifecycle handling
belongs to the reusable binding, not to each backend function of a category.

For a concrete example, see the [Sets implementation specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/001-sets/spec.md)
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
realization. A request in a residual is refused as `noImplementation`, two
mathematical readings without a selection as `semanticAmbiguity`, and several
eligible realizations without a licensed selection as `ambiguousRealization`,
all before dispatch. The [outcomes](dsl.md#outcomes) are fixed in the language
contract.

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

## Generic evaluator semantics and correctness

The executable input is the actual checked Lean term and its dependent
type, in the accepted formal environment. Use the upstream
CheckedComputationDerivation with its ordered exact-reference slots,
whole-family equality and checked domain evidence. Do not translate it
into an independent semantic language. Define the evaluator's admissible
fragment by the following closure rules, not by category or declaration
names:
- Rigid universe/type parameters, bound variables, checked local values,
  resolved public constants and exact tagged primitive/derived references
  retain their mathematical identity. All metavariables affecting a
  computation must be resolved; incidental expression metadata has no
  identity or meaning.
- Typed abstraction, application, capture, let, dependent substitution,
  composition and declared projections evaluate the actual subterms at
  their substituted types. A function-valued result retains its checked
  body, actual typed captures and domain, and is evaluated on demand; an
  opaque native value is never inspected as a Lean constructor.
- Expand transparent definitions through their checked bodies and use
  kernel-checked definitional reductions for purely formal terms.
  Constructor, match, projection and recursor reductions use actual
  formal constructor data and checked eliminators. When case data comes
  from a native object, obtain it through its declared public operation
  and exact dependent evidence. Do not implement an external primitive
  by reduction over a private representation. Proof/type arguments
  determine admission and dependent typing before any erasure.
- A recursive helper is admitted only with a checked decreasing/finite
  evaluation argument on its specified executable domain; instantiate
  the public recursion/induction rule and actual smaller arguments.
  Detecting a repeated declaration name is not a termination proof or
  a reason to reject justified recursion. Noncomputable existence or
  unrestricted classical choice is not a native operation. A choice
  needed by execution has a declared realized construction/primitive
  or a grounded checked derivation.
- At an external computational head use the exact authoritative
  ComputationRef and checked argument/result telescope. Only the
  independently declared primitive obligation crosses the boundary.
  An unregistered opaque mathematical head, unsupported expression,
  missing primitive realization, ambiguous realization and an
  ungrounded dependency cycle have distinct explanations. Preserve
  all proved alternative derivations; an ungrounded alternative is
  not grounds to reject an available finite grounded derivation.
  Unknown admission or unavailable result is not a negative theorem.

### Required coverage

The required fragment follows from the publication rule of the formal
owner, not from the published specimens. At the pinned revision,
[`validateComputationDerivation`](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/LeanCategories/Catalogue/Registry/Computation.lean)
admits a plan only when it is a transparent definition that is not
unsafe, is closed, uses each prerequisite slot outside type and proof
positions, and depends on no axiom other than `propext`,
`Classical.choice` and `Quot.sound`. Each derived body of each category
version is published through that rule, and the term of a session
expression is a checked Lean term. Thus each expression that an admitted
definition can need is a term of the twelve constructors of `Lean.Expr`,
and the evaluator treats each constructor:

| Constructor | Treatment |
| --- | --- |
| `bvar` | The variable of an enclosing `lam`, `forallE` or `letE`; dependent substitution. |
| `fvar`, `mvar` | Absent from a published plan. In a session term an `fvar` is a checked local value; an unresolved `mvar` rejects the term. |
| `sort`, `forallE` | Types. They fix admission and dependent typing and are no computational prerequisite. |
| `const` | An exact tagged reference is an external head. A transparent definition unfolds, except that a definition compiled by well-founded recursion follows the recursion rule below. A constructor, recursor, projection function or quotient primitive (`Quot.mk`, `Quot.lift`, `Quot.ind`) follows its kernel rule. `Classical.choice` has no native operation. `propext` and `Quot.sound` occur in proof positions only. An `opaque` constant, including the constant of a `partial def`, has no unfoldable body. The compiler attributes `implemented_by`, `extern` and `csimp` have no kernel meaning: the evaluator uses the checked body and never the compiler's substitute. Each other constant without an unfoldable body is an unregistered opaque head unless an exact tagged reference names it. |
| `app` | Beta reduction, or the rule of the head constant. |
| `lam` | A function value with its checked body and typed captures. |
| `letE` | Substitution of the checked value. |
| `lit` | A natural-number or string literal, with the kernel literal rules. |
| `mdata` | The enclosed term. |
| `proj` | The field of formal constructor data, or the declared public operation of a native object. |

The definitional reductions are those of the kernel: beta, delta, zeta,
eta for functions and structures, recursor and projection reduction on
constructor data, quotient reduction and literal arithmetic. A
definition that the publication rule admits has no other form, so a
later version cannot need an expression form outside this table. The
four derivations published at that revision have bodies of `lam`,
`app`, `const` and bound variables; they are controls of the table and
do not bound it. The admission controls of T161 and the case proof of
T163 range over each row, each reduction and each rule below, and T056
runs the plans of every version through the same definitions. The
admission control computes the executable closure of each published
derivation and of each demanded session term, that is, the constants
that unfolding reaches in computational positions, and assigns each
constant to exactly one row or rule; an unassigned constant is an
uncovered form. An uncovered row is a defect of the generic mechanism.

Three rules fix the reductions to which admitted definitions compile:
- **Recursion.** A definition by structural recursion compiles to the
  recursor of its inductive type, through `brecOn`, and reduces by
  recursor reduction on evaluated constructor data. A definition by
  well-founded recursion compiles to `WellFounded.fix`, whose kernel
  reduction needs the accessibility proof in constructor form; the
  evaluator does not reduce it. It evaluates `f a` through the
  unfolding equation `f x = F x (fun y _ => f y)` that the equation
  compiler proves, at the evaluated argument `a`. Each recursive call
  is at an argument `b` with a checked proof of `r b a` for the
  well-founded relation `r`. The tree of recursive calls is finitely
  branching and has no infinite path, so it is finite by König's
  lemma: evaluation of `f a` terminates when its nonrecursive parts
  terminate. The correctness proof uses the unfolding equation at this
  boundary, as it uses the checked equality of a derived plan.
- **Transport.** `Eq.rec`, `Eq.ndrec`, `Eq.mpr`, `cast` and the
  eliminations of `HEq` reduce by the kernel's K-like rule once the
  evaluated endpoints are definitionally equal, for example two
  numerals of equal value. A transport whose evaluated endpoints are
  not definitionally equal is an unsupported expression form, reported
  with its equation.
- **Decidability.** `ite`, `dite`, `decide` and `Decidable.rec` reduce
  on the `isTrue` or `isFalse` constructor of the evaluated instance.
  An instance through `Classical.propDecidable` reaches
  `Classical.choice` and has no native operation; an instance that an
  exact tagged reference realizes is an external head.

At each version, inspect its complete demanded checked definitions and
all required dependent intermediate computations; their executable
closures must be expressible in these rules, with any necessary further
generic rule specified and proved before admitting that version.
Report exact uncovered expression/dependency and repair the generic
mechanism at its owner, not a special case or a narrower mathematical
domain.

Prerequisite discovery is a least fixed point on the finite reference
closure, not a proof that a particular invocation is executable. Let R
be the exact references reached through admitted published derivations,
P ⊆ R the references with a candidate installed primitive registration,
and D(r) the admitted derivations of r, with finite slot-reference sets
S(d) ⊆ R. The candidate-grounded set A is the least subset containing P
and containing r whenever some d ∈ D(r) has S(d) ⊆ A. Iteration from P
stabilizes after at most |R| strict increases. A membership witness is
finite: at each nonprimitive step use a derivation whose slots entered A
at earlier stages. An alternative with an ungrounded slot does not
invalidate a grounded alternative.

For r ∉ A, let C(r) be the full closure of {r} under the slots
of all admitted derivations. Report every member of C(r) outside A
that lacks both a candidate registration and an admitted derivation;
distinguish a missing primitive from an unsupported expression in its
published derivation or an unregistered opaque head. Also report every
cycle reachable from r in the graph induced by C(r) outside A, with
edges given by admitted slot dependencies, including when both terminal
and cycle obstructions occur. Distinguish terminals reachable only
through grounded references (unavailable alternatives) from obstructions
along paths outside A: a reported unused alternative never invalidates
a selected grounded derivation. The explanation is nonempty: if the
reachable ungrounded subgraph has no terminal, every vertex has an
outgoing ungrounded edge (otherwise a derivation would ground it).
Finiteness then gives a reachable cycle.

At each demanded instantiated occurrence, use the exact checked input
form, domain evidence, parameters and selected data to establish eligible
registrations under the existing selection rule. A candidate in P can
be ineligible; multiple installed registrations need not overlap on the
actual input. Multiple eligible registrations are ambiguous unless a
licensed designation resolves them. Groundability alone does not resolve
that ambiguity, establish eligibility, or license fallback. Before
invocation, establish the selected finite grounded derivation and its
actual primitive realization at each demanded call; dependent inputs are
checked as they become available. Missing eligibility, unresolved
ambiguity, unsupported expressions, unregistered opaque heads and
ungrounded cycles retain distinct diagnostics. A provider refusal or
failure never selects a different realization. Neither discovery nor
evaluation decides arbitrary Lean terms or terminates arbitrary native
software.

Let E be the fixed checked mathematical environment and Γ the actual
checked context, including the selected mathematical inputs and their
evidence. Let read_E(Γ,q) denote the independently determined mathematical
reading, applicable domains and correct-result relation (possibly a
choice fibre). A concrete session state σ realizes Γ via the accepted
types, parameters, comparison maps and retained dependent selections.
Use the formal owner's realization/adequacy relations at that interface;
the kernel's relation relates its actual bindings, handles and
invocation results to those mathematical values. It is not a new
mathematical catalogue or a test of host equality.

The kernel owner proves the following for the actual checked runtime,
with theorem statements defined over its real reading, selection,
invocation, evaluation and session transition definitions:
1. **Semantic safety.** The answers that a manifest gives for parallel
   routes without a published answer are read before the evaluation and
   belong to Γ, because they settle how q is read. For fixed E, Γ and q,
   changing registered providers or their arbitrary response traces (including absence,
   wrong but well-shaped data, malformed replies and failure) cannot
   change the independently fixed reading, applicable mathematical
   domain or correct-result relation. Provider-dependent availability
   and computation/admission outcomes remain distinct. No untrusted
   reply supplies a formal proof or changes semantic identity. If a
   continuation requires evidence, it is admitted only under its
   declared evidence rule; a failed or unknown check cannot certify it.
2. **Conditional evaluator correctness.** For a well-typed admitted
   expression e in the required executable fragment, σ realizing Γ,
   a grounded derivation using the accepted exact references and
   correct primitive realizations on every selected call (including
   their full dependent results), every successful execution of the
   actual evaluator returns a value realizing the mathematical result
   relation of e in Γ. Prove substitution, application, projection,
   captures, selection and each actual reduction/recursive case;
   use the upstream checked equality at each derived-plan boundary.
   Each intermediate result extends the realizing environment at its
   actual dependent type, with its actual choices and maps, so the
   next step's hypothesis applies to that same selected value.
   Nonunique selected results need not be equal to a different valid
   choice. Prove completeness/progress: if each demanded form and
   reduction is covered by the executable rules, each required
   occurrence admits the selected finite grounded derivation at its
   actual dependent inputs, every demanded primitive has a uniquely
   eligible or licensed selected realization, and every such call
   terminates with a correct admitted result, then evaluation of e
   terminates and returns a value. Prove this using the finite grounding
   witnesses and the stated terminating reduction/recursion rules.
   Candidate membership in A or correctness of only the calls that
   happened to execute cannot substitute for these hypotheses.
3. **Session preservation.** Under the same realization hypotheses,
   a successful actual session step preserves the realizing context
   and all live selected dependent results, and its later calls
   preserve their identity and correctness relation. Failure or
   cancellation does not commit a new context/result pair; stale or
   lost resources follow the contract and cannot be replayed as
   evidence. These are guarantees of the managed session, not of
   arbitrary side effects of a foreign process.

T161 supplies checked admission/closure and the independent required
reading/source controls; T163 proves safety and evaluation correctness
of the actual core evaluator, using its real primitive-call trace
relation and the checked interface, not an alternative abstract
interpreter. T166 extends the proof to actual selection/ambiguity,
T170 proves managed session preservation, and T172 checks the complete
core theorem declarations by importing the implemented runtime and
session in tests/checked/CoreCorrectness.lean. T056 checks these
proofs on the complete required admitted fragment and every actual
version's executable closure through the same definitions, in the
existing FullExtensionAcceptance check and the checked theorem imports.
Keep the original real native execution and independent primitive
correctness assessments; these conditional theorems neither certify
native results nor replace H217/T217 and the higher-model comparisons.
A theorem about only the equality of an upstream plan, an unrelated
abstract evaluator, or finitely many native outputs does not meet
these obligations.

## Owner-local implementation tasks

The contract changes are [feature 002 T001–T009](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/c3b1dfce5795f34a017f38fa40c5f62904389f60/specs/002-core-functorial-transport/tasks.md), and the actual minimal native bindings are [leaves feature 089 T001–T008](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/c754eab63d4ffb783703c3be9e4fe86e844c1caa/specs/089-core-transport-witnesses/tasks.md), in the [release order](../plan.md#repository-ownership-and-handoff). Each has a separate implementing worker. cas-dsl consumes candidate interfaces for joint checks, then pins the published compatible tuple at T172. Creating these task links is not implementation or release evidence. Later full-version tasks remain independently due at their owners.
