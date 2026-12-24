# cas-dsl Constitution

## Core Principles

### I. Purpose and unit of mathematical growth

Build a categorical computer-algebra language in which researchers can use
existing mathematical software together. Formalize the mathematics once in
lean-categories, implement the common language once in Lean, and expose the
computations already provided by existing CAS and mathematical libraries
through small, interchangeable category implementations. The product is the
composition of these implementations, not another CAS.

A researcher can construct objects and maps, state propositions, compute
answers, and use the resulting objects and their selected structure in later
mathematics. Mathematical growth comes from the formal categorical
relationships. Computational growth comes from implementing their interfaces.
**Functorial transport by public API composition is the mechanism of mathematical growth.**
For an admitted structural functor F:C→D and construction T:D→E, the
transported construction is T∘F (on cores or other declared domains when
required). The object and arrow actions are the actual composite actions,
not forwarding methods or a linearized class hierarchy. A new category
with its generating structural maps gains existing applicable operations;
a new construction at an existing owner reaches existing eligible objects.
Neither direction requires edits to existing leaves, kernel or mathematical
definitions to accommodate that extension. Extend the formal diagram at
its generating owner; the definitions of foundational objects and
categories must not import later specializations or their implementations.
A leaf need only know its own mathematical interface and the shared
binding, not the full ancestry, other native representations or the
mechanism that composes applicable public operations. See the formal owner's
[inheritance proposition and generated-diagram calculus](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md#proposition-471-inheritance-by-composition-prop-inheritance-composition).

**Construct through public mathematical interfaces.** For F:C→D, the
declared source domain includes the mathematical parameters and selected
inputs that the construction requires. Produce the dependent arguments of
public D constructors from those inputs and public operations guaranteed
on that domain. Prove actual object and arrow actions and functor laws
for a declared functor; a nonfunctorial choice is not thereby a functor.
There is no class inheritance, forwarded parent implementation, transported
constructor packet, remembered construction recipe or provenance-dependent
source capability. A genuinely selected point, map or presentation is
exposed by its own public interface; session resource retention is not a
substitute for that interface.

**Derived mathematics belongs to lean-categories, never to a leaf.** A new
operation expressible by the accepted constructions is a checked definition
at the mathematical owner, including its dependent types, selections and
comparison laws. The checked definition includes its computational derivation through
existing declared operations; the kernel interprets it by generic
composition, projection and application. A noncomputable mathematical
existence definition alone is not an executable derivation.
There is no additional primitive port, registration, leaf method, forwarding
table or kernel special case for that operation. A genuine new primitive
computational obligation, independently specified at its mathematical
owner, extends the relevant computational version; it is not introduced
merely because a native CAS exposes a convenience routine.

**A leaf implements part of a category, and says which part.** Every
operation of a category is specified once, at its formal owner, as an
**obligation**: a functor, a natural transformation, a lift or a decision,
on a stated source category with stated morphisms and at its full
mathematical generality. A leaf does not change it. A leaf states what it
provides as **claims**. A claim names one obligation and one **region** of
its source category. A region is a property of objects together with a class
of morphisms between the objects that have it, for example the finite sets
with all maps, or all sets with the injective maps. The formalization has
declared both by name; without a named class, all morphisms are meant.
A leaf that covers a smaller region than the obligation has discharged the
obligation on that region and on nothing else; the rest of the source
category remains an open obligation that any leaf may claim later. This is
an ordinary, complete state of a leaf, not a defect. A leaf may mark a
region as **in progress**; the mark provides nothing, nothing is dispatched
to it, and it is reported.

A region may also be covered by an **extension** of a claimed one. An
extension is accepted only with three parts: a formal proof that the
obligation on the larger region is determined by its restriction to the
smaller one (for example that it is the pointwise left or right Kan
extension, with the comparison proved invertible), a computable recipe that
presents an object of the larger region by objects of the smaller one that
map to it, or to which it maps for a right extension, and the law that the
recipe is defined on the whole larger region. No algorithm for the larger
region is then written.

A version of a category is a set of obligations selected by the roadmap. It
is not a domain of objects. Which objects a leaf serves is said only by its
claims. Native storage, algorithms and conversions are private and
interchangeable. The same engine and its native operations may serve
several leaves. The declared generality of an operation is unchanged when
its implemented region is smaller.

**Every operation is a functor or a transformation between stated
categories.** Its specification names the source category including its
morphisms, the target, and the morphisms for which it is natural. An
operation whose result type depends on the object is stated as a lift or as
a natural isomorphism, not as a function into one fixed set. A hypothesis
such as finiteness, a chosen enumeration or a chosen basis is part of the
source category and never a hidden condition on a method.

**One algorithm has one owner.** An algorithm is implemented once, for the
largest category in which its statement holds, and every other category
reaches it through declared functors. The author of a category needs no
knowledge of the algorithms that it inherits or of the leaves that hold
them. A subcategory owns only the operations that need its hypothesis: an
algorithm that uses only a magma structure belongs to magmas, and one that
does not use finiteness does not belong to finite sets.

**Qualify the generic core before dependent mathematical development.**
Establish checked public interfaces, generic evaluation, actual object and
arrow composition, continued use of defining maps, and real native execution
on a minimal but sufficient declared mathematical domain before broad
dependent category work. Require independent extension in both directions,
including mathematical choices made independently after freezing the
applicable baseline, and substitution of conforming implementations. The
independent-choice evidence must apply to the actual qualified release.
A change affecting the tested generic mechanism after disclosure invalidates
that independence claim; repeat the affected experiment with fresh
independent choices against the corrected frozen baseline. Fixed cases
remain regression requirements, not substitutes for independent choice or
general correctness proofs. Exact witness, freeze, publication and acceptance
requirements belong to the feature. A restricted witness does not establish
completion of a broader version. Every external prerequisite has concrete
receiving-owner tasks and a separate implementer; the consuming repository
verifies actual integration.

**Grow a usable graph of category implementations.** Develop complete,
dependency-closed interfaces on concrete mathematical domains, selecting
them from actual research uses and ordinary mathematical constructions,
including returned maps needed in later work. Preserve the independently
specified product scope across implementations and successive versions.
The particular category sequence, source-recovery scope and qualification
milestones are fixed by the feature specifications, plan and tasks; their
requirements remain binding.

**Ambiguous routes are answered when a category is declared.** When a
functor is added to the registry, the route audit of the formal owner lists
every pair of distinct composites with the same source and target that the
addition creates, and states the data that each answer requires. Each pair
receives exactly one answer: an invertible 2-cell with its components and
its naturality proof; a preferred route, when the composites give different
results and one is the intended reading; or two separately named functors,
when both are intended. The formal owner records the answer with the
functor, or registers the pair as open with its two names and its question.
An open pair is answered by the leaf that offers the category: the contract
shows its author every pair with both routes, their values and the exact
data of each answer, and a manifest that offers the category without an
answer is refused. The answer is part of the contract of that leaf. A pair
that is neither answered nor registered as open stops the publication of
the functor. No pair is discovered during a computation. A natural
transformation that is not invertible never answers a pair.

### II. Mathematical meaning has one independent authority

The mathematical universe is the one fixed in the research programme's
[mathematical foundations](https://github.com/dzackgarza/research/blob/06cc28e5a7007acbd54b70033956b319e4ddf562/references/mathematical-theory-foundations.md)
and formal owner's [FOUNDATIONS.md](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md):
the universe-stratified (∞,2)-category of ∞-categories, including functor
categories, mapping objects, natural transformations and their higher cells.
This is the original semantic interface, within the more general external
higher universe and decoding/classification framework of the research
foundations (Higher Categories and Universes).
Use the actual points of categories, mapping objects and their iterated
higher mapping objects with the types and coherences fixed by the
foundations. Use their point, classifier, pullback, diagram-extension and
operadic constructions consistently. Distinguish a classifier's fibre over
a specified object from the property that this fibre is inhabited, and from
a selected point of that fibre. A property-valued classifier has the
appropriate proposition-valued fibre in the declared model; a selected
structure retains its actual lift and coherence data. Use the formal
owner's precise truncation, universe and existence hypotheses.

Sets are understood as 0-truncated spaces and ordinary categories through
their ordinary categorical realizations in the higher universe. A
computational realization is not a restriction on that universe. The
formal owner supplies the model-independent interface, universe and
existence hypotheses, and adequacy of each selected realization for its
promised operations, comparisons and continuations. Homological
constructions have their appropriate stable/derived semantics, with
homotopy-coherent limits, colimits and scalar change. A classical model or
specialization requires its actual mathematical comparison; equivalence
of models is not literal identification. The particular execution domains
and required model comparisons are fixed in the feature and mathematical
specifications.

lean-categories supplies the definitions, domains, parameters, hypotheses,
laws, notation, constructions, structural functors, comparison cells, proof
procedures and abstract computational obligations. Establish the mathematical
interface independently of any engine. Use actual checked Lean declarations
and their typed relationships as the kernel's semantic input. Grammar
recognizes syntax; the accepted declarations give it mathematical meaning.
Generated indexes and serialized exports publish information about the
declarations; the checked declarations remain authoritative.

**Mathematical meaning precedes implementation and formal-library encoding.**
Specify the actual mathematical construction, its domain, codomain,
parameters, hypotheses, variance, defining equations or universal property,
and required selected data at its mathematical owner. Justify mathematical
claims by independent proof or precise authoritative sources. Establish the
adequacy of reused formal definitions, including their hypotheses,
conventions and totalizations, for the intended mathematics. Neither
familiar CAS names, native algorithms, host types, a convenient formal
encoding, successful elaboration, nor a passing implementation test fixes
the mathematical question.

**Precise mathematics belongs in the checked formal specification.** State
definitions, dependent types, classifiers, source and target categories,
selected objects and maps, defining equations, universal properties,
functor actions, domain restrictions and theorems in Lean at the formal
owner. A claim of equivalence, naturality, invariance, uniqueness,
admissibility or a particular consequence requires its checked statement
and proof, or the precise unresolved proof obligation retained at its
owner. Resolve a substantive mathematical disagreement by a proof of the
faithful formal statement or by a formal counterexample. A vacuous
theorem, an added axiom, a sorry, a hidden strengthened premise or an
altered statement resolves nothing.

**Mathematical precision is a specification obligation.** Distinguish
objects, points, morphisms, arrow objects, mapping objects, endomorphism
objects, identities and monoidal units. Composition uses the actual
dependent endpoints, diagram shape, variance and coherences. Distinguish
families of generators from free objects on those indices, selected
representatives from classes, equality from isomorphism and equivalence,
and defining comparisons from numerical invariants. Specify every
admission condition, including conditions for a subsequent construction on
a returned value. General definitions, specialized theorems and supported
computational domains are different: finiteness, freeness, projectivity,
symmetry, flatness, or a selected presentation may not be inferred merely
from availability of an algorithm. A finite observation does not imply a
globally finite object. Distinct mathematical constructions have their
actual typed identities even if informal or surface names coincide. A
library convention is a valid operation only if independently intended and
explicitly defined.

**Formalize the general category first.** A category is formalized at the
generality of its mathematics, not of the algorithms or engines that happen
to exist; subcategories follow with the theorems that relate them. A
finiteness, freeness or base-ring hypothesis appears only with a
mathematical reason: the statement is false without it, or the value is not
computable without it. What a system such as Sage contributes is the
mathematics behind its features, not its representation.

**Existing data and chosen data are different categories.** A category in
which data exists (a countable set, a free module) and the category in which
that data is chosen (an enumerated set, a module with a chosen basis) are
different categories with a stated functor between them, and each operation
is owned by exactly one of them. Going from existence to a choice is not
computable; a leaf receives chosen data from a public constructor. A matrix,
a presentation or a normal form describes a morphism or an object relative
to chosen generators. It is never the definition of either.

**Each equality is its own decision.** Equality of elements, of maps, of
submodules and of objects, and the existence of an isomorphism, are separate
statements with separate decision operations. An isomorphism is never
reported as an equality.

For a fixed checked context and fully selected question, mathematical
meaning, admission conditions and the independently specified
correct-answer relation are invariant under the choice, absence,
replacement, order or behavior of providers. Distinguish a unique
invariant from a relation admitting distinct legitimate selected results;
retain the actual selected result for subsequent questions. A wrong or
malformed native reply cannot alter the question or supply mathematical
authority. Correct an erroneous mathematical statement by independent
mathematical reasoning at its source and reconcile its affected interfaces
and acceptance.

### III. Composition preserves selected mathematical data

Represent each binding occurrence by explicit typed state that retains the
actual selected objects, maps, presentations, parameters, choices, comparison
cells and universal data. A selected structure is more than its carrier or
apex. Carry its defining maps and witnesses into the next operation. Use
explicit occurrence identity, rather than expression metadata (Expr.mdata)
or reconstruction from equal expressions, endpoints or printed names.
Distinguish a property from a selected point of its classifier fibre,
an abstract object or morphism from a selected presentation and frame,
and its coordinate expressions, computational representations, invariants
and comparison maps. A selected mathematical presentation has its own
declared dependent interface; private implementation data may not be
promoted to required public structure on an intrinsic object. State the
actual comparison maps and equations, including changes of presentation,
and justify any claimed invariance or naturality. For a choice-producing
operation return the actual selected data and required defining and
comparison maps for every admitted input irrespective of native storage.
A consumer uses those data at their exact types. Distinct valid choices
need not be equal or canonical. Do not infer chosen structure from
existence, equality of mathematical invariants from equality of carriers,
or equality of selected actions and maps from equal endpoints.

Resolve applicable interfaces by the declared structural functors and their
actual object and morphism actions. Compute the complete first-binding
candidate family for an operation available by transport or composite construction.
Establish agreement for the whole relevant family through the admitted
comparisons/equalities, or use an explicitly licensed designation of the
surviving binding. Reuse the checked generating relations and their
composition/whiskering to establish whole-family agreement; the requirement
is agreement, not enumeration of every syntactic path. Do not replace a
mathematical comparison by equal endpoints, an arbitrary natural isomorphism,
priority or import order. Report unresolved mathematical ambiguity before
dispatch. If a resource limit interrupts discovery, report incomplete
resolution rather than a successful judgment on a truncated family. Parameter projection,
string equality and path ordering supply neither a structural action nor
mathematical agreement.

### IV. The Lean kernel and the public typed contract

The following division makes existing mathematics and computational software
independently reusable.

| Owner | What it supplies |
| --- | --- |
| lean-categories | The mathematical authority described in II: accepted typed category interfaces and independently fixed computational obligations. |
| cas-dsl | One generic Lean kernel: checked reading, structural selection, exact realization selection, generic composition, formal proof discharge, retained context, public session and independent acceptance. |
| lean-cas-dsl-leaf-contracts | One published typed, language-neutral invocation/data contract; generated category-version signatures and reusable bindings, codecs, registration, dispatch, handles, failures and lifetime services. |
| lean-cas-dsl-leaves | Actual category implementations, primarily wiring to existing CAS/library code, with native engine objects, algorithms and private representations. |

**Specification ownership follows these boundaries.** This constitution
governs the programme-wide architecture, purpose, mathematical independence
and quality requirements. The kernel's feature specifications own the
complete user-facing language, workload, generic execution behavior and
independent consumer acceptance; its plan owns integration and the actual
cross-owner dependencies. They request, but do not define, the mathematics
or prescribe the provider's private realization. The formal owner's
constitution governs its local formalization, source-fidelity, proof and
publication standards. Its foundations, mathematical specifications and
checked declarations alone fix mathematical definitions, dependent
interfaces, laws, comparisons and derived constructions. The contract
owner's constitution governs its reusable typed boundary; its specifications
and public interface artifacts fix the actual protocol, encodings, bindings,
lifetimes and conformance, projecting accepted mathematical declarations
rather than inventing their meaning. The leaves adopt these common
principles; their local guidance governs native contribution and the
category specifications fix actual required computational domains, complete
result and map obligations, and provider conformance. Their category-local
research and plans choose native realizations and algorithms, not
mathematical semantics. Each owner's actual tasks implement and publish
its own approved work. Protected consumer acceptance remains independent
of formal and native implementers' outputs. A leaf author consumes its
public mathematical interface and binding, not the kernel source or
protected expected answers.

Local governing documents may add owner-local requirements consistent
with the common boundaries. They do not amend another owner's mathematics,
common architecture, or independent acceptance. A missing mathematical
interface is specified and established at the formal owner, a missing
protocol capability at the contract owner, and a missing primitive
realization at its native owner; the kernel composes and independently
qualifies their published results. Receiving specifications state the
actual obligation and its complete acceptance, not just a link or a
consumer demand. Resolve a cross-owner conflict at the owner of the
affected requirement and reconcile its consumers before accepting the
change.

**Implement a leaf by binding existing mathematical software.** Choose an
existing CAS or mathematical library that supplies the category's operations.
Reuse suitable existing implementations and adapters first. In the language
natural to that engine, import its native API and the published category
interface, bind the constructors, maps and operations to the existing
routines, and state the claims. Decode the declared inputs and
return the actual results and dependent data through the shared binding;
reuse native values and maps across calls. Combine existing engines and
routines where useful. Implement genuinely missing computations with
established algorithms and available primitives.

Make the shared contract sufficient for this work: a leaf author should be
able to expose an ordinary existing computation by supplying essentially
the corresponding engine call. Improve the shared bindings or kernel if
routine wiring becomes complicated. Select engines by mathematical coverage,
complete result interfaces and ease of reuse. A replacement set algebra,
arithmetic engine or symbolic library is contrary to the purpose when the
required computations already exist. A leaf and its adapter may use any
language. Use the engine's natural interface and the released binding or
public protocol; a language-specific SDK is one implementation of the
contract, not a requirement imposed on other providers.

**Implement the common kernel by consuming the declared interfaces.** The
entire mathematical kernel and checked runtime are Lean. Its common execution
path has the following responsibilities:

1. Interpret the question and retain its checked context using the actual
   typed declarations and selected data of II and III.
2. Select the exact computational operation, input form and eligible
   registered realization. At the selected form, zero eligible realizations
   gives missing implementation, one gives the call, and several require an
   admitted selection or produce realization ambiguity. Keep the chosen
   realization and its inputs throughout execution.
3. Interpret the accepted derived definitions through the same generic
   execution path; invoke only their required primitive computations through
   the single released leaf contract. The formal owner supplies the mathematics
   of the composition; the kernel supplies its evaluation, not another
   mathematical algorithm. A formally admitted fused realization may
   optimize that composition but is not required for its availability;
   do not introduce a second mathematics or require consumers to select
   the fused algorithm. Keep formal definitions, derived executable
   constructions, and primitive computational obligations distinct:
   a proof of existence or a noncomputable definition is not a concrete
   result or executable algorithm.
   The kernel may settle propositions by registered formal proof procedures;
   it implements no primitive leaf operation. Neither a kernel literal
   special case, protocol validation nor a mechanical bridge is a
   computational implementation. Use the declared mathematical equality or
   predicate, rather than serialized data, printed terms or raw host equality.
4. Admit the complete declared result, retain its actual selected fields and
   owned handles, and pass them to subsequent operations. Keep context and
   managed computational state consistent: publish the checked context and
   owned result/resource state atomically on success, restore the prior
   valid session state on failure or cancellation, and release owned
   resources according to the contract. Specify the applicable failure,
   cancellation and lifetime guarantees at the contract; do not assume
   arbitrary external effects can be undone. Inspection and implementation
   discovery read checked state and registrations; computational work starts
   only when demanded.

**Gaps are computed before anything runs.** The kernel computes the
**residual** of every obligation from three published sources: the formal
registry, the manifests of the loaded leaves and the contract vocabulary.
The residual is the set of regions and morphism classes that no claim and no
accepted extension covers, pulled back along the functors that reach the
obligation. A request in a residual is refused before dispatch, with the
obligation, the region and the reason. A computation therefore never stops
with a failure that could have been known from the published declarations.
What remains is a claimed call that does not return the correct value; it is
a defect of the leaf and is reported with the claim. One command prints, for every
obligation of the registry and every region of it, including the
obligations that no leaf mentions, whether it is unclaimed, in progress,
claimed and failing, claimed and not reached by a test, or claimed with no
counterexample in the stated number of tests.

**A claim is a declaration, not evidence.** The kernel accepts every
well-formed claim and contains no mechanism that pretends to verify one. The
evidence is the protected suite of principle V and the leaf author's own
tests. The author runs one command of the leaf repository, `just conformance`,
which checks every claim against the law scenarios of the contract and names
each claim that is not met; the author corrects the leaf or the claim before
the leaf is published. Formalization, kernel and leaves use one another only through
published contracts; no part reads, inspects or depends on the source of
another. An obligation reaches a leaf author complete: the functors
involved, the comparison map, the law, the value types and who discharges
it, in terms of the contract alone.

The public contract carries exact selected calls, complete typed arguments
and results, native-value handles and distinct outcomes. Mathematical
meaning, semantic ambiguity and formal proof discharge belong to Lean.
Leaf answers are computational data, not formal proof or mathematical
authority. Ordinary computations do not require proof certificates. A checked
mathematical interface is not verification of its computational
implementation. Do not impose runtime recomputation of defining laws,
universal properties or coherence on every constructor/call to certify
untrusted native answers. A declared decision/certificate computation is
not prohibited. Distinguish formal admission (including required classifier
evidence) from independent correctness tests of the computation. Preserve
invalid, semantic ambiguity, missing implementation, realization ambiguity,
unavailable, unknown, malformed and internal-error outcomes distinctly.
An independently judged wrong answer is a computational result, not a new
failure stratum. Preserve declared exactness and approximation relations. Report the actual selected call's failure rather
than retrying a different form or realization.

For example, for finite sets a leaf binds the declared extent, membership,
equality and cardinality to a CAS's existing set and cardinality operations.
The kernel selects the actual set and cardinality functor and composes the
result with other accepted operations. For a product or lift, it retains the
returned object and the actual defining maps, so later operations can use
that selected construction.

Keep the typed contract and generic shared machinery statically typed;
language-specific provider bindings use the natural languages of their
engines. Surface elaboration and notebook clients consume the same checked
Lean runtime. If transport requires a bridge, give it only mechanical I/O,
handle, lifecycle and transaction responsibilities. Reuse the released
contract and its SDKs rather than introducing a second semantic runtime
or private protocol.

### V. Prove the claim actually made

Establish three separate properties of the product:

1. Semantic safety: for every fixed accepted context and question, arbitrary
   provider behavior leaves meaning, mathematical admission and the
   independently fixed correct-answer relation intact.
2. Conditional correctness: assuming primitive realizations satisfy their
   declared obligations and inputs realize the checked context, actual
   generic evaluation and subsequent uses satisfy the corresponding
   mathematical realization relation and preserve the actual selected data.
   Specify and prove this on the required executable domain, with explicit
   evaluation, grounding and termination hypotheses. Mathematical equality
   of the upstream composite is not by itself correctness of the interpreter.
3. Delivery: the published compatible implementation tuple and real leaves
   execute the entire required public workload, including its continuations,
   negative cases and independent extensions.

Prove the first two at their stated generality. Test the actual checked
kernel path, selected requests, admission and retained data; a protocol peer
or absent registration is appropriate evidence for those mechanisms.
Assess computational results against independent mathematics, using real
registered leaves and the complete public acceptance corpus. Keep literal
mathematical expectations independent of the implementation under test.
Use real source ambiguities and actual full workloads for their respective
acceptance requirements. Each test establishes the property and path that it
actually exercises. Assess delivery by completed mathematical behavior.

**The suite is written first, in the DSL, and is never changed.** A test is
a mathematical statement in the surface language with its expected outcome.
It names no engine, no leaf and no implementation detail, and a
mathematician can judge it by reading it. Its expected value comes from a
computable definition or a proved theorem of the formal owner, or from a
cited independent source. An accepted test is sealed: its file is never
edited or deleted, and the suite grows only by new files. A statement found
to be false is withdrawn by a row that names the proof of its negation; the
file stays. The suite of an interface is written as soon as the interface is
formalized and before any leaf of it.

Tests are generated in combinations from the formalized interface: objects,
constructions, methods, positions and laws that relate methods to each
other, so that a constant answer or an empty function fails. The number of
combinations is large and new ones are added continually. Running the suite
executes the implementations. Some inputs are
drawn only at acceptance, so that stored answers fail. A test carries no
mark that depends on a leaf. Its outcome is read against the claims of the
loaded leaves: a failure inside a claim is a defect of the leaf and is
printed as a failing claim; a refusal in a residual is a known gap. A
passing family is reported as "no counterexample in N tests", never as a
proof.

**The role that is tested cannot change a test.** The suite is published as
tags. The core role and the leaf role cannot write the suite paths or move
its tags, and they see only the test rows that their task names. The
enforcement is mechanical: role workspaces, write credentials per role, a
diff check on every pushed commit, tag and branch rules, and an hourly watch
that the rules are still installed. It is audited in version 1 by an attempt
at each known way to change a test, and every attempt must fail or be
reported.

### VI. Develop mathematically composable category versions

Begin with literal mathematical DSL questions and independently justified
expectations, including required negative outcomes and later uses of returned
objects and maps. Preserve the complete intended mathematical scope and
the independently fixed source requirements through every implementation
and refinement.

Use the actual typed mathematical interface to determine the work needed
for a question. Distinguish three relationships:

- Structural functors, classifier projections and their induced actions
  determine mathematical interpretation and compositional transport.
- Typed input/output interfaces, parameters, hypotheses, selected maps,
  comparisons and dependent result fields determine which category versions
  are needed to execute the question.
- Declared computation derivations determine which actual leaf calls can
  realize its selected mathematical operation.

A structural route is not a build order. Develop each dependency-closed
family of required interfaces when its actual typed inputs can be supplied,
after qualification of the generic mechanism where the family depends on
it. A consumer needing a particular public construction does not thereby
require completion of every operation in its owner's larger interface.
Later consumers use the same generic core; primitive computations remain
at their native owners and mathematical definitions at lean-categories.

Each category has its own specification and research at the computational
owner. Work backwards from the actual questions, constructions, and
continuations required by the source workloads and ordinary native CAS
interfaces. For each operation and extension of its supported domain,
identify the concrete use or native construction that requires it, its
mathematical dependencies, and the first version that needs it. Specify
the actual objects, morphisms, predicates, and functor actions, parameters,
hypotheses, complete dependent results, and independent expected behavior.
Identify the accepted declarations or the precise mathematical interfaces
to establish upstream. The version plan is a consequence of this work,
not an independently invented list of desirable mathematics.

Build the basic categorical construction calculus as a product requirement
in its own right, not merely as a collection of methods demanded by one
application. Derive the mathematical API at its generating owner by closing
the actual source requirements and ordinary mathematical construction
requirements under their typed parameter, output, selected comparison
and map dependencies. The introduction domain is the earliest concrete
domain required by that closure. Each additional capability has a
source-grounded mathematical-use basis; its existence does not make it
a dependency of an unrelated question.

The governing feature specifications fix the exact mathematical coverage,
including original source workloads, independent acceptance and parity;
the plan and tasks fix dependency order and approved qualification
boundaries. Develop ordinary foundational interfaces before the specialized
consumers that need them. Do not turn specialized workloads into artificial
prerequisites of ordinary constructions or use a computational limitation
to change intended mathematics. Later computational domains follow
actual mathematical use and source-backed native capabilities.

Research precedes architectural, mathematical-API and backend decisions.
Read the actual source requirements, authoritative mathematics, existing
implementations and maintained project research before designing anything
new. For a decision, investigate every credible alternative against the
same required concrete domain, not just the preferred option. Compare
actual documented or source-inspected APIs, supported coefficient and
presentation domains, returned maps/choices, cross-engine conversions,
existing adapters and the amount of missing mathematics or wiring. An
engine name, category label, successful scalar example or dependency count
is not such a comparison. Reuse the existing mathematical software and
map-returning implementations, including the research programme's
maintained libraries. Do not exclude a suitable CAS to avoid a dependency,
impose a language, or preserve a previous selection.

Select the realization only after that comparison establishes the choice;
resolve material unanswered alternatives instead of retrospectively
justifying a default. A decision concerns the workload and supported
domain, not a universal CAS ranking. Apply I: a derived definition at
lean-categories is not an additional port. Native API availability is not
a mathematical definition or evidence of execution correctness. During specification, establish the mathematics
and the actual available APIs; implementation tests are not a substitute
for that work.

The interface of a category is specified completely before any part of it is
implemented. A published version states all its obligations at their full
generality; the audit states which regions the released leaves cover. A
restricted core qualification cannot claim a broader version. Later versions
extend the covered regions without narrowing any original delivery
requirement.

**Every computational input and result has its actual mathematical type.**
Categories, their objects, maps, higher cells and generalized points are
interpreted in the common universe of II. For a concrete structured object
X and its selected carrier functor U, an element is a point of U(X);
when the element functor is corepresented, use the actual corresponding
generalized element. A representation never changes that type.

Specify operation families, their mathematical parameter and arity
objects, and their coherent substitution laws at the actual owner.
A binary map is binary; the appropriate associative and, where required,
unital algebra structure in the stated monoidal model supplies finite
arity operations through its actual laws and coherence. Higher operations
use the declared operadic structure and coherent cells. Unordered
families require the applicable symmetric coherence; neither a binary
map alone, 0-truncation alone, nor the syntax of a product supplies these
structures.

Specify the intrinsic construction, every selected presentation needed by
its mathematical interface, and their actual comparison maps and defining
laws at the mathematical owner. Preserve the distinction between an
invariant and its chosen representative, the comparison of an intrinsic
object with a presentation, and a separate coordinate-level operation.
A more specialized invariant or finite observation must use an explicitly
declared comparison and its domain, not an implementation convention.
The released interface is derived from the accepted declarations.

An API operation is a mathematical computation or construction, not
necessarily a computational port. The shared contract provides invocation
and representation machinery for primitive obligations; each engine's
native values and routines implement those obligations. Extend earlier
supported domains without changing their mathematical semantics.
The research identifies the existing
engine APIs, representations and conversions that realize those interfaces.
Use the actual selected owner of a declaration; a parameter category or an
engine library is not a substitute owner.

Use the single typed, language-neutral public contract with the real
category implementations and checked Lean runtime. Publish and pin
compatible interfaces and protocol versions before dependent deliveries
rely on them; qualify candidates in the approved dependency order.
Extend through that same contract and use ordinary versioning for
necessary incompatible changes. Specify the literal mathematical language
and independent acceptance before implementing its interpretation. All
surface and direct interfaces use the same mathematical execution path.
The particular initial delivery and publication order belongs to the
governing implementation plan.

Develop breadth and depth together, choosing the next concrete mathematical
workload from the actual prerequisite interfaces. A category version may be
implemented concurrently with the other versions it needs; unrelated
categories do not wait for an exhaustive earlier version or a globally
completed layer. A formal-only construction uses its actual checked
declarations and requires no manufactured computational implementation.
At each roadmap milestone, execute every sealed test whose obligations the
released leaves claim, including the full continuations, with real
implementations, and print the residual of every obligation of the milestone.
The full independently specified product and parity requirements are
coverage obligations, not serial kernel work packages.
Keep the independent mathematical oracle at the kernel owner. Complete the
missing formal definitions, contract capabilities and engine calls at their
actual owners; reuse the same native mathematical implementations wherever
they already supply the computation.

## Engineering Principles

### VII. Simplicity and fast feedback serve mathematical correctness

**Feedback belongs to the worker; acceptance does not.** The author of a
change runs the focused, commit and push tiers of the repository on the
author's own workspace; these give feedback and prove nothing about the
suite. Acceptance is the run of the sealed suite from its published tag
against pinned revisions, by the integration role or CI, never by the author
of the change under test. The author of an implementation receives public
obligations, the rows its task names and diagnostics; the source,
expectations, runners and scoring of the acceptance run are not writable
from that workspace. The shared feedback authority implements this boundary
before its first use, without a manual or pre-hook exception. Preserve all
first-use and subsequent recording requirements. The implementation and
release prerequisites of the workflow infrastructure live at its owner.

Reuse existing CAS implementations, libraries, bindings and infrastructure.
Prefer small native engine adapters and common reusable interfaces. Keep
supporting machinery proportional to the mathematical capabilities it delivers.
Work in the current shared compatible Lean/Mathlib environment, with released
dependencies and actual source declarations.

Exercise the smallest relevant real public regression during development.
Use test-first defect repair, tiered tests and full required acceptance at
mathematical milestones. In agent-driven work the limiting cost is often
detecting wrong or incompatible work, invalidation across dependencies,
coordination and repeated repair, not writing or reading source code.
Optimize the rate of correct integrated mathematical capabilities, not
generated lines, language prestige or installed-tool counts. Address
abstraction, type-inference complexity and maintainability according to
their actual effects on correctness and convergence; do not substitute
cosmetic changes or assumed bottlenecks for measured costs and the required
mathematical behavior.
Use static types and checked declarations to reject invalid mathematical
compositions at their origin; test well-typed results against independent
mathematics. Keep genuinely independent compilation units and stable
public interfaces; no unrelated specializations or test aggregates in
the routine import closure.

Establish the actual fast, rich development-feedback capability before
the first dependent mathematical work. Record timing for every constituent
activity of the feedback loop from its first invocation, including
preparation, fixtures, elaboration, imports, locks, rebuilds, nested work
and runtime refresh, with durable comparable input, environment and
revision context. Use the existing shared compatible native tooling,
preserve semantic dependencies, and separate the development context from
independent batch verification and the live CAS runtime. Exercise the
loop on real edits and their actual affected consumer, with freshness and
failure controls; a stale artifact or compiler success alone is not the
required consumer result. Keep routine construction and inspection lazy.
Investigate a concrete bottleneck with the native diagnostics when it
obstructs ordinary development. Final optimization and
independent whole-product trials proceed alongside the required
functionality. The feedback-loop specification and its owning plans and
tasks state the precise tools, bounds, current implementations and release
prerequisites.

### VIII. Mathematical delivery versus supporting work

Use the native Spec Kit workflow and Frontier Simplify extension. At
planning, mathematical milestones and periodically during ongoing or
stalled implementation, assess actual mathematical results, the standing
ratio of supporting machinery to product LOC, its trajectory, and recent
support-only churn using the
[delivery review](../extensions/frontier-simplify/commands/speckit.frontier-simplify.audit.md).
Classify by what the work actually does, not its author's stated purpose;
necessary support remains support. Product-directed but broken code is
not delivered mathematics. Challenge the design when support rivals the
product, work stalls or the architecture repeatedly fails; delete or replace
the offending abstractions and machinery where warranted, preserving the
actual mathematical requirements and behavioral tests. Use ordinary Git
inspection and the existing upstream skills for this review. The size
limits, budgets, roles and suite protection of Development Workflow are
separate and are enforced mechanically.

The core comes before the leaves. Everything in version 1 serves one of three
subjects: functorial transport with the core and the contracts; the
requirements that reach the author of a leaf without knowledge of the
kernel; and the ambiguous routes that are shown to the author of a category
with the data or the choice that each needs. Version 1 contains the
mathematics that these demonstrations need and nothing that is merely
desirable. Broad functionality is the aim of the project and belongs to the
later versions. Frontier
agents build the kernel, the contract language, the suite and the
enforcement, and state what is expected of later work; they do not carry out
the later formalizations and leaves, which are specified so that less
capable agents can do them.

## Development Workflow

Use the upstream Spec Kit workflow to specify, plan, implement and converge
on working mathematical category versions. Use its native extension and
artifact mechanisms for Frontier Simplify, including remote or autonomous
agents; use the normal CLI/skill workflow, not a second workflow router.
Resolve substantive dependencies and defects in the owning artifacts.
A requirement moved out of a governing artifact remains binding until
its full valid obligation is present at its actual authoritative owner.
Preserve exact mathematical scope, domains, required maps, acceptance
and dependencies when correcting placement. An erroneous formulation
must be replaced by the correct mathematics of the intended requirement
at its owner, not merely deleted or copied elsewhere. Verify the previous
and resulting operative artifacts against each other; history and generic
principles alone cannot substitute for a concrete displaced requirement.

**State each normative fact once at its authoritative owner.** Every
normative fact, including a mathematical type, domain, hypothesis,
requirement, version membership, dependency edge, completion state or
acceptance relation, has one authoritative owner and artifact. Other
documents cite that stable identity at its pinned revision or maintain an
explicitly subordinate derived view that is checked against it; they do
not independently redefine the same fact. A consumer owns its own
dependencies and completion state, a category specification consumes its
formal owner's exact version selection, and protected acceptance is never
generated from the implementation under test. On a revision, update and
verify every affected projection and consumer so stale or mismatched
identities cannot pass as coherent planning. Use deterministic validation
where the fact is mechanically checkable, and retain mathematical review
for semantic consistency; do not invent a second registry or workflow.

**Maintain the purpose and quality of every governing artifact.** Apply the
upstream Spec Kit
[evolving specifications](https://github.com/github/spec-kit/blob/v1.4.4/docs/how-to/evolving-specs.md)
and [persistence guidance](https://github.com/github/spec-kit/blob/v1.4.4/docs/how-to/persisting-specs.md)
to the maintained feature artifacts. Preserve and refine them in place
with their stable identities and valid acceptance. Classify every material
edit by what it actually changes, irrespective of the task, workflow
stage, authoring tool, or size of the diff:

- The constitution states project-wide principles, constraints and quality
  requirements. A particular mathematical construction, algorithm,
  acceptance fixture, task identifier, implementation sequence or
  temporary engineering decision is not itself a principle. Any
  mathematical example here is illustrative, not a privileged
  construction. Use the native constitution amendment and validation
  procedure for actual governing changes.
- Feature and category specifications state intended mathematical behavior,
  exact domains, hypotheses, constructions and acceptance. Mathematical
  declarations remain at their independent formal owner. Use the existing
  specify/clarify procedure to refine requirements. Evaluate the actual
  built-in requirements-quality checklist against the revised text;
  invalidate previously checked items when their criteria no longer hold.
  Custom requirements checklists retain their independent reviewer
  ownership. A consistent but mathematically incorrect specification fails.
- Plans and research record the selected implementation and its rationale,
  alternatives, actual prerequisites and work order; data models and
  contracts specify the applicable interfaces, types and state; tasks fix
  actionable units and their acceptance. Use the corresponding native
  planning and task operations for the affected artifacts and the existing
  analyze procedure to reconcile affected governing dependencies.
- Apply the shared documentation and writing policies for the actual
  document type, intended reader and task. Link canonical authorities,
  preserve required information, and distinguish explanation from
  normative requirements. Contributor lessons and operational instructions
  belong to their appropriate maintained guidance.

These authoring and quality obligations apply on every substantive
refinement, not just initial feature creation. The applicable operation
runs within the authorized existing workflow, including a bounded
source-only correction; a document revision does not itself authorize
product implementation or a new feature. Reuse unchanged valid evidence
and reevaluate affected requirements and dependent artifacts. Perform
the actual required authoring validation, independent review and
cross-artifact analysis before accepting the changed governing contribution;
review its mathematical accuracy, artifact purpose and authority, not just
internal consistency. An earlier accepted version or a passing unrelated
implementation check cannot certify a substantive new revision. Preserve
the established trivial-task route for genuine non-substantive editorial
corrections; diff size alone does not make an amendment of mathematical
meaning, acceptance or governance trivial. Do not let a new claim in a
changed governing document authorize its own deviation from pre-change
authority. Do not add a second workflow, review system or requirements
registry.

Planning produces an implementable mathematical specification and concrete
architecture/stack, not an implementation attempt.
Write the literal mathematical acceptance independently, derive the
interfaces and prerequisites, complete comparative research, then specify
the selected implementation and work order. Keep the category's spec and
research together at the leaf owner; keep shared contract/stack decisions
at their respective owners. Preserve the alternatives, source evidence,
reason for selection and superseding decisions in the relevant research
document, not merely in chat or Git messages. Reconcile the affected
specifications, plans, tasks, owner issues and agent entry points before
handing off. Implementation uses these artifacts and the independent
acceptance rather than inventing the missing specification.

**Roadmap.** Work is ordered as numbered versions, each version as
milestones, each milestone as tasks. The feature's roadmap states the
purpose of every version, the claim that every version-1 milestone proves
and the reason for the chosen order. Every specified item belongs to a named
milestone. Reorganizing the roadmap changes only the place of an item and
who works on it; no plan, functionality or earlier work is discarded.

**Complete planning.** Every category has its complete interface specified
before any of it is implemented: every constructor, method, functor,
universal construction, comparison and decision found in the surveyed
systems and in Mathlib, each assigned to a milestone by a fixed rule. A task
never plans, investigates, specifies or decides. Nothing is recorded as
blocked: whatever a task needs is itself a task with an owner, and a need
found during work becomes a task in the owning repository. A cross-repository
prerequisite is a named milestone of the other repository whose tasks are
already written. Core before leaves, limited scope, separate roles and
permanent tests are fields of the plan and not only principles: every
milestone names its claim and deliverable, and every task record names its
role, paths, budget, prerequisites, test statements and acceptance
command, so that work starts from the record alone. Decisions are taken from
the specifications, issues and history of this repository, its companions
and its predecessors lean-cas-dsl, sage-categories and research; none is
returned to the owner.

**Sizes.** A task is one commit by one role in one repository, at most 4
hours of continuous work. A milestone is less than 48 hours summed over its
tasks and ends in something a person can run and inspect, which is evidence
for one stated claim about the design. The scope of a task does not grow while
it is done. A task is checked by the commit tier, which compiles
incrementally and runs the linter;
the push tier runs when the last task of a repository milestone is
committed, and a push happens then and at no other time. A tier that prints
"No result" has produced no evidence.

**Budgets.** Every task and every milestone has one number, its budget. The
workflow records the time used. When the time used passes the budget of a
task, the workflow hands the task back as too large and it is split into new
tasks. When a milestone passes the sum of its tasks, the rest of the
milestone is replanned. Budgets never grow. A milestone that ends within
budget without its deliverable is recorded as stalled, not as done. Version
1 has a total budget; work added to it moves other work to a later version.

**Roles.** There are six roles: formalization, contract, test, leaf, core
and integration. Each works in its own workspace, which contains only what
the role may read and holds only the write credential of its own paths. The
role of a commit is the role in the record of the task that it completes. The formalization role never sees
the kernel. The leaf role sees the published contract interface and the audit
of its own manifest, and never the kernel. The core role never sees leaf
sources or the suite beyond the rows its task names. Roles meet only through
published artefacts: registry rows, the contract interface, suite tags,
manifests and reports. When a role cannot do its task from what it receives,
the contract is defective: the role files a contract-defect report at the
owner, and the report becomes a task. Reading another role's source is never
the remedy. A review that a task requires is done by a reviewer separate from
the author; where none is available, the acting agent uses its own review
subagents, each given only the role's view.

**Shared recipes.** The commit, push and CI tiers, with incremental
compilation and linting for Lean, come from the shared quality-control
repository. The justfile of this repository delegates to
them and adds only what is specific to it. A wrong shared recipe is corrected
there.

## Governance

The constitution governs every feature and replacement implementation.
Specifications fix user-visible mathematical behavior and acceptance; plans
select compatible representations, libraries, versions, transport, budgets and
work order within these invariants. Owner directions prevail. An agent's
proposal, historical workaround, engineering budget or observed implementation
limit is not an owner decision or a permanent restriction. Do not introduce
new gates, priorities, prohibitions or mandatory technologies without a
demonstrated need in the actual objective. Amend durable principles through
an explicit owner decision and an ordinary versioned source change, using
semantic versioning and reconciling affected requirements. When the owner
corrects an assumption, change the operative source documents and affected
decisions; do not leave the correction in conversation.

Owner direction is written into the constitution, the specifications or the
agent instructions of the owning repository in operative form before work
that depends on it starts. The register
[owner-requirements.md](../../docs/owner-requirements.md) records the
requirements, and the
[traceability table](../../docs/owner-requirements-traceability.tsv) names the
clause that states each one. A clause that no owner requirement, no rule of
this constitution and no mathematical reason supports is corrected when
found; who wrote it need not be established first.

**Version**: 4.0.0 | **Ratified**: 2026-11-28 | **Last Amended**: 2026-12-24
