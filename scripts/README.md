# Repository scripts

- `check_version_links.py`: validates the 149 category-version links against
  the committed derived `specs/001-categorical-research-language/formal-version-projection.json`
  and, with `--formal-checkout`, against the exact pinned `lean-categories`
  version authority, by running that owner's
  `scripts/category_version_projection.py` (version sections and receiving-task
  table in `downstream-owners.md`, rows projected from `api-obligations.md`);
  it does not re-parse the owner's documents. `--write-projection` regenerates
  the derived view;
  `--self-test` runs retained negative controls.
- `check_core_dependencies.py`: validates `core-dependencies.dot`, its
  SVG rendering and task-prerequisite reachability, including retained
  negative controls for a wrong dependency edge and a stale rendering.
  The rendering records the SHA-256 of its DOT source, so the check does
  not depend on the Graphviz version.
- `sage_functionality_inventory.py`, `sage_inventory_raw.py` and
  `sage_source_identity.py`: the owned raw observer implementation for the
  existing #20 Sage functionality inventory programme. They record source
  and runtime facts only, without mathematical classification or route
  assignment. No dirty/unresolved raw snapshot is committed here as parity
  evidence; a clean versioned inventory, mathematical classification and
  execution remain due at the existing #19/#20–#23 owners.
