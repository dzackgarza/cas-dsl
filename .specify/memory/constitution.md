# cas-dsl Constitution

## Core Principles

### I. The product is mathematics
The purpose is a growing categorical language in which a researcher performs actual
mathematical work. A construction, operation or result must remain usable in subsequent
mathematics. Specifications describe the research capabilities, not an agent's activity.
Deliver the complete original mathematical requirements. A plan, clean architecture,
passing internal test or recorded explanation is not a substitute for a working capability.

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

### IV. The computational boundary is not a second mathematical authority
The language determines and retains the complete mathematical question; the computation
provider realizes its independently specified operation. Only upstream-authorized formal
procedures discharge formal propositions. Unfolding a definition into declared operations
is composition, not permission to compute their values in the interpreter. Providers may
use mature algorithms, libraries and other computational operations through their public
interfaces. They return data, not mathematical proofs or new semantic rules. Do not
require a formal proof from a leaf for every numerical answer. Invalid, ambiguous,
unimplemented, unavailable, unknown, malformed and wrong outcomes remain distinct.
Exactness, stated approximation relations and valid selected choices remain intact.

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

Neither a generic argument nor a passing specimen discharges another obligation.
Assess against independent mathematics and the unchanged acceptance requirements,
including the original full-input workloads. Establish general claims at their
generality; use actual source-to-result executions to establish delivered behavior.
Acceptance expectations must not be authored to fit the candidate.

### VI. Deliver mathematical functionality in usable increments
Build and test real, connected mathematical capabilities as early as possible.
Extend the common mechanisms in the context of their actual uses, rather than
building a complete abstract infrastructure before any real computation. A missing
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

**Version**: 2.7.0 | **Ratified**: 2026-11-28 | **Last Amended**: 2026-11-28
