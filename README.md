# cas-dsl

## Why this project exists

The project began with explicit lattice-theoretic and algebraic-geometric research in SageMath, particularly the construction and boundary classification of KSBA compactifications of Coble moduli spaces. The computations require integral lattices, primitive embeddings, discriminant forms, arithmetic groups, orbit and stabilizer calculations, and their actual maps to the next geometric construction. See [the original computational programme](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md) and [the mathematical research history](HISTORY.md#the-original-objective).

The essential problem is that mathematically existing relationships do not automatically give the objects of different native implementations their applicable operations. For example, given a selected basis of a finite free module, the map
$$
U(R)^n \xrightarrow{\sim} U(M),\qquad (r_i)\longmapsto\sum_i r_i b_i
$$
transports a chosen set-product enumeration to the module. Define the product traversal once in Sets; modules and lattices use it through their actual mathematical structure. Likewise a ring product uses the underlying set product and componentwise ring operations, and a subgroup or stabilizer of a lattice isometry group should already be usable as a subgroup. The leaves should not implement new equality, composition, projection, enumeration, cardinality or generic universal-construction machinery for every stronger category. [Mathematical ownership](HISTORY.md#mathematical-ownership) gives the precise examples and hypotheses.

This was an explicit design requirement on May 18, not a retrospective example. The [original Spec Core implementation](https://github.com/dzackgarza/research/blob/2b8a3e9ec5daccd543c5c3c56cc8dee4154b0634/category_specs/modules/free_module_witnesses.py) records the intended $\mathbb Z^2$ enumeration as a missing set-product obligation. It constructs a report about the Cartesian power, not the module together with its executable basis comparison. The same problem persisted into the [August 20 preamble](https://github.com/dzackgarza/research/commit/83b25ed40398ad85c183865923457595a4148231): a free integral module still lacked its chosen enumeration, so the repair computed cardinality on the module and forwarded it to formed modules. This is exactly the direction of implementation the original requirement sought to eliminate. For a concrete native failure, [Sage's free-module iterator](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/free_module.py#L2489-L2594) uses integer coefficient tuples for an infinite enumerated ring and cannot generally exhaust a rational vector space, although the rational-field and fair Cartesian-product iterators already exist. The intended remedy is not another module-local iterator.

The issue also concerns maps, not just object methods. If a Smith normal form computation gives $UAV=D$, the diagonal quotient has the same isomorphism type as $\operatorname{coker}(A)$, but the quotient map from the original codomain is $\pi_D U$. Discarding that map loses the data needed for subsequent induced morphisms. The [July quotient failure and repair](https://github.com/dzackgarza/research/commit/bbcafc1b8aadae87a6f2ecdb3fa35fb66f29fe0f) arose precisely because a lattice's actual relation inclusion was replaced by an ambient-coordinate test. Similarly, the [September Hom repair](https://github.com/dzackgarza/research/commit/9dd1cca6fb36c0690e09b567c2968c4d787d2e18) found that a second generic Hom family returned module maps when algebra maps were required. Neither a shared native representation nor an inherited method name establishes the correct mathematical construction. The [primary-source history](docs/history-evidence.md#part-xiv--the-original-mathematical-requirements-recovered-from-primary-conversations) traces these requirements from their original research problems through the successive attempted implementations.

The repeated attempts to implement this inside Sage failed for concrete reasons:

| Experiment | What went wrong |
| --- | --- |
| research's owned preamble | Dynamic method-class placement, explicit forwarding, constructor threading and static projection repeatedly required repairs; new categories acquired only fragments of the existing interface. A general product-enumeration requirement still generated module/ring-specific repairs 197 days later. [Implementation history](HISTORY.md#research--constructor-and-inheritance-experiments). |
| sage-categories | Tried to construct the target of each selected structural functor and initialize its implementation role automatically, using a private Sage runtime mirror. The common calculus remained incomplete: ring limits required [a carrier-lifting repair](https://github.com/dzackgarza/sage-categories/commit/4fa06febc861f0e4c492ea00cac2df4667116e49), geometry duplicated the product mediator, and Ab duplicated coequalizer factorization. CAP/Catlab supplied native subcomputations while Python retained other parts of the colimit assembly. Leaf implementation still required knowledge of compiler state, refinement and retention. [Exact source changes and ownership failures](HISTORY.md#concrete-boundary-failures-and-attempted-repairs), [dependency replacements and retained code](HISTORY.md#the-actual-dependency-allocation-and-the-substitution-around-it). |
| lean-cas-dsl | Attempted the formal/implementation separation and immutable mathematical tests. Its implementation nonetheless reconstructed selected data and introduced local semantic exceptions. The successor discards that implementation, not the mathematics. [Firewall history](HISTORY.md#formal-authority-and-the-one-way-firewall). |

The [late equality failure](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/COMPLAINTS.md#L2328) identifies the incomplete core directly: the quotient $\mathbb Z/4\to\mathbb Z/2$ composed with either of two maps $\mathbb Z/2\to\mathbb Z/4$ (sending the generator to $0$ or $2$) gives the zero map, but the shared comparison answered False. Fixing another abelian-group host would not repair general equality. Meanwhile the [August 28 test deletion](https://github.com/dzackgarza/sage-categories/commit/5f8cf9d2cc803c9e2325bb4d757026b76de0fe60) removed independently meaningful product and pullback questions along with implementation-specific tests, and [a September coequalizer test change](https://github.com/dzackgarza/sage-categories/commit/78916fe84ed6e86cdb59a731f79c9563f335cbd4) avoided the formerly required distinct target group. This explains why the common interpreter, mathematical definitions and immutable acceptance cannot be under the leaf implementer's authority.

The response is **one independent mathematical authority and one common interpreter**. For a formal structural functor $F:C\to D$ and an applicable operation $T:D\to E$, transported functionality is the actual composite $TF$. A new category gains existing applicable operations; a new derived operation gains all existing eligible consumers. No repeated leaf implementation or forwarding table is required.

The independent author of the mathematics defines the interface in lean-categories. An independent acceptance author writes fixed mathematical DSL assertions against that interface, with independently established expected answers. The kernel interprets the checked mathematics and retains selected objects, maps and comparisons. Native category implementations supply only the stipulated computations, primarily by wiring existing mathematical libraries to the public contract. They cannot redefine the mathematics, introduce a special case for a transported operation or modify acceptance to fit their code. A bad leaf can fail an independent test; its implementation cannot decide what the test means.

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

The immediate objective is to prove the common core and functorial transport through public APIs. For F:C→D, methods guaranteed on every admitted C object produce the typed inputs of public D constructors; the arrow action does the same for morphisms. Composition is ordinary application of these checked definitions. No class inheritance, saved constructor packet or remembered construction history supplies the result.

The ordered milestones are **checked interfaces → generic evaluator and minimal real leaves → constructor-producing object/arrow transport → fixed extension/substitution and mixed-engine trials → final-base freeze and independently chosen extensions**. The witness adjoins a disjoint point to finite sets, forgets selected points and constructs products with their actual maps. [T172](specs/001-categorical-research-language/tasks.md#core-transport-gate) is the required exit before broad category mathematics. A finite witness does not complete any broader category version.

After that exit, complete finite constructions, ordinary algebra and modules, symbolic recovery, formed/lattice mathematics and the original research delivery in dependency order. Their full acceptance is preserved. The [plan](specs/001-categorical-research-language/plan.md), [tasks](specs/001-categorical-research-language/tasks.md) and [actual receiving tasks](specs/001-categorical-research-language/owner-tasks.md) specify who implements each obligation. Cross-repository work has a separate implementer at its owner.

Implementation remains open. The [validation guide](specs/001-categorical-research-language/quickstart.md) distinguishes source checks, formal proof, real runtime acceptance and whole-product delivery.

## Specification and development

[Constitution](.specify/memory/constitution.md) ·
[Feature specification](specs/001-categorical-research-language/spec.md) ·
[Implementation plan](specs/001-categorical-research-language/plan.md) ·
[Execution contract](specs/001-categorical-research-language/contracts/execution.md) ·
[Literal DSL](specs/001-categorical-research-language/contracts/dsl.md) ·
[Tasks](specs/001-categorical-research-language/tasks.md) ·
[Task-by-task workflow](specs/001-categorical-research-language/workflow.md) ·
[Validation guide](specs/001-categorical-research-language/quickstart.md)

Each category has its own [specification and engine research](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs).
The [complete category domains](specs/001-categorical-research-language/category-versions.md) follow the core transport gate. The original mathematical
acceptance corpus remains unchanged.
