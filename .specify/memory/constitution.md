# cas-dsl Constitution

## Core Principles

### I. Purpose and unit of mathematical growth

The product is a categorical computer-algebra language for actual mathematical
research. Researchers construct objects and maps, state propositions, compute
answers and compose the results in subsequent mathematics. Mathematical growth
and computational growth are independent: a new formal construction acquires
its interfaces through its declared categorical relationships, and a new
general operation reaches every object to which it applies. Neither requires
maintaining a second mathematical hierarchy. Installing, replacing or removing
an engine cannot change the mathematical questions that may be asked.

**The unit of implementation and extension is a category. A leaf implements a
category, including a parameterized category family.** A computational port is
one operation of that interface, not a leaf. An engine or process can realize
several categories; it is not itself a category. Implement a category in
successive versions with explicitly stated mathematical domains and interfaces.
Do not claim an entire category when only a bounded version is implemented.

**There is one generic Lean kernel.** It is not organized into mathematical
subject modules or successive category-specific interpreters. It consumes
independently declared mathematical interfaces and actual computational leaves.
Sets, rings, modules and every other category are consumers of this one kernel.
Adding a category version through the established mechanisms requires no
category-specific accommodating change to the kernel. The kernel owns the
public session and independent mathematical acceptance; it owns neither
mathematical definitions nor computational leaf implementations.

### II. Mathematical meaning has one independent authority
The independent mathematical development fixes the definitions, domains, laws, notation,
constructions, comparison cells, proof procedures and abstract computational obligations
before an implementation is assessed. The implementation and its providers cannot
choose their own meaning, admissibility, correctness relation or acceptance expectations.
An independent mathematical correction may change an erroneous requirement; a failed
implementation cannot. Computational availability, selection, failure and wrong replies
do not change the meaning of the same fully selected question.

### III. Composition preserves selected mathematical data
Retain the actual objects, maps, presentations, parameters, choices, evidence and
universal data on which each dependent use relies. Equal carriers or definitionally equal
expressions do not identify different selections or occurrences. The public interfaces of
accepted categories and their structural functors determine applicable constructions,
methods and their compositions. Resolve competing mathematical readings only by the
accepted comparison/equality rules or an explicitly permitted selection; otherwise refuse
the ambiguity before execution. Parameter projection alone does not license inheritance.
An accepted new object or operation must participate in the existing generic mechanisms
without accommodating changes to old definitions or implementations.

### IV. The Lean kernel and the public typed contract

The repository boundaries follow their mathematical responsibilities:

- **lean-categories** owns all mathematics, including each category's objects,
  maps, laws, dependent signatures, notation meanings, constructions, structural
  functors, comparisons and computational obligations.
- **cas-dsl** is the entire mathematical kernel, in Lean. It interprets source
  against actual typed declarations, retains checked context and selections,
  resolves structural inheritance and exact realizations, composes declared
  operations, admits returned data and discharges propositions by authorized
  formal procedures. It never computes a leaf's mathematical value.
- **lean-cas-dsl-leaf-contracts** owns the one published typed category
  implementation interface and invocation/data protocol. The interface is
  derived from the accepted mathematics. It defines no mathematics and imposes
  no provider language. Every call uses the exact selected operation, input
  form, dependent arguments and realization. Every reply is untrusted data
  admitted under that contract.
- **lean-cas-dsl-leaves** supplies independent category implementations against
  the released contract. A leaf owns its algorithms, private representations,
  dependencies and internal control logic. It cannot change the mathematical
  obligation or the conditions of acceptance.

The entire mathematical kernel is Lean, including the typed runtime interface.
Surface elaboration is a client of that runtime, not another interpreter or
a prerequisite for invoking checked mathematical operations. Transport, I/O,
handle ownership and session mechanics may use a thin statically typed bridge
where needed, but it cannot interpret mathematics, choose a route or implement
an operation. A second VM or semantic runtime is not required.

New project implementation code is statically typed; the current architecture
uses Lean and Rust. Do not introduce Python or dynamically typed adapter glue
into the kernel, contract or newly authored leaf implementations. Existing
external conforming engines may use any language, including Python; their
libraries and implementation choices cannot impose dependencies on the kernel.
Use mature computational implementations through the published boundary.

For example, in `2 * 3 = 6 in ℤ`, the kernel selects the actual numeral maps,
inherited operations and equality from the mathematical authority. Leaves
compute the selected obligations. A registered formal procedure can settle a
proposition without computing a leaf value. Unfolding a definition into
registered operations is composition, not permission for the kernel to compute
their values. Removing a leaf preserves the mathematical question and yields
the declared missing-implementation outcome; replacement by a conforming leaf
does not require changing the kernel.

Do not require proof certificates for ordinary computed answers. Invalid,
ambiguous, unimplemented, unavailable, unknown, malformed and wrong outcomes
remain distinct. Exactness, approximation relations and selected choices remain
intact.

