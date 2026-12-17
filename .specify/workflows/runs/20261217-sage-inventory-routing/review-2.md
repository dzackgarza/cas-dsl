# Review 2

Reviewer: fresh independent subagent `a3c980723d4701437` (reviewer-invocation fallback; the
rack service is not available in this session), with the contribution-alignment reviewer
prompt and review-1.md listed as the earlier report. Verdict: tasks_appended.

## Findings table (transcribed; the complete returned report is review-2-report.md)

| ID | Source | Location | Finding | Outcome | Consequence | Class | Correction |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | Owner msg 7; SPEC001 at c1d85cb: "Correct the conflicting document itself" | `specs/001-categorical-research-language/plan.md:98` | Still requires review "through a fresh Chat On Steroids one-shot on rack before publication"; contradicts AGENTS.md and CONTRIBUTING.md. | yes | yes | holding | Give line 98 the reviewer-invocation wording |
| H2 | `tasks.md` T190 acceptance at c1d85cb: "Each box of the Acceptance section of #20 is met, with its evidence linked on #20." | #20 box 1; `data/sage-functionality/*` at af083c8 | Box 1 evidence covers the 5f58add build; no double-build identical-SHA-256 evidence for the af083c8 snapshot. | yes | yes | holding | Run README steps 0-3 twice, compare SHA-256 of every file, link from #20 box 1 |
| H3 | `POLICY.NO_TYPE_ESCAPE`; bespoke-software-policy "NOT Excluded: Type-Erasure and Compiler-Evasion Constructs" | `scripts/sage_inventory_consolidate.py` | basedpyright: 44 reportExplicitAny, 55 reportAny, 1 reportUnnecessaryCast; observer imported as `Any`, bindings and entities `dict[str, Any]` behind `cast`. | yes | yes | holding | Typed records checked at load; remove the casts |
| D1 | frontier-simplify-review `metatest` | `check`, last block | Asserts `complete is False`, but the build hard-codes it; tests a constant, not the rule. | no | yes | debt | Assert the rule |
| D2 | Owner msg 10 | #20 Sources bullet | "does not re-enumerate" misdescribes the observer pass that re-parses files the index covers. | no | no | debt | Reword: the observer supplies fields the index lacks |

The reviewer also judged review-1.md an incomplete review (skills unread; author's summary).
It read the automated-reviews skills from a public clone.

## Author's resolutions

- H1: `plan.md` line 98 names the reviewer invocation: a rack one-shot, or a fresh independent subagent when rack is unavailable.
- H2: two rebuilds from the recorded revisions, run with the corrected script, are byte-identical to each other and to the committed snapshot (SHA-256 below).
- H3: every JSON value from a file or from the observer passes a checked boundary (`as_json`, `obj`, `objs`, `text`, `integer`, `boolean`, `texts`); rows, stubs, build arguments and diffs are TypedDicts; the observer's functions are bound once to declared callable types. `basedpyright`: 0 errors, 0 warnings. `ruff`: clean.
- D1: the build computes `complete` from the unknown files, unknown rows and runtime status; `check` asserts the rule (`completeness_claim_holds`) on the snapshot and rejects a synthetic claim with an unknown file and a pending runtime.
- D2: #20 Sources bullet reworded.

## Rebuild evidence

Builds A and B, both run as `data/sage-functionality/README.md` steps 0-3 into separate directories:

```
5b576805d1fe8817b7e4bc35969bf456ea778cb4c6c67404c988e688132e2b1e  categories-10.9.json
3718cd2c72db4e283aa2841882da046668b3aa224951d24d2eff4f231f3e67f6  checklist-unmatched.json
767c7a4d90833183a6adff198287c29846b1e2e7d822aa00d8da481ab425953b  constructions.json
e7798aede941c61ce3cf4aa3e3fbdd9695b7d360cc2b4ac805fc34e7803b574f  files.jsonl.gz
79427ef1bafab61ab07ddd0c377b7e0ad601fe4f4934caebcd4f568dff40dd25  inventory.jsonl.gz
4bd1d7aac8ccffd125ba7437eb9c9d396aba35d340bc876f122dd6c38cae7f26  sources.json
```

A, B and the committed files have the same digest for every file.

Later changes after review 3: `check` no longer uses a synthetic claim (review 3, D2); see review-3.md.
