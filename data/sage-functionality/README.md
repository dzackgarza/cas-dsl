# Sage functionality inventory

This directory is the versioned raw-observation and classification owner for
the [#19 parity programme](https://github.com/dzackgarza/cas-dsl/issues/19) and
its existing children [#20 inventory](https://github.com/dzackgarza/cas-dsl/issues/20),
[#21](https://github.com/dzackgarza/cas-dsl/issues/21) / [#23](https://github.com/dzackgarza/cas-dsl/issues/23)
classification and [#22 execution](https://github.com/dzackgarza/cas-dsl/issues/22).
The raw observer records source and runtime facts only; classification lives
under [classification-v1/](classification-v1/README.md). Execution is not
claimed or delivered here.

## Pinned snapshot

The committed snapshot is `sage-11.0.beta5-de9e0b233fe5`. It is bound to the
actual Sage installation in the research container `sage-research`:

- Sage `11.0.beta5`, CPython `3.14.10`, interpreter `/sage/.venv/bin/python3`.
- Immutable source revision `de9e0b233fe5abb0a4f885e28ea1f4dc2b3e1d08`, the
  image's `org.opencontainers.image.revision` label, whose `src/sage` tree
  matches the installed artifacts byte-for-byte on every paired maintained
  source file. The later `/sage/src` working tree at `6152ff` differs from the
  installed artifacts (7 source files and a deleted `sage/misc/sphinxify.py`);
  it is not the pinned source identity and must not be silently paired with
  this installation.
- Installed Sage root `/sage/.venv/lib/python3.14/site-packages/sage`.
- Registered leaf launch facts: the actual `leaves.json` backend command
  (`python3` + `backends/sage_backend.py`) and its `engine_python.require_engine`
  import-first/fallback behavior were probed; the probe records the actual
  interpreter/import origins for `sage`, `sage.all`, `sage.categories` and the
  engine module. The tuple is admitted only when the observer and registered
  launch agree on interpreter/import origins and all origin paths are under the
  expected installed root. A shadow Sage package outside `/sage/.venv` or a
  source tree with the same recorded version but different/missing content is
  rejected (exit status 2 and `counts.json` records
  `completeness.status = "refused-inconsistent-tuple"`).

`tuple.json` records the observed tuple, source and installed content digests,
the engine observation/probe, distribution versions (deduplicated, sorted) and
identity admission reasons. `identity.json` is the same identity evidence
split for inspection.

Regenerate in a clean pinned environment, first extracting the immutable source
tree (or using a clean checkout at that revision) and using the pinned
interpreter and actual leaves checkout:

```sh
git -C /path/to/pinned/sage repo archive de9e0b233fe5abb0a4f885e28ea1f4dc2b3e1d08 src/sage | tar -x -C /tmp/sage-source
PYTHONPATH=scripts /sage/.venv/bin/python3 scripts/sage_functionality_inventory.py \
  --source-root /tmp/sage-source/src \
  --out data/sage-functionality \
  --source-git-repo /path/to/pinned/sage \
  --source-commit de9e0b233fe5abb0a4f885e28ea1f4dc2b3e1d08 \
  --source-git-path src/sage \
  --leaf-root /path/to/lean-cas-dsl-leaves
```

`--runtime-only` resumes only the runtime stage of an existing versioned
snapshot; `--skip-runtime` is useful while checking source/identity fixtures.
The full command performs source hashing, available Cython/AST parsing, runtime
module observation and relation reconciliation deterministically; no timestamps
or temporary paths are written as tuple identity.

## Schema and stable identities

- `source-files.jsonl.gz`: every `.py`, `.pyx`, `.pxd` and `.pxi` maintained
  source file under `sage/`, including files missing from a dirty worktree.
  Fields include path, SHA-256, size, extension, explicit exclusion class,
  `tracked_in_commit`, `matches_commit`, `source_relation`, parse status,
  parse diagnostic (if any), declarations count and installed artifact
  relation. Test, doctest, documentation and build machinery are explicit
  exclusions; `sage/misc/sphinxify.py` is explicitly documented as
  documentation machinery. Missing or changed maintained files block source
  identity.
- `installed-artifacts.jsonl.gz`: the installed artifact manifest (source
  suffix files carry SHA-256; compiled/data artifacts carry path/size), with
  the source-to-installed relation. Generated installed extras are classified
  explicitly: namespace `__init__.py` markers, generated
  `sage/ext/interpreters/*`, generated `sage/config.py`, and test copy
  `sage/conftest.py`; any other extra source file is
  `unreconciled-installed-extra`. `.pxi` source templates and excluded
  machinery are explicitly marked not installed rather than treated as
  missing matched files.
- `source-bindings.jsonl.gz`: one row per parsed declaration/binding with
  `source_path`, `module`, `qualified_binding`, `kind`, `overload` ordinal,
  line/column, signature details, receiver, `dispatch_owner`, exclusion/status,
  details, and raw construction spelling flags where present. The stable ID is
  the SHA-256 of the compact JSON array
  `[source_path, qualified_binding, kind, ordinal]`; name equality never merges
  rows. `.py` files are parsed with Python `ast`; `.pyx`/`.pxd`/`.pxi` files
  are parsed with the Cython compiler parser (`Context.parse`), never regex.
  Parser failures remain `unknown` with diagnostic, never absent.
  Public binding status vs explicit exclusion (`non-public-helper`,
  `test-machinery`, `documentation-machinery`, `build-machinery`) is recorded
  per row; excluded rows are retained.
- `constructions.json`: `defined_constructions` (normalized construction
  families with loaded classes and raw spellings), `construction_classes`
  (class/receiver/parameters/signature/coordinates/returned construction
  candidates), `source_tags` (`_functor_category` values with raw source
  expression), `source_attachments` (raw spelling and `category_of` rows), and
  `loaded_construction_classes` from `FunctorialConstructionCategory`
  subclasses. Both `functorial construction` and `functorial_construction` are
  normalized while the raw spelling is retained; a spelling fixture cannot
  empty `defined_constructions`. The pinned runtime has the historical
  construction-class anchor of 17 loaded classes; its source class/attachment
  counts and category sample are recorded explicitly and compared with the
  historical #20 anchor in [classification-v1/README.md](classification-v1/README.md).
- `runtime-modules.jsonl.gz`: per-module status, normalized installed file,
  observed file, binding count and diagnostic; failed module imports stay
  `unknown`.
- `runtime-binding-relations.jsonl.gz` and
  `runtime-only-bindings.jsonl.gz`: explicit runtime observations with
  runtime module/binding, owner, object qualname/module, argspec, source
  path/line, local/origin stable IDs and relation status
  (`exact-definition`, `observed-alias-or-inheritance`,
  `ambiguous-definition`, `unresolved`, `unknown`,
  `observed-source-outside-manifest`). Runtime-only/inherited bindings are
  retained as explicit relations.
- `runtime-source-files.jsonl.gz`: observed runtime source files mapped to
  manifest paths with observed/source SHA-256 and byte-identical/content
  mismatch/outside-manifest status.
- `category-runtime-sample.json`: the `category_sample()` runtime sample; it is
  a sample, not the denominator, and no category bijection is asserted.
- `counts.json`: status counts and `completeness` with `claim_allowed`,
  `status`, and explicit `blockers`. Unreconciled files, unresolved/unknown
  runtime bindings and unknown runtime modules block any completeness claim.
  This snapshot's blockers are listed there rather than being hidden; an
  incomplete inventory is still useful evidence but is not a complete parity
  claim.

## Fixtures and controls

`python3 scripts/check_sage_parity.py --self-test` (or the pinned Sage
interpreter with Cython available) checks:

- method, free function, constructor, alias, overload collision, both
  functorial-construction spellings and the real `rank(x)` versus
  `FreeModule_generic.rank()`/`EnumeratedSets.ParentMethods.rank` name
  collision in `tests/sage-functionality/fixtures/source_tree/`;
- Cython `.pyx`/`.pxd` parser fixtures when Cython is available;
- added/removed/signature-changed and owner-changed drift rows in
  `tests/sage-functionality/fixtures/version_change/`;
- clean source/installed acceptance plus mutated-source and mutated-installed
  rejection at the same recorded version;
- shadow-Sage rejection and registered launch resolver observation on the
  actual leaf helper (`tests/sage-functionality/fixtures/leaf_fixture/` and the
  actual leaf checkout when present);
- snapshot identity admission, unique stable IDs, explicit dispositions,
  construction enumeration and completeness-blocker refusal;
- classification schema, exact-host/module-neighbourhood assertions and
  complete construction accounting.

No output asserts a Sage-category to catalogue-category bijection, and no raw
observer output supplies mathematical classification. The inventory remains
raw source/runtime evidence for the classification layer and #22 execution.
