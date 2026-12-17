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
- `check_task_document.py`: validates the itree records of
  `specs/001-categorical-research-language/tasks.md` (LF line endings, record
  layout with no other checkbox line, `order` equal to list position, unit
  names that do not repeat, unit membership and `Paths`, local prerequisites
  that exist and precede their consumer, and nonempty `requirements` that
  `spec.md` defines) and the task-by-task view of `workflow.md` that it
  derives from them, the version rows of `category-versions.md` and the task
  sections of `quickstart.md`. `--write` regenerates the view; `--self-test`
  runs retained negative controls for an empty and an undefined requirement,
  a late prerequisite, a wrong order, a repeated unit, a stray checkbox line,
  CRLF line endings and a stale view.
- `sage_functionality_inventory.py`, `sage_inventory_raw.py` and
  `sage_source_identity.py`: the owned raw observer implementation for the
  existing #20 Sage functionality inventory programme. They record source
  and runtime facts only, without mathematical classification or route
  assignment. No dirty/unresolved raw snapshot is committed here as parity
  evidence; a clean versioned inventory, mathematical classification and
  execution remain due at the existing #19/#20–#23 owners, as T190–T193 of
  `tasks.md`.
