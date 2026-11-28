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

## Computational implementations

The [category specifications and engine research](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs)
are maintained per category at the leaf owner. They choose and compare
existing mathematical engines at the actual supported domains. The kernel
uses the one released typed interface, independent of those choices. A
language-specific binding or PyO3 may be useful to a provider, but does not
become a kernel dependency.

## Mathematical sources and growth

- **Actual formal source:** use the accepted typed catalogue and the
  `Registry.Typed`, `Registry.Semantic` and `Registry.RouteDiscovery` APIs.
  Each category's own specification records its actual formal prerequisites.
  Exported metadata is documentation, not mathematical authority.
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
