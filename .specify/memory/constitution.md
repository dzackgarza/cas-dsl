# cas-dsl Constitution

## Core Principles

### I. The product is mathematics
The purpose is to let researchers construct and compose mathematical objects and maps,
state propositions and compute answers in a single categorical language. Its defining
advantage over an engine-specific CAS is that mathematical growth and computational
growth are independent: a new formal construction gains its applicable interfaces
from its categorical relationships, and a new general operation reaches existing
applicable objects without changing their implementations. A result retains its
selected mathematical data for subsequent use. Engines may be replaced or absent
without changing what the user can meaningfully ask.

The product spans separate repositories. This repository is the category-agnostic
kernel, not the mathematics catalogue or the collection of computational providers.
The unit of extension is a category, including a parameterized category family.
Each leaf is an implementation of a category's declared computational interface;
a backend process may host several such leaves. An individual operation is a port
of a leaf, not a leaf in its own right. A category is not a kernel subsystem. Concrete definitions, mathematical spelling
interpretations and declarations belong in lean-categories. Concrete computational
implementations and their registrations belong outside the kernel, in the leaves.
The kernel provides the public session and independent end-to-end acceptance.

Deliver the complete research capability through those interfaces, not a second
mathematical hierarchy or engine wrapper. Adding a category or provider through
an existing extension mechanism requires no accommodating kernel source change.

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

### IV. The kernel is Lean; computational leaves are language-agnostic

There are three distinct responsibilities:

- **Mathematical authority:** `lean-categories` in Lean defines the mathematics,
  domains, laws, constructions, notation, interfaces and independent obligations.
- **Kernel:** the entire mathematical language implementation is in Lean. It reads
  source, elaborates and checks the selected question against that authority, resolves
  structural routes and registered realizations, composes declared operations, and
  retains typed context and actual selections. It formally discharges propositions
  only through authorized procedures. It does not compute a leaf's mathematical value.
- **Leaves:** a leaf implements a category (or category family), at a specified
  version of its independently declared interface. Its constructors, maps, operations
  and structural functor actions realize the exact ports selected by the kernel. A
  leaf owns its algorithms, engine dependencies and private representations. The
  public contract imposes no provider implementation language. Its answers are computational data,
  not new mathematical definitions, laws or proofs.

An optional host or bridge is not another kernel: it carries the checked requests
and opaque handles, performs generic I/O, lifecycle and transaction mechanics, and
returns replies. It does not interpret mathematical data or select mathematical
routes. No particular host language, VM or extra process is a product requirement.
All newly authored kernel, contract and leaf-adapter implementation code is
statically typed. A dynamic-language engine can be used behind a typed leaf
adapter or as an external conforming provider; its language is not part of the
public contract.
Python, Rust, SageMath, SymPy and other engine dependencies on the leaf side impose
no dependency or language choice on the kernel or bridge. Do not import an engine
into the core to avoid a leaf call or make a language-specific provider API the
public leaf contract.

For example, in `2 * 3 = 6 in ℤ`, Lean determines the actual ring, its inherited
multiplication, numeral maps and equality obligation. Leaves realize those selected
computations; the bridge cannot calculate the answer, reinterpret the ring or choose
another input form. A registered formal proof procedure may settle a proposition
without a leaf. Unfolding a definition into declared operations is composition,
not execution of those operations. Removing an implementing leaf leaves the same
mathematical question well formed, with the declared missing-implementation outcome.
Replacing it with a conforming provider in another language needs no core change.

Do not require proof certificates for ordinary numerical answers. Invalid, ambiguous,
unimplemented, unavailable, unknown, malformed and wrong outcomes remain distinct.
Exactness, approximation relations and selected choices remain intact.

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

### VI. Deliver mathematical functionality in usable increments
Develop the common kernel and real category leaves together. Fix the DSL and the
public kernel–leaf interface before implementing against them. Mathematical acceptance
consists of independently true literal DSL statements; it is fixed before implementing
the category version. A typed runtime may execute the same questions before the surface
reader exists. Establish successive explicit category-interface versions, with actual
upstream definitions and structural dependencies, computational realizations and real
mathematical acceptance. The kernel is not a linear list of category subsystems or a
sequence of isolated generic-infrastructure milestones. A missing
input is substantive work at its mathematical, contract, environment or engine owner;
complete it and return to the consumer. Independent authorship governs the source
of definitions, acceptance and implementation obligations, not which contributor
may do authorized work in another repository. Do not impose credential isolation,
seals or irreversible approvals to enforce a rule of conduct. If a process blocks
the work it was designed to support, repair or remove the process. Use ordinary
mathematical judgment, including elementary algorithms when mature implementations
are absent; do not turn engineering guidance into a prohibition on doing the work.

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

The constitution fixes durable product, mathematical and engineering principles.
Feature specifications fix user-visible behavior and acceptance; plans choose
representations, languages, dependencies, budgets, delivery order and verification
methods. A plan may change those choices when evidence warrants it, without
changing the mathematics or silently weakening acceptance. Owner directions prevail.
Constitutional amendments require an explicit owner decision and an ordinary
versioned source change; use semantic versioning and reconcile affected requirements.
No additional approval or enforcement machinery is implied.

**Version**: 2.10.0 | **Ratified**: 2026-11-28 | **Last Amended**: 2026-11-28
