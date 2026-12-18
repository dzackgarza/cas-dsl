# Review not converged

After three contribution reviews (review-1.md, review-2-report.md, review-3-report.md), one
holding finding remained open. It is closed by the owner's message 12 in request.md.

| Finding | Owner | Record |
| --- | --- | --- |
| Review 3 H1: #20 Acceptance boxes 5 and 6 (engine identity, module neighbourhood) are not met; the reviewer asks for them under T190, or a `speckit-flow block` | ~~Open task T194 (`tasks.md`, unit `sage-runtime-reconciliation`), prerequisite of T191 and T192, owning issue #20 boxes 5 and 6~~ T190, closed on 2026-12-18 | ~~The boxes need the registered leaf launch in the shared research image `ghcr.io/dzackgarza/sage:develop`. This session has no Sage runtime, and its network settings refuse the image's blob host (`pkg-containers.githubusercontent.com`). The owner's message 7 in request.md ("A task can be routing into another repo to do or plan an entire feature") makes a needed step a task that routes to it rather than a block, so the step stays T194, run on the rack, and T191/T192 wait on it. Boxes 5 and 6 stay unticked on #20, and T190 stays unchecked in `tasks.md` until they are met.~~ The owner's message 12 settles that the inventory is static analysis of the documented source and needs no running Sage. T194 is removed, and T191 and T192 no longer list it. Box 6 (module neighbourhood) is met statically: the `check` fixture asserts, from the source rows, both `super_categories` methods, the `Modules(K)` → `VectorSpaces(K)` dispatch entry point `Modules.__classcall_private__`, the field parameter `K` of `VectorSpaces.__classcall_private__` and the `MatrixSpace` constructor, whose square case takes the category `Algebras(base)`. Box 5 (engine-identity controls) asked to identify a launched engine; the static inventory launches none, and its source identity is the commit and per-file SHA-256 recorded in `sources.json`, so the box is struck on #20 as unfounded. The members that the runtime step was to resolve are resolved statically through their classes' source bases (`inherited-from`). |

## Rebuild evidence after closing H1

Two builds through `uv run --script scripts/sage_inventory_consolidate.py build` from the
revisions in `sources.json` (schema 3: static inheritance, constructor entry points, no runtime
field) are byte-identical to each other and to the committed files. Rows by status:
82,092 source-observed, 45,063 excluded, 446 inherited, 3,344 unknown.

```
5b576805d1fe8817b7e4bc35969bf456ea778cb4c6c67404c988e688132e2b1e  categories-10.9.json
3718cd2c72db4e283aa2841882da046668b3aa224951d24d2eff4f231f3e67f6  checklist-unmatched.json
fddfd28c0a702aab2fac18035ee5ebc03733f63ae5585ffa5dfa08a75d9c063b  constructions.json
e7798aede941c61ce3cf4aa3e3fbdd9695b7d360cc2b4ac805fc34e7803b574f  files.jsonl.gz
735f54ad982b60a7acbef277894174fff21472f0ebad1fd7f6ac44466e1aa099  inventory.jsonl.gz
445dd38f38a2b0c641112ad3b087ee834c8b5642a5edba522d7ca5c569f60f09  sources.json
```

## Static resolution of the unknown rows (2026-12-18)

The coordinator's note of 2026-12-18 07:35 asked that every unknown row the Sage source decides
be resolved statically. The 3,344 unknown rows above came from three causes: files the observer
did not parse (template `.pxi` files, a C extern `.pxd`), `cimport` names that bound
nothing (so Cython bases such as `pAdicExtElement` did not resolve, and 4,847 rows were named
after cimported module paths), and members that the category framework supplies
(`CategoryObject.__getattr__` and `Element.__getattr__` look them up in the category's
`ParentMethods`/`ElementMethods`). The build now records cimports as excluded bindings with a
`cimport-of` relation, marks templates as parsed in their includers, resolves fully qualified and
relative base names, and decides each remaining row from the source (data README, Row schema).
0 files and 8 rows stay unknown; the 8 are members that a class's own `__getattr__` or
`__getattribute__` answers (`LazyFieldElement`, `Sandpile`, `Sequence_generic`), which the
source does not decide. Rows by status: 77,095 source-observed, 51,593 excluded, 719 inherited,
237 category-provided, 1 reexported, 2,251 absent, 8 unknown (131,904 rows). Spot checks of
absent rows against the source: `NefPartition.projection`, `BlockDesign.arc` (defined only
on `BalancedIncompleteBlockDesign`), `hilbert_polynomial`, `BQFClassElement`, the cdef enum
`expansion_mode`. Three builds are byte-identical to each other and to the committed files:

```
5b576805d1fe8817b7e4bc35969bf456ea778cb4c6c67404c988e688132e2b1e  categories-10.9.json
3718cd2c72db4e283aa2841882da046668b3aa224951d24d2eff4f231f3e67f6  checklist-unmatched.json
fddfd28c0a702aab2fac18035ee5ebc03733f63ae5585ffa5dfa08a75d9c063b  constructions.json
68fcfe9014cce2b20e710d5ac563f917469ae9ddc4718c5ca05e66f28d5b3cd7  files.jsonl.gz
8d3359ee8069d34d923f4c70cf483274f79f432b3588e081bc28e3e596b0c789  inventory.jsonl.gz
1a70628b4c9e63b321b2fa110aa2ca880387e447a70004a95300a8cb5f1b608d  sources.json
```
