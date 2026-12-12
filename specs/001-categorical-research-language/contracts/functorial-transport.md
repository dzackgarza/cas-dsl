# Functorial transport through public APIs

This is the core acceptance contract for [FR-003, FR-005, FR-009 and FR-015](../spec.md). [T160–T172](../tasks.md#core-transport-gate) implement it. The checked mathematical definitions and proofs belong to [lean-categories feature 010](https://github.com/dzackgarza/lean-categories/tree/main/specs/010-public-api-functorial-transport); the invocation contract and native primitive implementations have separate receiving tasks at their owners.

## Constructor inputs and source guarantees

For a declared functor $F:C\to D$, the implementation of $F(X)$ is a composition of public operations guaranteed for every object of $C$, ending in a public constructor for $D$. Each constructor argument has its actual mathematical type and is the result of a declared public API. Dependent arguments may use earlier API results. The corresponding action on $f:X\to Y$ uses the public morphism APIs of $C$ and the public morphism constructor of $D$, with exactly the selected endpoints $F(X)$ and $F(Y)$.

A constructor application therefore has the form

$$F(X)=\operatorname{construct}_D(a_1(X),a_2(X,a_1(X)),\ldots,a_n(X,a_1(X),\ldots,a_{n-1}(X))),$$

where each $a_i$ is a checked composition of public operations on its declared domain. This is a typing and dependency requirement, not a new serialized expression language. The existing checked Lean definition is the program. Ground syntax elaborates through declared literal or nullary constructors; raw backend values never become an undeclared constructor argument.

The source interface quantifies over every admitted object, morphism and implementation of $C$. An operation available only for a native subclass, only after one particular constructor, or only because an earlier caller retained extra information is not a source guarantee. If an operation needs a selected basis, point, presentation or comparison, either a public operation on $C$ supplies it on the whole stated domain, or the source is the category with that selected structure. Existence of a choice alone does not supply a chosen value. Fixed functor parameters are selected, typed public values at functor construction; they do not permit extra per-object inputs to an action already declared on $C$.

Every definition records the precise source methods, their domains, the target constructor signature, the expressions producing its arguments, and the proofs of its admission conditions. The formal owner proves the object and arrow action laws, including identities and composition. A runtime test on a few finite sets is not that universal proof.

## Composition and ownership

For $F:C\to D$ and $G:D\to E$, evaluate $G(F(X))$ and $G(F(f))$ by ordinary function application through the same evaluator. An operation $T$ defined on $D$ becomes available along $F$ by the same composition. There is no class inheritance, parent-method forwarding, copied interface implementation, special composite registration or category-name switch in the kernel.

The evaluator uses public source operations when the image is requested. It does not copy a packet of constructor arguments, remember how an input was constructed, replay its construction history, consult a hidden ancestry record, or reconstruct an image from representation tags. A leaf is allowed its own native storage for its object. That storage is accessible to another category only through the declared public API; it cannot become an additional mathematical premise.

Actual selected mathematical values remain actual values: a point, arrow, cone, basis or decomposition has its declared type and public operations. Keeping such an object alive in a session does not authorize a second transport payload. Resource handles, request identifiers, wire codecs and reference ownership implement invocation and lifetime only. Their contents and provenance cannot supply a missing source operation or determine mathematical equality. The [data model](../data-model.md) and [execution contract](execution.md) use “retained” in this sense.

Mathematical definitions, derived constructions and proofs remain at lean-categories. cas-dsl evaluates them generically. Computational algorithms and native representations remain in leaves; the shared leaf contract owns invocation and bindings. In particular, a derived operation expressible from existing primitive calls never requires a new leaf method merely because it has a new name.

## The finite witness

Use the existing ordinary mathematical categories and library constructions, restricted to finite sets for execution. Let $F$ adjoin a disjoint basepoint, let $U$ forget a selected point, and use binary products of pointed sets:

$$F(X)=(X\amalg\{*\},\operatorname{inr}(*)),\qquad F(f)=f\amalg\operatorname{id}_{\{*\}}.$$

The formal owner reuses Mathlib's pointed category and `typeToPointed`/`Option` construction, establishes the finite restriction and the comparison to the selected coproduct, and proves all the required laws. The product and its pairing use the actual selected projections. Their proof and declaration locators are released by the owner tasks; these displayed formulas are the required statements, not a claim that the project has already checked their proofs.

The constructor dependency chain is concrete:

| Constructed value | Public outputs consumed |
|---|---|
| $F(X)$ | The selected finite carrier of $X$, the public singleton, the selected coproduct and its right injection, and the point obtained by applying that injection. |
| $F(f)$ | The actual source arrow, singleton identity, coproduct map or mediator, selected endpoints $F(X),F(Y)$, and the checked point-preservation equation. |
| $U(P)$ and $U(h)$ | The pointed object's public carrier and the pointed morphism's public underlying arrow. A pointed object need not have been produced by $F$. |
| $P\times Q$ | The public carriers and marks, selected carrier product and projections, and the paired mark; its map action uses the public component arrows and pairing. |
| $U\circ F$ and a product after $F$ | The actual results of the preceding public applications. No composite port or remembered source arguments. |

The witness domain includes all finite objects and arrows admitted by these interfaces, including empty source sets and noninjective functions. It does not require all Sets@1 operations, all PointedSets@0 operations, infinite carriers, arithmetic, modules, topology or lattices. The witness's admitted domain is explicit in the formal declarations and contract. It must not be published as a completed broad category version whose remaining obligations are absent.

## Required acceptance

The independent acceptance author fixes these cases before their implementation. Execute through the direct checked Lean API, then the same public session. Use real existing CAS/library computations for the witness. Protocol peers establish protocol behavior only.

| Case | Required observable result |
|---|---|
| C01: object constructor | Adjoin the point to the empty set and to a two-element set. The former has one point and the latter has three; the added point is disjoint from every original point. All constructor inputs arise from the public operations listed above. |
| C02: arrow constructor | For $X=\{a,b\}$, $Y=\{0,1,2\}$ and $Z=\{u,v\}$, use $f(a)=0,f(b)=1$ and $g(0)=u,g(1)=g(2)=v$. Verify the actual images of every original and added point under $F(f)$, $F(g)$ and $F(gf)$. The target arrow is constructed on the selected endpoints. |
| C03: laws and distinguishability | Verify identity and composition against the formal laws. Replace $f$ by $f'(a)=1,f'(b)=0$ and distinguish $F(f)$ from $F(f')$ by public evaluation. Equal endpoints or cardinalities cannot identify the maps. |
| C04: composite use | Apply $UF$ to those objects and arrows and continue into a binary product. Compare with the separately applied functors using the declared comparison. Neither composite is registered as a new primitive. |
| C05: universal continuation | Use both projections, construct a nonconstant paired arrow, and check both projection equations and the declared uniqueness criterion. The resulting pointed product remains usable by $U$ and further public operations. |
| C06: construction independence | Consume an independently constructed pointed object and a finite object returned by a different public construction. The same source API expressions work without their creation arguments or history. |
| C07: selected structure and equality | Keep two pointed objects with the same carrier and different marks. Reject a carrier identity that is not point preserving. Compare actual arrows by the declared mathematical equality, not handles, source text or host identity. |
| C08: source-domain closure | Reject a proposed action whose derivation requires a point-selection method unavailable on its declared source. Admit it on the explicitly pointed source when the actual point is supplied through that API. The empty set also rules out a total operation selecting a point from every finite set. |
| C09: formal/implementation separation | Removing or replacing the provider leaves the same checked mathematical question and result type. A missing realization is distinct from invalid source typing or unresolved mathematical ambiguity. |
| C10: native representation substitution | Run the unchanged C01–C09 consumers on a second conforming native representation. Each provider satisfies the same admitted finite domain. No consumer, formal interface or kernel edit is allowed to accommodate the substitution. |
| C11: new derived operation | After freezing the kernel, contract and existing leaves, an independent author adds the pointed diagonal using only the published product and pairing operations. It runs on pre-existing eligible objects without a new primitive, forwarding method or kernel case. |
| C12: new source category | After that baseline freeze, a separate author supplies the public arrow-category interface for pointed finite sets and its domain functor. Reuse the formal owner's existing arrow-category construction and commuting-square laws. Existing operations become available by composition through that functor without edits to old consumers, leaves or kernel. |
| C13: selected lifetime | Reuse aliases and declared projections, retain the actual selected maps, and exercise failure, cancellation and worker replacement. Earlier valid values survive failed cells; stale resources are rejected; lost state is not recovered by replay. Deferred public functions use their actual typed captures, not a transport packet. |
| C14: structural selection | Exercise two genuinely different admitted routes and a declared agreeing comparison, then a case without agreement. Use the complete relevant comparison family or the permitted designation; the unresolved case is rejected before a native call. |

C11 and C12 are independently authored extension trials against a recorded baseline. They are additional early instances of the existing full extension requirement, not replacements for the later independent choices in T056. C02–C03 are essential: the original Core(Sets) cardinality regression remains required, but its discrete target cannot by itself distinguish the nontrivial target map action above.

## Exit and external implementation

T172 closes only after T160–T171 and all receiving implementation tasks required by them have landed, the general interface laws are kernel checked at the formal owner, and C01–C14 have valid evidence through the genuine runtime and public session. Absence of a kernel, unexecuted `.cas` sources, a protocol peer, a declaration export, a successful source-cap check or an owner-task link cannot satisfy this exit.

Each cross-repository prerequisite is the tuple `(repository, feature, task IDs, accepted revision)`. The coordinator assigns a different implementing worker in that repository, using its local spec and decomposition; the cas-dsl worker consumes the resulting published declarations or release and performs its own integration acceptance. A parent remains incomplete until both the receiving work and the integration succeed. The [task list](../tasks.md) and [owner task mapping](../owner-tasks.md) contain the actual links; there is no second scheduler.

Only after this exit may the broader category frontiers run. Their complete existing mathematics, native implementations, independent assertions, original spike, notebook delivery and research consumers remain required.
