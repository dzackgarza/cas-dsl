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
A new object gains the operations that apply through its structural maps; a
new general operation becomes usable by all objects to which it applies.
Extend either side through the same generic mechanisms, without editing
existing mathematics, leaves or kernel to accommodate each new category.

A **leaf is an implementation of a category**, possibly a parameterized
category family. A port is a declared part of that interface. The same
engine and its native operations may serve several category implementations.
The mathematical category is independent of its implementation. A version
of a leaf specifies the supported objects and presentations, morphisms,
and domains of its computational ports, with their actual input and output
interfaces. The declared generality of an operation remains unchanged when
its current computational domain is smaller.

**Grow a usable graph of category implementations.** Develop modest but
complete interfaces on concrete domains across the mathematical graph
before investing in more general algorithms for individual categories.
Choose those domains so their objects, operations and returned maps compose
into real mathematics. Start with finite sets and maps, then their selected
algebraic structures, scalar domains and modules. Extend these interfaces
to the required exact algebraic, symbolic and formed mathematics. The
original spike is the minimum recovery target; its valid mathematics and
required language behavior, not its old representation, guide the choice of
interfaces. Subsequent versions extend the computational domains to the full
specified mathematical workloads and wider CAS coverage.

### II. Mathematical meaning has one independent authority

