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
| [Sagebrush](https://sagebrush.space/) ([source](https://github.com/sagemathinc/sagebrush)) | Native computational engines, including exact linear algebra, polynomial arithmetic and number theory, with a Sage-compatible namespace. | Version 0.10.4 passes the finite-set and power-set cardinality checks below but lacks several required Sage set/map/limit interfaces. Reuse its existing research engines on their actual supported domains. |
| [Symox](https://github.com/keckj/symox) ([structural sets](https://github.com/keckj/symox/blob/e8d05c733916713167c14ff5a17cb104ef0ad93a/docs/symbolic-sets.md)) | Rust symbolic engine and SymPy-compatible Python API, including native scalar sets and additional structural set objects. | Real candidate for symbolic leaf computations. Source documentation specifies finite power-set enumeration limits and incomplete mixed structural set algebra; evaluate the required domains rather than assume SymPy parity. |
| [Symplex](https://docs.rs/symplex/latest/symplex/) ([matrix API](https://docs.rs/symplex/latest/symplex/matrix/index.html)) | Native symbolic expressions, exact rational arithmetic, sets, calculus, polynomials and exact matrices, including Hermite and Smith normal forms. | Candidate for exact linear algebra, polynomial, symbolic and lattice ports. Use the actual required exact domain and defining maps; independent acceptance assesses its computations. Its symbolic model or proof export is not mathematical authority for the kernel. |
| Existing SageMath/passagemath, SymPy, GAP, PARI, FLINT, Singular, Macaulay2, Julia/Catlab/Oscar | Established computational systems with existing routines and existing leaf adapters where available. | Reuse actual supported computations at the leaf owner, through native bindings, a typed adapter or the existing external process contract. Do not rewrite an available algorithm merely to eliminate an engine's private implementation language. |

Retain each selected CAS's exact integer/rational and mathematical object
representations within its leaf. Use `num-bigint`/`num-rational` where an
independent Rust adapter genuinely needs exact boundary data, not to replace
engine computations. Select libraries for category versions according to the
actual independently declared domains, complete outputs and existing
realizations. The set-engine comparisons below include released Sagebrush and Symox
packages. Choose additional engines for their demonstrated mathematical
interfaces, rather than making them mandatory dependencies.
The Rust contract binding is owned by the contract repository, not copied into
individual leaves or the kernel. See [category versions](category-versions.md)
for the actual mathematical work.

### Sets engine

**Decision.** Implement the initial concrete Sets, Core(Sets) and Cardinals
interfaces with the existing Sage-family APIs, using the installed SageMath
in the shared research image and the existing adapters. The tested modular
passagemath distribution provides the same relevant APIs. Use direct
`sage.*` imports to make that wiring reusable across both distributions.
For symbolic image sets, predicate-defined subsets and intervals, use
SymPy's existing symbolic set operations in the same category implementation.
This is a leaf-local engine choice; the public contract and kernel are
independent of every one of these libraries.

The first two versions require exact quoted-atom equality, finite extents,
cardinality, set algebra, products, coproducts, powers and their selected
maps. Sets@2 adds named number domains, finite functions and pullbacks.
These are the deciding requirements. In particular, the cost of reusing
an existing finite set is not the whole cost: an implementation must
carry its actual maps into subsequent computations and compose with other
category implementations.

#### Concrete wiring

| Declared computation | Selected native API |
|---|---|
| Finite extent | `sage.sets.set.Set(points)` on the actual decoded atoms |
| Cardinality | `S.cardinality()`, returned as the declared exact cardinal |
| Membership / extensional equality | `x in S` / `S == T` on the selected finite sets |
| Set algebra | `issubset`, `union`, `intersection`, `difference`, `symmetric_difference` |
| Product and projections | `sage.categories.cartesian_product.cartesian_product([S, T])`; retain the product and `cartesian_projection(i)` |
| Tagged coproduct | `DisjointUnionEnumeratedSets(Family([S, T]), keepkey=True)`; retain the source tags and actual injections |
| Power object | `sage.combinat.subset.Subsets(S)` and its exact cardinality |
| Finite functions and bijections | `sage.sets.finite_set_maps.FiniteSetMaps(A, B).from_dict(graph)`; retain the native map, domain, codomain and supplied inverse when applicable |
| Map composition | `FiniteSetMaps(A, C)(lambda x: g(f(x)))` with the actual composable native maps |
| Finite pullback | Reuse the existing set-limits adapter's product/filter construction with native map application and equality; return the selected subset and its two actual projection maps as native finite maps |
| Named domains | `ZZ`, `QQ`, `Zmod(n)` and existing Sage/GAP parents |
| Symbolic set descriptions | SymPy `ImageSet`, `ConditionSet`, `Interval` and its native set operations; use the actual declared domain, predicate and map |

Reuse [the existing leaf implementations](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/7d511a0/backends):
`sage_backend.py`, `sage_set_limits.py`, `sage_power_set.py`,
`sage_fin_rev.py` and `sage_symbolic.py`. Adapt their existing computational
calls to the released typed category interface. Use the native Python contract
binding directly. Finite maps and products should retain native objects and
actual defining maps, rather than substitute an apex size or compare serialized
JSON for mathematical equality.

Sage's [sets](https://doc.sagemath.org/html/en/reference/sets/sage/sets/set.html),
[products and projections](https://doc.sagemath.org/html/en/reference/sets/sage/sets/cartesian_product.html),
[tagged unions](https://doc.sagemath.org/html/en/reference/sets/sage/sets/disjoint_union_enumerated_sets.html),
[subsets](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/subset.html)
and [finite maps](https://doc.sagemath.org/html/en/reference/sets/sage/sets/finite_set_maps.html)
are the relevant existing implementations. Use unordered `Set` for extents;
`FiniteEnumeratedSet` retains enumeration order and repetitions. A generic
`SetMorphism` over raw string sets failed coercion in the installed Sage;
native `FiniteSetMaps` correctly accepted actual labeled sets and maps.
For explicit finite maps use that API rather than relying on generic
`SetMorphism` coercion. Native product elements admit their existing
projection maps, though coercing raw string pairs through the generic product
constructor failed on unordered `Set` factors. The product retains the
actual factors and selected maps.

The native-cardinality operation is exact, including large finite values.
An engine's infinity marker alone does not distinguish countable and
uncountable cardinals; encode the declared cardinal using the actual
selected domain. Formal meaning and exactness remain upstream.

#### Comparative engine selection

The following comparison uses actual released software and the required
mathematical interfaces. All eight named alternatives were exercised using
the shared research image's existing interpreters, including isolated
environments for the three distributions not already installed. The latter
used CPython 3.14.10, published packages and the existing compiler; the
shared installed environment was left unchanged.

| Engine | Concrete capability and decision |
|---|---|
| **SageMath 11.0.beta5** | Direct string atoms, set algebra, exact cardinalities, products, native projections, tagged coproducts, powers, named domains and labeled finite functions all exercised. `FiniteSetMaps` also supplies native maps for composed functions and pullback legs. The installed image and existing set/limit/map/parent integrations make this the smallest initial wiring job. |
| **passagemath-categories 10.8.14** ([package](https://pypi.org/project/passagemath-categories/), [distribution documentation](https://passagemath.org/docs/latest/html/en/reference/spkg/sagemath_categories.html)) | The same direct Sage module imports passed finite-set algebra, product/projection, tagged coproduct, power-set and empty-product checks. Adding the documented test extra, which supplies `passagemath-repl`, made the named-domain and native labeled finite-map checks pass. The categories-only environment lacks `sage.all`; use module-level imports. Its dependency `memory-allocator<0.2` required a source build on CPython 3.14. This is a tested alternate distribution for the selected Sage-family adapter, not a second mathematical implementation. Keep full Sage in the existing image; use the modular distribution when a separately deployable provider is needed. |
| **SymPy 1.14.0** ([set API](https://docs.sympy.org/latest/modules/sets.html)) | Finite construction, extensional equality, membership, algebra, native `ProductSet`, `DisjointUnion`, `PowerSet` and symbolic image sets were exercised. Distinct free `Symbol` and `Str` atoms did not give decidable nonmembership in this domain; exact encoded atoms did. Its natural representation of symbolic set expressions is valuable for later symbolic ports. Use it for those ports, while retaining Sage's existing finite-map and algebraic-parent integration for concrete sets. |
| **GAP 4.16.1** ([proper sets](https://docs.gap-system.org/doc/ref/chap21.html), [collections](https://docs.gap-system.org/doc/ref/chap30.html)) | Native `Set`, `Size`, membership, equality, set algebra, `Cartesian`, `Combinations` and tagged products passed. `Size(Integers)` returns infinity. A viable finite-set implementation. Reuse the existing GAP residue and group adapters; migrating all set/limit operations to GAP adds unnecessary new integration relative to the installed Sage-family interfaces. |
| **Julia 1.12.7** ([Base collections](https://docs.julialang.org/en/v1/base/collections/), [Catlab categorical algebra](https://algebraicjulia.github.io/Catlab.jl/stable/apis/categorical_algebra/)) | Native `Set{String}`, equality, membership, set algebra and `Iterators.product` passed. Oscar is installed. Catlab supplies finite-set morphisms and actual limit/colimit cones and universal maps; this is a useful existing categorical implementation for larger finite diagrams. Catlab and Combinatorics.jl were absent from the active load path, so their execution was not part of these checks. The initial concrete domain is already covered by Sage-family calls; use Catlab's published interface when its finite categorical algorithms are required, retaining the actual identifications of labeled sets with its finite representatives. |
| **Macaulay2 1.24.11** ([Set](https://macaulay2.com/doc/Macaulay2/share/doc/Macaulay2/Macaulay2Doc/html/___Set.html)) | Native `set`, `#`, membership, equality, algebra, `**` and `subsets` passed with string atoms. Its finite-set implementation is viable, but the initial categories have reusable Sage adapters and no M2 provider; choose M2 for the algebraic computations to which its existing interfaces apply. |
| **Sagebrush 0.10.4** ([released package](https://pypi.org/project/sagebrush/), [source](https://github.com/sagemathinc/sagebrush)) | The actual `sagebrush.sage.Set` handles duplicate string atoms, equality, membership, union/intersection/difference and exact cardinality. `Subsets(A).cardinality()` returned the exact large power-set cardinality. The tested Sage compatibility namespace lacks `cartesian_product`, `CartesianProduct`, `DisjointUnionEnumeratedSets`, `FiniteEnumeratedSet` and `SetMorphism`; `Hom(A,B)` for these sets raised `NotImplementedError`, and `ZZ.cardinality()` and `QQ.cardinality()` were unavailable. Good direct reuse for the supported native computations, including finite sets, but not a drop-in implementation of the selected set/map/limit interfaces. Its research engines remain attractive for their actual exact linear-algebra, polynomial and number-theory domains. |
| **Symox 0.1.2** ([released package](https://pypi.org/project/symox/), [structural sets](https://github.com/keckj/symox/blob/e8d05c733916713167c14ff5a17cb104ef0ad93a/docs/symbolic-sets.md)) | The actual package passed finite encoded-atom construction, equality, membership, union/intersection/difference, products, powers and tagged coproduct cardinality, and constructed native symbolic image and condition sets. The documented implementation has finite power-set enumeration limits and incomplete algebra mixing structural and native sets. These are concrete limitations on treating it as a general replacement for SymPy. Use the established SymPy set API for the selected symbolic ports; Symox can realize supported ports under the same contract without imposing a native language on the leaf. |

The comparable finite examples used sets of sizes two and three sharing
one atom, duplicate and empty inputs, equality after reordering, membership,
set algebra, a product of size six, a tagged coproduct of size five and a
two-element power set of size four where the corresponding API exists.
For the SymPy/Symox probes the literal string domain was encoded injectively
as exact integers with the nonzero-prefixed UTF-8 bytes; this is a probe
encoding, not the public representation. Both returned the correct finite
construction results and the exact value 1267650600228229401496703205376
for the cardinality of a 100-element power set through their native
`__len__()` method; Python's ordinary `len()` overflowed. Sage, passagemath
and Sagebrush returned that integer via their native `cardinality()` API.
Sage and passagemath returned actual product projections, zero-factor
product cardinality one and empty-times-infinite cardinality zero. Sage's
native finite-map constructor also passed labeled application, composition,
inverse application and the concrete pullback with both maps; passagemath
passed native labeled-map construction and application. The exact product
and pullback operations above therefore use real library primitives,
not a new set or function algebra.

These results justify the concrete engine assignment for the initial
category versions. They are comparisons of the relevant engine APIs,
not a claim of complete symbolic-set decidability or a completed
kernel–leaf implementation. Establish the full published category
interfaces and exercise the independent literal mathematics through
the real checked session as specified in the category milestones.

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
