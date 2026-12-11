# cas-dsl

## Why this project exists

The original problem was to construct and explicitly describe KSBA stable-pair
compactifications of moduli spaces of Coble surfaces, extending
[the earlier degree-two Enriques compactification research](https://doi.org/10.1017/nmj.2025.10).
The geometric strategy relates Coble, Enriques and K3 period loci, their
Baily–Borel cusps, semifans and actual stable degenerations. See the
[research statement](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/current-work.md) and
[original computational programme](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md).

This requires explicit indefinite lattices, primitive embeddings, discriminant
forms, the arithmetic groups of the specified moduli problems, and orbits of
primitive isotropic lines and planes with their incidence relations.
For example, forgetting a polarization changes the arithmetic quotient;
the [unpolarized Coble quotient](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/heegner-report/coble-heegner-research-report/baily-borel-boundary-and-integral-cusp-problems.md#L19-L35) has one line cusp and
one plane cusp, whereas the [degree-two quotient](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L540-L553)
has four line cusps, seven plane cusps and thirteen incidences. A computation
must retain the actual acting subgroup, stabilizer, embedding, quotient form
and induced maps, rather than returning isolated matrices or invariants.
Those outputs are inputs to the later reflection, affine and stable-model
constructions. The [geometric research history](HISTORY.md#the-geometric-objective-compactifying-moduli-of-surfaces)
explains how these requirements changed as the mathematics developed.

Sage was the original working environment. Weeks of attempting the research
computations exposed computational limitations of the available Sage algorithms,
missing indefinite-lattice operations, inconsistent mathematical interfaces and
fragmented access to existing software. The
[early lattice-engine research](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/INDEX.md) compared Sage, Oscar/Hecke, GAP and
other systems operation by operation, with the mathematical hypotheses and
result types. The first response was to improve the Sage lattice library, then
to organize its methods at their mathematically correct owners throughout the
category hierarchy. This work preceded the separate sage-categories and Lean
projects. The mathematical method ordering, static projection of Sage's dynamic
categories and first-class functor implementations were already attempts to
solve this research problem inside Sage.

The difficulty is that research continually generates new mathematical
requirements. If an agent must write a new script, wrapper, conversion or
inherited method for every new construction, the effort of reconciling that
software eventually displaces the research. For example, an orthogonal group of
a lattice must already be a group in the mathematical sense: its subgroups,
stabilizers and actions must support the applicable existing operations on
groups, including operations introduced later. The discriminant module
$L^\#/L$ must support the applicable module operations; its quadratic form
and the actual quotient map provide its additional structure. These interfaces
must follow from mathematics, not from which native class happened to implement
the construction.

**cas-dsl is intended to make such mathematical growth compositional and
sustainable.** A researcher or agent should specify new mathematics once,
implement its genuinely new computations using the available native algorithms,
and immediately be able to compose the results with existing mathematics.
Neither the addition of a new category nor the addition of a generic operation
should require repairing all existing downstream implementations. The system
must preserve mathematical meaning even when a computational implementation
is incomplete or wrong.

The earlier Sage experiments attempted to realize this goal directly within
Sage's category system. Their repeated inheritance, construction, and
method-placement failures motivated the independent typed mathematical
authority and generic evaluator described below. See the
[original research and architectural history](HISTORY.md) for the actual
Sage workloads, method inventories, successive implementations and source
evidence, and the [topic/source index](docs/history-index.md) for the original
records. The [September 29 design discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L612-L619)
explains why the architectural change was necessary.

cas-dsl replaces the archived [lean-cas-dsl](https://github.com/dzackgarza/lean-cas-dsl).
The replacement is under development; [the roadmap](https://github.com/dzackgarza/cas-dsl/issues/1)
owns delivery. The [constitution](.specify/memory/constitution.md) governs its
architecture and the independently specified mathematical requirements.

Each leaf implements a category using suitable existing engines, in their
natural languages. The common Lean kernel determines mathematical meaning,
selects the actual declared computations and composes their results.

## Architecture

| Responsibility | Owner |
|---|---|
| Definitions, laws, interfaces, comparisons and formal obligations | [lean-categories](https://github.com/dzackgarza/lean-categories) (Lean) |
| Entire mathematical kernel: source reading, typed elaboration, route/realization selection, proof discharge, retained context | cas-dsl (Lean) |
| Language-neutral manifest, invocation, data and failure protocol | [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts) |
| Category leaves (each implements one versioned category interface) | [leaves](https://github.com/dzackgarza/lean-cas-dsl-leaves), in any language |
| I/O, opaque handles and session mechanics | Lean using the existing CasContract transport |

## Adding a category implementation

Read the accepted category interface from lean-categories and the corresponding
public contract. Import the existing engine and the released contract binding.
Connect the declared constructors, maps and operations to the native engine
calls; register the category version. The shared binding handles invocation,
data codecs and native-value lifetimes. The kernel supplies categorical
selection and composition for all registered implementations.

For example, use Sage's `Set(points)` and `S.cardinality()` to realize
finite-set construction and cardinality. The leaf returns the declared data;
the kernel retains the selected object and composes it with other categories.

## Development

Build a usable graph of concrete category implementations: finite sets and
maps with their actual predicate/cardinality interfaces; exact scalar and
algebraic parents and maps; ordinary modules, kernels, quotients and ideals;
then deeper algebraic, symbolic and formed mathematics. Develop these
interfaces together as the actual selected mathematical dependencies permit.
Recover the original spike's valid mathematics and language capabilities as
well as the complete independently specified successor workloads.

A category version defines supported domains, not a new category or a
restriction on the mathematical meaning of its operations. Each has its own
specification and research at the computational owner. Specify the literal
mathematical questions first; establish the public typed contract with the
first real category implementations. Develop the common checked Lean runtime
and its surface reader with those consumers. See the [mathematical scaffolding](specs/001-categorical-research-language/research.md#mathematical-scaffolding)
and [category-version milestones](specs/001-categorical-research-language/category-versions.md).

The replacement implementation is under development. Use the shared research
container and [validation guide](specs/001-categorical-research-language/quickstart.md).

## Specification and development

[Constitution](.specify/memory/constitution.md) ·
[Feature specification](specs/001-categorical-research-language/spec.md) ·
[Implementation plan](specs/001-categorical-research-language/plan.md) ·
[Execution contract](specs/001-categorical-research-language/contracts/execution.md) ·
[Literal DSL](specs/001-categorical-research-language/contracts/dsl.md) ·
[Tasks](specs/001-categorical-research-language/tasks.md) ·
[Validation guide](specs/001-categorical-research-language/quickstart.md)

Each category has its own [specification and engine research](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs).
The current [category milestones](specs/001-categorical-research-language/category-versions.md)
start with finite symbolic Sets and Cardinals. The original mathematical
acceptance corpus remains unchanged.
