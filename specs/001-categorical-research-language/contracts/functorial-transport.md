# Functorial transport through public APIs

This is the core acceptance contract for [FR-003, FR-005, FR-009 and FR-015](../spec.md). The milestones v1.3 to v1.5 and v1.15 to v1.18 of the [roadmap](../roadmap.md), with T160–T172, T179, T180 and T182–T184, implement it; v1.6 to v1.9 and v1.14 apply it to the enumeration of ℤⁿ, ℚⁿ and ℤ[x]. The checked mathematical definitions and proofs belong to [lean-categories feature 010](https://github.com/dzackgarza/lean-categories/tree/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport); the invocation contract and native primitive implementations have separate receiving tasks at their owners.

## Constructor inputs and source guarantees

For a declared functor $F:C\to D$, the implementation of $F(X)$ is a composition of public operations guaranteed for every object of $C$. Whenever it constructs a target object, every input of that public $D$ constructor is the result of a declared public API, at its actual mathematical type. Dependent arguments may use earlier API results. A public projection that already returns the selected $D$ object returns that object directly; it does not rebuild it. The corresponding action on $f:X\to Y$ uses the public morphism APIs of $C$ and, when constructing an arrow, the public morphism constructor of $D$, with exactly the selected endpoints $F(X)$ and $F(Y)$.

A constructor application therefore has the form

$$F(X)=\operatorname{construct}_D(a_1(X),a_2(X,a_1(X)),\ldots,a_n(X,a_1(X),\ldots,a_{n-1}(X))),$$

where each $a_i$ is a checked composition of public operations on its declared domain. This is a typing and dependency requirement, not a new serialized expression language. The existing checked Lean definition is the program. Ground syntax elaborates through declared literal or nullary constructors; raw backend values never become an undeclared constructor argument.

The source interface quantifies over every admitted object, morphism and implementation of $C$. An operation available only for a native subclass, only after one particular constructor, or only because an earlier caller retained extra information is not a source guarantee. If an operation needs a selected basis, point, presentation or comparison, either a public operation on $C$ supplies it on the whole stated domain, or the source is the category with that selected structure. Existence of a choice alone does not supply a chosen value. Fixed functor parameters are selected, typed public values at functor construction; they do not permit extra per-object inputs to an action already declared on $C$.

Each definition's actual checked type and body expose its source operations, their domains, the target constructor signature, the expressions producing its arguments, and the proofs of its admission conditions. A second metadata table does not supply these dependencies. The formal owner proves the object and arrow action laws, including identities and composition. A runtime test on a few finite sets is not that universal proof.

## Composition and ownership

For $F:C\to D$ and $G:D\to E$, evaluate $G(F(X))$ and $G(F(f))$ by ordinary function application through the same evaluator. An operation $T$ defined on $D$ becomes available along $F$ by the same composition. There is no class inheritance, parent-method forwarding, copied interface implementation, special composite registration or category-name switch in the kernel.

The evaluator uses public source operations when the image is requested. It does not copy a packet of constructor arguments, remember how an input was constructed, replay its construction history, consult a hidden ancestry record, or reconstruct an image from representation tags. A leaf is allowed its own native storage for its object. That storage is accessible to another category only through the declared public API; it cannot become an additional mathematical premise.

Actual selected mathematical values remain actual values: a point, arrow, cone, basis or decomposition has its declared type and public operations. Keeping such an object alive in a session does not authorize a second transport payload. Resource handles, request identifiers, wire codecs and reference ownership implement invocation and lifetime only. Their contents and provenance cannot supply a missing source operation or determine mathematical equality. The [data model](../data-model.md) and [execution contract](execution.md) use “retained” in this sense.

Mathematical definitions, derived constructions and proofs remain at lean-categories. cas-dsl evaluates them generically. Computational algorithms and native representations remain in leaves; the shared leaf contract owns invocation and bindings. In particular, a derived operation expressible from existing primitive calls never requires a new leaf method merely because it has a new name.

## One owner for an algorithm

An operation belongs to the largest category in which its statement holds, and
its algorithm is implemented once, for that category. Every other category
reaches it by transport: its author supplies functors into neighbouring
categories and the comparison maps that those functors need, and does not need
to know that the algorithm exists. The model case is the enumeration of a left
module with a chosen basis over a ring R whose elements are enumerated. The ring is
arbitrary, and the basis may be infinite.

| Part | Owner | Content |
| --- | --- | --- |
| traversal of the tuples Xⁿ with values in an enumerated set X, and of the finitely supported families with values in an enumerated pointed set with at least two elements | enumerated sets | the algorithm and the formulas for the n-th element and for the position of an element |
| transport of an enumeration along a bijection | enumerated sets | if X is enumerated and Y → X is a bijection, Y is enumerated |
| coordinates of a based module | based modules | a functor from based modules to families with values in the set of coefficients, and a natural isomorphism of the underlying set of the module with the set of these families |
| enumeration of a based module | a file of lean-categories that belongs to neither, `LeanCategories/Foundation/Enumeration/OfCoordinates.lean` | the composite of the three rows above. It contains no algorithm |

The files, registry rows, claims and records about modules contain the third row
and no traversal. The leaf for modules provides the third row only. In the language
the composite has the chosen enumeration of the coefficients as its argument. The
enumeration needs the chosen basis and the chosen enumeration of R; a free module
without a chosen basis has no n-th element. Whether the enumerated set is finite is
a fact about regions: it is finite exactly if the basis is empty, or if the ring
has one element, or if the basis and the ring are both finite. An operation that needs only the existence of a generating
family stays on finitely generated modules and is not moved to the category with
a chosen one.

Leaves share constructions only in this way: an object or a map returned by one
leaf enters another through the public operations that lean-categories declares,
and through nothing else.

## Parallel routes and their answers

Two composites of declared functors with the same source and target are parallel
routes. When a functor is added, the route audit of lean-categories lists every
pair of parallel routes that the addition creates and states, for each pair, the
data that an answer requires. The author who offers the category through a leaf is
shown every pair from this category, whether or not it has a published answer, and
gives one of three answers:

1. **An invertible 2-cell.** Its data is one isomorphism for every object of the
   source, and the proof that the squares of all maps commute. The kernel then
   uses either route and applies the component where the two results are
   compared. Example: the sets that underlie the additive and the
   multiplicative monoid of a ring; the component is the identity of the set.
2. **A preferred route.** The author names one route and gives no 2-cell. The
   kernel uses the named route always and says so in `#explain_route`. It never
   replaces the result by that of the other route. This is a complete answer; the
   author does not have to show whether the routes agree. Example: the module of an
   algebra A over R is meant over R and not over A.
3. **Two named functors.** Both routes are meant and give different results.
   Each has its own name, and an expression that names neither is refused as
   `semanticAmbiguity`. Example: the additive and the multiplicative monoid of a
   ring.

A natural transformation that is not invertible is no answer. The report for a
pair contains the two composites by name, their values on a generic object and a
generic map, the target, and for each answer the exact data that it needs: for a
cell its components, the squares to be satisfied, and the coherence equations with
the cells that are already registered. The author needs neither the kernel nor the
rest of the formalization to answer it.

An answer is given in one of two places. A row of the registry of lean-categories
is fixed for every leaf, and its mathematical content is proved there. A pair that
lean-categories lists without an answer is answered in the manifest of the leaf that
offers the category, and the answer is part of the contract of the leaf. A manifest
that offers a category and leaves such a pair without an answer is refused, and so
is one that contradicts a published answer. In a manifest a cell can be named only
if it is published, since it states an equality; a preferred route and two names
need no formal work. A functor whose pairs are neither answered nor listed as open
is not published.

The leaf author may be the author of the category itself, and the category may be any
category. A category that is not in the registry is added there by the formalization
role from the description of the author, with its report of parallel routes; its
author then answers as above. If a leaf needs a functor that the contract does not
name, this is reported as a contract defect. The algorithm that finds the pairs, the
form of the page and the format of an answer are in
[ambiguity](../architecture/ambiguity.md).

## The finite witness

Use the existing ordinary mathematical categories and library constructions, restricted to finite sets for execution. Let $F$ adjoin a disjoint basepoint, let $U$ forget a selected point, and use binary products of pointed sets. In the conventional carrier-element notation, writing $v(a)$ for a finite-set arrow means public $\operatorname{app}(v,a)$; for a pointed arrow $h$, writing $h(a)$ means $\operatorname{app}(U(h),a)$. The typed constructors below use global points, not this element notation:

$$F(X)=(X\amalg\{*\},\operatorname{inr}(*)),\qquad F(f)=f\amalg\operatorname{id}_{\{*\}}.$$

The formal owner reuses Mathlib's pointed category and `typeToPointed`/`Option` construction, establishes the finite restriction and the explicit comparison below to the catalogue's existing `Elements(id_Sets)` pointed realization, and proves all the required laws. Their proof and declaration locators are released by the owner tasks; the formulas below are required definitions and proofs to formalize, not a claim that the project has already checked them.

### Public parameterized constructions and exact endpoints

The finite-set API supplies one declared chosen coproduct family $S(X,Y)$, its public arrows $i^0_{X,Y}:X\to S(X,Y)$ and $i^1_{X,Y}:Y\to S(X,Y)$, and its copairing operation. Use the existing tagged-sum construction, with the mathematical type and tags declared by this API. These operations are indexed by the actual public objects $X,Y$; they do not discover a coproduct by inspecting an arbitrary carrier. Calling this family again denotes the same declared mathematical construction. A different native encoding must realize it through its public injections and eliminator; it cannot silently choose an unrelated coproduct or use handle equality to identify the endpoints.

For $f:X\to X'$ and $g:Y\to Y'$, the public definition is

$$S(f,g)=[i^0_{X',Y'}\circ f,\ i^1_{X',Y'}\circ g]:S(X,Y)\longrightarrow S(X',Y').$$

It satisfies $S(f,g)i^0_{X,Y}=i^0_{X',Y'}f$ and $S(f,g)i^1_{X,Y}=i^1_{X',Y'}g$. Equality after both injections proves its identity and composition laws by coproduct uniqueness. The arrow's declared domain and codomain are the exact objects of the chosen family, including when the caller created those objects earlier. Native resources may be fresh, but their public maps and typed realizations must satisfy these same equations at those endpoints.

Use $\operatorname{pointed}(A,h)$ for the canonical public constructor with $h:1\to A$. The DSL presentation $\operatorname{Pointed.make}(A,a)$ elaborates to $\operatorname{pointed}(A,\operatorname{const}_A(a))$ for a carrier element $a$, with the same constructor identity. Let $1$ be the public singleton, $\star=\operatorname{id}_1:1\to1$ its canonical global point, and $\mathrm{unitElt}$ its unique carrier element. For any finite set $A$, use the declared public inverse equivalence $\operatorname{ev}_A(h)=\operatorname{app}(h,\mathrm{unitElt})$, $\operatorname{const}_A(a):1\to A$ between global points and carrier elements. Naturality is $\operatorname{ev}_B(v\circ h)=\operatorname{app}(v,\operatorname{ev}_A(h))$ for $v:A\to B$. Define the selected mark $s_X=i^1_{X,1}\circ\star:1\to S(X,1)$. Then

$$F(X)=\operatorname{pointed}(S(X,1),s_X),\qquad
F(f)=\operatorname{Pointed.hom}(F(X),F(Y),S(f,\operatorname{id}_1),\ S(f,\operatorname{id}_1)\circ s_X=s_Y).$$

The last argument is the checked point-preservation law from the right-injection equation. The source and target $X,Y$ come from the public endpoints of $f$; the implementation never attempts to recover $X$, an injection or a coproduct witness from the plain pointed object $F(X)$. The public inputs suffice for the entire definition. The carrier comparison from `Option X` sends `some x` to $\operatorname{app}(i^0_{X,1},x)$ and `none` to $\operatorname{ev}_{S(X,1)}(s_X)$; its inverse is the public sum eliminator. The two inverse equations follow by the two sum cases, and the equations above prove naturality with `Option.map f`. At the pointed owner, the comparison to `Elements(id_Sets)` sends $(A,h:1\to A)$ to $(A,\operatorname{ev}_A(h))$. A pointed arrow with underlying $v:A\to B$ and law $v\circ h=k$ maps to $v$ with $\operatorname{app}(v,\operatorname{ev}_A(h))=\operatorname{ev}_B(k)$, by the naturality equation above. The inverse sends a marked element $a$ to $\operatorname{const}_A(a)$ and the same underlying map $v$ with global-point preservation, which follows from naturality and injectivity of $\operatorname{ev}_B$. The two inverse laws give the unit and counit comparisons with the same underlying identity maps. Their naturality follows from the unchanged underlying map and extensional equality of pointed maps. Both presentations preserve the selected mark via this equivalence.

Products have the same explicit discipline. The finite-set API supplies a chosen family $B(X,Y)$ with public projections $p^0_{X,Y},p^1_{X,Y}$ and pairing $\langle u,v\rangle$. For $P=(X,x:1\to X)$ and $Q=(Y,y:1\to Y)$, write $\mathrm{Ppt}(P,Q)=\operatorname{pointed}(B(X,Y),\langle x,y\rangle)$ for the pointed-product object, with global mark $\langle x,y\rangle:1\to B(X,Y)$. Its arrow on pointed maps $(h,k)$ has underlying map $\langle U(h)\circ p^0_{X,Y},U(k)\circ p^1_{X,Y}\rangle$ at the exact chosen carrier-product endpoints. Write $\pi_j$ for its selected pointed projections, so $U(\pi_j)=p^j_{X,Y}$. For a pointed pairing $\ell=\langle h,k\rangle_*$, the set-level continuation is $U(\pi_0)\circ U(\ell)=U(h)$ and $U(\pi_1)\circ U(\ell)=U(k)$ by functoriality, not composition of pointed and set maps. The projection equations prove point preservation, identity and composition; equality after both projections proves uniqueness. The public product-cone constructor exposes its actual apex, projections and mediator as a typed mathematical cone. An arbitrary pointed carrier has no product-projection API. A consumer wanting the projections uses the declared parameterized product operations or the actual public cone, never construction history attached to the apex.

Both providers must implement the public sum/product families and their equations on their whole admitted finite domain. The substitution trial uses objects and maps obtained before the tested operation and checks the equations against their actual selected public injections/projections. A provider-specific permutation of a sum carrier or change of product coordinates requires the declared public comparison with its equations; a private layout guess or remembered constructor call cannot supply it.

The constructor dependency chain is concrete:

| Constructed value | Public outputs consumed |
|---|---|
| $F(X)$ | The selected finite carrier of $X$, the public singleton, $S(X,1)$ and $i^1_{X,1}$ from the public parameterized family, and the composite global point $s_X=i^1_{X,1}\circ\star$. |
| $F(f)$ | Public endpoints $X,Y$ and the actual source arrow $f$, singleton identity, the declared $S(f,\operatorname{id}_1)$ on the same chosen family, selected endpoints $F(X),F(Y)$, and its checked point-preservation equation. No injection is recovered from a plain pointed object. |
| $U(P)$ and $U(h)$ | The pointed object's public carrier and the pointed morphism's public underlying arrow. A pointed object need not have been produced by $F$. |
| $P\times Q$ | The public carriers and marks, the parameterized carrier product $B(X,Y)$ and its public projections/pairing, and the paired mark; its map action uses the public component arrows and pairing. A public cone supplies projections when the consumer asks for the whole selected limit. |
| $U\circ F$ and a product after $F$ | The actual results of the preceding public applications. No composite port or remembered source arguments. |

The witness domain includes all finite objects and arrows admitted by these interfaces, including empty source sets and noninjective functions. The finite route fixture below adds only the fixed two-point coslice and its public structural actions. It does not require all Sets@1 operations, all PointedSets@0 or CosliceSets@0 operations, infinite carriers, arithmetic, modules, topology or lattices. The witness's admitted domain is explicit in the formal declarations and contract. It must not be published as a completed broad category version whose remaining obligations are absent.

### Concrete structural routes

Let $K=\{0,1\}$ be the public two-element finite set and $C=(K\downarrow\mathrm{FinSet})$. Its object is an actual public arrow $q:K\to X$; an arrow from $q$ to $q'$ is $u:X\to X'$ with $u q=q'$. Reuse the formal owner's fixed-coslice construction and these ordinary finite arrows, without a new native mathematical engine. Its public projections supply $q$, $X$ and $u$.

There are two declared structural functors $E_0,E_1:C\to\mathrm{FinPointed}$, where $i_j:1\to K$ is the selected public global point corresponding to $j$, $E_j(q)=\operatorname{pointed}(X,q\circ i_j)$, and $E_j(u)$ the pointed map with underlying map $u$, and the ordinary coslice forgetful functor $H:C\to\mathrm{FinSet}$ with $H(q)=X$, $H(u)=u$. Composing the commuting-triangle equation with $i_j$ proves point preservation; the underlying identity and composition prove the functor laws. The fixture's structural diagram contains $H,E_0,E_1,U$ and their composites and identities. The explicit free-pointing functor is not an additional implicit structural route. All three first-binding routes $H,U E_0,U E_1$ to `FinSet` agree on every object and arrow. The declared comparisons $U E_j\Rightarrow H$ have component $\operatorname{id}_X$ at $q$, so their naturality equation is $u\operatorname{id}_X=\operatorname{id}_{X'}u$. For a finite-set operation whose first applicable binding is at `FinSet`, use these comparisons for the whole candidate family, including the direct forgetful route.

