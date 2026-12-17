# Review 3: returned report

Reviewer: fresh independent subagent `aeef11bff0f5b6aa0` (reviewer-invocation fallback; the
rack service is not available in this session), contribution-alignment reviewer prompt,
earlier reports review-1.md and review-2.md. The text below is the reviewer's complete
returned report, unedited.

---

# Review 3: contribution alignment, run 20261217-sage-inventory-routing (dzackgarza/cas-dsl)

**Verdict: tasks_appended.** Two holding findings remain. This is the third review of this kind, so under "Three reviews" in `~/ai/spec-kit/workflows/README.md` the author starts no fourth review. It records an owner for each open finding in `review-not-converged.md`.

**What I reviewed:** everything after the starting revision `c1d85cb` up to `45ad801`. The working tree is clean. I also read the current bodies of issues #20 and #19, the receiving issues lean-categories#266–#270 and lean-cas-dsl-leaves#8, and their native blocker links.

**Skills read:**
- `frontier-simplify-review`
- `writing-scripts-and-cli-interfaces`
- from automated-reviews `1ef4251`: the `policy-index` policies, the type-escape section of `bespoke-software-policy`, and the `test-guidelines` and `reviewing-llm-code` file sets.
- The `~/ai/opencode/skills` links to these skills point at a checkout that is missing on this machine, so I read them from the clone at `/home/claude/dzackgarza/automated-reviews`.

## Requirements taken from the owner's text (written down before reading the author's account)

- **R1** (intake, message 1): T190 / #20, the Sage parity inventory, is to be finished. The owner states that it is not.
- **R2** (messages 2, 10): start from the existing enumerations of Sage methods in the owner's repos. Reinventing them would be a waste.
- **R3** (messages 3, 5): no rule may forbid reusing, consolidating or starting from the existing inventories. Remove such text without trying to prove where it came from.
- **R4** (message 4): differences between Sage versions are not a reason to set those inventories aside.
- **R5** (message 6): formalization belongs in cas-dsl tasks, but it is done elsewhere. The task routes to a whole feature in lean-categories as a step or prerequisite.
- **R6** (message 7): a task can route into another repository to plan or do a whole feature. A rack review is not required; reviews may use the subagent fallback.
- **R7** (messages 8, 9): do not launder the problem, and do not spend effort hunting other "invented" constraints.
- **R8** (message 11): the old work exists to reduce work for this task, not to add red tape.

## What the contribution does with each requirement

**R1: partly met.**
- Boxes 1–4 and 7 of #20 are checked, with evidence. I ran `python3 scripts/sage_inventory_consolidate.py check` and it printed `sage inventory fixtures: ok (130945 rows)` in about 9 s.
- Boxes 5 and 6 were moved to a new task, T194. T190's acceptance was narrowed to match, so #20 is still unfinished (finding H1).

**R2: met.** The rows come from:
- the lean-sage-port `sage-inventory index` (Sage 11.0.beta5)
- sage-stubs (11.0.rc0)
- the research `sage.categories` 10.9 census
- the research lattice method checklist
- the source pass of the vendored raw observer, which is existing code (research PR 278).

No new enumerator was written. The observer adds the bindings, file manifest and construction candidates that the index lacks.

**R3: met.** The edits to #20 and to the descriptions in `tasks.md` and `category-versions.md` now say to consolidate the existing enumerations. The correction lines on #20 cite the owner's messages; they do not trace where the old text came from.

**R4: met.** Each source keeps its Sage version as provenance, and rows are joined by `<module>:<qualified name>`. The pinned-tuple and no-mixing rules of #20 are struck.

**R5, R6: met.**
- `owner-tasks.md` gains a routing paragraph, and `tasks.md` gains a whole-feature routing sentence.
- lean-categories#266–#270 exist and are open. Each is blocked by cas-dsl#2.
- Together they block #4, #5, #7, #8, #9, #10, #28 and #29, matching the text.
- The reviewer-invocation fallback is now written into AGENTS.md "Planning coherence", CONTRIBUTING SPEC001, `plan.md:98` and `checklists/requirements.md`. No rule requiring rack only remains in the repository's markdown.
- The `debt.md` row about the missing rack review was removed.
- `check_task_document.py` and `check_core_dependencies.py` both pass.

**R7: met.** The contribution adds no audit or hunt task.

**R8: met, with one caveat.** The added obligations come from #20's own boxes, except the meta-test reported as debt D2.

**Not established:**
- I did not rebuild the snapshot from its sources. The committed SHA-256 digests match the digests recorded for builds A and B in `review-2.md`.
- The edit history of #20 and #19 is unreadable (GitHub GraphQL is refused), so I judged their current text.
- The record does not show which proposals messages 8 and 11 were answering.
- `ruff format --check` reports that the script would be reformatted. A formatter is not a compiler, type checker or linter, so this is not a finding.

## Status of the earlier findings

**Review 1:**
- **H1: open for boxes 5–6** (H1 below). Boxes 2, 3, 4 and 7 are corrected.
- **H2: corrected.** Each row now has bindings, paths, receivers, dispatch owners, relations, status, diagnostics, runtime and `content_sha256`.
- **H3: corrected.** `plan.md` line 60 exempts T190.
- **H4: corrected.** basedpyright reports 0 errors.
- **D1: corrected.** Regeneration step 0 is present.
- **D2: corrected.** The sentence on #19 now names T190 and T194; it falls under H1.
- **D3: corrected.** #20 now cites the owner's messages for each struck requirement.
- **D4: corrected.** The script is executable.

