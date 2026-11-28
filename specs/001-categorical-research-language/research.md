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
| [Symox](https://github.com/keckj/symox) ([structural sets](https://github.com/keckj/symox/blob/e8d05c733916713167c14ff5a17cb104ef0ad93a/docs/symbolic-sets.md)) | Rust symbolic engine and SymPy-compatible Python API, including native scalar sets and additional structural set objects. | Real candidate for symbolic leaf computations. Source documentation specifies finite power-set enumeration limits and incomplete mixed structural set algebra; evaluate the required domains rather than assume SymPy parity. |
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

#### Comparative engine selection

Select against the actual category-version obligations, not merely finite
containers. Sets@0 needs exact symbol equality, membership and cardinality;
Sets@1 additionally needs products, tagged coproducts, powers and their
actual maps; Sets@2–3 extend to named domains, finite maps and pullbacks,
symbolic subsets/images and non-enumerating representations. Later categories
also need to consume these native results. Prefer existing integrations and
complete mathematical outputs over the language or size of an engine.

| Candidate and primary source | Evidence and disposition |
|---|---|
| SageMath 11.0.beta5 ([Sets](https://doc.sagemath.org/html/en/reference/sets/sage/sets/set.html), [Cartesian products](https://doc.sagemath.org/html/en/reference/sets/sage/sets/cartesian_product.html)) | Installed: the finite-symbol and finite-construction checks above pass. Actual product elements admit native projections; powers have exact cardinalities without enumeration. Named algebraic parents, existing maps and existing Sage set/limit/cardinal/other leaf adapters make reuse particularly direct. Selected for the first finite/named-domain versions, not as a universal set-theory engine. |
| [SymPy 1.14.0](https://docs.sympy.org/latest/modules/sets.html) | Installed: native `FiniteSet`, `ProductSet`, `DisjointUnion`, `PowerSet`, `ImageSet`, `ConditionSet` and named sets. Finite construction, membership/equality, algebra, products, coproducts and powers passed with exact encoded string atoms. Free `Symbol` and `Str` expressions do not supply decidable distinct-atom membership in these tests. Stronger direct representation for symbolic set expressions; use for the declared symbolic image/predicate ports when appropriate. A Sage-compatible algebraic parent/map and the exact cardinal contract still require appropriate wiring. |
| [passagemath-categories](https://passagemath.org/docs/latest/html/en/reference/spkg/sagemath_categories.html) | The modular Sage-derived distribution explicitly includes Sets, category constructions, basic rings/fields and combinatorics. Its [Cartesian-product API](https://passagemath.org/docs/latest/html/en/reference/sets/sage/sets/cartesian_product.html) exposes native projections and cardinality. This is an attractive deployment alternative for the same Sage-family adapter, particularly for standalone wheels, not a reason to reimplement the leaf. The actual shared image contains Sage rather than a tested passagemath distribution; verify dependency/API compatibility before switching. |
| GAP 4.16.1 ([proper sets](https://docs.gap-system.org/doc/ref/chap21.html), [collections](https://docs.gap-system.org/doc/ref/chap30.html), [combinations](https://docs.gap-system.org/doc/ref/chap16.html)) | Installed: `Set`, `Size`, `IsEqualSet`, membership, union/intersection/difference, `Cartesian`, `Combinations` and tagged products pass. `Size(Integers)` returns infinity. A viable finite-set engine; retain existing GAP group and residue computations. The existing Sage limit/parent integrations would require new equivalents or cross-engine mappings if all initial Sets operations moved to GAP. |
| Julia 1.12.7 ([Base sets](https://docs.julialang.org/en/v1/base/collections/), [Combinatorics.jl](https://juliamath.github.io/Combinatorics.jl/), Oscar) | Installed: Base `Set{String}`, cardinality, membership, equality, algebra and `Iterators.product` pass. Oscar is installed; the standalone Combinatorics package was not found on the active load path. Combinatorics/Oscar/Catlab are candidates for richer constructions; this check does not establish those category interfaces. Native Julia is viable but would require a new leaf-side binding and integration for the selected set ports. |
| [Macaulay2 1.24.11](https://macaulay2.com/doc/Macaulay2/share/doc/Macaulay2/Macaulay2Doc/html/___Set.html) | Installed: `set`, `#`, membership, `===`, set algebra, `**` product and `subsets` pass on string atoms. An actual alternative for finite sets; its commutative algebra and scheme operations are valuable elsewhere. No existing M2 category provider in this leaf repository; reuse it for appropriate algebraic computations rather than require it to replace existing set/limit integrations. |
| [Sagebrush](https://github.com/sagemathinc/sagebrush/tree/ee16120cf2d60eb951118768818b5f960d3054ea) | Source and documentation inspected, not installed/executed here. Its Rust engine workspace supplies arithmetic, exact linear algebra, polynomials, number theory and symbolic calculus. The [Magma set catalogue](https://github.com/sagemathinc/sagebrush/blob/ee16120cf2d60eb951118768818b5f960d3054ea/catalog/magma/sets.json) documents `Subsets` for enumerated sets with partial compatibility. The public native-engine inventory and inspected source paths do not establish a ready-made full Sets/selected-map adapter. Candidate for supported mathematical computations; not selected merely for Rust. |
| [Symox](https://github.com/keckj/symox/tree/e8d05c733916713167c14ff5a17cb104ef0ad93a) | Source inspected, not installed/executed here. The [structural-set documentation](https://github.com/keckj/symox/blob/e8d05c733916713167c14ff5a17cb104ef0ad93a/docs/symbolic-sets.md) describes native finite/product/image/condition sets plus Python structural `PowerSet` and `DisjointUnion` with cardinality/membership. Power-set enumeration is limited to 16 base elements; mixed structural/native set algebra has documented gaps. A meaningful SymPy-compatible candidate, but a switch needs actual behavioral compatibility on the required set domains, not just API-name coverage. |

**Direct comparison in the shared research image, 2026-11-29.** For the
finite tests the decoded atoms were distinct strings; in SymPy an exploratory
exact atom code used `Integer(int.from_bytes(b"\x01" + atom.encode("utf-8"), "big"))`
in a separately selected symbol domain. The leading nonzero byte makes the
encoding reversible; it is a test encoding, not a prescribed public
representation. For both Sage and SymPy the two sets of sizes 2 and 3 with
one shared atom gave a product of size 6, disjoint union of size 5 and
two-atom power set of size 4. Sage also returned actual product projections,
the zero-factor product cardinal 1, and the empty times infinite cardinal 0.
For a 100-element finite base, Sage `Subsets(Set(range(100))).cardinality()`
returned exactly `1267650600228229401496703205376` without materializing
the power set. SymPy's `PowerSet(FiniteSet(*range(100)))` returned the same
integer from its native `__len__()` method, while Python's `len()` raised
`OverflowError`. Thus SymPy can compute that cardinal but the adapter must
avoid truncation through Python's index-sized length protocol. These checks
compare actual APIs, not performance benchmarks or end-to-end leaf tests.

**Decision:** keep the Sage-family implementations as the initial concrete
Sets/Core(Sets)/Cardinals provider, using the installed Sage and its existing
adapter/parent/map code. Direct string atom support, exact arbitrary-size
cardinalities and existing limit and algebraic-parent integration are concrete
reuse advantages. Reuse SymPy's existing symbolic set constructions for
later image/condition/interval-style ports when they match the formal domain.
Passagemath is a compatible-interface deployment candidate subject to actual
dependency verification. GAP, Julia and M2 are viable engines, rather than
failed alternatives; use their native computations wherever they reduce work.
Sagebrush and Symox have specific documented capabilities worth evaluating
at the relevant category version. This choice is not a claim that Sage is
globally optimal, fastest, or implements all mathematical sets. It preserves
one language-neutral contract and lets a category implementation combine
engines, retaining its actual maps and native values.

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
