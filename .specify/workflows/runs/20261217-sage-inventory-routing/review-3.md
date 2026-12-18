# Review 3: author's resolutions

The reviewer's complete report is review-3-report.md. This is the third review of this kind,
so no fourth review is started; review-not-converged.md gives the owner of the open finding.

| ID | Resolution |
| --- | --- |
| H1 | ~~Not converged; owner in review-not-converged.md. In place: T191 and T192 now list T194 as a prerequisite, so classification again waits on the runtime facts; T194 names where it runs.~~ Closed on 2026-12-18 by the owner's message 12: the inventory is static analysis; box 6 is met by a static source fixture, box 5 is struck as unfounded, and T194 is removed (review-not-converged.md). |
| H2 | Corrected. The CLI is typed Cyclopts commands (PEP 723 metadata, run through `uv run --script`); the observer's four functions have a declared interface in `scripts/sage_functionality_inventory.pyi` and are imported directly. `vars()`, `BuildArgs`, the `Callable` casts and the argument casts are deleted. The remaining casts follow an `isinstance` guard. basedpyright in the script's own environment: 0 errors, 0 warnings. ruff: clean. |
| D1 | Corrected. `completeness_blockers` computes `completeness_blocked_by` from the unknown files (9), unknown rows (3,790) and runtime status; `complete` is its emptiness. |
| D2 | Corrected. The build and `check` use the same `completeness_blockers`; `check` asserts that the recorded claim and blockers follow from the snapshot's own counts. The synthetic dictionary is deleted. |
| D3 | Corrected. review-2-report.md and review-3-report.md hold the complete returned reports; review-1.md states that review 1's complete text was not retained. |

## Rebuild evidence after these changes

Two builds through `uv run --script scripts/sage_inventory_consolidate.py build` (Cython 3.3.1
from the script metadata) from the revisions in `sources.json` are byte-identical to each other
and to the committed files. Only `sources.json` changed from review 2's digests (the computed
`completeness_blocked_by`).

```
5b576805d1fe8817b7e4bc35969bf456ea778cb4c6c67404c988e688132e2b1e  categories-10.9.json
3718cd2c72db4e283aa2841882da046668b3aa224951d24d2eff4f231f3e67f6  checklist-unmatched.json
767c7a4d90833183a6adff198287c29846b1e2e7d822aa00d8da481ab425953b  constructions.json
e7798aede941c61ce3cf4aa3e3fbdd9695b7d360cc2b4ac805fc34e7803b574f  files.jsonl.gz
79427ef1bafab61ab07ddd0c377b7e0ad601fe4f4934caebcd4f568dff40dd25  inventory.jsonl.gz
0919fb9d39decec94b7cf5069397fe4bc74dba5704632ccadfde08bebbf17bdc  sources.json
```
