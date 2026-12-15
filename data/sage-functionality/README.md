# Sage functionality observation snapshots

This directory is the versioned raw-observation destination of the existing
[#20 Sage inventory programme](https://github.com/dzackgarza/cas-dsl/issues/20) and the
[#19 parity programme](https://github.com/dzackgarza/cas-dsl/issues/19). It
records observed Sage source declarations and runtime bindings only. It does
not assign mathematical meaning, catalogue identities, routes, supported
domains, classifications or execution outcomes; those are owned by
[#21](https://github.com/dzackgarza/cas-dsl/issues/21),
[#23](https://github.com/dzackgarza/cas-dsl/issues/23) and
[#22](https://github.com/dzackgarza/cas-dsl/issues/22).

## Current snapshot

`tuple.json` records the observed tuple: Sage 11.0.beta5 at source commit
`6152ff51090be37e6bf503cc062bc9d7e1ca0f6c`, Python 3.14.10, interpreter
`/sage/.venv/bin/python3`, source root `/sage/src`, the installed distribution
versions, and `source_dirty: true`. The dirty flag is part of the observation;
this snapshot is not a clean-environment completeness claim.

Regenerate with the selected pinned Sage interpreter:

```sh
PYTHONPATH=scripts /sage/.venv/bin/python3 scripts/sage_functionality_inventory.py \
  --source-root /sage/src --out data/sage-functionality
PYTHONPATH=scripts /sage/.venv/bin/python3 scripts/sage_source_identity.py \
  --source-root /sage/src \
  --snapshot data/sage-functionality/sage-11.0.beta5-6152ff51090b
```

The observer imports Sage only after persisting the source manifest; it records
compiler/parser failures as `unknown` rather than deleting declarations.

## Schema and stable identities

- `source-files.jsonl.gz`: every `.py`, `.pyx`, `.pxd` and `.pxi` path under
  `sage/`, its SHA-256, exclusion class and parse status. Test, documentation
  and build machinery are explicit exclusions.
- `source-bindings.jsonl.gz`: one row per parsed source binding with
  `source_path`, `qualified_binding`, `kind`, overload `ordinal`, line/column,
  signature details, receiver, dispatch owner, exclusion and status. The
  stable `id` is the SHA-256 of the compact JSON array
  `[source_path, qualified_binding, kind, ordinal]`. Name equality never merges
  rows; aliases and runtime attachments remain explicit rows/relations.
- `runtime-modules.jsonl.gz`: per-module runtime observations of public
  bindings, owner, argument spec, source path/line where available, and
  diagnostics. Missing or failed observations stay `unknown`.
- `runtime-source-files.jsonl.gz`, `runtime-binding-relations.jsonl.gz` and
  `runtime-only-bindings.jsonl.gz`: byte-identical source correlation and
  explicit unresolved, ambiguous, alias/inheritance and runtime-only relations.
- `source-runtime-relations.jsonl.gz`: source-to-runtime reconciliation using
  exact source coordinates, with unresolved cases retained.
- `constructions.json`: raw source construction candidates/attachments and the
  loaded functorial-construction subclass sample. It is not a mathematical
  classification.
- `category-runtime-sample.json`: the `category_sample()` instance probe.
- `counts.json` and `source-identity-counts.json`: observed status totals.
  Unresolved and `unknown` entries prevent a completeness claim.

## Observed unresolved limits

The retained snapshot has thousands of unresolved runtime-alone and source
matching rows, plus `unknown` parser/module entries and explicit exclusions.
No output asserts a Sage-category to catalogue-category bijection, and no row
here is a parity claim. A later clean-tuple regeneration, fixture set and
classification/execution accounting remain required by #20–#23.