### V. Prove the claim actually made
Three obligations must not be conflated:
1. Semantic safety: for a fixed accepted mathematical context and question, every
   permitted provider behavior leaves meaning, applicability and expected results intact.
2. Conditional correctness: assuming the primitive computations satisfy their
   independently fixed obligations, the generic composition and subsequent uses
   preserve those obligations and actual selected data.
3. Delivery: the actual published implementation and providers perform the entire
   required public workload, including its continuations, protected negative cases
   and independent extensions.

Kernel evidence observes the actual typed reading, prepared operation and operands,
route and realization selection, dispatch, reply admission, retained data and later
uses. A protocol peer or absent registration can exercise these without computing
a mathematical answer. Numerical correctness is independently assessed using actual
leaves; it is not a prerequisite for testing a generic kernel mechanism. The full
end-to-end workloads must still succeed with real leaves.

Neither a generic argument nor a passing specimen discharges another obligation.
Assess against independent mathematics and the unchanged acceptance requirements,
including the original full-input workloads. Establish general claims at their
generality; use actual source-to-result executions to establish delivered behavior.
Acceptance expectations must not be authored to fit the candidate.

### VI. Development is driven by actual category versions

Fix the public mathematical language and its independent acceptance statements
before implementing against them. Acceptance uses literal DSL mathematics with
independently justified expected relations, not backend-specific examples or
implementation-generated answers. Negative controls specify the required
outcomes. The acceptance remains fixed while implementations change.

Establish and publish the typed kernel–leaf contract at the beginning of
development, exercising its actual boundary with the first real category
implementation. Freeze the compatible interface and protocol version before
dependent implementations rely on it. Later categories extend the interface
through the same mechanisms; a necessary incompatible contract correction is
a deliberate versioned change at the contract owner, not a private dialect or
a fallback. Freezing is ordinary API versioning, not a seal or approval service.

The milestones are versions of individual categories, not subjects, engines or
serial kernel mechanisms. Each version specifies:

1. Its exact supported mathematical objects, morphisms, constructors, operations
   and structural actions, including dependent data and hypotheses.
2. The actual formal declarations and category-interface dependencies required
   at lean-categories before implementing the corresponding leaf.
3. The computational implementation of that interface, using existing engines
   and ordinary established algorithms rather than inventing a CAS.
4. Independently true literal DSL statements that exercise the required
   interface, together with the required negative and continuation cases.

Develop the common kernel and real category versions concurrently. Establish
a direct checked runtime path with the first real leaf before spending work on
surface elaboration. The runtime may initially be unpretty; the literal DSL
and its mathematical meaning are already specified. The completed category
version must execute its actual source acceptance through the common kernel.
A protocol peer can establish a boundary behavior, not mathematical delivery.
Independent category versions proceed as their actual mathematical dependencies
permit. No requirement for a complete kernel precedes real leaf development;
no category-specific interpreter is a substitute for the common kernel.

Missing declarations, ports or engine capabilities are actual work at their
owning repository; complete them there and return to the consumer. Independent
authorship concerns the sources of definitions, obligations and acceptance, not
which contributor may do authorized work. Do not impose credential isolation,
seals or irreversible approvals to enforce a rule of conduct. If supporting
machinery obstructs its intended mathematical work, repair or remove it.

## Forbidden constructions

These are explicit prohibitions, not merely examples of undesirable style:

- **Local mathematical authority:** category, constructor, literal, method or operation
  name tables, hard-coded mathematical IDs and cases, and closed local classifications
  (such as a `TermKind` enum) that substitute for the upstream typed declarations.
  Grammar and notation may parse syntax; they may not independently assign mathematics.
- **Textual semantic recovery:** parsing printed Lean expressions, metadata, edge lists
  or exported JSON to recover types, declarations, applicability or comparisons in place
  of the actual checked Lean data. Derived indexes and serialization of already selected
  data are permitted; they are not independent semantic authorities.
- **Loss and reconstruction of selections:** discarding a selected route, map, cone,
  leg, presentation, parameter or witness; reconstructing it from an apex, carrier,
  category name, printed expression, endpoint match or definitionally equal object;
  using `Expr.mdata` as an occurrence-identity or selected-structure side channel.
- **False route resolution:** arbitrary search-depth or candidate-count cutoffs that
  silently omit admissible readings; agreement by string or edge-list equality;
  resolving unagreed routes by enumeration order; claiming whole-family agreement after checking
  only a subset. A resource limit may report incomplete resolution, never a successful
  mathematical judgment based on the truncated search.
- **Backend-dependent mathematics:** substituting a category or carrier ID for the
  selected input form; emitting ordered fallback input forms; choosing by first installed
  registration, priority, cost, Python type or data shape; retrying a different route
  or registration after failure. Resolve the mathematical question independently,
  and retain the exact selected realization. Zero eligible realizations is a missing
  implementation; multiple eligible realizations without an admitted selection is
  realization ambiguity.
