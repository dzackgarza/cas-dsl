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

## Engineering Principles

### VII. Simplicity and fast feedback serve mathematical correctness
Use the simplest design that satisfies the full requirements. Reuse established
mathematical algorithms and infrastructure rather than inventing machinery.
Keep the ordinary edit-to-result loop fast: exercise the smallest relevant public
regression with its real dependency closure, keep setup explicit, and reserve
necessary long runs for completed capabilities and milestones. A slow or incorrect
feedback loop is a defect to simplify and repair, not a reason to forbid running it; final workload optimization and independent
whole-product trials do not block unrelated missing functionality.

Use tiered public-behavior tests and test-first defect repair. Protocol peers check
protocol and error behavior, not positive mathematical delivery. Retain useful
application/test logs and compact durable measurements of test and computation costs
(including setup, fixtures and nested work, with input, environment and revision).
Measure before optimizing and address the actual dominant cost. Do not turn the
measurement system, its metadata or its archival integrity into a project of its own.
Construction and inspection must not force expensive computation without a demand.

### VIII. Mathematical delivery versus supporting work

Classify all planned work and repository LOC into two classes:
- **Mathematical delivery:** source that directly implements a required public
  mathematical operation, judgement, construction, continuation or research workflow,
  independent mathematical definitions and acceptance assertions, and real behavior tests.
- **Support:** everything else, including build, governance, planning prose and machinery,
  diagnostics, timing, archives, test harnesses and their own tests.

Classify by actual behavior, not names, author explanations or future intentions.
An elaborator that preserves a selected cone contributes to mathematics; a test of
a timing record's hash does not. Necessary support is still support. An unused
generic mechanism is not mathematical delivery merely because a future use is
plausible. Classify mixed files by their constituent code. The reviewer reads
the original mathematical requirements and source before the author's classification;
unsubstantiated classifications default to support. Product-directed but defective
code is not a delivered mathematical outcome.

During Spec Kit planning, identify the mathematical result of each milestone and
classify its tasks accordingly. Estimate the supporting work as well as the
mathematical work; put support at its first real use, not in an open-ended
preliminary infrastructure milestone. Prefer reuse to new code.

At every milestone and once per active development day, measure the two standing LOC
totals and their trajectory from Git, following the upstream [ceremony ratio
case study](https://github.com/MongLong0214/frontier-simplify/blob/main/assets/hero.svg).
Also measure recent additions by class and the share of commits devoted solely to
maintaining support machinery. Read the diffs: commit subjects, explanations and
claims of rigor are leads, not classifications. Include standard imported tooling
in the inventory but report it separately from project-authored support; do not
mistake an unchanged upstream Spec Kit installation for agent-built ceremony.

A fresh adversarial review is mandatory when any of these holds:
- Project-authored support equals or exceeds mathematical delivery in standing LOC
  (1:1 is a hard trigger, not a target); compare with the implementation and
  behavior tests alone as well, so inherited acceptance files cannot hide drift.
  A rising ratio is an early warning.
- Project-authored support accounts for more than 25% of local additions in the
  preceding 24 hours, once at least 200 lines have been added, or 500 local support
  LOC have been added since the last review. Count gross additions so rewrites
  cannot hide churn; report imported unchanged tools and inherited specimens separately.
- Over half of recent development commits only maintain support; two attempts to repair the
  same fundamental abstraction have failed; or a process prevents mathematical work.

These are review triggers, not quotas or proxies for correctness. Use the standing
ratio to expose the burden already accumulated, the rolling additions and maintenance
commits to expose continuing displacement, and actual mathematical outcomes to judge
whether the design works. Do not inflate product code to improve a ratio.

Do not continue enlarging the suspect design before the review. A fresh reviewer
must challenge the abstraction and ask whether the work should exist at all,
using the installed `frontier-simplify-audit` skill. Apply `frontier-simplify`
when planning or remediating process; use `frontier-simplify-review` for substantial
change reviews and repeated repair rounds.
Inspect the code, mathematical outcomes and the actual history, including repeated
failed repairs and lengthy commit explanations defending work without new mathematical
behavior. Such explanations cannot justify classifying support as delivery.
Delete unnecessary work, replace a broken abstraction, or reset the affected
implementation when warranted. Repair the cause and resume the mathematical task.
Keep the original mathematical requirements and real behavioral tests.

Use [speckit-delivery-review](../../.claude/skills/speckit-delivery-review/SKILL.md)
and the upstream read-only audit helper at the native Spec Kit hooks and phase
checkpoints. Record the actual counts and findings briefly in the existing milestone
issue. No new classifier, ledger, approval gate or audit-report project.

## Development Workflow

Use standard Spec Kit to state the product requirements, choose a design, execute
the dependency-ordered work and converge against those same requirements.
Keep the specification, design and task list distinct. Plan small functional
milestones with concrete mathematical outcomes and regular design reviews.
Apply `frontier-simplify` to each plan before implementation. Apply
`frontier-simplify-audit` at the reviews required in VIII. Convergence must
reconsider failed abstractions, not just append patches and administrative tasks.
Only actual prerequisites of a capability may block that capability; no checklist, review report, timing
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

**Version**: 2.5.0 | **Ratified**: 2026-11-28 | **Last Amended**: 2026-11-28