The two first bindings at `FinPointed` need not agree: at $q=\operatorname{id}_K$, the public selected-point operations return $i_0$ and $i_1:1\to K$, with distinct carrier elements $0$ and $1$ under $\operatorname{ev}_K$. A carrier identity does not preserve these marks. There is also no natural isomorphism $E_0\Rightarrow E_1$ on the whole source category: take $X=\{0,1,z\}$, let $q$ include $K$, and let $e:X\to X$ fix $0,1$ and send $z$ to $0$. If such an isomorphism had component $a:X\to X$, pointedness gives $a(0)=1$ and naturality gives $ea=ae$. Evaluating at $z$ yields $e(a(z))=1$. As $e^{-1}(1)=\{1\}$, this forces $a(z)=1=a(0)$, contradicting injectivity. An arbitrary pointed isomorphism on one two-element carrier cannot replace the missing natural comparison. Without an explicitly licensed route at the source, the pointed-level lookup therefore reports ambiguity before a native call. A source-specific designation may select $E_0$ or $E_1$ only under the existing explicit designation rule; it cannot assert their equality.

## Required acceptance

The independent acceptance author fixes these cases before their implementation. Execute through the direct checked Lean API, then the same public session. Use real existing CAS/library computations for the witness. Protocol peers establish protocol behavior only.