- **Interpreter mathematics:** computing a declared leaf operation in the interpreter
  (including literal special cases), inventing local numeral or transport semantics,
  or deciding mathematical equality by raw/canonical JSON, printed strings, or Python
  object equality instead of the declared formal or computational predicate.
- **Inert queries with computational effects:** executing a leaf to answer
  `implemented` or an inspection/discovery query; treating failed computation as
  mathematical falsity or a missing registration. Preserve unknown and each failure
  stratum rather than converting them into a successful result.
- **Lossy or independently advancing session state:** exporting only category names,
  descriptors and IDs in place of complete checked context; committing the worker's
  context separately from its runtime values, or publishing results from a failed cell.
- **Duplicate execution contracts:** locally copying or forking the leaf SDK,
  inventing parallel ANF schemas or negotiation protocols, accepting incomplete
  replies, or maintaining a legacy protocol fallback instead of the released contract.
- **Obsolete dependencies:** using an archived implementation's package directory,
  a divergent Lean/Mathlib closure, or a stale export as a substitute for the current
  authoritative environment.
- **Synthetic acceptance:** adding production test-only endpoints, fabricating a
  catalogue diamond to claim source-level ambiguity refusal, hard-coding computed
  answers to satisfy tests, or treating internal checks, mocks, shortened inputs and passing examples
  as evidence of the required independent mathematical behavior. Synthetic fixtures
  may test the mechanism they actually exercise, not stand in for the public path.
- **Self-serving process:** credential isolation and seals, timing-record integrity
  machinery, review ledgers, and artificial workflow or feedback restrictions that
  displace or block the mathematical work they were intended to support.

A construction violating these prohibitions is not a foundation to extend. Remove it
and implement the required behavior at its proper mathematical or computational owner.

## Engineering Principles

### VII. Simplicity and fast feedback serve mathematical correctness
Use the simplest design that satisfies the full requirements. Reuse established
mathematical algorithms and infrastructure rather than inventing machinery.
Keep the ordinary edit-to-result loop fast: exercise the smallest relevant public
regression with its real dependency closure, keep setup explicit, and reserve
necessary long runs for completed capabilities and milestones. A slow or incorrect
feedback loop is a defect to simplify and repair, not a reason to forbid running it. Final workload optimization and independent
whole-product trials do not block unrelated missing functionality.

Use tiered public-behavior tests and test-first defect repair. Protocol peers check
protocol and error behavior, not positive mathematical delivery. Retain useful
application/test logs and compact durable measurements of test and computation costs
(including setup, fixtures and nested work, with input, environment and revision).
Measure before optimizing and address the actual dominant cost. Do not turn the
measurement system, its metadata or its archival integrity into a project of its own.
Construction and inspection must not force expensive computation without a demand.

### VIII. Mathematical delivery versus supporting work

Classify planned work and repository LOC by their actual purpose: mathematical
implementation, definitions and behavioral tests are product; governance, build
infrastructure, instrumentation and their tests are support. Necessary support
remains support. Plan milestones around working mathematical capabilities.

Apply Frontier Simplify when planning. At each mathematical milestone, and during
prolonged implementation at least once per active day without a milestone review,
use its audit to compare product and support LOC, recent support-only churn and
actual mathematical results. Review sooner if a design repeatedly fails or a
process obstructs the work. The [delivery review](../extensions/frontier-simplify/commands/speckit.frontier-simplify.audit.md)
gives the measurement method. When machinery rivals the product or growth fails
to deliver mathematics, challenge the design, delete unnecessary work and replace
failed abstractions. Restart an implementation when that is simpler than patching.
Keep the mathematical requirements and genuine behavioral tests.

## Development Workflow

Use Spec Kit to specify, plan, implement and converge on real mathematical
capabilities. Use the native Frontier Simplify extension hooks.
Apply them at their named stages, using an existing review if it already covers
the work. Reviews guide the next implementation decision; they are not new tasks,
acceptance gates or required reports.

## Governance

The constitution fixes the purpose, repository ownership, category-as-leaf
identity, the single Lean kernel, typed public boundary, implementation typing
policy, mathematical acceptance and category-version development principles.
These govern every feature, including a replacement implementation or a
regenerated plan. Feature specifications fix user-visible mathematics and
acceptance; plans select compatible libraries, representations, transport,
versions, budgets and concrete work order within those invariants. A plan does
not authorize changing an invariant. Owner directions prevail.
Constitutional amendments require an explicit owner decision and an ordinary
versioned source change; use semantic versioning and reconcile affected requirements.
No additional approval or enforcement machinery is implied.

**Version**: 2.11.0 | **Ratified**: 2026-11-28 | **Last Amended**: 2026-11-28
