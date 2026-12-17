# Review 2: returned report

Reviewer: fresh independent subagent `a3c980723d4701437` (reviewer-invocation fallback; the
rack service is not available in this session), contribution-alignment reviewer prompt,
earlier report review-1.md. The text below is the reviewer's complete returned report,
unedited. The author's resolutions are in review-2.md.

---

## What I reviewed

- Repo: /home/claude/cas-dsl. Start revision: c1d85cb.
- Contribution:
  - commits 5f58add and af083c8;
  - an uncommitted change to `.specify/workflows/runs/20261217-sage-inventory-routing/request.md`, which appends owner messages 8–11;
  - the author's edits to issues #20 and #19;
  - the new issues lean-categories#266–#270.
- Workflow: owner-sdd. I applied "Contribution alignment" and "Review findings" from `~/ai/spec-kit/workflows/README.md`.
- Skills: `skill-cli` is not installed here. The skill links under `~/ai/opencode/skills` that point into automated-reviews are broken (policy-index, test-guidelines, reviewing-llm-code, anti-slop, bespoke-software-policy). I cloned public `dzackgarza/automated-reviews` (read-only) and read them there. I read frontier-simplify-review from `~/ai/opencode/skills`.

## Owner requirements, taken from request.md before reading the author's account

- R1 (msg 1): T190 (#20) is not finished; finish it.
- R2 (msg 2): near-complete enumerations of Sage methods already exist in the owner's repos.
- R3 (msg 3): no spec forbids reusing, consolidating or starting from those inventories. Remove that confabulated restriction.
- R4 (msg 4): differences between Sage versions are no reason to reject them.
- R5 (msg 5): do not try to "prove" that the owner never said it.
- R6 (msg 6): formalization is a cas-dsl task that trees out to a whole feature in lean-categories, as a step or prerequisite.
- R7 (msg 7): a task can route into another repo to do or plan a whole feature. A rack review is not required; the fallback to your own subagents covers any review.
- R8 (msg 8): do not launder the problem.
- R9 (msg 9): do not spend effort hunting for other "invented" constraints.
- R10 (msg 10): the parity inventory must really reuse the old work, not reinvent it.
- R11 (msg 11): the old work exists to reduce work for this task, not to create red tape.

## What the contribution does with each requirement

**R2, R3, R10 — reuse of the existing enumerations.** `scripts/sage_inventory_consolidate.py` joins four existing sources by `<module>:<qualified name>`:
- lean-sage-port `sage-inventory index` output (66,424 rows, read directly);
- sage-stubs;
- the research `sage.categories` 10.9 census;
- the research lattice checklist.

It also adds the source pass of the raw observer `scripts/sage_functionality_inventory.py`. That observer was already in the repo at c1d85cb and is unchanged, so no new parser was written.

The no-reuse wording is gone:
- removed from `category-versions.md` and `scripts/README.md` ("No dirty or unresolved raw snapshot is committed…");
- the "Pin one Sage installation" and "do not join tuples" text is struck on #20.

**R4 — versions.** Each source keeps its Sage version as provenance (`sources.json`). Rows are joined across 10.9, 11.0.beta5 and 11.0.rc0.

**R1 — T190 status.**
- T190 no longer has T172/T178 as prerequisites (`tasks.md`, `plan.md` line 60, `category-versions.md`, #19).
- #20 boxes 1–4 and 7 are ticked. Boxes 5–6 (runtime engine checks) move to the new task T194. The obligations are kept, not dropped.
- T190 is not shown to be finished: see H2.

**R5, R8, R9.** The contribution contains no provenance-tracing proof and no audit for other constraints. The only related text is the short authorization citation on #20. I could not establish what "launder this problem" (msg 8) referred to; nothing in the diff matches it.

**R6 — formalization routing.**
- `owner-tasks.md` routes the category-version formalization to the whole-feature owning issues lean-categories#266–#270 and the native leaf work to lean-cas-dsl-leaves#8.
- Checked on GitHub: all are open; #266 and #268 are blocked by cas-dsl#2 and block cas-dsl #7, #10, #28, #29 and #4.
- The `tasks.md` cross-repo sentence now covers routing to a whole receiving feature.
- I read the bodies of #266 and #268 (blocker links) only.

**R7 — review fallback.** `AGENTS.md` (Planning coherence), `CONTRIBUTING.md` SPEC001 and `checklists/requirements.md` now name the subagent fallback, and the rack debt row is removed. `plan.md` line 98 still requires rack (H1).

**R11 — red tape.**
- T194 takes runtime reconciliation off the inventory's critical path.
- The schema-2 fields (receivers, dispatch owners, bindings, per-row hash) come from the #20 Rows and Tuple text at the start revision, which no owner message supersedes.
- I found no new gate that blocks T190.

**Checks I ran:**

| Command | Result |
| --- | --- |
| `python3 scripts/sage_inventory_consolidate.py check` | ok, 130,945 rows, about 6 s |
| `check_core_dependencies.py`, `check_task_document.py` (and `--self-test`), `check_version_links.py` | pass |
| `ruff check` (default rules) | clean |
| `pyright` | 0 errors |
| basedpyright 1.1.414 (pyright 1.1.414) | 0 errors, 118 warnings (H3) |

**What I could not establish:**
- Whether the af083c8 snapshot regenerates byte for byte. That needs the Sage, lean-sage-port, sage-stubs and research checkouts; it is the author's step (H2).
- The text of #20 before the author's edits. The REST API keeps no body history, so I checked fidelity only through the visible strikethroughs.
- What exactly msgs 8, 10 and 11 were answering. The context is not recorded.

## Earlier report (review-1.md)

review-1.md is not a complete review. It states it did not review test-guidelines, reviewing-llm-code, anti-slop, policy-index or bespoke-software-policy, and it is the author's summary with a resolution column, not the reviewer's report. This report is therefore the complete review.

On its earlier findings:
- H1: corrected. Boxes 2, 3, 4 and 7 are evidenced; 5 and 6 are kept at T194, so the requirement is preserved (AGENTS.md: "Preserve every original requirement").
- H2: corrected. The fields are binding in #20 Rows at the start revision.
- H3: corrected (`plan.md` line 60).
- H4: corrected as to errors. The type-escape warnings remain (H3 below).
- D1: closed; Step 0 is present.
- D2: closed; the #19 correction is present.
- D3: closed; the citation line is present.
- D4: closed; file mode is 100755.

## Score questions

**H1 — rack still required in `plan.md`.**
- Outcome: yes. `plan.md:98` still tells planners to "obtain independent review through a fresh Chat On Steroids one-shot on rack before publication", with no fallback.
- Consequence: yes. A planner reading `plan.md` would treat rack as required and stop when rack is down. A planner reading `AGENTS.md` or `CONTRIBUTING.md` would use the subagent fallback.

**H2 — no determinism evidence for the committed snapshot.**
- Outcome: yes. T190's acceptance at c1d85cb requires each #20 box "met, with its evidence linked on #20". Box 1's evidence ("two builds give identical SHA-256 for every file") links the 5f58add files. The script (471 lines changed), the README and all the data changed in af083c8, and no rebuild evidence for af083c8 is recorded.
- Consequence: yes. The author has to run the regeneration twice at af083c8 and link the result.

**H3 — `Any` and casts in the new script.**
- Outcome: yes. `uvx basedpyright scripts/sage_inventory_consolidate.py` reports, for example, `sage_inventory_consolidate.py:66:39 - warning: Type 'Any' is not allowed (reportExplicitAny)` (44 of these), 55 `reportAny` and 1 `reportUnnecessaryCast`. `observer_module() -> Any` and the `dict[str, Any]` bindings erase types at the module and JSON boundaries.
- Consequence: yes. The fix changes the code: typed records with a runtime check at the boundaries.

**D1 — completeness check tests a constant.**
- Outcome: no. Box 7 holds today.
- Consequence: yes. The check would assert the blocking rule instead of a frozen state.

**D2 — #20 wording on re-enumeration.**
- Outcome: no. The observer is existing code; no new enumerator was written.
- Consequence: no. Wording only.

## Findings

| ID | Source (quoted sentence, rule ID or policy code) | Location | Finding | Outcome | Consequence | Class | Correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | Owner msg 7: "I have no idea why a \"rack review\" was required. There is a clear fallback for using your own subagents for any review task" (resolution: msg 7 supersedes the rack-only wording; SPEC001 at c1d85cb: "Correct the conflicting document itself") | `specs/001-categorical-research-language/plan.md:98` | Still requires review "through a fresh Chat On Steroids one-shot on rack before publication". The AGENTS.md and CONTRIBUTING.md wording now contradicts it. | yes | yes | holding | Give line 98 the same reviewer-invocation wording (rack, or a fresh independent subagent when rack is unavailable) |
| H2 | `tasks.md` T190 acceptance at c1d85cb: "Each box of the Acceptance section of #20 is met, with its evidence linked on #20." | #20 Acceptance box 1; `data/sage-functionality/*` at af083c8 | The box 1 evidence covers the 5f58add schema-1 build. No double-build identical-SHA-256 evidence exists for the committed af083c8 snapshot (17.6 MB, 130,945 rows). T190 is not shown to be finished. | yes | yes | holding | Run README steps 0–3 twice at af083c8, compare the SHA-256 of every file, and link the result from #20 box 1 |
| H3 | `POLICY.NO_TYPE_ESCAPE` (policy-index); bespoke-software-policy, "NOT Excluded: Type-Erasure and Compiler-Evasion Constructs" | `scripts/sage_inventory_consolidate.py` (e.g. lines 66–69, 83, 102–103, 186–189) | basedpyright reports 44 `reportExplicitAny`, 55 `reportAny` and 1 `reportUnnecessaryCast`. The observer module is imported as `Any`, and observer bindings and index entities are `dict[str, Any]` behind `cast`. | yes | yes | holding | Import the observer's declared functions directly and give its bindings, the index entities and the census input TypedDicts checked at load. Remove the casts. |
| D1 | frontier-simplify-review: "a check or a test \| it can fail while the software is correct \| `metatest`" | `scripts/sage_inventory_consolidate.py` `check`, last block | Asserts `complete is False and files_unknown > 0`, but the build hard-codes `"complete": False`. The check tests a constant, not the rule that unreconciled files block a completeness claim. | no | yes | debt | Assert `not complete or (files_unknown == 0 and runtime != pending)`, or a `debt.md` row |
| D2 | Owner msg 10: "It would be a massive, massive waste to reinvent it" | #20 Requirements, Sources bullet | The sentence "A thin adapter … does not re-enumerate what they already enumerate" sits beside an observer pass that re-parses every `.py`/`.pyx` file lean-sage-port already indexed (65,000+ rows asserted by both). It is existing tooling, but the sentence misdescribes the design. | no | no | debt | Reword: the observer supplies fields the index lacks (bindings, receivers, dispatch owners, overloads, manifest) |

## Conclusion

The table has three holding findings (H1, H2, H3), so work remains for the author: **tasks_appended**. D1 and D2 are debt: close them with a short edit or record them in `debt.md`.
