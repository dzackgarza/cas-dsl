# Design decisions

## Runtime placement

The invariant is mathematical authority versus computational realization, not
Lean versus a particular engine language. The entire mathematical kernel is
Lean. An optional host may implement only mechanical execution and interoperability.
Engine access (SageMath, SymPy or otherwise) is not a reason to select a host
language: a leaf is a category implementation, and its engine dependencies
remain private to that leaf.

### Selected architecture: direct Lean runtime

Use a persistent checked Lean session and the existing length-framed stdio
transport from the public leaf contract. Source elaboration and notebook
clients invoke the same checked session API. Lean owns selected contexts,
requests, realization selection, reply admission and atomic publication.
The leaf process owns its algorithms and private values; the session retains
only the declared data and scoped computational handles.

The released [CasContract.Port source at f3f351e](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/f3f351e0a16666dd259f803e85efc44a8ee2df8c/CasContract/Port.lean#L1710-L1751)
already implements `Conn`, `writeFrame` and `readFrame` using
`IO.Process.Child` and length-prefixed UTF-8 JSON. Its
[`call`](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/f3f351e0a16666dd259f803e85efc44a8ee2df8c/CasContract/Port.lean#L1808-L1827)
sends an operation with arguments and reads the matching reply. Reuse these
mechanics, along with the [Lean process API](https://lean-lang.org/doc/reference/latest/IO/Processes/).
Complete the actual typed category-version, exact input-form, reply and
lifetime contract at its owner; the old string/JSON call and its decoder are
not evidence of a complete v2 interface.

This choice removes the need for a separate host interpreter, a Lean-to-host
serialization layer, a second VM and a second copy of the session state.
It does not require Python, PyO3 or a native CAS dependency in the kernel.
Use the engine's natural language binding against that same public contract;
Rust/Serde is an option for native adapters, not a leaf language requirement. The concrete protocol is fixed with the first real category version,
not with a host-language choice.

### Alternative: Rust host with embedded Lean

A separate Rust host could provide generic execution, session lifecycle,
opaque handle management, transactions and notebook transport while calling
the actual Lean kernel in-process. It need not communicate with Lean through
a custom JSON-line subprocess. This alternative has the following boundary:

```text
client / notebook
        |
Rust host: mechanical I/O, lifecycle, selected-call dispatch
        | typed Lean exports / existing FFI
Lean kernel: actual catalogue, checked questions, routes, context
        |
        +-- exact selected calls through the public leaf contract
                |
                +-- Rust-native category leaf
                +-- Rust adapter -> PyO3 -> SageMath / SymPy
                +-- external engine category leaf
```

This is an alternative transport/host architecture, not a second mathematical
kernel. Lean must still own the checked context, dependent selections, formal
admission and exact operation/realization selection. Rust may carry opaque
Lean references or checked call data, not reconstruct their meaning from
printed terms. A host can perform transaction mechanics but cannot advance
an independent mathematical context. PyO3 belongs only inside the appropriate
leaf. In-process Lean embedding does not require in-process loading of untrusted
computational engines; the category contract can retain separate processes.

Existing interoperability libraries are substantial alternatives to writing
a bespoke host bridge:

| Library | Actual documented capability | Design disposition |
|---|---|---|
| [lean-rs 0.12.0](https://docs.rs/lean-rs/0.12.0/lean_rs/) | Native Lean runtime initialization, Lake capability loading, typed exported functions, lifetime-bound Lean handles and callback registration. Calling exports still requires correct native signatures and ownership. | Preferred starting point if a native Rust host is actually needed; reuse its typed FFI rather than writing raw bindings. |
| [lean-rs-host 0.12.0](https://docs.rs/lean-rs-host/0.12.0/lean_rs_host/) | Higher-level host/session API, imported Lean environments, elaboration and checking, session reuse, diagnostics and cancellation facilities. Uses bundled Lean export shims and consumer capabilities. | Suitable candidate when the host needs those services; for only calling typed exports, its documentation recommends the smaller lean-rs dependency. Neither is the CAS category contract. |
| [Lean FFI](https://lean-lang.org/doc/reference/latest/Run-Time-Code/Foreign-Function-Interface/) | `@[export]` and `@[extern]` through the C ABI, with Lean-specific object ownership and initialization. The official manual describes the interface as unstable. | Existing primitive beneath native hosting. Do not invent an FFI layer or assume arbitrary Lean/Rust structs have a shared layout. |
| [Telltale Lean Bridge 6.0.0](https://docs.rs/telltale-lean-bridge/6.0.0/telltale_lean_bridge/) | Bidirectional conversion of Telltale session types to Lean-compatible JSON, with a Lean subprocess runner for protocol verification. | Useful reference for typed protocol interchange and cross-validation, not a general Lean FFI or CAS runtime. No Telltale protocol machine is required by this design. |

Embedding could eliminate a custom Lean subprocess manager and the
Lean/host packet grammar, as well as the rejected Python orchestration stack.
These are prospective benefits if a host is needed, not measured improvements
over the selected direct Lean path. The direct path already avoids that host
boundary entirely. The category contract, actual mathematical selections,
leaf process lifecycle and independent acceptance remain necessary either way.

**Decision:** implement the direct Lean session first. There is presently
no demonstrated integration requirement for an extra host process, native
embedding or second execution runtime. This is a concrete choice of the
smaller architecture, not a claim that Rust hosting is impossible or that its
libraries are inferior. If an actual notebook/client or transport requirement
makes native hosting useful, consume the same checked Lean API with an existing
Lean–Rust binding. Reuse the existing category contract without inventing a
new interpreter. Native hosting is not a prerequisite to the first leaf.

### Toolchain compatibility

Observed in the shared `sage-research` container on 2026-11-29: Lean
`4.37.0-rc1` (compiler commit `0b77e12952ad39077d80d8bd6b66d601f225c321`),
Cargo `1.85.1`, and the lean-categories checkout at
`c22a329c74060129923d2f1ee78ff5a9ef5f3e5b`. The published cas-dsl toolchain
file still names Lean 4.33.0. Reconcile the actual shared dependency tuple in
the existing first task; do not create a separate toolchain for hosting.

The [lean-rs compatibility policy](https://jcreinhold.github.io/lean-rs/architecture/02-versioning-and-compatibility.html)
ties support to its explicit toolchain table and Lean header digests.
The public crate documentation establishes its APIs, not compatibility with
this image. The supported-toolchain entry and Rust minimum compiler version
for the observed release have not been established here, and no native host
has been built with the actual lean-categories environment. If native hosting
is selected, use a compatible published version, load the real Lake-built
catalogue capability, call actual exported typed functions and preserve the
existing session and lifetime behavior. Do not infer compatibility from the
presence of a crate or downgrade the project's shared Lean/Mathlib closure to
make an optional bridge work.

## Computational library selection

The following libraries are candidates for realizing category interfaces,
not substitutes for the kernel, mathematical catalogue or public contract.

| Library | Documented scope | Use in category implementations |
|---|---|---|
| [SageMath sets](https://doc.sagemath.org/html/en/reference/sets/sage/sets/set.html), [SymPy sets](https://docs.sympy.org/latest/modules/sets.html) and GAP collections | Existing concrete and symbolic mathematical set implementations. | SageMath is the selected initial Sets engine; reuse its existing leaf adapters and the declared set/limit/map ports. SymPy and GAP remain usable where their actual operations match the formal domain. |
| [PyO3](https://docs.rs/pyo3/latest/pyo3/) | Rust bindings to the Python interpreter, including importing and invoking Python modules from a Rust executable. | Optional adapter dependency for leaves using existing SageMath or SymPy routines. Its Rust types and interpreter lifetime model do not make arbitrary Python engine objects checked mathematical values; decode through the declared interface. |
| [Sagebrush](https://sagebrush.space/) ([source](https://github.com/sagemathinc/sagebrush), [engine overview](https://sagebrush.space/articles/number-theory/)) | Native Rust computational engines including exact linear algebra, polynomials and number theory, exposed through notebook/CLI and Python interfaces. | Candidate for actual ring, module, matrix and number-theory ports. Verify the particular native crate/API and complete selected outputs, especially bases, maps and transformations; not a blanket SageMath replacement. |
| [Symox](https://pypi.org/project/symox/) | Described by the [package index](https://getsafety.com/packages/pypi/symox) as Rust symbolic mathematics with a SymPy-compatible Python API. | Possible symbolic leaf engine. The native Rust interface, license, supported operations and compatibility remain unverified; do not select it merely because its implementation is Rust. |
| [Symplex](https://docs.rs/symplex/latest/symplex/) ([matrix API](https://docs.rs/symplex/latest/symplex/matrix/index.html)) | Native symbolic expressions, exact rational arithmetic, sets, calculus, polynomials and exact matrices, including Hermite and Smith normal forms. | Candidate for exact linear algebra, polynomial, symbolic and lattice ports. Use the actual required exact domain and defining maps; independent acceptance assesses its computations. Its symbolic model or proof export is not mathematical authority for the kernel. |
| Existing SageMath/passagemath, SymPy, GAP, PARI, FLINT, Singular, Macaulay2, Julia/Catlab/Oscar | Established computational systems with existing routines and existing leaf adapters where available. | Reuse actual supported computations at the leaf owner, through native bindings, a typed adapter or the existing external process contract. Do not rewrite an available algorithm merely to eliminate an engine's private implementation language. |

Retain each selected CAS's exact integer/rational and mathematical object
representations within its leaf. Use `num-bigint`/`num-rational` where an
independent Rust adapter genuinely needs exact boundary data, not to replace
engine computations. Select libraries for category versions according to the
actual independently declared domains, complete outputs and existing
realizations. The additional native CAS candidates above have not been built
or executed in the shared image; none is a new mandatory dependency or a
substitute for an already working realization.
The Rust contract binding is owned by the contract repository, not copied into
individual leaves or the kernel. See [category versions](category-versions.md)
for the actual mathematical work.

### Sets engine

Use **SageMath** for the initial finite-symbol Sets, Core(Sets) and Cardinals
realizations. The installed research image already provides it, and
[lean-cas-dsl-leaves](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/8fbf395/backends)
already has `sage_backend.py`, `sage_set_limits.py`, `sage_power_set.py`,
`sage_fin_rev.py` and `sage_symbolic.py`. Reuse their real engine calls and
compatible ports. Correct their boundary decoding and mathematical defects at
the leaf owner; do not replace them with a bespoke finite-set library.
Use the direct Sage API and existing Sage adapters first. PyO3 is only needed
if a particular native adapter has an actual interoperability requirement.
There is no Python orchestration layer in the kernel. Keep existing conforming
providers available through the same public contract. Do not add a mandatory
Rust wrapper to a Python engine or rewrite its calculations in Rust.

| Declared operation | Existing Sage computational API |
|---|---|
| Finite extent of decoded formal symbols | `Set(points)` |
| Cardinality | `S.cardinality()` |
| Membership / extensional equality | `x in S` / `S == T`, at the selected domain |
| Subset, union, intersection, difference, symmetric difference | `issubset`, `union`, `intersection`, `difference`, `symmetric_difference` |
| Product | `cartesian_product([S, T])` with actual factors and projection data |
| Coproduct | `DisjointUnionEnumeratedSets(Family([S, T]), keepkey=True)`, retaining the source tags and injections |
| Power set | `Subsets(S)`, including its exact cardinality |
| Named number domains | Existing Sage parents `ZZ`, `QQ`, `Zmod(n)`, enumerated sets and the existing symbolic APIs |

These are engine calls, not new mathematical declarations or public wire
schemas. The leaf returns the required selected objects and maps, not only
cardinalities. Preserve native engine values rather than comparing printed
expressions or serializations as mathematical equality. The engine's
`Infinity` alone does not distinguish countable and uncountable cardinality;
encode the declared countable cardinal only where the actual domain supplies
that information.

Sage's [set reference](https://doc.sagemath.org/html/en/reference/sets/sage/sets/set.html),
[enumerated-set reference](https://doc.sagemath.org/html/en/reference/sets/sage/sets/finite_enumerated_set.html),
[Cartesian-product reference](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/cartesian_product.html),
[tagged disjoint union](https://doc.sagemath.org/html/en/reference/sets/sage/sets/disjoint_union_enumerated_sets.html)
and [subsets](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/subset.html)
document the APIs. Direct checks in the existing shared image on 2026-11-29,
Sage 11.0.beta5, established duplicate elimination, extensional equality,
empty set, membership, finite set operations, Cartesian-product cardinality
and enumeration, tagged disjoint-union cardinality/membership, power-set
cardinality and named integer/rational/residue domains. `FiniteEnumeratedSet`
preserved repetitions and enumeration order; it is not a replacement for
`Set` on unordered input. Direct construction of a Cartesian-product element
by calling the product on a pair of strings raised `NotImplementedError`
with these Sage factors; use its actual enumerated elements and selected
maps rather than assuming arbitrary point coercions work.

**Alternatives:** SymPy exposes `FiniteSet`, `ProductSet`, `PowerSet`,
`ImageSet`, `ConditionSet` and symbolic named domains; it is a credible
alternative and useful for symbolic subsets. A direct test of distinct
`Symbol`/string-expression atoms in the installed SymPy returned undecided
nonmembership, so its literal encoding must respect the declared decidable
symbol equality. [GAP collections](https://docs.gap-system.org/doc/ref/chap30.html)
provide established finite set operations and are already used for residue
sets and groups. [Julia sets](https://docs.julialang.org/en/v1/base/collections/)
provide established collection operations, with CAS implementations available
through the Julia ecosystem. [Sagebrush](https://sagebrush.space/) is a
candidate for native research computations; its complete set and selected-map
interface has not been established here. These are valid engines when the
required mathematical interfaces are supported. Sage is selected because
its relevant calls are already available and used in the deployed leaf
repository. Standard Rust collections are suitable for adapter storage, but
choosing them instead of a CAS would discard existing mathematical
implementation coverage for no demonstrated benefit.

The engine API checks are not a completed leaf implementation. The first
category still needs the upstream typed extent/literal declarations and the
released category interface, real invocation and independent acceptance.

## Mathematical sources and growth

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
