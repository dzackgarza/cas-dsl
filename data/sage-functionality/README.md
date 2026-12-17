# Sage functionality inventory (T190, #20)

The inventory consolidates the Sage enumerations that already exist in the
owner's repositories. It is built by `scripts/sage_inventory_consolidate.py`,
a thin adapter that joins their rows; it parses nothing that an existing tool
already parses. It records source facts only: no mathematical meaning, route
or category correspondence (those belong to T191 and T192).

## Sources and their Sage versions

Each source keeps the Sage version it enumerates, as provenance. Rows from
sources at different versions are joined by ID. Reconciliation against the
running registered engine is a later verification step: run
`scripts/sage_functionality_inventory.py` there and reconcile its bindings
with these rows by module and qualified name, which yields the small set of
renames, deprecations and removals. It is not a precondition of this inventory.

| Source | Repository | Sage version | Contribution |
| --- | --- | --- | --- |
| `lean-sage-port` | dzackgarza/lean-sage-port, `tools/inventory` (`sage-inventory index`) | 11.0.beta5 (`c00171e`) | base rows: every class, module-level function and method of `src/sage` `.py` (ast) and `.pyx` (Cython parser), with line, bases and doctest count |
| `sage-stubs` | dzackgarza/sage-stubs | 11.0.rc0 | signatures (`stub_signatures`) and names the source index does not list (inherited overrides, Cython declarations, stub-only aliases) |
| `research-categories-10.9` | dzackgarza/research, `writing/data/sage-source-audit-10.9/` | 10.9 (`686dc1a`) | `category_census` on the 222 category classes; axioms, aliases and the 17 functorial constructions in `categories-10.9.json` |
| `research-lattice-checklist` | dzackgarza/research, `references/lattice-engines/method-inventories/sage_methods_checklist.md` | not recorded | `lattice_checklist` (doctest-tested or not) on the curated lattice and quadratic-form methods |

`sources.json` records the exact repository revision, Sage version and
commit, file hash and row counts of every source, and the totals.

## Files

- `inventory.jsonl.gz`: one JSON object per row, sorted by `id`.
- `categories-10.9.json`: census metadata, functorial constructions, axioms and aliases.
- `checklist-unmatched.json`: checklist items with no row at their module
  and class. Most are methods a class inherits or receives at runtime
  (for example `IntegerLattice.LLL`); the runtime reconciliation resolves them.
- `sources.json`: provenance and totals.

## Row schema and ID rule

The ID is `<module>:<qualified name>`, the ID that lean-sage-port and the
research census already use, for example
`sage.modules.free_module:FreeModule_generic.rank`. A bare name never merges
rows across modules or classes: `sage.misc.functional:rank` and
`sage.modules.free_module:FreeModule_generic.rank` are separate rows. Repeated
definitions of one qualified name (overloads, conditional definitions) are one
row; their stub signatures are all kept.

| Field | Meaning |
| --- | --- |
| `id`, `module`, `qualname` | ID and its parts |
| `kind` | `class`, `function` or `method` |
| `public` | no component of the qualified name starts with `_` |
| `sources` | the sources that assert the row |
| `source_line`, `bases`, `doctests` | from lean-sage-port, where it lists the row |
| `stub_signatures` | from sage-stubs, where it lists the row |
| `category_census` | role, implementation kind, defining relation, axiom, functorial construction and source location, from the 10.9 census |
| `lattice_checklist` | `tested`, from the lattice checklist |

## Regeneration

```sh
# 1. Sage source at the lean-sage-port baseline commit (sparse, no blobs until needed)
git clone --filter=blob:none --no-checkout https://github.com/sagemath/sage sage-src
git -C sage-src sparse-checkout set src/sage src/doc/en/reference build/pkgs
git -C sage-src checkout c00171e47d6e68d8148d7ee10c4dd77b71a97662

# 2. lean-sage-port's own index of that checkout
cat > baseline.yaml <<YAML
checkout: $PWD/sage-src
paths:
  source: src/sage
  manual: src/doc/en/reference
  packages: build/pkgs
  version: src/sage/version.py
YAML
(cd lean-sage-port/tools/inventory && uv run --locked sage-inventory index "$OLDPWD/baseline.yaml" "$OLDPWD/lsp-index")

# 3. Consolidate (from the cas-dsl root)
python3 scripts/sage_inventory_consolidate.py build \
  --lsp-index lsp-index --lsp-repo lean-sage-port \
  --stubs sage-stubs --stubs-sage-version 11.0.rc0 \
  --census research/writing/data/sage-source-audit-10.9/sagemath-10.9-category-inventory.json \
  --checklist research/references/lattice-engines/method-inventories/sage_methods_checklist.md
```

With the source revisions in `sources.json`, the build is deterministic: it
reproduces these files byte for byte.

## Drift

A new Sage version gives a new snapshot. `python3
scripts/sage_inventory_consolidate.py diff OLD.jsonl.gz NEW.jsonl.gz` lists
added and removed rows and rows whose kind, bases or signatures changed. The
10.9 census stays as its own source, a separate regression.
