# Sage functionality inventory (T190, #20)

The inventory consolidates the Sage enumerations that already exist in the
owner's repositories. It is built by `scripts/sage_inventory_consolidate.py`,
a thin adapter that joins their rows; every parse is done by an existing tool
(the lean-sage-port scanner and the vendored raw observer). It records source facts only: no mathematical meaning, route
or category correspondence (those belong to T191 and T192).

## Sources and their Sage versions

Each source keeps the Sage version it enumerates, as provenance. Rows from
sources at different versions are joined by ID. The inventory is static
analysis of the pinned source, its docstrings and the stubs; it launches no
Sage. A member that its class only inherits is resolved statically: the
build walks the class's bases, as the source, the index and the stubs name them
(through the module's import, alias and value bindings), and records the first
base definition as an `inherited-from` relation with status `inherited`.
`__classcall__` and `__classcall_private__`, the construction entry points of
Sage's `ClasscallMetaclass` (`Modules(K)` calls `Modules.__classcall_private__`),
are recorded as constructor methods, like `__init__`, not as private helpers.

Every row that no source binding defines is then decided from the source
alone, in this order: a row in an excluded file is `excluded`; a module the
checkout does not contain, or a module-level name its parsed source does not
bind, is `absent` (asserted only by the sources that list it, usually
sage-stubs); a name bound by a `from M import *` is `reexported` (relation
`reexport-of`); a member that a base class defines is `inherited`, including
a Python built-in base (`builtins:object.__init__`); a member of a class under
`CategoryObject`, `Element`, `Map` or `Category` that a category's
`ParentMethods`, `ElementMethods`, `MorphismMethods` or `SubcategoryMethods`
defines is `category-provided`, with each defining category class as a
`category-candidate` relation (the source decides that the attribute lookup
goes through the category; which candidate a given parent's category chain
reaches depends on that parent's category); a member that the class and its
bases do not define is `absent`. A row stays `unknown` only where the source
does not decide it: the class answers attribute lookup with its own
`__getattr__` or `__getattribute__`, or a base does not resolve.

| Source | Repository | Sage version | Contribution |
| --- | --- | --- | --- |
| `lean-sage-port` | dzackgarza/lean-sage-port, `tools/inventory` (`sage-inventory index`) | 11.0.beta5 (`c00171e`) | base rows: every class, module-level function and method of `src/sage` `.py` (ast) and `.pyx` (Cython parser), with line, bases and doctest count |
| `sage-stubs` | dzackgarza/sage-stubs | 11.0.rc0 | signatures (`stub_signatures`, read by the raw observer's Python pass) and names the source index does not list (inherited overrides, Cython declarations, stub-only aliases) |
| `source-observer` | dzackgarza/cas-dsl, `scripts/sage_functionality_inventory.py` `source_observations` (vendored from research PR 278) | 11.0.beta5 (`c00171e`), the same checkout as the index | the file manifest with exclusions and parse diagnostics; `.pxd`/`.pxi` declarations, lazy imports, import, alias, value and attribute bindings; every overload with its signature, receiver and dispatch owner; the functorial-construction candidates |
| `research-categories-10.9` | dzackgarza/research, `writing/data/sage-source-audit-10.9/` | 10.9 (`686dc1a`) | `category_census` on the 222 category classes; axioms, aliases and the 17 functorial constructions in `categories-10.9.json` |
| `research-lattice-checklist` | dzackgarza/research, `references/lattice-engines/method-inventories/sage_methods_checklist.md` | not recorded | `lattice_checklist` (doctest-tested or not) on the curated lattice and quadratic-form methods |

`sources.json` records the exact repository revision, Sage version and
commit, file hash and row counts of every source, and the totals.

## Files

- `inventory.jsonl.gz`: one JSON object per row, sorted by `id`.
- `categories-10.9.json`: census metadata, functorial constructions, axioms and aliases.
- `files.jsonl.gz`: the manifest of `src/sage` (`.py`, `.pyx`, `.pxd`, `.pxi`):
  path, SHA-256, status, the exclusion reason and the parse diagnostic. The status is
  `parsed`, `excluded` (with the reason; `c-extern-declarations` for a `.pxd` made only of
  `cdef extern from` blocks) or `parsed-in-includers` (a template `.pxi` that does not parse
  alone; `included_by` names the files that include it, whose parse covers it); `unknown`
  would mark a file that none of these decides.
- `constructions.json`: the observer's functorial-construction class candidates, functor tags
  and attachments with their raw and normalized spellings, at 11.0.beta5.
- `checklist-unmatched.json`: checklist items with no row at their module
  and class. Most are methods a class inherits (for example `IntegerLattice.LLL`),
  or that its category attaches through `ParentMethods`/`ElementMethods`.
- `sources.json`: provenance and totals.

## Row schema and ID rule

The ID is `<module>:<qualified name>`, the ID that lean-sage-port and the
research census already use, for example
`sage.modules.free_module:FreeModule_generic.rank`. A bare name never merges
rows across modules or classes: `sage.misc.functional:rank` and
`sage.modules.free_module:FreeModule_generic.rank` are separate rows. Repeated
definitions of one qualified name (overloads, conditional definitions) are one
row; every definition is kept in `bindings` and every stub signature in
`stub_signatures`.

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
| `bindings` | each definition the raw observer found: kind, overload, source path, line, column, signature, receiver, dispatch owner, status, exclusion, details, observer ID |
| `paths`, `receivers`, `dispatch_owners`, `exclusions` | the distinct values over `bindings` |
| `relations` | explicit `inherits`, `inherited-from`, `alias-of`, `lazy-import-of`, `import-of`, `cimport-of` (a compile-time `cimport`, excluded as `compile-time-cimport`), `reexport-of`, `category-candidate`, `value-of` and `attached-value` relations |
| `status`, `diagnostics` | `source-observed`, `excluded` (all definitions excluded, or the file excluded), `inherited` (no definition of its own; its class's bases define it, named by `inherited-from`), `category-provided` (no definition in the class or its bases; the category framework supplies it, candidates named by `category-candidate`), `reexported` (bound by a star import, named by `reexport-of`), `absent` (the 11.0.beta5 source does not define it; the diagnostic names who asserts it) or `unknown` (the source leaves it to a dynamic `__getattr__`/`__getattribute__` or an unresolved base, with the reason). `sources.json` counts each static decision under `static_resolution` |
| `content_sha256` | SHA-256 of the row's canonical JSON without this field |

## Regeneration

```sh
# 0. The source repositories at the revisions recorded in sources.json
git clone https://github.com/dzackgarza/lean-sage-port && git -C lean-sage-port checkout 22821f818482e6592e2025bb055e0dcee7babee5
git clone https://github.com/dzackgarza/sage-stubs && git -C sage-stubs checkout b61d0b7ab9db47558f238d78f602e86476aeefec
git clone https://github.com/dzackgarza/research && git -C research checkout 06cc28e5a7007acbd54b70033956b319e4ddf562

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

# 3. Consolidate (from the cas-dsl root); uv provides the pinned Cython and Cyclopts named in the script metadata
uv run --script scripts/sage_inventory_consolidate.py build \
  --lsp-index lsp-index --lsp-repo lean-sage-port --sage-source sage-src \
  --stubs sage-stubs --stubs-sage-version 11.0.rc0 \
  --census research/writing/data/sage-source-audit-10.9/sagemath-10.9-category-inventory.json \
  --checklist research/references/lattice-engines/method-inventories/sage_methods_checklist.md
```

Steps 0 to 3 check out the source revisions recorded in `sources.json`;
the build is then deterministic and reproduces these files byte for byte.

## Fixtures

`uv run --script scripts/sage_inventory_consolidate.py check` (part of
`just test-commit`) checks the #20 fixtures against the committed files: a method, a
free function and their collision (`FreeModule_generic.rank` and
`sage.misc.functional:rank`), a constructor, an alias, a lazy import, an overload
collision (`sage.arith.misc:CRT_list`), every 10.9 census construction class among the
current candidates, the 10.9 anchors (17 constructions, 193 declaration rows, 148
attachments, 74 categories), both spellings of `functorial construction`, a version
change (added, removed, signature- and owner-changed rows), a statically inherited
member (`AskeyWilsonAlgebra.monomial` from `CombinatorialFreeModule.monomial`), the
static resolution (the excluded cimport `sage.matrix.matrix_dense:matrix`,
`ode_system.__init__` inherited from `builtins:object.__init__`,
`pAdicZZpXElement.lift_to_precision` provided by
`CompleteDiscreteValuationRings.ElementMethods`, the star re-export
`sage.all_cmdline:RealNumber`, the stub-only `BlockDesign.arc` as absent,
`Sequence_generic.__getslice__` left unknown by its `__getattr__`), the manifest
(`CA_template.pxi` parsed in its includers, `triangulation/data.pxd` excluded as C
extern declarations, no file unknown), the
module neighbourhood from the source (`Modules.super_categories` and
`VectorSpaces.super_categories`; `Modules.__classcall_private__`, the `Modules(K)` →
`VectorSpaces(K)` dispatch entry point; `VectorSpaces.__classcall_private__` with its
field parameter `K`; the `MatrixSpace` constructor, whose square case takes the category
`Algebras(base)`), the completeness rule (`complete` and `completeness_blocked_by` in
`sources.json` follow from the snapshot's unknown files and unknown rows by the same
function the build uses), and
the absence of any classification field.

## Drift

A new Sage version gives a new snapshot. `python3
scripts/sage_inventory_consolidate.py diff OLD.jsonl.gz NEW.jsonl.gz` lists
added and removed rows and rows whose kind, bases, signatures, dispatch owners,
receivers or status changed. The
10.9 census stays as its own source, a separate regression.
