# cas-dsl

## Why this project exists

The project began with explicit lattice-theoretic and algebraic-geometric research in SageMath, particularly the construction and boundary classification of KSBA compactifications of Coble moduli spaces. The computations require integral lattices, primitive embeddings, discriminant forms, arithmetic groups, orbit and stabilizer calculations, and their actual maps to the next geometric construction. See [the original computational programme](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md) and [the mathematical research history](HISTORY.md#the-original-objective).

The essential problem is that mathematically existing relationships do not automatically give the objects of different native implementations their applicable operations. For example, given a selected basis of a finite free module, the map
$$
U(R)^n \xrightarrow{\sim} U(M),\qquad (r_i)\longmapsto\sum_i r_i b_i
$$
transports a chosen set-product enumeration to the module. Define the product traversal once in Sets; modules and lattices use it through their actual mathematical structure. Likewise a ring product uses the underlying set product and componentwise ring operations, and a subgroup or stabilizer of a lattice isometry group should already be usable as a subgroup. The leaves should not implement new equality, composition, projection, enumeration, cardinality or generic universal-construction machinery for every stronger category. [Mathematical ownership](HISTORY.md#mathematical-ownership) gives the precise examples and hypotheses.

The repeated attempts to implement this inside Sage failed for concrete reasons:

| Experiment | What went wrong |
| --- | --- |
| research's owned preamble | Dynamic method-class placement, explicit forwarding, constructor threading and static projection repeatedly required repairs; new categories acquired only fragments of the existing interface. A general product-enumeration requirement still generated module/ring-specific repairs 197 days later. [Implementation history](HISTORY.md#research--constructor-and-inheritance-experiments). |
| sage-categories | Attempted to isolate a common Cat and private compiler, with leaves specifying only local mathematical structure and wiring existing libraries. The core and leaves were developed together against unstable internals; general limits, maps, equality and transport were duplicated in individual leaves. CAP/Catlab were ignored or only partially integrated, and native replacements introduced new boundary failures. The shared core acceptance was reopened on September 27. [Actual source-level failure analysis](HISTORY.md#sage-categories--design-and-stall) and [dependency integration history](HISTORY.md#cap-compilerforcap-and-gatlabcatlab-prior-art-already-used). |
| lean-cas-dsl | Attempted the formal/implementation separation and immutable mathematical tests. Its implementation nonetheless reconstructed selected data and introduced local semantic exceptions. The successor discards that implementation, not the mathematics. [Firewall history](HISTORY.md#formal-authority-and-the-one-way-firewall). |

The response is **one independent mathematical authority and one common interpreter**. For a formal structural functor $F:C\to D$ and an applicable operation $T:D\to E$, inherited functionality is the actual composite $TF$. A new category gains existing applicable operations; a new derived operation gains all existing eligible consumers. No repeated leaf implementation or forwarding table is required.

The independent author of the mathematics defines the interface in lean-categories. An independent acceptance author writes fixed mathematical DSL assertions against that interface, with independently established expected answers. The kernel interprets the checked mathematics and retains selected objects, maps and comparisons. Native category implementations supply only the stipulated computations, primarily by wiring existing mathematical libraries to the public contract. They cannot redefine the mathematics, introduce an inherited-operation special case or modify acceptance to fit their code. A bad leaf can fail an independent test; its implementation cannot decide what the test means.

The original September 29 owner instructions specify [zero leaf semantic authority](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1058-L1064) and [blind formalization, acceptance and implementation stages](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1367-L1373). The [technical history](HISTORY.md), [primary evidence](docs/history-evidence.md) and [source index](docs/history-index.md) document why this separation is required. The successor is under development; the [constitution](.specify/memory/constitution.md) governs the actual implementation.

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
