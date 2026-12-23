# Repository scripts

- `check_version_links.py`: validates the 149 category-version links against
  the committed derived `specs/001-categorical-research-language/formal-version-projection.json`
  and, with `--formal-checkout`, against the exact pinned `lean-categories`
  `downstream-owners.md`. `--write-projection` regenerates the derived view;
  `--self-test` runs retained negative controls.
- `check_core_dependencies.py`: validates `core-dependencies.dot`, its
  SVG rendering and task-prerequisite reachability, including retained
  negative controls for a wrong dependency edge.
- `sage_functionality_inventory.py`: versioned raw Sage source/runtime
  observer for the existing #20 inventory programme. It records a pinned
  source manifest, explicit exclusions, stable source-binding IDs, Cython/AST
  declarations, constructions, runtime observations and explicit
  aliases/inheritance/unknown relations; it binds engine/import origins and
  installed artifacts and refuses an inconsistent tuple. It records no
  mathematical classification.
- `sage_engine_identity.py` and `sage_source_identity.py`: correlate the
  observer and the registered leaf launch with actual interpreter/import
  origins, immutable source revision/content hashes and installed artifacts;
  mismatched source trees or shadow Sage packages are rejected controls.
- `sage_inventory_raw.py`: raw vendored observation helpers without category
  interpretations or hard-coded paths/counts.
- `build_sage_classification.py`: builds the versioned mathematical and
  construction classification artifacts under
  `data/sage-functionality/classification-v1/` from the pinned inventory and
  curated rulings/formal questions; it does not read retired research
  manifests or PR branches.
- `check_sage_parity.py --self-test`: focused fixtures and retained negative
  controls for source parsing, drift/diff, source/engine identity, snapshot
  structure, module-neighbourhood observations and construction
  classification coverage.
- Schema, ID rules, identity admission, completeness blockers, fixtures and
  regeneration commands are documented in `data/sage-functionality/README.md`;
  classification scope and remaining gaps are documented in
  `data/sage-functionality/classification-v1/README.md`. #21/#23 classification
  and #22 execution remain at their existing owners; see
  `specs/001-categorical-research-language/category-versions.md`.
