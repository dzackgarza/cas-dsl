# Design decisions

## Why the replacement and workflow exist

The owner-approved reset replaces the archived lean-cas-dsl, not the
mathematical scope of that project. The recovered successor prototype at
[55ca799](https://github.com/dzackgarza/cas-dsl/commit/55ca799) immediately
recreated the rejected design: printed-metadata parsing, named mathematical
special cases, discarded selected routes, candidate input selection by a
Python runtime, raw JSON equality, a duplicate SDK and synthetic ambiguity
probes. The [purge at 86e1690](https://github.com/dzackgarza/cas-dsl/commit/86e1690)
removed that implementation rather than making it a foundation for incremental
repair. Recover the valid independent questions and domain requirements, not
the old runtime, its private representations or its test-only mechanisms.

The owner retained upstream Spec Kit after comparison with the archived
history. Kernel-first delivery, Custodian sealing and security-style process
gates preceded Spec Kit; dependency cycles and support-heavy plans
subsequently proliferated within it. The framework organizes work but
cannot repair a mistaken mathematical objective. Reuse its normal spec,
plan, tasks, implementation and convergence workflow; improve the contents
instead of replacing it with a parallel planning system. The documented
review integration is the native Frontier Simplify extension, installed
from the shared agent environment. The [native extension adoption](https://github.com/dzackgarza/cas-dsl/commit/13d7e85)
superseded the bespoke prerequisite-script workflow router. The common CLI
and skills are the normal route for remote and local agents; this is not a
security boundary requiring protection against deliberate evasion.

The [upstream Frontier Simplify case study](https://github.com/MongLong0214/frontier-simplify)
uses standing verification-machinery/product LOC and maintenance churn to
expose permanent support burden. Those signals, combined with actual
mathematical outcomes, are the reason for periodic and milestone reviews.
The old timing-record hashes, Custodian seals and corruption-replay machinery
are support regardless of their authors' claimed benefits; selected cone
retention and genuine mathematical behavioral tests are product-directed.
Neither product LOC nor passing meta-tests establishes delivered mathematics.
Use the existing measurement helper and approximate source classification.
The earlier invented percentage/line-count cutoffs, compulsory independent
reviewers, duplicated audit reports and custom workflow routing were rejected.
The response to drift is an adversarial examination of the abstraction,
including deletion or replacement if warranted, not a new compliance system.
Current engineering size and latency budgets are plan choices, not the
definition of the product or a substitute for correctness.

This records the decisions from the owner's 2026-11-28/29 recovery discussion.
The active constitution governs; archived design records remain evidence,
not competing instructions.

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
are maintained per category at the leaf owner. They derive the required
interfaces from the actual source questions and concrete ordinary CAS
functionality before comparing the existing mathematical engines at those
domains. The initial proposal to use Rust's BTreeSet rather than a CAS
merely to avoid dependencies was rejected: the purpose is to reuse complete
native CAS operations and dependent constructions, including maps and
presentations, with minimal wiring. Likewise the mandatory Rust-adapter
proposal was superseded by completely language-agnostic providers and
adapters. The current Sets comparison and any subsequent revisions belong
in its own research, not here. A Python SDK is compatible with this
architecture; a Python mathematical kernel or a host chosen to import
Sage/SymPy is not. The kernel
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

### Inheritance, mathematical definitions and the leaf boundary

The [research foundations §47](https://github.com/dzackgarza/research/blob/main/references/mathematical-theory-foundations.md#proposition-471-inheritance-by-composition-prop-inheritance-composition)
and [§51](https://github.com/dzackgarza/research/blob/main/references/mathematical-theory-foundations.md)
give the growth mechanism. If F:C→D is structural and T:D→E is a
construction, T∘F is already a construction on C: its object action is
T(F(X)), its arrow action T(F(f)), and the two functor laws follow by
substitution. The same argument on cores covers isomorphism invariants.
Introducing either F or T does not change the other definition. With the
constituent computational interfaces supplied, the checked composition
requires no additional primitive implementation. This is the reason to
formalize derived functionality at lean-categories rather than introduce
per-category methods, a second derivation registry or adapter obligations.

The historical [sage-categories complaints](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md)
document the failed black-box leaf premise: leaves knew about refinement,
native retention, dynamic classes and inherited identity/composition.
Its [system dependency rules](https://github.com/dzackgarza/sage-categories/blob/main/specs/system.md)
and the successor's [functorial execution model](https://github.com/dzackgarza/lean-cas-dsl/blob/main/specs/architecture.md)
specify the intended repair. Sage's controlled C3 solves an order
linearization problem, not equality of mathematical functors: see
Hivert and Thiéry, [Controlling the C3 super class linearization algorithm](https://arxiv.org/abs/2401.12740).
Use the upstream generating structural functors and checked comparisons,
not an independent host-language hierarchy. For k successive diamonds
there can be 2^k paths, yet if the required comparison is given in each
diamond, whiskering and composing those comparisons gives agreement with
one fixed route. The [conditional rewriting result in §53.5](https://github.com/dzackgarza/research/blob/main/references/mathematical-theory-foundations.md#proposition-535-conditional-decision-by-convergent-rewriting-prop-rewriting-decision)
does not promise arbitrary categorical equality is decidable. Establish
the required agreement at its formal owner; the resolver must not invent
it or lose possible competing bindings.

Sage's [finitely generated PID modules](https://doc.sagemath.org/html/en/reference/modules/sage/modules/fg_pid/fgp_module.html)
use an implementation built on free-module quotients. That representation
is not the category interface. For a finitely generated Z-module M, the
structure theorem supplies the existence of a Smith decomposition
M ≅ Z^r ⊕ ⊕_i Z/(d_i); a selected decomposition includes the actual
isomorphism and inverse. The [formal owner's presentation fibre](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md#definition-34-presentation-space-of-a-functor-value-def-presentation-space-functor)
and [lift/section definition](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md#definition-53-lift-and-section-def-lift-section)
distinguish existence from a choice. The [core module version specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/030-core-modules-r/spec.md)
already requires the actual Smith maps. Every implementation of the
admitted intrinsic interface must supply the required choice operation;
a consumer of Smith data takes that selected dependent result, not an
engine-specific matrix class. For choices φ_M, φ_N, the coordinate map
of f:M→N is φ_N f φ_M⁻¹; the intermediate isomorphism and its inverse cancel under
composition. Invariant factors alone do not give those maps. Cardinality
is inherited through the actual underlying set and its core, not a module
method. Adding a derived construction such as the cardinal of an
underlying cokernel needs no new port once its constituents are available.
The [published API reference](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/api/README.md)
already treats gcd and matrix rank in this manner. The choice of a native
Smith algorithm or optional fused composite is local implementation
research, not a mathematical prerequisite imposed on other leaves.

### What the competing architectures actually establish (December 2026)

The relevant comparison is the rate of correct integrated mathematics as
new independently authored domains and operations accumulate, not the
amount of generated code, language syntax, execution performance,
portability or ease of building a user-facing adapter. Sagebrush is a
port of existing mathematical functionality, with independent reference
checks; cas-dsl instead reuses implementations through a single formal
interface. A verification project such as Hex has a different additional
deliverable. Its progress cannot be compared to a port on the assumption
that both must prove all new algorithms. Do not infer language productivity
from this comparison; there is no paired agent-throughput experiment.
A new provider is chosen by the actual mathematical functionality and
complete typed outputs it supplies, not by a mandatory implementation
language. Haskell's [computational-algebra](https://konn-san.com/computational-algebra/)
implements generic polynomial/ideal operations and FGLM, including
runtime-reflected extension-field and quotient parameters, though the
[Hackage release](https://hackage-content.haskell.org/package/computational-algebra)
is from 2017; inspect the development repository before adopting it.
Rust's feanor-math and Algebraeon also contain substantial generic exact
algebra. Lean's existing executable libraries are distinct from its
extensive abstract Mathlib theory: importing a noncomputable definition
does not implement an algorithm. Reuse computational packages and
available semantic correspondences without a blanket requirement to
reimplement their algorithms or integrate their entire theory closure.
Sagebrush's independent-port restrictions are not cas-dsl's reuse policy.

The historical problem is the cross-product of new representations and
existing operations: each author must rediscover ancestor interfaces,
fill in forgotten methods and maintain conversions as the catalogue grows.
In [Thiéry's 2016 Sage–GAP semantic handle prototype](https://github.com/nthiery/sage-gap-semantic-interface),
the exact example is cardinality: the old handle could call GAP Size only
when constructed through particular group constructors, although Size is
a set operation. The prototype places handles in inferred Sage categories
and shares adapters at category owners. This is useful prior art, not
proof of independent mathematical authority: inferred backend properties
are not formal classifier evidence. Its multisystem discussion identifies
the n(n−1) potential directed pairwise adapters. The [2018 OpenDreamKit
modularity assessment](https://opendreamkit.org/2018/07/13/ModularityInMathematicalComputation/)
identifies tightly coupled integration (Sage) and duplicated independent
packages (GAP); its [Math-in-the-Middle work](https://opendreamkit.org/2017/03/25/Sage-MMT-export/)
uses a system-independent ontology and alignments. A common typed
mathematical interface is the relevant reuse mechanism, not a separate
ontology of native types, per-engine conversions or another adapter DSL.

For finite-dimensional V over F_q, a chosen basis gives a bijection of
its underlying set with F_q^n, so the cardinal is q^n. Cardinality is an
invariant on the core of the relevant sets, not on all set maps. The
number of elements is independent of the selected basis; numbering or
coordinates are not. The same underlying-set and power constructions
work for any admissible module realization, including quotients and
homology objects when the required mathematical maps are supplied.
The existing object-discovery workload includes finite, countably
infinite, uncountable and rank-zero cases. Do not implement module-local
cardinality or require enumeration to compute the cardinal of an
infinite set. Sage's [free-module tutorial](https://doc.sagemath.org/html/en/reference/modules/sage/modules/tutorial_free_modules.html)
attributes its separate FreeModule/CombinatorialFreeModule families
partly to historical accident. Sage also documents [a free-module implementation without a
distinguished basis](https://doc.sagemath.org/html/en/reference/tensor_free_modules/sage/tensor/modules/finite_rank_free_module.html)
separate from its based implementations; that valid mathematical
distinction must not fragment intrinsic module operations.

| Evidence / mechanism | Consequence for the selected architecture |
| --- | --- |
| Watt, [Post Facto Type Extension for Mathematical Programming (2006)](https://www.csd.uwo.ca/~watt/pub/reprints/2006-dsal-postfacto.pdf): declaring Integer a differential ring in Axiom indirectly coupled ordinary abelian-group interfaces to differential algebra; full interface type-checking took days. Aldor permits retroactive extension of domains and domain constructors without changing their representation. | Introduce structural relations and new constructions at their generating mathematical owners; old categories do not import future specializations. A post-facto implementation declaration is not a substitute for the checked structural functor or derived definition. |
| [Sage controlled C3 documentation](https://doc.sagemath.org/html/en/reference/misc/sage/misc/c3_controlled.html) explicitly distinguishes its linearization mechanism from intended semantics independent of linearization; Hivert–Thiéry (2024) show ordinary C3 cannot realize every suitable hierarchy. [OSCAR](https://docs.oscar-system.org/stable/LinearAlgebra/module_introduction/) documents two finitely presented module implementations with different domains and algorithms. | Correct linearization, multiple dispatch and separate optimized implementations can be useful locally but cannot establish coherent mathematical inheritance. Preserve the same intrinsic interface, exact selected domains and public maps; do not reproduce the native class graph. |
| [CAP derivations](https://github.com/homalg-project/CAP_project/blob/master/CAP/gap/Derivations.gd) declare prerequisite operations, possibly in other categories, and choose derived algorithms using applicability and weights. [Categorical towers](https://github.com/homalg-project/CategoricalTowers) give executable positive evidence: [internal symmetric-algebra modules in graded S4 representations](https://github.com/homalg-project/CategoricalTowers/blob/master/InternalModules/examples/RepS4InternalSymmetricAlgebraModules.g) use generic fiber products and homology; [the biset category (April 2026)](https://arxiv.org/abs/2604.18346) is built by composing standard categorical constructions. | Reuse these implementations where their actual interfaces fit. The general growth mechanism already follows from the formal compositional definitions; do not reproduce a separate derivation registry for that purpose. Algorithm alternatives/cost selection are local realization decisions, distinct from the mathematical definition. |
| Lynch et al., [GATlab (2024)](https://arxiv.org/abs/2404.04837), migrates models along maps of theories; for a theory map f:T→S the restriction of a model M is M∘f. Its [concrete model interface](https://github.com/AlgebraicJulia/GATlab.jl/blob/main/src/models/ModelInterface.jl) still requires operations supplied by models. [Hierarchy Builder (2020)](https://doi.org/10.4230/LIPIcs.FSCD.2020.34) uses factories/builders to evolve packed algebraic hierarchies compatibly. | These are restricted positive evidence for explicit mathematical interfaces and composition, not additional inheritance systems to build alongside lean-categories. A complete implementation of the required categories and dependent selections is still necessary. |
| [Algebraeon free modules](https://github.com/pishleback/Algebraeon/blob/main/rings/src/linear/finitely_free_module.rs) explicitly delegate set validation, equality, enumeration and size to their function-space implementation; [feanor-math ring documentation](https://docs.rs/feanor-math/latest/src/feanor_math/ring.rs.html) warns that distinct runtime rings can share an element type. | Strong static traits and generic defaults help but do not eliminate per-representation forwarding or establish selected mathematical identity. Runtime separation is not impossible in these languages: see Kiselyov–Shan's [Implicit Configurations](https://homes.luddy.indiana.edu/ccshan/prepose/p1214-kiselyov.pdf) and Rust's [generative brands](https://docs.rs/generativity/latest/generativity/). Neither establishes the required categorical inheritance. Supply the structural comparison once, let unchanged consumers use it, and retain exact parent data. |
| [Hex](https://github.com/leanprover/hex), [CompPoly](https://github.com/Verified-zkEVM/CompPoly), and [SymLean](https://github.com/lean-dojo/SymLean) supply relevant executable algebra or certified computation. [Alkahest](https://github.com/alkahest-cas/alkahest) uses symbolic computation and optional Lean certificates. [DeepAI CatLab](https://github.com/deepai-org/catlab/blob/main/Catlab/Operators/TheoryFamily.lean) constructs theories parametrized by syntactic generator assignments, not the needed general executable models of mathematical objects. | Investigate these and newly active GitHub projects for actual reusable computations, formal interfaces and generic extension examples, not only established CAS brands. Neither large algorithm coverage, a certificate-producing interface nor an AST of a mathematical theory is evidence of the full categorical growth mechanism. |

In particular, Hex's [design](https://github.com/kim-em/hex-dev/blob/main/SPEC/design-principles.md)
uses narrow computational packages and separate mathlib correspondence
packages. Its dimension-indexed [matrices](https://github.com/kim-em/hex-dev/blob/main/HexMatrix/Basic.lean),
defining-polynomial-indexed [finite fields](https://github.com/kim-em/hex-dev/blob/main/HexGFqField/Basic.lean),
and [tower flattening maps](https://github.com/kim-em/hex-dev/blob/main/HexNumberFieldTower/Flatten.lean)
are strong reusable components. Its commits [#8473](https://github.com/kim-em/hex-dev/commit/6ca15de629ecd456d446fe990cc67e6649e17dde)
(overlapping matrix scalar actions), [#9193](https://github.com/kim-em/hex-dev/commit/f0899e8ba06158356af9a7ce8e157ff098d36497)
(duplicate/import-sensitive instances) and [2d4948d](https://github.com/kim-em/hex-dev/commit/2d4948df77c72df4556b22304fdc53569a268503)
(replacing PolyOps abstraction by DensePoly in consuming libraries) show
that dependent typing and independent packages alone do not supply
coherent general mathematical inheritance. Do not require Hex to become
a general CAS: use its relevant executable packages as leaves with the
formal owner defining the mathematical meaning. Inspect the actual released
library and compatibility, rather than treating a planned library in
hex-dev as available. Reuse existing correspondence proofs when useful;
ordinary native computations are not obliged to supply new correctness
proofs for their results.

Wieser's [scalar-actions paper](https://arxiv.org/abs/2108.10700) and
[multiple-inheritance hazards (2023)](https://arxiv.org/abs/2306.00617)
explain why typeclass coherence is a separate issue even in Lean.
For example, on the same scalar field and carrier K=F_4, the usual
action a·x=ax and the action a·x=a²x differ: Frobenius is a field
automorphism, and for a generator α with α²+α+1=0 the two actions on 1
give α and α+1. Both satisfy the module laws by restriction along
field homomorphisms. Thus equality of carrier and scalar types does
not identify selected structure. Likewise matrices with compatible
dimensions need not be composable coordinates of the intended maps if
the two intermediate bases differ; the actual comparison map must be
inserted. A natural isomorphism does not give equality of arbitrary
choice-sensitive results. Use the exact comparison required by the
typed downstream operation.

**Conclusion and limits of the evidence.** No inspected general-purpose
CAS demonstrates both directions of this extension model at the required
generality. CAP and GATlab in particular give positive evidence for
restricted instances, not counterexamples to functorial inheritance.
The proposition removes the need for extra definitions/implementations of
T∘F and hence that mandatory source-edit cost. In particular a new derived definition
should add one definition at its actual owner, not an entry for every
existing descendant; a new leaf supplies its own immediate mathematical
interface, not a catalogue of all ancestral methods. It is not an empirical
claim that all engineering complexity remains constant or a theorem
that all operations have executable algorithms: supply the primitive
obligations on their admitted domains, retain selected data and prove
the appropriate generic interpretation and comparisons. Do not respond
to an absent implementation by making a native representation a
mathematical hypothesis or requiring separate leaf work for a derived
definition. Confirm the complete result in the real unchanged consumer
and the prescribed frozen-extension trials. No catalogue-size or
generated-LOC metric can establish this result.

### Agent development feedback

The porting comparison's relevant causal evidence is [Sagebrush
development](https://github.com/sagemathinc/sagebrush/blob/master/DEVELOPMENT.md)
and its actual regressions: [#1370](https://github.com/sagemathinc/sagebrush/commit/72a0376a28ea14cdb6636635c4d87a54327e43ad)
silently truncated incompatible matrix shapes; [#757](https://github.com/sagemathinc/sagebrush/commit/f9cfbb742f0f14e22a6929d257b986c38a93c8bb)
confused polynomial coefficients with a new series variable; [#823](https://github.com/sagemathinc/sagebrush/commit/621d2892cd3532117a84cb73b246a12aea1bf839)
accepted invalid exact/inexact coercions; [#2365](https://github.com/sagemathinc/sagebrush/pull/2365)
mispropagated fractional-power precision; [#2587](https://github.com/sagemathinc/sagebrush/commit/e3ee6de65542f0e7940be0072907a958bf6c75b0)
failed to terminate on erf(0). Some failures were in the compatibility
layer, so changing only a kernel language would not remedy them. Typed
dimensions, selected mathematical parent/structure and precise
operation domains prevent specific classes of invalid compositions;
ordinary typing alone does not establish correct coercions, precision
formulae, termination or numerical answers. Use independent
mathematical expectations and differential reference computations.
Choose stronger contracts where they eliminate repeated failures,
not because code is prettier or uses more type-level constructs.

The immediate engineering advantage of Lean must be earned through
its actual feedback loop, not presumed from the language. Rust's
targeted Cargo check/test and GHC's typecheck/interface reuse are
analogous local feedback mechanisms; no measured comparative ranking
was established. The useful mechanisms here are Lean's
[module visibility](https://lean-lang.org/doc/reference/latest/Source-Files-and-Modules/),
semantic import analysis and native artifact reuse in
[Lake](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/),
and [Beam](https://github.com/leanprover/lean-beam)'s persistent
elaboration, version-associated diagnostics, concurrent speculation and
checkpointing. Keep the stable declared interfaces below frequently
changed native implementations, and avoid reverse dependencies on
future extensions or aggregating unrelated mathematical libraries in
the inner loop. Expose typed definitions and dependent signatures to
agents, not a parallel metadata or semantic runtime. Keep private
implementation changes from invalidating unrelated consumers where
the module API permits; the categorical graph may contain mutual
structural maps, but this does not imply cyclic physical imports.

[#16](https://github.com/dzackgarza/cas-dsl/issues/16) already owns the
complete executable feedback work, including the measured historical
[stall](https://github.com/dzackgarza/lean-cas-dsl/issues/73) and
[edit-to-result investigation](https://github.com/dzackgarza/lean-cas-dsl/issues/84).
Coordinate with [lean-categories#248](https://github.com/dzackgarza/lean-categories/issues/248).
Use the pinned Beam rather than assume upstream main's interfaces:
[status](https://github.com/leanprover/lean-beam/blob/main/docs/STATUS.md)
and [sync/checkpoint semantics](https://github.com/leanprover/lean-beam/blob/main/docs/SYNC_AND_DIAGNOSTICS.md).
Speculative elaboration is neither a persisted edit nor a mathematical
result; checkpoint readiness is not clean batch verification. Refresh
dependent contexts and the actual CAS runtime after changes; avoid
racing external builds with live Beam documents. Measure the whole
repeated edit-to-current-diagnostics and edit-to-original-consumer
interval, not a cold-install or isolated compiler microbenchmark.
See [quickstart](quickstart.md#development-feedback) for the work
sequence and the existing issue for progressive verification recipes,
negative controls and the required measured improvement. This is
foundational development infrastructure co-developed with the first
real slice, not another production interpreter or a gate requiring
all mathematics to exist before meaningful feedback.

The old [formal source selection contract](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/contracts/mathematical-input.md)
continues to govern complete reading, whole-family agreement, admitted
designation, choices and dependent selected data. No old implementation or
generated metadata parser is inherited.

## Mathematical scaffolding

### Decision

Use breadth-first mathematical growth with closed concrete interfaces, directed
by spike recovery. A category implementation is a versioned supported domain
of its actual interface, not a claim to implement every computation possible
in the category. Start with small usable extents and maps, then connect a
wide graph of concrete algebraic parents, maps, actions and outputs. Deepen
each interface when another mathematical workload demands it. Retain the
spike as a minimum mathematical recovery target, not as an architecture or
as a list of special cases to implement.

There are three distinct strategies:

- Direct recovery of the spike gives a concrete independent target and favors
  existing CAS algorithms, but its original local operations and artificial
  receiver classes cannot determine the new categorical decomposition.
- Strict bottom-up completion gives a useful ordering for structural
  prerequisites but overconstrains delivery if it requires a complete lower
  category before any higher category. The structural graph is not a DAG,
  and result and parameter dependencies are not generally structural arrows.
  General sets and functions are much broader than the concrete domains
  required for elementary arithmetic and rational linear algebra.
- Broad concrete interfaces plus demand-driven deepening permit early
  composability. Use the actual selected categorical data of a mathematical
  question to determine its required interface, then extend the category
  versions together until that workload works. This preserves both the
  foundational discipline and the spike's concrete target.

The third is the selected plan. This is an engineering choice, not a theorem
that category theory mandates one development order. The
[Sage category framework](https://doc.sagemath.org/html/en/reference/categories/sage/categories/primer.html)
shows how generic operations on structured parents can be shared across
existing implementations. [Catlab's categorical algebra interfaces](https://algebraicjulia.github.io/Catlab.jl/stable/apis/categorical_algebra/)
show existing finite-map and limit data with actual cones, not just cardinality
answers. These are examples of reusable computational interfaces, not
requirements to replace the engine decisions in the individual leaf research.

### What recovery means

Use the original [SPEC.md at 73bfb11](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb11/SPEC.md),
the [first spike tests at a69aeb8](https://github.com/dzackgarza/lean-cas-dsl/blob/a69aeb8/tests/test_e2e.py),
and the already researched [spike inventory at db211fb](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md).
The latter covers the original notebooks, specification, roundtrip and
end-to-end tests and Lean tests, including the expanded spike at 32e6872.
Reuse that inventory rather than invent a second list.

Its companion [statement-to-operation derivation](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md)
and [source routes](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/workload-routes.json)
are the requirements evidence for the original workload. Derive the
category API backwards from the actual source definitions, assertions
and later uses of their maps and results. For example, the R01
annihilator requires the selected quotient scalar map, restricted
module, core invariant to discrete ideal objects and actual principal
ideal comparison. It does not require a general ideal decomposition
or lattice algorithm. P13 requires the actual root multiset and its
multiplicity/size/support maps, rather than a new factorization result
ontology. RX-LIFT requires the actual typed carrier/value morphisms,
restriction object, forward/inverse comparisons and induced factors
with the selected cone; a numerical kernel alone cannot realize it.
The early category versions are the closure of these requirements and
the concrete basic CAS construction questions, not a list of all
mathematically possible methods. The latter source of requirements
does not make unrelated categories prerequisites for spike recovery.


Its 157 computational rows include 92 carried by the then fixed workloads,
9 partly carried and 56 not carried; the inventory also identifies 38
non-category features and 18 spike ceilings. These are archival counts,
not current execution results. The two sets of acceptance obligations are
not interchangeable: the original 32 fixed files remain unchanged and
the valid missing spike questions must be admitted and executed as well.
A refusal outside the promised spike is not itself a successful computation
to recover, but later accepted workload obligations remain due. Preserve
the original B0 and parity scopes of the [archived specification](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/spec.md)
as well as the successor's extended research scope.

The early historical tests already exercise integer and residue arithmetic,
integer factorization, polynomial coefficient change and factorization,
rational matrix inverse and determinant, a cyclic integer module's
annihilator, arithmetic progressions and selected indexing, cardinality,
structured missing-implementation and failure atomicity. These are a useful
early connected target after the initial finite interface. The expanded
spike adds exact algebraic real/complex values, finite and symbolic sets
and functions, subspace equality, images and kernels, calculus, differentials
and primitives, and series/truncation. A scope limited to the current
permanent and extension files alone misses parts of this target.

Use the archived proposed assertions as mathematical candidates, not an
oracle to copy uncritically. For example, a double root gives a one-element
root support but a multiplicity-two root multiset; the historical first
spike's integer indexing order and the expanded spike's selected
Denumerable order differ. Make the selected enumeration explicit, and
admit the appropriate actual root result type. Recover the later selected
spike convention using its actual ranking and inverse, rather than pretending
countability determines it. The leaf author gets the admitted interface,
not the independent fixture answers.

### The dependency relation

For a selected mathematical question and its required continuations,
take the closure of the actual formal declarations, supported typed
inputs, outputs, maps, hypotheses, comparisons and demanded computational
ports needed to execute it. Close under the prerequisites of each included
obligation. If the same interface participates in several questions, use
their union: the union of closed sets of obligations is closed, because
each included obligation and all of its prerequisites belong to one of
those closed sets. This observation explains why mutually dependent selected
interfaces can be delivered jointly and why unrelated operations need not
precede a given workload. It is not a new dependency solver, generated
registry or progress system. Resolve the actual route in Lean and exercise
the actual leaves and continuations.

The [previous structural scaffold](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/scaffolding.md)
was a source-derived snapshot with 100 registered categories, 49 reaching
Sets under its chosen cut and 51 not doing so. It cut the outgoing Sets
edges to calculate a height. Its
[category-scope assignment](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/category-scope.md)
placed rows in the latest category in that ordering, including parameter
categories. Those are historical research aids, not authority for operation
ownership or a complete execution dependency order.

The following concrete corrections are supported by the current inspected
lean-categories source at c22a329 (paths under
LeanCategories/Catalogue/Semantics):

1. **Sets and subobjects are mutually dependent even in the finite domain.**
   Foundation/Subsets declares structural functors in both directions,
   fun.sets.whole_subset and fun.subobjects_sets.domain. Therefore a
   strict topological order of these two categories is impossible: either
   one would have to be strictly earlier than the other. Moreover the
   membership/equality methods belong to Subobjects(Sets); the corresponding
   functors from Core(Subobjects(Sets)) have point/subset predicate element
   categories as targets. These interfaces belong in the initial finite
   frontier, not after Sets@2. Foundation/Cardinality declares the separate
   fun.sets.cardinality from Core(Sets) to Cardinals. FiniteSubsetLiterals
   gives a point of a power object via Finset; the initial actual finite
   extent, selected inclusion and quoted-symbol ambient must be available
   independently upstream.
2. **Algebra branches and has coherence obligations.** The direct ring
   multiplicative-monoid path and its semiring path have the registered
   comparison in Algebra/ComputationDerivations; Algebra/NamedRings and
   AdditiveOperations also compare the actual underlying-carrier actions.
   The additive and multiplicative structures must remain distinct.
   The complete existing RX05 workload is an early algebraic target, not
   a sample of ring arithmetic in isolation. The construction graph contains
   more than one structural path; verify the required whole-family agreement
   rather than choosing one route by order.
3. **Module parameters and output categories are real dependencies.**
   Modules/CatalogueRegistration has a ring-parameterized family and its
   fibre inclusion, underlying action, projection and reindexing. The
   projection to the scalar ring is not structural inheritance. In
   Modules/Rank and Modules/Operations the rank and annihilator functors
   have domain Core(Modules) and targets Cardinals and Ideals,
   respectively. The latter was absent from the successor's milestone
   table. The ordinary arrow kernel/image/cokernel/coimage constructions
   also require actual subobject/quotient objects and defining maps.
   These interfaces can be developed on rational vector spaces and selected
   residue modules without completing all formed-module computations.
4. **Countability and enumeration are different.** Foundation/CatalogueRegistration
   provides the countable and enumerated classifications; Foundation/Rankings
   registers selected finite and countable rankings, realized positions,
   index maps and nth. Its nth is a map defined on realized positions, not
   an arbitrary integer index into every countable set. Establish the
   named selected integer/rational rankings before recovering those calls.
5. **Parameters do not transfer an operation's ownership.**
   Algebra/NumberSystems and Semirings register gcd and primality as
   Sets morphisms; Algebra/Polynomials registers the polynomial maps,
   including full factorization data; Algebra/LinearAlgebra registers
   determinant, trace, rank, characteristic polynomial, kernel and span
   maps in Sets, and matrix-linear-map construction in Modules. A selected
   polynomial ring, field or module parameter must exist, but does not
   move a Sets-owned port to a ring leaf. Extend those concrete Sets
   interfaces concurrently with the relevant algebraic versions.

For example, the residue module can be specified with the existing
restricted-regular construction in Modules/IntegerResidueModules. For the
actual quotient map q : Z → Z/4, the annihilator of the restricted module
is ker(q) = (4): every element of ker(q) acts as zero, and an annihilator
element acts as zero on the class of 1, hence lies in ker(q). An independent
acceptance question must compare the returned *ideal* with the actual
principal ideal in Ideals(Z), not compare a scalar generator with an
untyped string. The admitted ideal-value constructor/equality and exact
computational interface still need to be established upstream.

The [integration table](category-versions.md) selects the initial finite,
broad elementary algebra, exact algebraic/symbolic and formed/lattice
frontiers. They can overlap as soon as a particular workload's prerequisites
exist. All category-local specifications and engine choices remain with the
leaf repository. This analysis is based on inspected declarations and
historical workload sources; the current full typed catalogue and
computation closure must be checked on the compatible published tuple
before treating any of these versions as executable.


### Check against the typed imported catalogue

The shared Lean environment was queried through LeanCategories.Catalogue.Semantics
and semanticState rather than a printed-metadata parser. On the installed
prebuilt catalogue it returned 96 categories and 58 immediate structural edges.
The actual edges include Sets ↔ Subobjects(Sets) and Core(Sets) ↔
Core(Subobjects(Sets)). Cardinality is nonstructural from Core(Sets) to
Cardinals; the point/subset predicate functors start at Core(Subobjects(Sets)).
The modules fibre inclusion is structural; reindexing, underlying and
projection are nonstructural in the queried state. Rank and annihilator have
distinct actual cardinal/ideal result categories. Kernel/image/cokernel
constructions retain their actual subobject or quotient interfaces.

The query also exposes a stale-build discrepancy: the inspected
Algebra/ComputationDerivations.lean declares the ring-to-semiring and
semiring-to-monoid routes, and Algebra/AdditiveOperations.lean declares the
additive-group-to-additive-monoid route, but those edges were not present in
the imported prebuilt state. Thus this is evidence about the installed
typed state, not proof that it is the complete current source catalogue.
Resolve the shared source/build tuple before interface release and before
claiming whole-family agreement or coverage. Do not derive a competing
catalogue from this observation.

The selected Mathlib Denumerable equivalences were evaluated independently
on indices 0 through 4: integers give 0, -1, 1, -2, 2 and rationals give
0, -1, -1/2, 1, 1/2. These are the choices used by the named ranking
obligations, not a canonical ordering of every countable set. The actual
chosen ranking and inverse are part of the formal interface.

The category research records the subsequent native API probes on the
installed Sage/GAP image. In particular finite labeled operation tables,
factorization units and multiplicities, principal integer ideals, exact
complex square roots, rational interval endpoints, repeated polynomial
roots, exact matrix kernels/images and lazy power-series coefficient
evaluation were exercised. These verify individual native APIs, not the
complete leaf, shared contract or checked runtime. The independent
recovery source and its mathematical justification live in
[tests/spike](../../tests/spike/README.md).

## Higher-categorical semantics and intrinsic invariants

### Adopt the existing foundations

The mathematical authority already states the intended universe in
[FOUNDATIONS.md](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md),
Definitions 1.2–1.4, 2.1, 3.1–3.4, 8.1, 9.1, 10.2, 13.10–13.11,
44.1–44.5, 46.1–46.4, 49.1–49.2 and Conventions 64.1–64.6,
64.14–64.16. Its source is the research programme's
[mathematical foundations](https://github.com/dzackgarza/research/blob/main/references/mathematical-theory-foundations.md).
The original lean-cas-dsl C7 and FR-021 explicitly required this
higher universe and the adequacy of truncated execution. The replacement's
ordinary-category wording omitted that requirement. Restore it, including
the existing foundation programme in lean-categories issue #30 and feature
005. Do not define a different category ontology at the kernel or leaf.

An object X is the point h_X:*→C. A morphism f:X→Y is the point
h_f:*→Map_C(X,Y); the mapping object in the ambient (∞,2)-category is
Fun(C,D), retaining its noninvertible natural transformations. An element
of a decoded object is a point of that object. For a representable
underlying-element functor, the actual corepresenting object gives the
equivalent generalized element. For example Hom_R(R,M) ≅ U(M) by
evaluation at 1, with inverse m↦(r↦rm). The set-valued realization is
the 0-truncated case. See Kerodon
[Corollary 4.7.4.23](https://kerodon.net/tag/06RE) and
[§4.7.6](https://kerodon.net/tag/0583).
Ordinary nerve realizations preserve their actual functors, mapping sets
and ordinary natural transformations. Higher data and homological
constructions require the appropriate model and comparisons, not a
claim that every derived construction is an ordinary one. For example
derived tensor of Z/2 with Z/2 over Z has H_1=Z/2 (compute using the
two-term free resolution with differential 2); the ordinary tensor
alone is not adequate for that observation.

### Arity and coherent operations

For a cartesian ambient E, the operation classifier is the
homotopy pullback of Ar(E)→E×E along X↦(X^n,X), with the actual
universal operation. In the fixed ordinary domain, an associative
operation has a unique n-fold operation for n≥1 obtained from the
binary operation: induction using associativity gives equality of
all bracketings (split into the first k inputs and the remaining
inputs, then induct on the second block). A nullary operation
requires the selected unit. Independence of permutations requires
commutativity as well (adjacent transpositions generate the
permutation group). The higher analogue is the specified algebra over
the associative operad, modeled by a coherent A-infinity structure,
and, for unordered finite families, the specified commutative/symmetric
operadic structure. These are the actual boundary and matching-object
constructions of FOUNDATIONS §§8–11; the appropriate operadic model
and fillers are mathematical data. A binary map alone supplies none
of this coherence. A morphism X×Y→Z with unrelated types is not a
variadic operation by default.

Use a finite index object S and a family a:S→U(R), rather than
host variadic overloads. An ordered n-tuple is the specialization
S=Fin(n). A selected finite enumeration or permutation transports
the input along the actual bijection. A fold or finite-family
operation may be implemented by a single native CAS call, with
the same admitted mathematical meaning.

### Ideals, generators and gcd

For commutative R, let I_R be the actual poset category Ideal R
of ideals by inclusion. It already exists as
LeanCategories.Algebra.Ideals in Algebra/Ideals.lean. Its principal
and finitely generated refinements PrincipalIdealCat and
FinitelyGeneratedIdealCat are full subcategories. The catalogue's
current cat.ideals_r is Disc(Ideal R); that is the core of the
ideal poset up to the canonical equivalence, not the entire
ideal category. In particular the annihilator functor on the
core of modules is unchanged mathematically: compose its discrete
target with the actual inclusion/equivalence to Core(I_R).
Expose the full poset and the actual submodule functor in the
formal owner (the existing #203 and #225 work). Do not conflate
the discrete invariant view with the inclusion-order view.

For a ring homomorphism f:R→S, ideal extension Ideal.map f and
contraction Ideal.comap f are the existing functors I_R⇄I_S
and their adjunction (Ideal.map_le_iff_le_comap). The corresponding
ring–ideal pair category uses morphisms f with f(I)⊆J and quotient
R/I→S/J. To fix R as a PID, pull back the ideal family along the
point h_R:*→PIDs, where PIDs is the full replete property subcategory
of commutative rings on principal ideal domains. The result is the
fixed-ring fibre, not the full subcategory of PIDs on R (which
retains all ring endomorphisms). A scalar of R is a point of the
decoded U(R), not a ring endomorphism.

Given a:S→U(R), the free-module adjunction extends it uniquely to
ã:R^(S)→R, e_s↦a(s). Its image is the ideal generated by a:
the image consists precisely of finite sums of r_s a(s).
Thus Ideal.span(range a) is the ordinary image, with actual mono
i:I↪R and epi q:R^(S)↠I satisfying ã=i∘q.
Mathlib supplies Finsupp.linearCombination and
Finsupp.range_linearCombination, Ideal.span and the existing
module image/coimage constructions. For finite S, R^(S) is
canonically equivalent to R^S by the finite-support comparison.
The selected free cover is the actual FreeCover(R,S) object
(LeanCategories/Modules/TruncatedResolutions.lean), not a list
reconstructed from the ideal. Its ordinary epi need not be a
derived equivalence. The ideal/submodule and quotient/image
observations here are classical, with the appropriate truncated
realization explicitly stated.

For fixed S, the category of ideal generating presentations is
the pullback of FreeCover(R,S)→Mod_R along I↦the underlying module
of the actual ideal inclusion. An object retains I↪R and its
cover q:R^(S)↠I; an arrow uses an ideal inclusion and a
cover-preserving square. For varying finite S use the actual
index family (transport along index bijections), or select S in
the fibre. The existence of some finite cover is finite generation,
not a chosen cover. Evaluation of q on the canonical basis followed
by i recovers a. Conversely starting from a recovers its actual
image factorization; the comparison is the uniqueness of that
factorization with its defining maps. Selecting generators from I
is a point in this presentation fibre, and the two directions do
not supply an equivalence between all generating families and ideals.
The forgetful map has generally many choices over one ideal.

For principal ideals, the generator relation is
G_R={(I,d): I principal, span{d}=I}. Its projection to principal
ideals is a family of choices on the core; its other projection
is the actual point of U(R). It is the singleton-index case of
the generating presentation above (the corresponding cover is
R↠I). A generator selection is a section on the admitted domain,
or a particular selected point of the fibre. Do not make it a
nonconstant functor from the inclusion poset to discrete U(R):
0→I for every I would force all images equal. In an integral
domain, two generators of a nonzero principal ideal differ by
a unit: if a=rb, b=sa then (1−rs)a=0, hence rs=1. Conversely a
unit multiple has the same ideal. The zero ideal has generator zero.
The actual principal ideal poset is thus the poset of associate
classes with reverse divisibility order, including zero.
The normalized generator on Z is its nonnegative generator;
on K[x] for a field K the monic generator, with zero for zero,
is another admitted normalization. There is no section natural
under all PID isomorphisms: on Q[x] the automorphism x↦−x fixes
(x) but fixes none of its generators cx, c≠0. A normalized
selection must retain its convention and applicable comparisons.

For a finite family a in a PID, define ideal-valued gcd as the
ideal I=span(range a), followed by the principal-generator lift
only if requested. Equivalently I is the finite join of the
principal ideals span{a_s} in the ideal poset, where join is sum.
This follows because an ideal contains all a_s iff it contains
their generated ideal. Hence it is independent of bracketing,
permutation and repetition; the empty join is zero. The ideal
sum is the commutative idempotent monoid structure under inclusion.
The normalized gcd of the family is its selected generator. For
Z, span{gcd(a,b)}=span{a,b} by Mathlib's span_gcd (see
RingTheory/PrincipalIdealDomain.lean, also IsBezout.span_gcd);
the binary NumberSystems.gcd agrees with the normalized integer
specialization. By uniqueness of the nonnegative generator and
the join law, every binary bracketing computes the same n-ary
answer. The same ideal generator interpretation holds for a
finitely generated principal ideal in a Bézout domain. A general
GCD domain has a divisibility gcd on associate classes instead:
in the UFD Q[x,y], gcd(x,y)=1 while (x,y) is proper, since
evaluation at (0,0) annihilates its generators but not 1.
These two admitted interpretations must remain distinct.

### Cardinal-valued rank and its finite realization

The formal Rank_R:Core(Mod_R)→Disc(Cardinal) is the actual
Module.rank invariant (Modules/RankFunctor.lean). On a free
module it is cardinality of a basis index set, independent of
the chosen basis by the rank/basis theorem with its admitted
rank hypotheses. On general modules use the declared Module.rank
definition and its hypotheses; a basis is not presumed to exist.
Finite locally free rank at varying primes is a different
rank function; derived virtual/Euler rank is a different invariant.

For a selected linear map A:M→N the rank of A is
Rank_R(dom(Im(A))) with the actual image mono in Subobjects(Mod_R).
This extends to matrix presentations: A∈Mat_{m,n}(R) determines
a linear map R^n→R^m via the selected coordinates; its rank
is the same invariant of its image. For a field and finite
m,n this image is finite-dimensional, hence the cardinal is
finite. For the selected square-matrix domain over nontrivial
commutative rings, the existing formal owner already proves
LinearAlgebra.rank_matrixLinearMap, rank_le_size and
rank_cardinal_image: (Matrix.rank A : Cardinal) =
Module.rank R (LinearMap.range A.mulVecLin), under the stated
Nontrivial hypothesis. Preserve those exact hypotheses rather
than generalize field rank to arbitrary rings by fiat.

The comparison n↦#Fin(n) identifies discrete ℕ with the full
subcategory of Disc(Cardinal) on finite cardinals. Injectivity
is Mathlib Nat.cast_injective (using the CharZero instance for Cardinal), and every finite cardinal
has this form by the definition of finiteness. Its inverse is
the finite-cardinal observation, not unrestricted Cardinal.toNat
(which sends infinite cardinals to zero). If ordered observations
are wanted use the corresponding ordered comparison with
Cardinalities. The public rank and span-dimension operations
therefore return cardinal objects through the actual image/domain
and core-rank functors. The existing natural-valued
mor.sets.matrix_rank and mor.sets.span_dim declarations are
finite observations (finrank) with explicit comparison; register
the public rank reading at the actual cardinal-valued construction.
Do not silently reinterpret the natural result as a cardinal or
keep two meanings of rank selected by engine. A leaf can use
Matrix.rank(), rank(), or finrank() privately and return the
actual finite cardinal representation through the common contract.
This avoids an unnecessary materialized basis while retaining
every demanded image, basis or presentation when that data is
part of the question.


The independent source `tests/category-versions/ideal-generators-v0.cas`
tests the finite specializations of these constructions. The integer
families (6,10,14), (2,4,6), (-6,10,14) all generate (2): all
entries are even and 2 is either an entry or an integer combination
(e.g. 2=2·6−10 and 2=2·(-6)+14). The zero and empty families generate
zero. A selected cover recovers I since its image is I by
surjectivity, not because it reuses the original generating tuple.
The rational matrix with rows (1,2) and (2,4) has image the line
spanned by (1,2), by direct multiplication, with nonzero first
column. A one-element basis gives cardinal one; its finite natural
observation is one by the stated comparison. These requirements
do not prescribe a generating basis or depend on a CAS's result.