**Review 2:**
- **H1: corrected.**
- **H2: corrected.** The digests match; I did not rebuild.
- **H3: open** (H2 below). The JSON boundary is now checked, but type escapes remain, and the correction added `vars()` and a double cast in `main()`.
- **D1: replaced by a meta-test** (D2 below).
- **D2: corrected.**

## Score answers

- **H1.** Outcome: yes. Owner message 1 says the task is unfinished. T190's acceptance at `c1d85cb` requires every box of #20, and boxes 5 and 6 are left undone while T190 is redefined as complete without them. Consequence: yes. The implementer must carry out boxes 5 and 6 under T190, and T191/T192 again wait on the runtime facts.
- **H2.** Outcome: yes. The policy names "casts, double casts … `vars()`" in owned code. Consequence: yes. The code that parses the CLI and imports the observer changes.
- **D1.** Outcome: no. The completeness claim is blocked (`complete: false`). Consequence: yes. The record changes what a reader of #20 is told.
- **D2.** Outcome: no. Box 7 holds without it. Consequence: yes. A test assertion changes.
- **D3.** Outcome: no. Consequence: no. Only the run's evidence records change.

## Findings

| ID | Source (quoted sentence, rule ID or policy code) | Location | Finding | Outcome | Consequence | Class | Correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | `POLICY.NO_ADMIN_COMPLETION` (invalid local fix: "Marking as future work") | `tasks.md` T190 (`acceptance` = boxes 1–4, 7) and the new unit T194; `plan.md` M8 row and line 60; #20 boxes 5–6 and "Implementation order"; #19; `data/sage-functionality/README.md`; `scripts/README.md`; `category-versions.md` | Review 1 found boxes 5–6 unmet. The correction relabelled them as a later task instead of doing them. **Conflict and resolution:** T190's acceptance at `c1d85cb` reads "Each box of the Acceptance section of #20 is met". Owner message 4 supersedes only the pinned-tuple, no-mixing precondition (the struck Tuple text). No owner message removes boxes 5–6, and the author left both live on #20. Message 1 records the task as unfinished. T191/T192 now depend only on T190, so classification no longer waits on any runtime fact. | yes | yes | holding | Restore T190's acceptance to every #20 box. Fold T194's work into T190, and remove T194 and every reference to it. Run boxes 5–6 with the vendored observer on the registered leaf launch after the consolidation (versions stay provenance, per message 4). If that engine cannot be reached from the run, record it with `speckit-flow block` at the execute gate instead of redefining the task. |
| H2 | `POLICY.NO_TYPE_ESCAPE` | `scripts/sage_inventory_consolidate.py:798-805` and `:215, :221, :243-244` | Lines 798–805, added at `45ad801`: `cast(dict[str, object], vars(parser.parse_args()))`, the double cast `cast(BuildArgs, cast(object, parsed))`, and unchecked `cast(Path, …)` / `cast(str, …)`. Lines 215–244: the untyped observer's functions are cast to declared callables, which `POLICY.NO_UNTYPED_IMPORT_LEAK` lists as an invalid fix ("casting imported values to expected types"). basedpyright's 0 errors / 0 warnings comes from these escapes, not from declared types. The casts at 67, 69, 72 and 123 follow an `isinstance` guard and are not counted. | yes | yes | holding | Type the arguments at the parser (an `argparse.Namespace` subclass with annotated fields passed as `namespace=`, or typed Cyclopts commands per `writing-scripts-and-cli-interfaces`), and delete `vars()`, `BuildArgs` and the casts. Give `source_observations`, `constructions`, `FileRows` and `py_scan` declared signatures (annotations in the observer, or a stub beside it), import them directly, and delete the `Callable` casts. |
| D1 | `tasks.md` T190 acceptance at `c1d85cb`: "with its evidence linked on #20" | `scripts/sage_inventory_consolidate.py:576, 588-591`; `sources.json` `totals`; #20 box 7 evidence | `completeness_blocked_by` is a constant list of two items: unknown files and pending runtime. It omits the 3,790 `unknown` rows, yet the box 7 evidence says it lists "rows without a source binding". `runtime` is the constant `RUNTIME_PENDING`, so `complete` is always false. | no | yes | debt | Compute `completeness_blocked_by` from the counts, or delete it and correct the box 7 evidence text. |
| D2 | `frontier-simplify-review` `metatest` | `scripts/sage_inventory_consolidate.py:766-770` (with `:391-400` and `:587`) | The synthetic negative case exercises the checker's own predicate `completeness_claim_holds`, not the build's rule at line 587. It can fail while the build is correct. The assertion on the snapshot is vacuous while `complete` is false. | no | yes | debt | Keep one implementation of the rule, used by both the build and the check, and delete the synthetic dictionary. |
| D3 | CONTRIBUTING `SPEC001` at `c1d85cb`: "Obtain independent review through the shared workflow" (the runbook: "keep it at the existing evidence owner … does not … select from it") | `review-1.md`, `review-2.md` | `review-1.md` is the author's summary of the review. `review-2.md` keeps only the findings table, with the author's paraphrase and resolutions mixed in. | no | no | debt | Keep each reviewer's complete returned text, this report included, in the run directory, with the author's resolutions separate. |

## Conclusion

Work remains for the author: holding findings H1 and H2. Because this is the third review, the author gives each open finding an owner in `review-not-converged.md` and starts no fourth review. D1–D3 go to the run's `debt.md` unless a short edit closes them.