The mathematical universe is the one fixed in the research programme's
[mathematical foundations](https://github.com/dzackgarza/research/blob/main/references/mathematical-theory-foundations.md)
and formal owner's [FOUNDATIONS.md](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md):
the universe-stratified (∞,2)-category of ∞-categories, including functor
categories, mapping objects, natural transformations and their higher cells.
This is the original semantic interface, within the more general external
higher universe and decoding/classification framework of the research
foundations (Higher Categories and Universes).
An object X of C is a point h_X:*→C; a morphism f:X→Y is a point of the
actual mapping object Map_C(X,Y). Iteration gives the higher cells.
Use the same point, classifier, pullback, diagram-extension, and
operadic constructions throughout the mathematics. Membership in a
classifier is a selected lift in its homotopy fibre. A property truncates
the fibre; chosen structures retain the actual point and its coherences.

Sets are 0-truncated spaces; ordinary categories are locally
0-truncated ∞-categories. The initial Lean implementation uses their
ordinary categorical realizations. This is an execution model, not a
restriction on the intended mathematical universe. The formal owner
supplies the model-independent interface, universe/existence hypotheses
and adequacy of each selected realization for its promised operations,
comparisons and continuations. Homological constructions are understood
in their appropriate stable/derived ∞-categories, with homotopy-coherent
limits, colimits and scalar change. Ordinary objects, chain complexes,
presentations and resolutions are actual models or explicit classical
specializations, with their comparison theorems. A classical image or
quotient is not automatically the corresponding derived object.

lean-categories supplies the definitions, domains, parameters, hypotheses,
laws, notation, constructions, structural functors, comparison cells, proof
procedures and abstract computational obligations. Establish the mathematical
interface independently of any engine. Use actual checked Lean declarations
and their typed relationships as the kernel's semantic input. Grammar
recognizes syntax; the accepted declarations give it mathematical meaning.
Generated indexes and serialized exports publish information about the
declarations; the checked declarations remain authoritative.

A fully selected question has the same meaning, admissibility and expected
result under every choice, absence, replacement, ordering or behavior of
computational providers. Correct an erroneous mathematical statement by
independent mathematical reasoning at its source.

### III. Composition preserves selected mathematical data

Represent each binding occurrence by explicit typed state that retains the
actual selected objects, maps, presentations, parameters, choices, comparison
cells and universal data. A selected structure is more than its carrier or
apex. Carry its defining maps and witnesses into the next operation. Use
explicit occurrence identity, rather than expression metadata (Expr.mdata)
or reconstruction from equal expressions, endpoints or printed names.

Resolve applicable interfaces by the declared structural functors and their
actual object and morphism actions. Compute the complete first-binding
candidate family for an inherited operation or composite construction.
Establish agreement for the whole relevant family through the admitted
comparisons/equalities, or use an explicitly licensed designation of the
surviving binding. Report unresolved mathematical ambiguity before dispatch.
If a resource limit interrupts discovery, report incomplete resolution rather
than a successful judgment on a truncated family. Parameter projection,
string equality and path ordering supply neither structural inheritance nor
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

**Implement a leaf by binding existing mathematical software.** Choose an
existing CAS or mathematical library that supplies the category's operations.
Reuse suitable existing implementations and adapters first. In the language
natural to that engine, import its native API and the published category
interface, bind the constructors, maps and operations to the existing
routines, and register the category version. Decode the declared inputs and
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
3. Invoke the selected leaf through the single released contract. **All
   mathematical calculations belong to leaves.** The kernel composes
   declared calls and may settle propositions by registered formal proof
   procedures; it computes no declared leaf operation. Neither a kernel
   literal special case, protocol validation nor a mechanical bridge is a
   computational implementation. Use the declared mathematical equality or
   predicate, rather than serialized data, printed terms or raw host equality.
4. Admit the complete declared result, retain its actual selected fields and
   owned handles, and pass them to subsequent operations. Keep context and
   computational state consistent: publish both on success, roll back both on
   failure or cancellation, and release owned resources according to the
   contract. Inspection and implementation discovery read checked state and
   registrations; computational work starts only when demanded.

The public contract carries exact selected calls, complete typed arguments
and results, native-value handles and distinct outcomes. Mathematical
meaning, semantic ambiguity and formal proof discharge belong to Lean.
Leaf answers are computational data, not formal proof or mathematical
authority. Ordinary computations do not require proof certificates. Preserve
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

1. Semantic safety: for every accepted context and question, provider
   behavior leaves meaning, applicability and independently fixed
   expectations intact.
2. Conditional correctness: assuming the primitive computations satisfy
   their declared obligations, generic composition and later uses preserve
   those obligations and the actual selected data.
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

### VI. Develop mathematically composable category versions

Begin with literal mathematical DSL questions and independently justified
expectations, including required negative outcomes and later uses of returned
objects and maps. Preserve the complete intended mathematical scope; recover
the actual valid computations and language features of the original spike
as well as the independently fixed successor workloads.

Use the actual typed mathematical interface to determine the work needed
for a question. Distinguish three relationships:

- Structural functors, classifier projections and their induced actions
  determine mathematical interpretation and inheritance.
- Typed input/output interfaces, parameters, hypotheses, selected maps,
  comparisons and dependent result fields determine which category versions
  are needed to execute the question.
- Declared computation derivations determine which actual leaf calls can
  realize its selected mathematical operation.

A structural route is not a build order. For example, Sets and
Subobjects(Sets) have structural actions in both directions; develop the
required finite interfaces together. An annihilator of a module uses the
selected scalar ring and an ideal-valued output; it does not inherit ideal
operations from the module's carrier. Recovering elementary ring arithmetic
does not require a complete symbolic Sets implementation. Develop each
closed family of required interfaces as soon as its actual inputs can be
supplied. Grow the common kernel with these real consumers.

Each category has its own specification and research at the computational
owner. Enumerate its mathematical API with the first required
category-version tag for each operation and each extension of its supported
domain. Specify the actual objects, morphisms, predicates, and functor
actions, their mathematical parameters and hypotheses, and their complete
dependent result signatures. Identify the accepted declarations or the
precise mathematical interfaces to establish upstream.

Build the basic categorical construction calculus as a product
requirement in its own right. The first broad ordinary domains provide
actual mapping objects, structural functor actions and classifier lifts,
finite diagram limits and colimits with mediators, subobjects and
quotients, free and chosen presentations, tensor/dual and scalar change,
actions, and elementary graded, filtered and complex objects.
Work backwards from the actual mathematical computations in the fixed
acceptance and spike sources and from concrete basic CAS construction
interfaces, including their subsequent categorical uses. Derive the
mathematical API at its generating owner by closing those requirements
under actual parameter, output, selected comparison and map dependencies.
An introduction version is the earliest concrete domain needed by that
closure. An additional common-CAS construction must have its own native
source and mathematical-use basis; its existence does not make it a
dependency of an unrelated spike question. The first versions admit
concrete ordinary domains; they do not require general algorithms on
arbitrary higher or infinite objects.

Use the original literal acceptance, recovered spike and fixed B0 as
independent requirements and to extend the basic domains. Later
research consumers and full parity retain their entire obligations,
but their specialized algorithms and full source accounting follow
the foundational interfaces they consume. Do not make a deep
research example the prerequisite for an ordinary construction or
let its current absence remove elementary category machinery.
Determine later computational domains from their actual mathematical
use and the source-backed native capabilities.

For each selected version, the local research identifies concrete
documented or source-inspected native computations, supported coefficient
and presentation domains, the actual returned map/choice data, and why
these routines are selected over the relevant available alternatives.
Reuse the existing mathematical software and map-returning implementations,
including the research programme's maintained computational libraries.
A formal construction or an operation realized by an existing composite
does not introduce a redundant native port. Native API availability is
not a mathematical definition or evidence of execution correctness.

A thin first version is the complete admitted ordinary construction interface on its concrete domain; later versions deepen it without narrowing the original delivery requirements.

**Every computational input and result has its actual mathematical type.**
Categories, their objects, maps, higher cells and generalized points are
interpreted in the common universe of II. For a concrete structured object
X and its selected carrier functor U, an element is a point of U(X);
when the element functor is corepresented, use the actual corresponding
generalized element. A representation never changes that type.

Specify operation families, their mathematical parameter and arity
objects, and their coherent substitution laws at the actual owner.
A binary map is binary; an associative or unital algebra structure
supplies its corresponding coherent finite-arity operations. In a
0-truncated realization associativity and unit equations suffice for
these operations. In a higher domain the selected operadic structure
supplies the coherent cells. A commutative operation on finite unordered
families uses its actual symmetric coherence; the syntax of a product
alone supplies none of these properties.

Identify intrinsic constructions and their chosen presentations.
For example, a finite generating family for a module or ideal determines
its free cover and inclusion by the image factorization; selecting
generators or a normalized principal generator is a lift in that
presentation family. The ideal, its generating family and a chosen
generator are not interchangeable. Integer gcd is the normalized
generator of the ideal generated by the given finite family. Rank is
the cardinal-valued invariant of the actual selected module, including
the image of the linear map represented by a matrix. Finite rank can
be expressed as a natural point by the explicit comparison with finite
cardinals; this does not change the invariant's target. Establish the
actual mathematical maps, hypotheses and comparisons at lean-categories,
and derive the released interfaces from those declarations.

An API operation is a mathematical computation or construction. The
shared contract provides invocation and representation machinery; each
engine's native values and routines implement the stated mathematical
operations. Extend earlier supported domains without changing their
mathematical semantics.
The research identifies the existing
engine APIs, representations and conversions that realize those interfaces.
Use the actual selected owner of a declaration; a parameter category or an
engine library is not a substitute owner.

Establish the typed, language-neutral public contract with the first real
category implementations and the checked Lean runtime. Publish and pin its
compatible interface and protocol version before dependent implementations
rely on it. Extend the category interfaces through that same contract;
correct necessary incompatible changes with ordinary versioning. The
initial checked runtime may be called directly. Specify the literal DSL first
and build surface elaboration over that working runtime, so every prescribed
source question executes through the same mathematical path.

Develop breadth and depth together, choosing the next concrete mathematical
workload from the actual prerequisite interfaces. A category version may be
implemented concurrently with the other versions it needs; unrelated
categories do not wait for an exhaustive earlier version or a globally
completed layer. A formal-only construction uses its actual checked
declarations and requires no manufactured computational implementation.
At each mathematical version, execute the entire specified domain of
acceptance, including the full continuations, with real implementations.
The original spike recovery, full baseline, full B0 and later parity
requirements are coverage obligations, not serial kernel work packages.
Keep the independent mathematical oracle at the kernel owner. Complete the
missing formal definitions, contract capabilities and engine calls at their
actual owners; reuse the same native mathematical implementations wherever
they already supply the computation.

## Engineering Principles

### VII. Simplicity and fast feedback serve mathematical correctness

Reuse existing CAS implementations, libraries, bindings and infrastructure.
Prefer small native engine adapters and common reusable interfaces. Keep
supporting machinery proportional to the mathematical capabilities it delivers.
Work in the current shared compatible Lean/Mathlib environment, with released
dependencies and actual source declarations.

Exercise the smallest relevant real public regression during development.
Use test-first defect repair, tiered tests and full required acceptance at
mathematical milestones. Measure actual feedback and computation costs,
including setup, inputs, environment, revision and nested work. Retain compact
durable measurements and useful logs. Improve the actual dominant cost;
keep routine construction and inspection lazy. Final optimization and
independent whole-product trials proceed alongside other required functionality.

### VIII. Mathematical delivery versus supporting work

Use the native Spec Kit workflow and Frontier Simplify extension. At planning,
at each mathematical milestone and at least once per active day during
prolonged implementation, assess actual mathematical results, product versus
support LOC and recent supporting churn using the
[delivery review](../extensions/frontier-simplify/commands/speckit.frontier-simplify.audit.md).
Review sooner when the architecture repeatedly fails or supporting machinery
obstructs delivery. Simplify or replace the problematic implementation while
preserving the mathematical requirements and genuine behavioral tests.
The reviews inform the implementation decisions in the ordinary workflow.

## Development Workflow

Use Spec Kit to specify, plan, implement and converge on working mathematical
category versions. Apply the configured Frontier Simplify hooks at their
named stages, reusing existing reviews that cover the work. Resolve substantive
dependencies and defects in the owning artifacts through ordinary source
changes.

## Governance

The constitution governs every feature and replacement implementation.
Specifications fix user-visible mathematical behavior and acceptance; plans
select compatible representations, libraries, versions, transport, budgets and
work order within these invariants. Owner directions prevail. Amend durable
principles through an explicit owner decision and an ordinary versioned source
change, using semantic versioning and reconciling affected requirements.

**Version**: 3.10.0 | **Ratified**: 2026-11-28 | **Last Amended**: 2026-11-29
