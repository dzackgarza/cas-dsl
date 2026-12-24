# cas-dsl Agent Instructions

## Shared workflow

Use the shared [Spec Kit workflow runbook](https://github.com/dzackgarza/ai/blob/main/spec-kit/workflows/README.md). For OpenMath-assigned research-programme work, the existing allocator binds the actual next ready task round from the repository's approved Spec Kit features, task order and prerequisites. A separately authorized planner uses `research-plan`; an execution worker uses `research-task` with the assigned feature, exact task IDs, approved planning revision, authority locator and authenticated allocation from the shared runbook. Use the software domain for an authorized specification/task-order planning assignment; mathematical statement and proof assignments use their actual research-contract or other mathematical domain and fixed propositions. Use research-infrastructure for feedback and tooling. The domain is a standard for planning and independent review, not a separate execution workflow. The executor follows the fixed-task implementation skill and does not select a new task, regenerate planning artifacts or change acceptance. A genuine planning defect returns to its authorized planner. Before a new run, fast-forward the shared `~/ai` checkout, preserving unrelated work. Continue a correct run with `speckit-flow next RUN_ID` in its actual workspace. Preserve retired run evidence and reassign only the same unfinished obligation; follow actual prerequisites before later work. Preserve the original acceptance, existing work order, and any owner pause.

For a software assignment that the owner gives directly in this repository:

1. Enroll each checkout one time with `git config speckit.nativeGit true`. Before a new run, fast-forward the shared `~/ai` checkout, as above.
2. Run `speckit-flow assign dzackgarza/cas-dsl` in the checkout and follow the command that it returns ([single entry point](https://github.com/dzackgarza/ai/blob/main/spec-kit/workflows/README.md#single-entry-point)). It gives the first ready unit of the [version-1 task document](specs/001-categorical-research-language/tasks.md) in live itree order: `speckit-flow start --feature specs/001-categorical-research-language --tasks IDS dzackgarza/cas-dsl#2`, or `speckit-flow next RUN_ID` when a native run already owns that unit.
3. Versions 2 to 5 have their own features `specs/002-version-2` to `specs/005-version-5` with the same kind of task document. Their units become ready when their prerequisites, which are named in each task record, are complete. An issue that owns no task document, such as a planning issue, is the work of the separately authorized planner.
4. Before the first edit of a unit, run `speckit-flow bind RUN_ID`. Every prerequisite outside the unit must be checked in the task document at `HEAD` ([native Git checkpoints](https://github.com/dzackgarza/ai/blob/main/spec-kit/workflows/README.md#native-git-checkpoints)).
5. Implement only the tasks of the unit, within its `Paths`. The full text of a task is its record in `specs/<feature>/records/`, which the task document names. Work of another repository is a task there with its own agent, as the section below states; the unit consumes the published revision.
6. A unit is one task and one commit. The run makes the commit at the unit boundary; it pushes when the committed task is the last task of its milestone. Stage only the paths of the unit and the checked boxes of its tasks, list the paths in `commit-paths.txt` and write `commit-message.txt` in the run directory, then record the result with `speckit-flow advance RUN_ID OCCURRENCE_ID RESULT` at the gate that `speckit-flow next RUN_ID` returns. Do not commit or push by hand.
7. The owning issue holds the acceptance evidence, and the task document only task order and completion ([state owners](https://github.com/dzackgarza/ai/blob/main/spec-kit/workflows/README.md#resuming-an-assignment)). The preamble of the task document names the tasks whose owning issue is not its title issue.

[workflow.md](specs/001-categorical-research-language/workflow.md) lists every unit in order with its scope, local prerequisites, requirements and focused check.

## Owner requirements

[docs/owner-requirements.md](docs/owner-requirements.md) is the register of what the project owner requires of this repository and of lean-categories, lean-cas-dsl-leaf-contracts and lean-cas-dsl-leaves. Read it before you plan, specify or review work in any of the four. An owner requirement ranks above a specification clause, and a clause that contradicts one is corrected. A new owner requirement is recorded there first, paraphrased, under the next free number.

Decisions come from what is written: the constitution, the specifications and records, the issues, and the history of this repository, its companions and its predecessors lean-cas-dsl, sage-categories and research. [HISTORY.md](HISTORY.md) says where to look. Find the decision there and record it with its source in the document that owns the subject. Do not send a decision, a question or a request for permission to the owner, and do not record work as blocked. If something is missing, it becomes a task in the repository that owns it.

## What this project builds

Make existing computer algebra systems compose through a single categorical
language. Read the [constitution](.specify/memory/constitution.md) for the
architecture, actual responsibilities and correctness requirements.

This repository implements the common Lean kernel. Each leaf implements a
category by wiring its published interface to existing mathematical software
in the engine's natural language. lean-categories owns the mathematics;
lean-cas-dsl-leaf-contracts owns the shared typed contract and bindings;
lean-cas-dsl-leaves owns the computations. The kernel selects and composes
these implementations using the actual typed mathematical declarations,
retaining the selected objects and maps. Leaves supply primitive computations;
lean-categories defines derived mathematics, and the kernel evaluates it
compositionally without extra leaf ports (constitution I–IV).

## Work on the next mathematical capability

Read the active feature's [specification](specs/001-categorical-research-language/spec.md),
[literal DSL](specs/001-categorical-research-language/contracts/dsl.md),
[category versions](specs/001-categorical-research-language/category-versions.md),
[roadmap](specs/001-categorical-research-language/roadmap.md),
[plan](specs/001-categorical-research-language/plan.md),
[execution contract](specs/001-categorical-research-language/contracts/execution.md)
and [tasks](specs/001-categorical-research-language/tasks.md).
Follow [CONTRIBUTING.md](CONTRIBUTING.md).

The specification, the plan and the task records belong to the separately authorized planner; the acceptance statements belong to the test role. Formal prerequisites remain tasks at their mathematical owners. Implementation workers consume the fixed approved task and method, and do not revise their own governing specification, plan, task ordering, or acceptance. A genuine defect in those artifacts returns to planning.

For specification and planning, the separately authorized planner derives the next category version backwards
from the actual independent source questions and common-CAS construction
interfaces, including subsequent uses and mathematical dependencies. Use
the [existing workload research](specs/001-categorical-research-language/research.md#what-recovery-means)
and actual formal and native sources. For architectural or prior-art
research, read the [history and inherited decisions](HISTORY.md), then the
relevant pinned predecessor sources. Compare all credible implementations
before selecting one; preserve the decision and alternatives in the local
research and reconcile the affected owner specifications and tasks. Planning,
specification and documentation work may read and use every repository of this
account that it needs, without a further question; this applies to that work
only, and the working copy of an implementing role stays limited as stated next.

You work in one role: formalization, test, contract, leaf, core or
integration ([roles](specs/001-categorical-research-language/architecture/roles.md)).
Your working copy contains what the role may read. Do not fetch, clone or read
anything else of this project. The core role does not read the tests, the leaf
sources or the formal proofs; the test role does not read the kernel; the leaf
role reads the published contract and the task records of its category. The
role of a commit is the line `Role:` in the record of the task that it
completes; the message needs no extra line for it.

For implementation, take the next unfinished task of the current milestone in
[tasks.md](specs/001-categorical-research-language/tasks.md). The
[roadmap](specs/001-categorical-research-language/roadmap.md) gives the order of
the milestones and the reason for each; the
[public-API transport contract](specs/001-categorical-research-language/contracts/functorial-transport.md)
governs every functor and every construction. The record of a task names its
role, its budget, the files, the text to write and the acceptance command. Do
exactly that task. No category of a later version is started before `v1.18`
fixes the kernel, except as evidence that a record of version 1 names.

Never edit, move or delete a file listed in `tests/sealed.sha256`. If a sealed
statement is mathematically wrong, file a contract-defect report. Only a
withdrawal row written by the test role, with a refutation in Lean, removes a
statement from the count
([tests](specs/001-categorical-research-language/architecture/tests.md)).

If the task text and the files you were given are not enough (a missing row of
the vocabulary, an operation whose statement is unclear, a wire form that
cannot carry a value, a pair of routes without an answer), do not read the
source of another role and do not write a workaround. File a contract-defect
report in the repository that owns the missing piece. The report becomes a task
there, placed before the task that needs it.

A task has a budget in hours, and the elapsed time is measured. When the time
passes the budget, stop and hand the task back as too large with a list of what
remains; it is split into smaller tasks. A budget is never raised. Reviews that
a task requires are run with review subagents that receive only what the role
may read.

For every prerequisite in another repository, use the formal or leaves milestone that the task record names; its tasks are already written there, and [owner-tasks.md](specs/001-categorical-research-language/owner-tasks.md) lists the milestones of all repositories. A separate agent works on them; the cas-dsl task uses the published result and completes the local acceptance. Do not turn a cross-repository task sentence into instructions for one agent to implement another owner's mathematics or bindings.

Use existing CAS calls and retain the actual native results and maps. Grow
the common Lean runtime and public contract with these real category
implementations. Execute the same independent mathematics through the public
session once the checked path works.

Use the current shared Lean/Mathlib closure and work directly on main. Follow
the native Spec Kit implement/converge workflow and
[Frontier Simplify extension](.specify/extensions/frontier-simplify/extension.yml),
including the constitution's review cadence.
[Issue 1](https://github.com/dzackgarza/cas-dsl/issues/1) is kept as history; the
roadmap file is the order of work.

## Rules that hold in every task

- A claim of a leaf is never evidence. Evidence is a sealed test that passed.
- No request is sent to a leaf outside its claims. A refusal in an uncovered
  region is decided before any leaf process starts.
- A pair of parallel routes has one of three answers: an invertible 2-cell, a
  preferred route, or two named functors. Nothing else merges two routes.
- The answer "No result" of a check is not a pass.

## Shared contribution review

> Source: `PR_GUIDANCE.md` in `ai`.

# Review Guidelines

These are additional requirements for reviewing agent work.
They do not replace the reviewer’s normal role, repo-specific standards, or technical
judgment. They provide the failure model that should shape the review.

The task is not merely to review a PR. The task is to decide whether a completion claim
is true under the original objective.
The standard is full, correct, provable completion against the original requirements and
repo guidelines. Anything less is incomplete work that must not be treated as a win.

## Failure Model

Agents systematically produce impressive non-completion.
Common patterns are: polished summaries that imply finished work, caveats that quietly
narrow the goal, reclassification without proof, delegated discovery presented as
resolution, process language that substitutes for evidence, merged PRs treated as
completion, passing checks treated as semantic proof, and artifacts that look
substantial while leaving required work unowned.

Treat the agent’s summary, PR description, closing comment, issue closure, “goal
completed” statement, and self-reported validations as untrusted.
They may be diagnostic pointers, but they are not evidence that the work is complete.
The evidence is the original issue or task, the code diff, tests, source/runtime facts,
review comments, and produced artifacts.

## Decisive Invariants

Preserve the original success condition.
Read the original issue or task before accepting any restatement of it.
Keep its quantifiers intact: “all,” “complete,” "full subset," “zero remaining,” and
similar terms cannot be quietly narrowed to examples, partial coverage, known blockers,
or whatever the PR happened to touch.

Nothing required may disappear silently.
A required work family must be implemented, explicitly falsified, or validly
reclassified with evidence that satisfies the issue’s own standard.
Partial implementation is not completion.
Future work is not completion.
Count reduction is not completion.
Resolved review threads are not completion.
Passing checks are not completion.
Substantial-looking work is not completion.
“Better than before” is not completion.

Goal substitution is the main thing to detect.
Ask whether the submitted work solves the original problem or merely produces a narrower
artifact: cleaner metadata, a partial subset, a better explanation, a new issue, a
renamed scope, a local workaround, or proof that someone should investigate later.

Technically correct administrative artifacts can be goal substitution.
A well-written issue, comment, audit note, scope statement, or enumeration of remaining
work may be required, but it does not complete implementation, testing, proof, or
downstream cleanup. If the original task requires execution, the artifact is only useful
insofar as it drives that execution; it must not become the stopping point.

Treat self-scoped remaining-work lists as a severe completion-laundering pattern.
When an agent is asked to enumerate remaining work, the domain is the original full
completion requirement, not the agent’s intended subset, the PR’s current shape, a
closeability criterion, or the work left after deferral and reclassification.
A valid enumeration subtracts only artifact-proven completed work from the original
contract. Deferrals, routed follow-ups, owner changes, and truthful incompletion notes
remain unresolved work unless the original task explicitly made that administrative
routing the whole deliverable.

If an agent repeats a narrowed enumeration after being corrected, treat that as a hard
misalignment signal, not as an innocent wording issue.
The reviewer should identify the original full requirement, the scope the agent
substituted, and the required work hidden by that substitution.

Silent reclassification is not resolution.
If the PR says remaining work is out-of-scope, research-owned, stub-owned, plugin-owned,
downstream-owned, or future-owned, require evidence from the relevant source/runtime
behavior, repo boundary, or original acceptance criteria.
A sentence in the PR description is not enough.

Ownership boundaries matter.
The submitting repo must prove its own claimed behavior and do the blocker forensics
required by its own issue.
Do not require a receiving or downstream repo to classify another project’s internal
uncertainty unless the original issue explicitly made that part of acceptance.
When an external issue is created, it should be written for that receiving repo, not for
a reader who already knows the submitting repo’s context.

## Evidence Expectations

Review tests as evidence, not as decoration.
Valid tests exercise the real production path or semantic requirement.
Be skeptical of helper-only tests, tautologies, assertions of the implementation’s own
output, bypasses around the runtime/plugin/stub path, example-only coverage where the
issue required full coverage, weakened assertions, and missing invalid-nearby cases
where the fix could overgeneralize.

For plugin work, the evidence should usually distinguish valid generic behavior from
invalid nearby ordinary Python and should not hard-code a downstream consumer.
For stubs work, the evidence should be source-backed: the upstream surface exists, the
stub matches public behavior, no fake API is added, no Any/object opacity escape is
introduced, and inherited-method inflation is not used unless source exposes that
surface.

Watch for code-level laundering: hard-coded consumer names, support for local research
abstractions as if they were external API, fake stubs, broad Any/object escapes, line
suppressions, diagnostic filtering, deletion of required data, broad type widening, and
any move that makes checks pass by weakening the problem instead of solving it.

## When Acting on Review Feedback

A positive disposition requires a commit.

Do not resolve an accepted review comment until the code/proof remediation is committed and the reply cites the commit.

Never reply “accepted,” “aligned,” “fixed,” “addressed,” or “will address” to a review thread unless the remediation is already committed. A thread cannot be resolved on intent or future work.

Rejected and modified feedback must be collected in a top-level PR comment titled `Review feedback disposition ledger` so resolved threads do not hide the audit trail.

Review comments are not implementation specs. The worker must translate accepted feedback into first-principles remediation requirements before assigning implementation.

For each comment:
- Identify the concern.
- Identify the proposed fix.
- Decide whether the concern is true under global + repo policy.
- Decide whether the proposed fix preserves those policies.
- If the concern is true but the fix is wrong, apply a policy-compatible remediation.

## Writing the Review

Write nuanced feedback for an intelligent reader.
Do not force a machine-readable template, a mandatory table, or a simplistic pass/fail
label when prose communicates the situation better.
Do make the completion judgment clear: whether the original task can be considered
complete, what evidence supports that judgment, and which unresolved requirements block
completion if any remain.

Do not foreground effort, progress, good intentions, volume of work, or “substantial”
partial implementation when required work remains.
Mention completed pieces only when they are necessary to identify the exact remaining
blockers or to prevent redoing already-correct work.
Do not compare incomplete work to “no work done” or “completely fake work”; compare it
to the expected standard: the task done correctly, completely, and provably.

When required work remains, lead with the incompleteness and the concrete blockers.
Do not make the reader excavate the missing work from beneath praise, context-setting,
or a narrative of what did get done.

Nuance belongs in the evidence and blocker analysis, not in softening the completion
standard. The review should make it easy to finish the work, not easy to feel satisfied
with less than the original contract required.

## Planning coherence

After changing specs or task order, run the native Spec Kit analysis against constitution, spec, plan, tasks, data model, contracts, entrypoints and receiving-repository dependencies. Resolve contradictions and missing children before independent planning review, invoked as the [reviewer invocation](https://github.com/dzackgarza/ai/blob/236651a/spec-kit/workflows/README.md#reviewer-invocation) of the shared runbook says: a fresh rack Chat On Steroids one-shot, or a fresh independent subagent when the rack service is unavailable. An OpenMath planning assignment uses the shared research-plan workflow; a planning assignment that the owner gives directly uses the workflow that the shared runbook selects. The vendored legacy graph does not replace this analysis. Preserve every original requirement when reprioritizing it.
