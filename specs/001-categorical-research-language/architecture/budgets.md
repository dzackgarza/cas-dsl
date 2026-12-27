# Budgets

A task takes at most a few hours and a milestone at most two days of continuous
work, and an overrun leads to a new plan before more time is spent (R14 and R15 of
the [requirements register](../../../docs/owner-requirements.md)). The shared
workflow in the repository `ai` holds the mechanism. This document states what it
does for this project.

## 1. The numbers

- The `Budget:` line of a task sets its time limit, at most 4 hours.
- A milestone has the sum of the budgets of its tasks in all repositories, and
  this sum is less than 48 hours. A milestone with several pushes in one
  repository has parts, such as v1.3a and v1.3b. Their sum counts.
- There is no grace period. A task that needs more time than its budget is
  too large and goes back for decomposition.

`python3 scripts/check_plan.py` refuses a plan that breaks one of the two limits.
The [roadmap](../roadmap.md) gives the sum of each milestone.

### Generated tokens

Set the limit before starting work (R79). Read the task's required changes,
prerequisites and acceptance cases. Calibrate against completed work of
comparable scope and complexity on the same model, using measured reasoning,
output and generation time. Link each comparison to its repository, feature,
task ID and provider receipt on the owning issue. Include retries and count
each request once. A session shared by several tasks needs request boundaries
before it can supply a measurement for one task. Count reasoning once if the
provider includes it in the output total.

Write `Token budget:` followed by a positive integer below `Budget:` in the
task record. The [renderer](../../../scripts/plan_records.py) carries it to
the same unit in `tasks.md`, outside the eight lines read by itree. The
published document owns later changes, including caps for tasks generated
directly from the catalogue. A missing line means the allocation is still
outstanding. Neither the renderer nor the [checker](../../../scripts/check_plan.py)
infers a number from planned hours. Regeneration refuses to drop or raise
an existing limit, even when forced.

Record available provider measurements alongside the task's acceptance
evidence on the owning issue. Report generated, input and cached input counts
separately and identify any overlap. Input never spends this budget. If a
counter is unavailable, say so and leave the count unknown. A session whose
provider supplies no counts cannot be metered here.

When an unfinished task reaches either limit, stop with the box open and
record the exact remaining acceptance obligation. Resume only through the
planning procedure for an overrun. Use measured results to calibrate future
allocations and retain the evidence for any revision. These file checks
cannot detect what a running session has spent.

## 2. What counts as used

The time of a task runs from `speckit-flow bind`, which fixes the task and its
starting commit, to the commit of the task. Two kinds of time are subtracted:

- time in which the run is blocked, from `speckit-flow block` to
  `speckit-flow unblock`, for example while a reported contract defect is
  corrected;
- idle time: when 60 minutes pass without a change of a file, of the index or of
  the state of the run, the time from the last change to the next one.

The commit of a task records both numbers in its message, for example
`Spec-Kit-Budget: v1.4 2.4h/3h`. The history of the four repositories is thereby
the record of the hours, and no separate table is kept.

```console
$ speckit-flow budget ~/ws/*/*
milestone	unit	checkout	planned	used	state
v1.4	T203	/home/user/ws/core/cas-dsl	3	1.2	ok
v1.4	-	all	45	9.6	ok
```

The state is `ok`, `over`, `idle` or `blocked`. A timer on the owner's host runs
the same command every 30 minutes over all working areas and writes one comment on
the issue of the run for each new `over` or `idle`.

## 3. What happens at an overrun

| Observation | Response |
| --- | --- |
| A task has used its budget. `speckit-flow next` shows `over_budget`. | The worker finishes only when its next step is the commit. Otherwise it hands the task back with the result `task_too_large` and the finished part of its work. |
| A run is `idle`, or was handed over twice without progress. | `speckit-flow next` continues it with another worker. When it stalls again, it is handed back as too large. |
| The used hours of a milestone exceed its sum and tasks are left. | `speckit-flow bind` refuses the next task of the milestone and prints the command that starts the replanning. |
| All tasks are complete and the acceptance command does not print the expected result. | The milestone is not complete. Nothing is pushed as its end. The difference is written as one or more tasks with the next free ids, and their budgets count for the milestone. |

A milestone can thus pass its sum by at most the last bound task.

## 4. The new plan

A task that was handed back is not tried again unchanged. The workflow's
decomposition step reads the partial result and does one of three things:

1. It splits the task along the files or statements that its record lists. The
   parts have new ids, name the original task, keep its role and requirements, and
   each has a budget of at most 4 hours. Together they contain everything that the
   original task promised.
2. It adds the missing piece as a task of the repository that owes it, by the
   procedure for a [contract defect](roles.md#4-when-the-contract-is-wrong-or-incomplete).
3. It adds a task for the tool when the time was lost to a slow or broken tool,
   in `ai`, in ai-review-ci or in the repository of the tool.

For a milestone, the finished tasks stay where they are. The unfinished ones move
to a new milestone directly after it, with a deliverable of its own that a person
can inspect, and with new budgets that use the measured hours of the finished
ones. The scope does not shrink. A part that turns out to belong to a later version
is moved there by name, and the text of the roadmap says so.

A budget overrun is information about the plan. It is no reason to lower an
acceptance condition, to skip a test or to finish a task without its evidence.
