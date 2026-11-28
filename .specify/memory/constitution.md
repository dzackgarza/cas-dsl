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
seals or irreversible approvals to enforce a rule of conduct.

## Engineering Principles

### VII. Simplicity and fast feedback serve mathematical correctness
Use the simplest design that satisfies the full requirements. Reuse established
mathematical algorithms and infrastructure rather than inventing machinery.
Keep the ordinary edit-to-result loop fast: exercise the smallest relevant public
regression with its real dependency closure, keep setup explicit, and reserve
necessary long runs for completed capabilities and milestones. A slow or incorrect
feedback loop is an immediate defect; final workload optimization and independent
whole-product trials do not block unrelated missing functionality.

Use tiered public-behavior tests and test-first defect repair. Protocol peers check
protocol and error behavior, not positive mathematical delivery. Retain useful
application/test logs and compact durable measurements of test and computation costs
(including setup, fixtures and nested work, with input, environment and revision).
Measure before optimizing and address the actual dominant cost. Do not turn the
measurement system, its metadata or its archival integrity into a project of its own.
Construction and inspection must not force expensive computation without a demand.

### VIII. Detect displacement of mathematical work early

At each Spec Kit milestone review, and once per active day between milestones, a fresh
reviewer examines the source and Git diff since the preceding review. Classify all lines
by their actual purpose: **deliverable** if they directly implement, specify or test a
required mathematical capability or its necessary public behavior; **support** otherwise,
including governance, test infrastructure, reporting, telemetry and review machinery.
Count additions and removals in both classes. Mixed files are classified by changed
behavior, not filename; doubtful lines count as support. Commit messages and claimed
future benefits are not evidence of a mathematical contribution.

If support additions exceed deliverable additions, invoke an adversarial review of the
work, not a new gate. Also review immediately if a process prevents mathematical work,
an abstraction repeatedly fails the same invariant, or code grows without corresponding
public capability. Apply [frontier-simplify and its audit skill](https://github.com/MongLong0214/frontier-simplify)
to identify unnecessary machinery and defective assumptions. Delete, simplify or replace
the responsible design when warranted; reconsider the architecture or reset the work when
incremental repairs perpetuate the defect. Preserve genuine mathematical requirements,
tests and necessary boundaries. Act on the findings and resume mathematical work.
The ratio is a warning, not an acceptance target. Use ordinary Git inspection and the
existing milestone review; do not build a classifier, ledger, enforcement system or
additional review workflow to implement this rule.

## Development Workflow

Use standard Spec Kit to state the product requirements, choose a design, execute
the dependency-ordered work and converge against those same requirements.
Keep the specification, design and task list distinct. Only actual prerequisites
of a capability may block that capability; no checklist, review report, timing
record or optional workflow output creates a new completion condition by itself.
Do not schedule a new administrative task in place of the mathematical work it
was meant to support. Record general contribution lessons in CONTRIBUTING.md.

## Governance

The constitution fixes durable product, mathematical and engineering principles.
Feature specifications fix user-visible behavior and acceptance; plans choose
representations, languages, dependencies, budgets, delivery order and verification
methods. A plan may change those choices when evidence warrants it, without
changing the mathematics or silently weakening acceptance. Owner directions prevail.
Constitutional amendments require an explicit owner decision and an ordinary
versioned source change; use semantic versioning and reconcile affected requirements.
No additional approval or enforcement machinery is implied.

**Version**: 2.1.0 | **Ratified**: 2026-11-28 | **Last Amended**: 2026-11-28