| Case | Required observable result |
|---|---|
| C01: object constructor | Adjoin the point to the empty set and to a two-element set. The former has one point and the latter has three; the added point is disjoint from every original point. All constructor inputs arise from the public operations listed above. |
| C02: arrow constructor | For $X=\{a,b\}$, $Y=\{0,1,2\}$ and $Z=\{u,v\}$, use $f(a)=0,f(b)=1$ and $g(0)=u,g(1)=g(2)=v$. Verify the actual images of every original and added point under $F(f)$, $F(g)$ and $F(gf)$. The target arrow is constructed on the previously selected endpoints and satisfies both public injection equations above; deriving it from a differently permuted, un-compared coproduct fails those equations. |
| C03: laws and distinguishability | Verify identity and composition against the formal laws. Replace $f$ by $f'(a)=1,f'(b)=0$ and distinguish $F(f)$ from $F(f')$ by public evaluation. Equal endpoints or cardinalities cannot identify the maps. |
| C04: composite use | Apply $UF$ to those objects and arrows and continue into a binary product. Compare with the separately applied functors using the declared comparison. Neither composite is registered as a new primitive. |
| C05: universal continuation | Obtain the actual public product cone or the parameterized public projections, construct a nonconstant paired arrow, and check both projection equations and the declared uniqueness criterion. The resulting pointed product remains usable by $U$ and further public operations; apply $U$ to the actual pairing, both selected pointed projections and both input maps, checking the set-map equations above. Do not obtain projections from a plain pointed carrier. |
| C06: construction independence | Consume an independently constructed pointed object and a finite object returned by a different public construction. The same source API expressions work without their creation arguments or history. |
| C07: selected structure and equality | Keep two pointed objects with the same carrier and different marks. Reject a carrier identity that is not point preserving. Compare actual arrows by the declared mathematical equality, not handles, source text or host identity. |
| C08: source-domain closure | Reject a proposed action whose derivation requires a point-selection method unavailable on its declared source. Admit it on the explicitly pointed source when the actual point is supplied through that API. The empty set also rules out a total operation selecting a point from every finite set. |
| C09: formal/implementation separation | Removing or replacing the provider leaves the same checked mathematical question and result type. A missing realization is distinct from invalid source typing or unresolved mathematical ambiguity. |
| C10: native representation substitution and composition | Run the unchanged C01–C09 and C14 consumers on a second conforming native representation. Each provider satisfies the same admitted finite domain. Also execute the mixed-engine map continuation below, with both independent providers contributing actual primitive results to one checked composition. No consumer, formal interface or kernel edit is allowed to accommodate the substitution or combination. |
| C11: new derived operation | After freezing the kernel, contract and existing leaves, an independent author adds the pointed diagonal using only the published product and pairing operations. It runs on pre-existing eligible objects without a new primitive, forwarding method or kernel case. |
| C12: new source category | After that baseline freeze, a separate author supplies the public arrow-category interface for pointed finite sets and its domain functor. Reuse the formal owner's existing arrow-category construction and commuting-square laws. Existing operations become available by composition through that functor without edits to old consumers, leaves or kernel. The constructors of arrows and squares and the operations that return their parts have published bodies, the constructor and the fields of the structure of arrows; the kernel keeps the parts (T509), and no request is added. |
| C13: selected lifetime | Reuse aliases and declared projections, retain the actual selected maps, and exercise failure, cancellation and worker replacement. Earlier valid values survive failed cells; stale resources are rejected; lost state is not recovered by replay. Deferred public functions use their actual typed captures, not a transport packet. |
| C14: structural selection | Use the fixed two-point coslice and the exact structural diagram $H,E_0,E_1,U$ above. At the `FinSet` first binding, check the actual identity comparisons for all three routes on objects and nonidentity arrows. At the `FinPointed` first binding, $q=\operatorname{id}_K$ yields distinct marks and the three-element endomorphism rules out a whole-domain natural isomorphism. Without the permitted explicit designation, reject the unresolved lookup before a native call. The compared routes, components and negative instance are fixed independently of the provider. |

### C10 mixed-engine map continuation

A complete homogeneous run on each provider is necessary but does not establish the cross-engine rule in [execution.md](execution.md). On the frozen T168 core with the independently authored second provider, use the same fixed C02 objects $X=\{a,b\}$, $Y=\{0,1,2\}$ and map $f(a)=0,f(b)=1$. Choose the initial Sage finite-set realization for the public finite-set primitives and the independent GAP/CAP pointed realization for the pointed primitives, through the existing eligible-realization selection; no new mathematical route or provider preference is introduced. In one session construct the actual $S(X,1),S(Y,1)$, marks $s_X,s_Y$ and $S(f,\operatorname{id}_1)$ from those Sage calls. Apply the unchanged $F$ object and arrow definitions to these selected data: CAP's public pointed constructor and pointed-arrow constructor consume the actual typed outputs. Obtain $U(F(f))$ and its selected endpoints from the public forgetful action, and consume that returned map in Sage's finite-map evaluation. Both native boundaries must be crossed by the actual dependent values, not merely by two independent executions of the same question.

Where the realizations differ, use the existing declared public comparisons $a_X:S(X,1)\xrightarrow{\sim} U(F(X))$ and $a_Y:S(Y,1)\xrightarrow{\sim} U(F(Y))$, preserving the chosen injections and marks. These compare realizations of the same declared sum family at the already selected parameters; they do not recover injections from a plain pointed carrier. Write $\operatorname{mark}(P):1\to U(P)$ for its selected public mark. Check both inverse equations for each comparison, $a_X\circ s_X=\operatorname{mark}(F(X))$ and $a_Y\circ s_Y=\operatorname{mark}(F(Y))$, and the square

$$U(F(f))\circ a_X=a_Y\circ S(f,\operatorname{id}_1).$$

The equations include the case of identity mathematical comparisons with different native realizations. By composing the square with $a_Y^{-1}$ and using the coproduct injection equations above, the retained map $a_Y^{-1}\circ U(F(f))\circ a_X$ sends the public points $\operatorname{app}(i^0_{X,1},a)$, $\operatorname{app}(i^0_{X,1},b)$ and $\operatorname{ev}_{S(X,1)}(s_X)$ respectively to $\operatorname{app}(i^0_{Y,1},0)$, $\operatorname{app}(i^0_{Y,1},1)$ and $\operatorname{ev}_{S(Y,1)}(s_Y)$. Apply the actual returned map through the ordinary public API at all three points. These expectations follow from the public laws, independently of either engine. Use only the existing typed source operations, public comparisons and binding encodings; never pass a foreign scoped handle as if it were local, copy private layouts, save constructor recipes or recompute the pointed result in the source engine. Require actual admitted calls and returned-value use across both registered native owners, as observed by the existing execution records. A fallback to a single engine or parallel homogeneous runs cannot pass this continuation. If a needed input layout or realization of an existing public comparison is missing, the current contract002 T004 and leaves089 T004 obligations to accept outputs of both representations remain unsatisfied; there is no new category primitive or provider-specific transport algorithm. If an existing baseline interface or kernel needs repair to support this continuation, apply T169’s invalidation and new independent-trial rule, not an accommodation of the frozen consumer.

C11 and C12 are independently authored extension trials against a recorded baseline. They are additional early instances of the existing full extension requirement, not replacements for the later independent choices in T056. C02–C03 are essential: the original Core(Sets) cardinality regression remains required, but its discrete target cannot by itself distinguish the nontrivial target map action above.

C11 and C12 are fixed disclosed controls against the T168 baseline; they do not supply independent-choice evidence. The following additional controls qualify actual cross-engine composition and mathematical choice on the final base; the later complete T056 trials remain due.

### C15: mixed-engine public composition

Use two engines in one session: the sets backend on Sage and the backend on the GAP package FinSetsForCAP of leaves 089 T004. In one checked public session, Sage constructs X={a,b}, Y={c,d} and f:X→Y with f(a)=d,f(b)=c. Use the actual public finite extents, supplied-map observations and public selected label comparisons to construct CAP realizations X'={p,q}, Y'={r,s}, with a_X(a)=q,a_X(b)=p,a_Y(c)=s,a_Y(d)=r and actual inverse maps. Obtain f':X'→Y' in CAP by the declared public transport/constructor composition on the actual Sage-produced map data, not an independently supplied f' answer. The actual selected comparison must satisfy both inverse equations and a_Y∘f=f'∘a_X, checked on both points; f'(q)=r and f'(p)=s. The public binding supplies the exact source extent/map/point data through the declared operations; a handle is usable only by its declared owner. Use public mathematical comparisons and constructors when realizing data in another owner; no private native-layout translation or special kernel path.

Continue in CAP with a selected product Y'×X', using pairing of f' and id_X' to obtain h:X'→Y'×X' and its actual selected projections. Check π₁∘h=f' and π₂∘h=id_X' and evaluate h and both returned legs at q and p. Consume the resulting π₁∘h point/map through the public inverse comparison in the original Sage realization: the continuation on a gives d and on b gives c. Check a_Y⁻¹∘π₁∘h∘a_X=f with actual endpoints and both selected inverse laws; every continuation uses the actual earlier produced value. The source, transfer and consumer calls must demonstrate genuine invocation of both engines and complete map/point result use; independent repetitions of an entire workload, scalar-only comparison, or passing an opaque foreign handle do not pass. Fix the literal question and exact expected equations independently before affected implementation (T161). T169 executes C15 with the two candidate providers; T182/T172 require it on the final base. Native089 T004 retains all of its own full-domain cross-provider controls.

### C16/C17: independently chosen final-base extensions

The scope is ordinary finite categories of finite sets, selected points,
finite diagrams and their existing public object, nonidentity-arrow,
parameterized sum/product and mapping/continuation interfaces. Fix the
choice procedure and complete mathematical obligations now, not the
concrete choices. T182 runs the fixed C01–C15 and core proof checks,
after T169/T170/T171 (including T179/T180 and formal feedback) and the
actual existing formal, contract and leaf publications. It fixes the
exact base B: actual source revisions, compiler/dependency tuple,
checked declarations and admitted domains, compiled kernel and binding,
both old implementations, unchanged consumers, original selected objects
and maps, and their fixed source/expected mathematical relations.
It publishes the immutable freeze through the existing native release
records; no new freeze service. Only after B is fixed, independently
allocated mathematical authors, neither the kernel/contract/old-leaf/
consumer author nor the protected source author, independently choose:
- C16: a genuinely new derived construction applicable to existing
  admitted objects and nonidentity maps, expressible using B's public
  operations. Publish its actual checked definition, typed telescope,
  object and arrow/continuation laws and grounded derivation; it adds
  no primitive, special evaluator path or old implementation.
- C17: a genuinely new source category in this finite domain with
  a declared structural functor to an existing admitted category
  exposing an old applicable construction. Publish actual public
  constructor and arrow API, checked object and arrow actions,
  identity/composition and defining-map laws. Only genuine new-source
  primitive obligations, if required by the independently established
  mathematics, may have a new provider; the already published generic
  binding must support the additive typed declaration projection.

Neither choice, its concrete definitions, nor its acceptance input
may be disclosed or preselected to accommodate B before freeze.
The formal definitions and their mathematical obligations are published
as additive trial inputs, not a change to the frozen declarations.
T168 qualifies the generic public question/expected-relation ingress before B. T183's separately allocated acceptance/source author fixes each full
literal question, actual selected object and nonidentity-arrow inputs,
their expected object/arrow results, defining equations, comparisons
and dependent continuations from B and the new independently fixed
mathematics, with correct source proofs/relations, before affected
provider implementation or observation of candidate native results.
Supply these only as additive literal and checked-source inputs (C16.cas, C17.cas and IndependentCoreDerived.lean/IndependentCoreSource.lean); do not change the frozen generic driver or old consumer. Keep these protected sources and expected relations unchanged; the
native author receives the public declared interface and conformance
requirements, not protected answers. The receiving contract owner
projects the new required signatures using the existing binding; the
native owner supplies only any genuine new-source primitive obligations
and independent full public conformance. T184 executes both complete
protected trials through B's actual unchanged generic evaluator and
public session, retaining results for subsequent existing operations.
Both must work without accommodating changes to B or its consumers.
A new public declaration or genuine new-source leaf is the allowed
additive extension; it cannot change old declarations, runtime,
binding, old providers or acceptance.

T172 consumes B and exactly those trial inputs, verifies all original
fixed and added controls and the implementation-linked core proofs, and
pins B for subsequent ordinary work. A publication-only change is
identity preserving only when the actual relevant mathematical declarations,
checked executable inputs, bindings/implementations, compiler dependencies
and consumer sources/results remain the same, as verified against the
tested tuple. If any relevant semantics, generic behavior, implementation
or consumer changes after B, including lifecycle or feedback integration,
the independent-choice qualification for it is invalid. Requalify the
fixed controls and freeze the corrected final base, then select genuinely
fresh independent choices and protected sources; rerunning disclosed
choices is only a regression. The additive trial publications are not
prerequisites of B's existing formal/contract/native base releases:
B precedes the new choice, source fixation, any new-source implementation
and T184. A future repaired base must obey the same order. No final
T172 dependency or publication may silently replace any tested relevant
component. C02–C03 are essential: the original Core(Sets) cardinality regression remains required, but its discrete target cannot by itself distinguish the nontrivial target map action above.

## Exit and external implementation

T172 closes only after T160–T171, T179/T180 and T182–T184 and all their actual receiving implementation tasks have landed, the general interface laws are kernel checked at the formal owner, the actual core evaluator correctness theorems are checked at cas-dsl, and C01–C17 have valid evidence through the genuine runtime and public session on the exact final base and its allowed additive trial inputs. Absence of a kernel, unexecuted `.cas` sources, a protocol peer, a declaration export, a successful source-cap check or an owner-task link cannot satisfy this exit.

Each cross-repository prerequisite is a named milestone of the other repository with complete task records. The role that owns it does the work in its own workspace; the cas-dsl task consumes the published result and performs its own integration acceptance. The [task list](../tasks.md) and [owner task mapping](../owner-tasks.md) contain the links; there is no second scheduler.

The later versions of the roadmap start after version 1, whose milestone v1.18 is this exit. Their complete existing mathematics, native implementations, independent assertions, original spike, notebook delivery and research consumers remain required.
