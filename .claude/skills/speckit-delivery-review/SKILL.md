---
name: speckit-delivery-review
description: Apply the existing Frontier Simplify audit to actual mathematical delivery at a Spec Kit milestone, daily review, or drift trigger.
---

# Mathematical delivery review

Read the constitution and the installed frontier-simplify and frontier-simplify-audit
skills. Use the existing agent/subagent capability for a fresh reviewer at milestones
and when a constitutional trigger fires. If unavailable, do the source review yourself
without claiming independence; reviewer availability must not stop mathematical work.
Read the original mathematical requirements and source before the implementer's
classification or defense. A review is due at the milestones and intervals in the
constitution; do not repeat a review of the same unchanged scope.

## Classify by what the code does

Product LOC implements a named required mathematical behavior on the public
execution path, states an independent mathematical definition/acceptance assertion,
or tests that behavior. Retaining a selected cone or enforcing an actual leaf
input contract is product, even if currently defective. It is not a completed
result until the independent public check holds. Support LOC manages the work:
build/provisioning, process, measurement, reporting, their validators and tests,
and prose planning/governance. Necessary support remains support. Do not credit
an invented registry, a synthetic test-only bypass or an unused generalization
on the basis of the behavior the author hopes it will eventually enable.

Historical anchors from lean-cas-dsl:
- `fa4109ba0`: Custodian seal, signature, authority checks and workflows are support.
- `e23a819`: T369 timing-source hash enforcement is support, even if every corruption test passes.
- `4c6be22`: keeping the actual selected limit and its legs is product; its task-list edit is support.
- Expr.mdata reconstruction is product-directed but defective design; repeated losses of
  selected data call for replacement, not more code or an improved LOC ratio.

Start with the following source classes in this repository. All
`.specify/`, `.claude/`, Markdown plans/reports, build manifests, `justfile`,
test orchestration and the duplicate `src/cas_port.py` SDK are support.
`tests/acceptance/*.cas` and their extension files are inherited product
specimens, not evidence of delivered implementation. `CasElaborator/`,
`src/cas_runtime/` and mathematical behavior tests are product candidates,
not blanket exemptions: split out environment setup, test-only endpoints,
synthetic probes and other support. Count new unknown paths as support unless
the reviewer identifies their concrete mathematical role. Do not relabel the
same code between snapshots to improve the ratio.

For each new or mixed component, ask which original public mathematical behavior
it actually performs or tests. A claim that deleting it would break a build,
a report, a gate or an internal invariant is not evidence of mathematical delivery.
Inspect relevant call sites, tests and outputs. Ambiguous/unsubstantiated work
counts as support until established otherwise. The reviewer owns the classification.

## Look at the numbers

Use the upstream read-only `.claude/skills/frontier-simplify-audit/scripts/measure.sh` with disjoint
path expressions derived from the tree. Inspect mixed files and adjust the sums
by their actual line ranges. Use `git ls-files` and `git show REF:path | wc -l`
for exact committed snapshots (the upstream helper reads the working tree).
Inspect the current tree, previous milestone and preceding daily snapshots to
compare standing product and support LOC. Count imported unchanged tooling as
support but show it separately; generated project machinery is not exempt.
Keep the inherited mathematical corpus visible separately from implementation.
Use:
```sh
git log --first-parent --diff-merges=first-parent --numstat --no-renames --since='24 hours ago'
git diff --numstat HEAD
git ls-files --others --exclude-standard
```
Sum gross additions by class and inspect support-only commits and churn, including
mixed diffs. The upstream subject-line heuristic finds candidates, not proof.
Classify current uncommitted work separately. Check the thresholds in the
constitution and inspect the actual unchanged mathematical outcomes, not task
counts or the author's explanation of why checks passed.

At the review, report the revision, standing support:product and imported support LOC,
recent additions by class and support-only maintenance commits, actual mathematical
outcomes, and concrete findings. Put these briefly in the existing feature or
milestone issue so the next review can compare the same measurements. No new
ledger, dashboard, classifier or CI gate. Inspect earlier findings before
repeating a review; repair or delete the machinery or abstraction responsible
for confirmed defects, then resume the mathematical task. Use frontier-simplify-review
for substantial changed-code reviews; the existing optional external review
runner is not a prerequisite. A ratio is a warning about drift, never a correctness
certificate or an instruction to inflate product LOC.
