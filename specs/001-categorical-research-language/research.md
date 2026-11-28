# Design decisions

- **Lean-only kernel:** the contract already provides Lean-side types and process
  transport in `CasContract.Port` and manifest/failure types in the other
  `CasContract` modules. The published revision
  [f3f351e](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/tree/f3f351e)
  has `Conn`, `writeFrame`, `readFrame`, `call` and `stop`. Reconcile its
  version and current typed request/result needs before freezing. Its existing
  older Lean pin and JSON reply decoder are not evidence of complete v2 support.
  [Lean process API](https://lean-lang.org/doc/reference/latest/IO/Processes/)
  supplies subprocess handles without another host. Telltale and Lean–Rust
  embedding are unnecessary for this initial architecture.
- **Rust leaf glue:** [BTreeSet](https://doc.rust-lang.org/std/collections/struct.BTreeSet.html)
  supplies finite set construction, length, membership, union, intersection and
  difference without a mathematical library. `String` is sufficient for formal
  symbolic atoms. [PyO3](https://docs.rs/pyo3/latest/pyo3/) is confined to leaves
  using existing Sage/SymPy routines; the public boundary stays typed and language
  neutral. Use established exact arithmetic and matrix/polynomial libraries or
  existing engine adapters, not a new CAS. The Rust contract binding is owned by
  the contract repository, not copied into the kernel or individual leaves.
- **Actual formal source:** the existing catalogue already owns named sets,
  finite subsets, cardinality, finite-set graph literals, and structural actions.
  `FiniteSubsetLiterals.lean` interprets a finite literal as a point of a power
  object, not automatically an object of Sets. The symbolic atom domain and
  actual selected extent-to-set construction needed for literal symbolic sets
  must be supplied/verified upstream. Never infer them from a host list length.
  Use `Registry.Typed`, `Registry.Semantic`, `Registry.RouteDiscovery` and the
  existing registered entries; exported metadata is documentation, not authority.
- **Separate growth:** the category version defines the mathematical obligations
  and supported domain; a leaf realizes it. The generic kernel consumes the
  same category interface independently of engine implementation. Work on real
  leaves and kernel concurrently rather than perfecting a standalone kernel
  before any real computation. Freeze acceptance and the common public contract
  early; implement the user-facing reader after the direct typed runtime path.

The old [formal source selection contract](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/contracts/mathematical-input.md)
continues to govern complete reading, whole-family agreement, admitted
designation, choices and dependent selected data. No old implementation or
generated metadata parser is inherited.
