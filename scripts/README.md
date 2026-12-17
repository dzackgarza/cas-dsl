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
- `sage_inventory_consolidate.py`: builds the T190 (#20) Sage functionality
  inventory in `data/sage-functionality/` by consolidating the existing
  enumerations (the lean-sage-port `sage-inventory index` output, the
  sage-stubs stubs, the research `sage.categories` 10.9 census and the
  research lattice method checklist), joined by `<module>:<qualified name>`,
  each source keeping its Sage version as provenance, with the bindings, file
  manifest and construction candidates of the raw observer's source pass over
  the same Sage checkout. It parses nothing itself. `diff` lists added,
  removed and changed rows between two snapshots; `check` runs the #20
  fixtures against the committed files. Schema, ID rule and
  regeneration are in `data/sage-functionality/README.md`.
- `sage_functionality_inventory.py`, `sage_inventory_raw.py` and
  `sage_source_identity.py`: the raw runtime observer. It records source
  and runtime facts only, without mathematical classification or route
  assignment, and is the later verification step: run against the
  registered engine, its bindings are reconciled with the consolidated
  inventory by module and qualified name. Mathematical classification and
  execution remain due at #21–#23, as T191–T193 of `tasks.md`.
