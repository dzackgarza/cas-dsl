---
name: speckit-delivery-review
description: Apply the upstream Frontier Simplify audit at mathematical milestones or when development drifts into supporting machinery.
---

# Mathematical delivery review

Use the installed frontier-simplify and frontier-simplify-audit skills and the
constitution. Inspect actual mathematical results and Git history, preferably
with a fresh reviewer when the design is suspect. If a review has already
covered the current work, use its findings rather than running another review.

## Classify by purpose

Product: source that directly implements mathematics, its public execution
path, independent specifications of mathematical behavior, and behavioral tests.
Support: governance, build and provisioning, diagnostic instrumentation,
reporting, planning machinery and their own tests. Necessary support remains support.
Inspect what code does rather than trusting commit explanations.

Historical anchors from lean-cas-dsl:
- `fa4109ba0`: Custodian seals and authority checks are support.
- `e23a819`: T369 timing-source hash enforcement is support.
- `4c6be22`: retaining the selected limit and its legs is product; editing its
  task list is support.
- Expr.mdata reconstruction was product-directed but defective. Repeated loss
  of selected data called for replacing that abstraction, not adding patches.

In cas-dsl, start with `CasElaborator/`, `src/cas_runtime/` and behavioral
tests as product candidates; build files, governance and planning are support.
Split mixed files approximately where significant. Report imported tools and
the inherited acceptance corpus separately so neither distorts the comparison.

## Measure and act

Run the upstream read-only `.claude/skills/frontier-simplify-audit/scripts/measure.sh`
with suitable path expressions for the current tree. Use Git's LOC and numstat
history to compare the standing machinery-to-product ratio and support-only churn
with earlier milestones. Inspect the actual diffs, especially if the categories
are disputed. Subject-line matches are leads, not confirmed classifications.

Look for the pattern in Frontier Simplify's upstream case study: accumulated
machinery rivaling the product, continuing support-only commits, and repeated
failed repairs despite little delivered functionality. If found, challenge the
design and remove or replace the offending machinery or abstraction. Use
frontier-simplify-review for substantial implementation reviews when useful.
Keep actual mathematical acceptance intact. Resume the mathematical task.
A short finding in the existing milestone issue is enough when worth retaining.
No audit ledger, mandatory reviewer approval or review-only implementation task.
