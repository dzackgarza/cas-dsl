# Design decisions

See the [repository history and inherited architectural decisions](../../HISTORY.md)
for the originating mathematical requirements, predecessor implementations,
CAP/CompilerForCAP/GATlab research and the reasons for the redesigns. The
[full historical evidence record](../../docs/history-evidence.md) preserves
the earlier source investigations and corrections. This file owns the
current design research.

## Current core qualification decision

The [transport contract](contracts/functorial-transport.md) makes the prior composition principle operational: public source APIs produce the typed inputs of public target constructors, on both objects and arrows, without inheritance or remembered constructor packets. The finite free-pointing/forget/product witness requires a nontrivial target map action and continued use of the result. The original cardinality regression is retained as additional acceptance. The full later category domains and original source obligations remain due in versions 2 to 5 of the [roadmap](roadmap.md).

The formal implementation reuses Mathlib's [Pointed and typeToPointed declarations](https://github.com/leanprover-community/mathlib4/blob/9f5e3ee/Mathlib/CategoryTheory/Category/Pointed.lean), together with existing finite full-subcategory and product interfaces. [Formal feature010](https://github.com/dzackgarza/lean-categories/tree/ec1ca96e921ab09dd678e451b683c8420451768f/specs/010-public-api-functorial-transport) owns the actual finite restriction, constructor signatures, arrow actions, proofs and library comparisons. The native implementation uses the existing category research; the core adds no replacement finite algebra engine.

The chosen sum/product families, injections, projections and map actions are public parameterized constructions with exact dependent endpoints. A plain pointed object supplies its carrier and mark, never the injections of an alleged earlier coproduct. The [complete dependency expressions](contracts/functorial-transport.md#public-parameterized-constructions-and-exact-endpoints) give the Option comparison and the existing Elements(id_Sets) realization. A forgetful projection returns the existing selected public value without reconstruction. The [finite structural-route fixture](contracts/functorial-transport.md#concrete-structural-routes) fixes all three agreeing routes from the two-point coslice to FinSet and proves why the two Pointed first bindings cannot be naturally identified. These are required formal/public-API properties of the mechanism, not native layout or retained constructor history.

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

## Earlier ownership and feedback failures

The September [sage-categories initial-ordinal correction](https://github.com/dzackgarza/sage-categories/commit/f391fef28e9d775ee38d4a8c0fc2ab9b75cd1cd8) removed the silent fallback from an undecodable cardinal expression to ordinal zero. This is a concrete wrong-result mechanism, not a reason to ban ordinal arithmetic. The successor formal ordinal-to-cardinal functor is monotone but not injective on objects: ω and ω+1 both have cardinal ℵ₀ (adjoin one point to a countably infinite set), so their nonidentity inequality maps to an identity. The registered natural arithmetic arrow operations have actual ordinal endpoints, as derived by Cantor normal form in the [leaf research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/068-ordinals/research.md). Keep these two computations separate and use the selected arrow rather than attempting to recover an ordinal from its cardinal value.

For fixed-ambient Boolean operations, the historical [research comparison repair](https://github.com/dzackgarza/research/commit/420cc98ee728c1453b213347b92bd5f28c345b81) delegated subset equality to defining containment at the power-set owner; its chart equations were explicitly unexecuted. [sage-categories 30c62b3](https://github.com/dzackgarza/sage-categories/commit/30c62b323a02b577ac8eaed9d5eddf52b951e94c) repaired the erroneous use of undecided propositions as truth values and the inference of infiniteness from failure to establish finiteness. [lean-cas-dsl c9e6b43](https://github.com/dzackgarza/lean-cas-dsl/commit/c9e6b43ca922625ff3dc0419e35a747b84ba9f77) distinguished a named-set inclusion judgement from a proposition on subsets of one ambient, with only its focused runtime tests verified. Preserve these distinctions, not their historical runtime. The existing sets-v1.cas operations concern finite supports in Symbols; the frozen finite_sets.cas instead selects ℤ, which is not a finite ambient. The finite power-algebra acceptance now exercises an actual finite ambient separately and preserves the named-ambient workload at its proper introduction.

For f:X→Y, pointwise membership proves f⁻¹(A∩B)=f⁻¹(A)∩f⁻¹(B) and f⁻¹(Y\A)=X\f⁻¹(A), and likewise for union, difference, symmetric difference and both bounds. The same membership equivalence gives (g∘f)⁻¹=f⁻¹∘g⁻¹ and id⁻¹=id on every subset, so the lifted arrows form the contravariant functor to BooleanAlgebras. Conversely the parity map Fin(4)→Fin(2) takes the disjoint singletons {0},{2} to the same singleton {0}; its direct image cannot be a Boolean homomorphism. The [native comparison](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/007-boolean-algebras/research.md) uses the existing set and selected map implementations. No separate Boolean expression engine or arbitrary finite-Boolean-algebra representation is needed for these power objects.

The September [research enumeration ownership correction](https://github.com/dzackgarza/research/commit/24ced11e1723de39be49c5ed3e109496eba615f1) moved enumeration and cardinality to their generating owners (explicitly unverified); [sage-categories 80c00dde](https://github.com/dzackgarza/sage-categories/commit/80c00ddeef865ad7525e7437e2c02843b4ce812c) transported the selected product enumeration and its inverse through the actual limit action. The November [archived enumeration decision](https://github.com/dzackgarza/lean-cas-dsl/commit/b1f5ab6d5c7a0bd68aabef7e9a781d7722894e90) selected existing formalized enumeration and evidence-based refinement. These are not grounds for requiring a ranking to construct a countable carrier. In the current formal owner's CountableSetCat the full-subcategory Hom is the function Hom; finiteToCountable and enumeratedToCountable lift the existing forgetful functors. For the independent finite control the graph (0,1,1) followed by the transposition (1,0) gives (1,0,0), so admission as an injection would wrongly reject it and substituting index maps would lose the actual composite. The [local countability research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/045-countable-sets/research.md) proves the finite product and named algebraic cardinal comparisons. Finite source actions need neither named scalar domains nor polynomial cardinality; the latter uses the corresponding later carrier interface.

The October [research subobject Mor-owner correction](https://github.com/dzackgarza/research/commit/5f870d49b74858ba03ec219a3cee8e6bfa33473f) retained the actual commuting triangle and used monic cancellation only after its law was established; the change is evidence of ownership intent, not a proof of the previous runtime. The November [archived subtype lowering correction](https://github.com/dzackgarza/lean-cas-dsl/commit/e24045caacbfaeef40ba9854f5b6dafbead62e19) reports twelve rejected statements when the retained admitted value was sent at its ambient type. Recover the distinction at the initial finite mono-arrow frontier, not the historical Python/Lean wrapper. The selected fibre is thin but non-skeletal; its posetal reflection classifies extents. The direct/preimage adjunction already has finite image and pullback prerequisites at Sets@1. Its proof and native reuse are in the [subobject research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/006-subobjects-sets/research.md). For the finite control f sends 0,1 to 0 and 2,3 to 1, i has image {1}, and j labels {2,0} in that order. Thus f[im i]={0}, f⁻¹[im j]={0,1}, and the unique square's left map takes 0 to 1 in the selected label set. The unit is a proper inclusion into the two-point saturation; the counit omits the missing target 2. A same-sized identity square between the two different singleton inclusions is invalid.

The November [native preimage coset-space repair](https://github.com/dzackgarza/sage-extensions/commit/582210c184e3bb3cfa69394d951ce33dd0c06716) and [regression](https://github.com/dzackgarza/sage-extensions/commit/e17f1e7e30a3cd3e9f4e60562f469c0e928529fe) show that an index, section, Schreier generating map and augmentation must consume the same selected coset construction. The [research orbit-fibre theorem](https://github.com/dzackgarza/research/commit/a88a7d3b1d7f8486810e4359f47843f7f45cc493) distinguishes the double-coset reduction (requiring kernel containment) from the separate stabilizer-image theorem for the specified other arithmetic groups. The ordinary finite quotient must therefore be implemented before the lattice consumer, and the arithmetic reduction must retain its actual hypotheses; a native coset count does not establish them.

For the independent finite control take S3 on {0,1,2}, a=(01), b=(12), c=aba=(02), H=⟨a⟩, K=⟨b⟩. The right coset Hb contains ab but not ba; bH contains ba but not ab since the two 3-cycles differ. The identity double coset HK={1,a,b,ab} has four distinct elements. The other class HcK={c,ba} has two because cbc⁻¹=a, so ac=cb and acb=c. The stabilizer of 1 in H×K is trivial (H∩K=1); at c it is exactly {(1,1),(a,b)}, since h c k⁻¹=c iff h=c k c⁻¹. The projections onto the right and left coset sets factor the double-coset map since each one-sided orbit lies in a double orbit; surjectivity gives uniqueness. The map taking value 1 only at the identity cannot descend along H\G because it separates 1 and a. H is not normal since conjugation by b takes a to c∉H. These independent statements distinguish orientation, admission, and map preservation; the [leaf research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/040-subobjects-groups/research.md) records native GAP operations and their observed limitations. The original #8 full source obligations remain unchanged.

The September [scheme-point/base correction](https://github.com/dzackgarza/sage-categories/commit/6de3cbf92517232e42fa98629590e9346bc20bd7) separated underlying topological points from Spec(K)-valued points and Spec(ℤ)-valued categorical points, with a supplied structure arrow. The source explicitly noted unavailable Sage runtime validation. The September [archived Algebras/Schemes plan](https://github.com/dzackgarza/lean-cas-dsl/commit/127df81fa8f23e4d7d77fe1bcda63f5f0a989bae) and [later reader](https://github.com/dzackgarza/lean-cas-dsl/commit/cbfc5552a23ea771458955f5b072e3efe2ff0e18) addressed typed placements; those placements alone do not prove the base-change map calculus. The maintained [native fibre and slice tests](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/schemes/test_base_change_fibres_and_slice_adjunction.sage) include nonreduced ramification and pullback along squaring. The rational control specializes the same construction: for R=ℚ[t], A=ℚ[x], maps t↦x² and t↦x, base map t↦0, the pushouts are A/(x²) and A/(x). In the former x is nonzero by degree (no multiple of x² equals x), x²=0, and both x↦0 and x↦x define distinct endomorphisms. Each commutes with the base map and is uniquely determined by the image of the generator. The corresponding Spec arrows reverse direction and factor the selected pullback cone by the tensor universal property; see [Stacks Project fibre products](https://stacks.math.columbia.edu/tag/01HX). Both fibres have one prime (every prime contains the nilpotent, and the quotient by it is ℚ), so underlying point sets cannot distinguish them. Negation of x preserves x², and the resulting map on the first fibre sends the nonzero class e to −e, distinct from e in characteristic zero; applying it twice fixes the generator and all rational constants. The carrier identity between the original two relative objects fails because x²≠x in ℚ[x]. These independent expectations require retaining actual selected algebra structure maps, projection, mediator and native quotient, not the old wrapper or a new scheme engine. Source-backed native comparison and domain restrictions are in the linked Algebras/Schemes leaf research.

The September [tensor coherence regression](https://github.com/dzackgarza/sage-categories/commit/ed97a9cda3a33769fd36b7dd6470977a8dad059d) compared actual left/right tensor map composites, triangle and pentagon; [3edc29b](https://github.com/dzackgarza/sage-categories/commit/3edc29b4c666841eae1b03d1c39ba5a2d7e7780d) removed an abelian-specific forwarding factor. The October [research tensor-pullback repair](https://github.com/dzackgarza/research/commit/7f082f5c3670b302f6c65b3cb94b65dfd1750560) retained the defining form and map rather than expanding nested tensors. The maintained library subsequently moved to sage-extensions ([279bde6](https://github.com/dzackgarza/research/commit/279bde696de69dee3c9feafd4cdea4e93c74a9ad)); the archived paths are historical evidence, not the current backend. The September [parity decision](https://github.com/dzackgarza/research/commit/5c7d47b866d26cfe4409e491d1489b71b2477f7c) and [alternating refinement](https://github.com/dzackgarza/research/commit/8ec20b945a1477d34a6ba9af8b80936a47e4e252) explicitly distinguish the selected parity homomorphism and the odd-square property; the former implementation was unverified. The same selected-map principle applies to the ordinary super frontier: signed multiplication is not a proof of natural symmetry, and a native ordinary tensor fallback is incorrect for odd factors over ℤ. The [local super research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/080-super-modules/research.md) derives the signed symmetry, its algebra compatibility, actual exterior extension and naturality. Reuse the graded convolution and native tensor actions rather than introduce a separate symmetry evaluator.

The October [polynomial-cover repair](https://github.com/dzackgarza/research/commit/9ecbe6f0e5232bba75ac347606bf764c23d63377) moved the private nonmonic quotient engine out of the selected symmetric-algebra cover. The [zero-relation repair](https://github.com/dzackgarza/research/commit/047238431087f0c34d6e1c424bc8745428b3ec7f) retained the actual generating module rather than treating absence of relations as a selected free basis; [028e2d65e4](https://github.com/dzackgarza/research/commit/028e2d65e4663a8f892e2857e1d4a8fa67044a3c) identified equal-label cache collisions. Recover these selected maps, not the Python cache or new quotient machinery. The existing native [symmetric-algebra research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/075-associative-unital-algebras/research.md#selected-symmetric-algebra-quotient-and-transport) supplies the proof and concrete backend evidence for the cyclic integral quotient. In Sym(ℤ/4) the generator has order four, and the inclusion of ℤ/2 sends its generator to twice that generator; the square is therefore zero under the induced map, unlike reduction to Sym(ℤ/2). The [independent continuation](../../tests/category-versions/module-powers-v1.cas) tests the actual projection, degree-one comparison and functor action rather than a rank or native parent identity. This is the already required ordinary power/quotient frontier, not the polynomial-coefficient research-module domain.

The May [research sidedness decision](https://github.com/dzackgarza/research/commit/cd84d845fd51dfbb276ac873049827259a719b67) rejected unqualified module-object multiplication and scalar-structure mutation in favor of named typed constructions. The September [relative tensor refactor](https://github.com/dzackgarza/sage-categories/commit/56e0c055050ad643369cc43c37c3cf7d1cad3074) deleted the duplicate abelian-specific object/map action in favor of the one relative tensor bifunctor, while [a945ac2](https://github.com/dzackgarza/sage-categories/commit/a945ac24e7cc9e81802f3695a2a416307738621c) checked its actual quotient descent and composition. The October [lean-cas-dsl correction](https://github.com/dzackgarza/lean-cas-dsl/commit/479d9bceb318a8966c95b3d1f9c19e68b9e03534) explicitly rejected identifying Sage's Modules(R) with all (R,R)-bimodules; its rational scalar control could not discriminate the two. These corrections survive the reset as typed actions, not the old Python category graph. The native strategy already selected in [Bimod(R,S) research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/077-bimodules/research.md) is a finite rational tensor followed by the existing span and quotient, with the selected projection, rather than a second tensor evaluator. In the regular matrix example, (E12 E21)⊗1=E12⊗E21=1⊗(E12 E21) by balancing; multiplication identifies all three with E11, not E22. For the central scalar endomorphisms 2 id and 3 id the induced map takes that element to 6E11, and composition with the pair 5 id and 7 id takes it to 210E11. The induced map is unique because pure tensors generate the quotient. The separate conjugation-twisted quadratic field fixture distinguishes handedness even with a commutative ring: i·1=i and 1·i=−i, and commuting of actions follows from associativity and the fact that conjugation is a field automorphism. Use the native exact quadratic field and conjugation (the selected finite-dimensional coefficient case, not general algebraic-number solving).

The April research commit [1d318fd30c](https://github.com/dzackgarza/research/commit/1d318fd30c) removed redundant domain/codomain, composition, identity and Hom/End/Aut surfaces from individual category specifications. In August the owner explicitly rejected patching Sage categories as the mathematical authority ([2e38013e64](https://github.com/dzackgarza/research/commit/2e38013e64)); [e824f72abd](https://github.com/dzackgarza/research/commit/e824f72abd) removed reflective constructor dispatch. The later [sage-categories intent](https://github.com/dzackgarza/sage-categories/blob/c967127/INTENT.md) explains why replacing a forwarding method with a class-placement edge or reconstructing a selected form from its carrier reproduces the ownership defect. In the present architecture this means one typed declaration of generic mapping-object operations, actual structural functor actions, and retained selected maps, not per-category reimplementations or reflective engine dispatch. The current constitution supersedes the old Python-specific solution.

A concrete counterexample was recorded in [sage-categories 93c8ff4](https://github.com/dzackgarza/sage-categories/commit/93c8ff4): the coequalizer of the zero and doubling maps from C₂ to C₄ returned False for equality of their composites with its projection, even though both pointwise comparisons were True. The precise internal conversion from Unknown to False was not isolated. Recover the mathematical regression, not that implementation: with additive residues, q:C₄→C₄/⟨2⟩, both q(0) and q(2) are the identity, whereas q(1) is not. The quotient has two elements and the map C₄→C₂ by reduction modulo two descends uniquely to an isomorphism. This finite domain is ordinary AbelianGroups@0, not research-grade group computation. The native [GAP group-map API](https://docs.gap-system.org/doc/ref/chap40.html) and [normal subgroup quotient API](https://docs.gap-system.org/doc/ref/chap39.html) are already part of the group backend decision; use the actual quotient projection and generator-image descent, or the selected equivalent integral module quotient, with its comparison maps. No new universal-construction engine is required.

The July [lean-cas-dsl vertical slice](https://github.com/dzackgarza/lean-cas-dsl/commit/a69aeb8) established a real Sage-connected execution path; [91891c5](https://github.com/dzackgarza/lean-cas-dsl/commit/91891c5) added preferred-functor receiver transport. The September [sealed-pin mismatch](https://github.com/dzackgarza/lean-cas-dsl/blob/98096e3/proposals/sealed-kernel-pin-mismatch.md) records incompatible kernel and formal schema revisions under a seal; the evidence was source inspection rather than a build. The November owner commits [032feda](https://github.com/dzackgarza/lean-cas-dsl/commit/032feda) and [4b180e3](https://github.com/dzackgarza/lean-cas-dsl/commit/4b180e3) identify two more concrete stalls: single statements reportedly took 41–183 seconds, so full-file task loops exceeded the 300-second loop, and prerequisite tasks had no producing workstream or formed cycles. Use real focused statements in the short loop and complete files at the mathematical milestone; produce missing prerequisites at their owners, co-develop compatible interfaces, and pin the verified tuple after the first real call. Do not restore a sealing authority or require a complete broad kernel before the first real leaf. The current plan establishes the generic mechanism with minimal genuine leaves, then requires T172 before substantive downstream mathematics. The present reset at 86e1690 removed 2,955 lines rather than perpetuating the category-specific prototype. The earlier [November task repair](https://github.com/dzackgarza/lean-cas-dsl/commit/4c2745b63780ce08cd51d92003a628d081117edd) records 577 loop runs without a closed task over two days, an opaque T007 and about 120,000 characters of correction tables. Its useful lesson is to keep the exact executable check in the owning task/acceptance source, not duplicate it in another planning table. The successor [contract-cycle repair](https://github.com/dzackgarza/cas-dsl/commit/330e027717af73f7bb5ead92f518a17686cd59cd) likewise makes the initial direct Lean API a participant in contract validation rather than a consumer waiting for an already frozen contract.

For the first transport, the [Core(Sets)@0 API and native research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6ef228b/specs/002-core-sets/research.md#version-0) select the existing Sage Set and FiniteSetMaps operations. In the two finite graphs of sets-maps-v0.cas, g(f(a))=a, g(f(b))=b, f(g(c))=c and f(g(d))=d, so f and g constitute an isomorphism of the selected extents. Both extents have two distinct atoms; the cardinality equality follows from the isomorphism, and its arrow in the discrete category of cardinals is unique. Only the counts and the actual finite graph operations need native computation; the formal equality arrow is not an engine implementation. A focused probe in the existing Sage research runtime constructed Set(["a","b"]), Set(["c","d"]) and both FiniteSetMaps parents, verified the two point applications and both composite identities on their full domains, and obtained both cardinalities as 2. This checks the native primitives, not the public Lean execution. The initial release must exercise this existing @0 functor, not later TwoSubsets or a synthetic transport.

The earlier bootstrap correction [sage-categories cab239d9](https://github.com/dzackgarza/sage-categories/commit/cab239d95cdb8fce55b55d9c643151ac899bf6ad) removed the dependency of elementary finite extent construction on a chosen cardinal representative: empty and singleton sets were directly constructed and the enumeration's cardinal query was initially undecided. [f86b169d](https://github.com/dzackgarza/sage-categories/commit/f86b169dea34be9aaa385c8c8db98a14112dc8d1) then installed the actual cardinal query, finite properties and map interfaces. Preserve this useful dependency cut, not the old dynamic handler design. Counting a selected extent consumes that extent; constructing the extent does not require first computing a cardinal object or completing the cardinal arithmetic domain. The October [research cardinal arrow implementation](https://github.com/dzackgarza/research/commit/7e00988eb5ff9fe7b68abab24f15d1d791baa0c1) concerns the ordered Cardinalities category (arrows are inequalities). It must not be reused as the target of the present core functor, whose [formal definition](https://github.com/dzackgarza/lean-categories/blob/b759180beb3eb925d0337ac1d947e040d10427fb/LeanCategories/Foundation/Cardinality.lean) uses `Cardinal.mk_congr` and `eqToHom` in the discrete category. Both maps between equal-size sets in the new initial control have the same cardinal image, but only their respective inverses give core arrows: pairing the first forward map with the second inverse gives transpositions on both carriers. Testing only equality of cardinal images or bijectivity of individual graphs cannot establish that law. The [Sage finite-map API](https://doc.sagemath.org/html/en/reference/sets/sage/sets/finite_set_maps.html) provides native domain/codomain parents and dictionary/callable maps; the [existing comparative selection](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6ef228b/specs/001-sets/research.md#comparative-engine-selection) already compares Sage and its modular distribution with GAP, SymPy, Julia/Catlab, Macaulay2 and other candidates. It selects Sage's shared finite-map and extent path on the present domain, not a separate cardinal or isomorphism solver. The new controls use only those same native primitives.

A more specific transport failure appears in [research 5d75f186b2](https://github.com/dzackgarza/research/commit/5d75f186b2): Sage's class-based construction lookup lost the owned module Hom interface when the scalar ring was a field and produced a bare set map instead of a linear map. Its correction also removed a stored injectivity flag. For a free module on a subset of basis labels, the inclusion is split by the linear map sending the complementary basis vectors to zero, including the empty subset; no image normal form or asserted host flag is required. In the successor, a field refinement must preserve the actual module mapping-object type and selected scalar parameters; the elementary free-module construction needs the declared basis maps, not an unrelated generic injectivity solver or host subclass dispatch.

The September [sage-categories inverse regression](https://github.com/dzackgarza/sage-categories/blob/c0a791d6137dbacd5f5ce68721d63b8fe1df86b8/tests/kernel/test_retained_inverses.sage) rejects an inverse whose source is a different equally sized carrier and checks both directions of composed inverses. The November [lean-cas-dsl occurrence repair](https://github.com/dzackgarza/lean-cas-dsl/commit/340469e36f2f30b8776efada6c9d1573df1e2934) shows another failure: independently selected lifts reused a matching Lean definition, while aliases and repeated projections were required to reuse the original result. Recover the generic occurrence regression at the first finite core-map/diagram frontier, without waiting for bilinear lifts. A real finite three-cycle and transposition discriminate composition order and endpoint-only selection; a protocol-peer control distinguishes separate equal-expression construction occurrences from aliases, which mathematical equality alone cannot do. The native finite graph implementation already selected for Sets and Core(Sets) suffices. No cache registry or special lift evaluator is justified.

The June [research module-morphism change](https://github.com/dzackgarza/research/commit/db2c98ceb26a7c4330a78d54d2278340cf26a47a) identified scalar extension of a linear map as an ordinary module operation, not a lattice operation; the formed structure must be transported or checked separately. September [sage-categories 2ca0b29](https://github.com/dzackgarza/sage-categories/commit/2ca0b296ca0a30bb1d6ac85ea9645bcb6a5c7f4c) repaired erased scalar parameters in the module interface. October [lean-cas-dsl 513adea](https://github.com/dzackgarza/lean-cas-dsl/commit/513adea2ec8248926f237f295ee5f7fc1547d679) checked actual reindex actions and incompatible scalar fibres; November [969953f](https://github.com/dzackgarza/lean-cas-dsl/commit/969953fda8ae7189ccc5bd45c5f9d31391bcffb9) removed the Function.const/Expr.mdata cartesian envelope in favor of explicit source selections. Recover the typed functor action, not the old encoding or a separate lattice base-change implementation. RX06 already tests restriction; the missing independent early extension-map regression is multiplication by two on the free integral line. Along ℤ→ℤ/2 its tensor extension is zero (2·1=0 in the target), while the identity remains nonzero. For every m, the unit sends 2m to 1⊗2m=2⊗m=0, proving the naturality equation in scalar-change-v0.cas. This ordinary finite-free check needs no general PID presentation solver or coextension.

The maintained [Sage Extensions scalar-change implementation](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/functors/scalar_change.py) applies the actual coefficient map to generator images in _ScalarExtensionFunctor._apply_morphism and exposes both adjunctions, with [native triangle](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/modules/test_base_change_adjunction_archive.sage) and [coextension transpose](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/modules/test_coextension_of_scalars.sage) source tests. These are source-inspected capabilities, not a claim that the new public DSL runs. On the later presented domain, (ℤ/2)⊗_ℤ(ℤ/4)≅ℤ/2 by the cyclic presentation; the map sending 1 mod 4 to 1 mod 2 is well-defined and its extension transpose sends 1⊗1 to 1. The inverse transpose recovers it since every residue is a multiple of 1. The two adjunction bijections follow from the defining formulas in contracts/dsl.md and the tensor and Hom universal properties. Reuse the native map action and adjunction components and the existing shared generic composition; do not add redundant backend ports.

### Cardinality and products do not select an enumeration

The [August owner ruling recorded in lean-cas-dsl 6f4e19b](https://github.com/dzackgarza/lean-cas-dsl/commit/6f4e19b) replaced local zigzag algorithms by the actual Mathlib denumeration. The September [inverse regression e9c38dd](https://github.com/dzackgarza/sage-categories/commit/e9c38dd21652f1117841edd53c5edeaf8a3eb9a5) retained the chosen index inclusion and both inverse equations. The current formal implementation has a distinct mathematical defect: [Foundation/Sets.lean at 37be45cc](https://github.com/dzackgarza/lean-categories/blob/37be45cc96b97c378dcb317053217d216778bd34/LeanCategories/Foundation/Sets.lean) defines realizedPositions by success of raw decode. [Mathlib Encodable](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Logic/Encodable/Basic.html) requires only decode(encode(x))=some x. Encode a singleton at 2 and decode every natural to its unique point: the class law holds, but encoding its decoded 0 gives 2, not 0. The existing decode₂ checks re-encoding, so its successful positions are precisely im encode: one inclusion follows from that check and the other from the class law. Restrict the index map to that image and decode₂ is its two-sided inverse. T062 requires the actual formal repair and this regression; finite-encoded-positions-v0.cas tests the distinct public sparse positions 2 and 5 and the negative hole and noninjective graph. These use the finite native image factorization, not a new rank implementation. See the [owning backend research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/046-enumerated-sets/research.md#version-0).

The August research repair [ad064e21ac](https://github.com/dzackgarza/research/commit/ad064e21aca46ff39d3ee3a87de265306feb1fc6) traced a cardinality query on H3 to recursive implicit sequence iteration: a countable parent inherited indexing without an actual iterator. It removed the generic enumeration-based cardinality fallback. The September Sage Categories repair [66c0943](https://github.com/dzackgarza/sage-categories/commit/66c09436e26a6cc667f35e425139e33746e61a84) restored mixed finite/non-finitely-realized products with retained factor projections and a mediator, rather than forcing their factors into the finite CAP representation. [e9c38dd](https://github.com/dzackgarza/sage-categories/commit/e9c38dd) separately checked both selected ranking inverse equations. The later [lean-cas-dsl analysis 25e4c69](https://github.com/dzackgarza/lean-cas-dsl/commit/25e4c696ffc5ecb425e72cd4283a87f3956b19d1) distinguished the formal Encodable category (all functions) from a literal coslice (enumeration-preserving triangles). These are independent mathematical structures; neither the cardinal functor nor a product construction chooses a ranking. The archived [14b0cff](https://github.com/dzackgarza/lean-cas-dsl/commit/14b0cff) then measured a bounded original cardinal observation without expansion. Keep these lessons in the ordinary named-carrier frontier, not the later ranking-transport research work.

The [mixed-product acceptance](../../tests/category-versions/mixed-products-v2.cas) uses Fin(2) × ℤ. The map (i,z) ↦ (i,rank(z)) gives a bijection to Fin(2) × ℕ for any independently established bijection ℤ ≅ ℕ; (i,n) ↦ 2n+i is a bijection to ℕ by quotient and remainder. This proves cardinal ℵ₀ without selecting a ranking in the session. Fin(0) × ℤ is empty because a point would have a first coordinate in Fin(0). For h:Fin(2)→ℤ given by 0↦−3, 1↦7, the unique pairing of id and h is i↦(i,h(i)), so both displayed leg equations hold on the full finite source. The public graph is finite; no arbitrary infinite-map equality is needed. Sage's [Cartesian product API](https://doc.sagemath.org/html/en/reference/sets/sage/sets/cartesian_product.html) retains actual factors and projections, including named infinite parents. Its [category methods](https://doc.sagemath.org/html/en/reference/categories/sage/categories/sets_cat.html) compute empty-factor cardinality and finite products directly; its Infinity result alone does not determine a mathematical cardinal. Reuse the selected native product and the declared cardinal arithmetic/comparison at Core(Sets) and Cardinals. Do not introduce a product iterator, independent rank choice, or new cardinal representation to obtain the result.

The September [selected order transport change](https://github.com/dzackgarza/sage-categories/commit/414c9f5a6ada3ebe0dc451cf721aca82601d17ec) retained the actual bijection and inverse instead of recognizing an order by its carrier; its message records expected native verification, not a proved release. The November archived [enumeration conflict](https://github.com/dzackgarza/lean-cas-dsl/commit/25e4c696ffc5ecb425e72cd4283a87f3956b19d1) is now resolved mathematically by lean-categories' [EnumeratedMonotone.lean](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Foundation/EnumeratedMonotone.lean): the order induced by encoding is its injective pullback of the natural order; the two carrier routes have a natural isomorphism with identity underlying components. In particular a bijection reversing the natural labels on Fin(3) is monotone from the reversed selected ranking to the increasing ranking, not from the increasing ranking to itself. The map from reversed Fin(3) to increasing Fin(2) taking 2,1 to 0 and 0 to 1 is monotone but not rank-preserving: ranks 0,1,2 map to 0,0,1. Its composite with the reverse comparison is the graph 0↦0,1↦0,2↦1. These follow by comparing the three positions, so the public continuation tests the actual maps, not merely order type or cardinality. The order-type action on the core follows from `ordinal_type_congr` and `orderType_eq_of_iso` in [WellOrderedSets.lean](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Foundation/WellOrderedSets.lean); an arbitrary constant monotone map from a three-point chain to a two-point chain cannot induce 3≤2. Preserve the actual comparison and inverse; the selected [native finite poset API](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/posets/posets.html) supplies the unique linear extension and monotone-map predicate, not an independent ranking choice.

### Created finite limits are ordinary finite operations

The September [sage-categories pullback functoriality regression](https://github.com/dzackgarza/sage-categories/commit/8049173) verified actual component actions on a morphism of cospans, not merely a comparison of their apex sizes. The archived [October registered pullback run](https://github.com/dzackgarza/lean-cas-dsl/commit/fd878a9) returned the correct three-point cone but failed to compute cardinality on the constructed result. The [November creation-lift regression](https://github.com/dzackgarza/lean-cas-dsl/commit/2c60137) separately failed to read the finite-set pullback registered in Sets, and [b785450](https://github.com/dzackgarza/lean-cas-dsl/commit/b785450) repaired loss of the exact retained diagram endpoints in the old implementation. These failures concern the composition mechanism, not a missing finite-cardinality algorithm.

The two original cospans in sets.cas are finite, and the already specified Sets@1 finite-diagram interface and FiniteSets@0 creation lift cover their mathematical domain. Move their independent acceptance to that frontier. For f=(0↦0,1↦1,2↦1) and g=(0↦1,1↦0), the pullback consists exactly of (0,1),(1,0),(2,0); g is a bijection and the first projection has inverse x↦(x,g⁻¹f(x)). For any compatible pair of maps from T the unique mediator sends t to (a(t),b(t)), since its coordinates are fixed. The supplementary finite-diagrams fixture checks both projection equations and that factoring the defining legs returns the identity, without requiring a native label convention. The [existing comparative native research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/001-sets/research.md#foundational-finite-construction-calculus) selects Sage Extensions pullback_construction and its retained factorizer; GAP CAP and Catlab alternatives require explicit label transport. No separate pullback-cardinality port or second finite diagram implementation is needed. The genuine created cone must retain both source and image diagrams and the admitted comparison, not reconstruct a Fin(n) solely from a cardinal.

### Relative objects retain the selected arrow, not a carrier property

The August [research slice refactor](https://github.com/dzackgarza/research/commit/158429e687110e1fd957e012ae025d59837c72a5)
deleted 262 lines of separate slice machinery in favor of arrows;
[f028aac13c](https://github.com/dzackgarza/research/commit/f028aac13c50ddf8ef50699a8ea51f18fa965d55)
then restored their actual categorical arrow types. The October
[several-slices correction](https://github.com/dzackgarza/research/commit/c61988a1f45aece8cc41daca6e1657db32aa2d1f)
records an assertion failure when adding a second selected arrow to one
carrier. Its Python family/cache solution is not the new architecture:
even a fixed carrier and fixed base can support several distinct arrows.
The September [sage-categories base-change owner refactor](https://github.com/dzackgarza/sage-categories/commit/299f1185ca3621c5d272b01f96d1fc5b02f6ffb7)
kept base change on the functor, while the November
[lean-cas-dsl slice reader](https://github.com/dzackgarza/lean-cas-dsl/commit/cbfc5552a23ea771458955f5b072e3efe2ff0e18)
introduced family-at-base qualification for algebras and schemes. A
successful qualification alone is not evidence that the actual structure
arrow or its induced morphisms survived. Establish the finite analogue
first in [finite-slice-base-change-v0.cas](../../tests/category-versions/finite-slice-base-change-v0.cas).

For h:Fin(2)→Fin(2) constant 0 and p=(0,1,1), p'=(1,0,1)
on Fin(3), their pullbacks have respectively the pairs (a,0) and
(a,1) for a∈Fin(2). The swap of 0 and 1 intertwines p,p' and
induces (a,0)↦(a,1); the identical cardinalities cannot establish
this action. Postcomposition of r:X→A by h and the pullback along h
are adjoint: a map u with p u=h r determines the unique pair
(r,u), and composing that pair with the second projection recovers u.
The unit and counit are the same mediators/projections at identity
maps. Dually, push out i:Fin(2)→Fin(3), i=(0,1), along h.
The tagged disjoint union has five points; the relations identify
B0, X0 and X1, leaving B1 and X2 as distinct classes. The map from
X sending 0,1 to B0 and 2 to B1 descends uniquely together with
id_B; this follows directly from the generated equivalence relation.
The tests check these actual maps, not native labels or arbitrary
representatives. The full adjunction also requires both triangular
identities and naturality of both components. For the slice adjunction
a unit is the pair (r,id) and a counit the second projection, so
their triangle composites have the defining components of the identity;
the two naturality equations follow by the same projection uniqueness.
Dually the coslice unit is the original-carrier injection and counit
the induced pushout map. The first triangle is identity on both
pushout injections by the counit's defining restrictions, and the
second is identity on the original carrier by the same restriction.
Uniqueness of the pushout map proves naturality.

The earlier family repair explicitly replaced a repeated slice's arrow
(c61988a1f, commit message and arrow_categories.py), so checking only
different bases would miss the loss of simultaneous selections. The
relative product of p and p' in the control has five pairs: one over
0 and four over 1, rather than nine pairs in the carrier product.
The explicit five-point source lists (0,1), (1,0), (1,2),
(2,0), (2,2); its two projections form a cone over B. Its factor
has those projection composites, so the five distinct pairs have
distinct images. Cardinality five forces coverage and rules out
missing or duplicate pairs. The relative coproduct of i and ip identifies
exactly two disjoint pairs in the six tagged points (X0 with X'0
and X1 with X'2), leaving four classes. The images of X0, X1,
X2 and X'1 must be pairwise distinct and exhaust the four-point
apex; together with the two identifications this rules out both
extra identifications and extra points. Its factor to Ip is the
unique descent of (r,id); each injection restriction recovers the
given map. The carrier identity does not define the coslice map
I→Ip because the markings differ at 1. These computations use the
same native pullback/pushout and selected mediators, not a relative
diagram implementation with independent arithmetic. A native probe
(Sage 11.0.beta5, sage-extensions dbd1b7af; unrelated working-tree
changes outside the set/diagram sources) returned cardinalities 5
and 4 and verified both leg agreements and the two restrictions of
the factors (id,s) and (r,id), using pullback_construction and pushout_construction.
The strengthened probe also verified the five-point cone's two factor
equations and five distinct images, and the four distinct injection
values with both identifications. This verifies the underlying native operations, not the relative
DSL admission or the adjunction implementation. Reuse the already selected
[Sage Extensions pullback and pushout constructors](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/abstract_categories/cat.py#L893-L982)
and their retained factors; the existing Sets comparative research
covers CAP and Catlab alternatives. The formal slice/coslice and
adjunction declarations, not separate category-specific native
algorithms, supply their induced actions.

The September [defining-arrow repair b4029318](https://github.com/dzackgarza/sage-categories/commit/b4029318196d27d0c4e7ad70c805c6837c8468ab) replaced a structure wrapper with the actual object's arrow in the defining projection to the arrow category. Retain the selected arrow, not that historical host-object accessor. The existing Mathlib [Over/Under limit interface](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Limits/Over.html) creates colimits for Over.forget and limits for Under.forget. Indeed, a cocone of arrows over B induces a unique map from the carrier colimit to B by its universal property; any competing relative factor is the unique carrier factor and commutes over B by uniqueness on the cocone. The dual argument applies to Under. The slice coequalizer control has relations 0~1 and 1~2, with 3 separate, and the target map takes values (0,0,0,1); the two classes therefore have distinct images in B. In the coslice equalizer control the parallel functions agree exactly on {0,2}; the selected marking (0,2) factors uniquely through that inclusion and is a bijection to the equalizer. The carrier identities are valid relative maps but fail the required parallel-map equations at 0 and 1 respectively. Over a two-point base the terminal slice and initial coslice have two carrier points, not the singleton or empty carrier of the unqualified constructions; the other two have empty and singleton carriers respectively. These follow directly from the universal properties of identity, empty and singleton maps. Reuse the existing Sets equalizer/coequalizer and nullary constructors and the generic relative lifts; no additional mathematical algorithm is necessary. A native Sage Extensions probe at dbd1b7af verified both selected carrier constructions on exactly these graphs, including the two quotient classes, the two equalizer points, the descended map to B on every target point and the lifted marking on both base points. This establishes native availability, not the public DSL or its formal registration.

### Effective relations and retained quotient maps

The August [research separation of subobjects from subquotients](https://github.com/dzackgarza/research/commit/7929e0de8d9ae2ebacc306087e89beb9284bdb2f)
removed the automatic subquotient supercategory edge. The September
[represented-quotient regression](https://github.com/dzackgarza/sage-categories/commit/c91c1b1f844c2b827a7cff74d6e331090564f7f0)
exhibited two distinct representatives (2 and 6) of the same parity
class; extracting either did not give an inverse of the projection.
The November [old selected-limit repair](https://github.com/dzackgarza/lean-cas-dsl/commit/b785450)
restored actual diagram endpoints after reading a selected limit.
Together these give the concrete early quotient requirement: retain
the mono and epi of a selected span independently, and compare the
coimage and image via the actual factor, not a class representative
or a host-category edge.

For f:Fin(4)→Fin(3) with values (1,1,2,1), its image is {1,2},
its kernel pair has 3²+1²=10 elements, and the coequalizer has
two classes {0,1,3}, {2}. The actual corestriction e has exactly
these fibres, so the unique factor [x]↦e(x) is bijective; its
inverse sends e(x) to [x], independent of x. The supplied mono
j:Fin(2)→Fin(3), j=(2,1), has the same image but the factor
through it is (1,1,0,1), not f's original labels. The mono
(0,1) has the same cardinality but does not admit the factor
since f(2)=2. In a span X←S→Q the two arrows have common
source S; the compatible map of spans is precisely a natural
transformation, determined by the two commuting squares sharing
the actual S→T component. A bijection of quotient carriers
does not imply such a transformation. These facts use only
ordinary finite sets (Mathlib's [TypeCat mono/epi facts](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Types/Basic.html));
the existing leaf research specifies the native realization.

The September [sage-categories quotient representative change](https://github.com/dzackgarza/sage-categories/commit/c91c1b1f844c2b827a7cff74d6e331090564f7f0) explicitly distinguished a retained representative from a section: the same even class can retain 2 or 6. Its [finite diagram correction](https://github.com/dzackgarza/sage-categories/commit/a6d4f4800441ac9a05e06662d5989afe1353550d) required a decided mathematical equality, not a host assertion on a proposition. The [relative coequalizer registry deletion](https://github.com/dzackgarza/sage-categories/commit/5985f1651a13e88a8d08f35d46949545281d6abb) also removed fake identity provenance. Recover these distinctions at the finite quotient frontier: a retained representative is not the class, and a projection alone does not identify a selected universal construction. Use the retained actual pair and factor rather than a reverse registry. The native Sage Extensions selected coequalizer and finite pullback already provide the required constructions.

For the independent finite-quotient-actions-v0.cas control the pairs (0,1) and (1,2) generate exactly the classes {0,1,2} and {3}. The kernel pair therefore has 3²+1²=10 ordered pairs. Both coequalizers identify exactly those classes; their unique factors are inverse because each composite agrees with the identity after the respective surjective projection. The second quotient has classes {0,1} and {2}; both supplied maps preserve the first relation but take its first class to different target classes. Their descended maps differ without comparing representatives. The identity of X is not constant on the first class and cannot descend. These facts prove the expected outputs independently of native class labels.

### Group limits retain the selected projections

The unverified October [research group-product change](https://github.com/dzackgarza/research/commit/d9822ea7b9)
distinguished native finite product projections from componentwise products
on more general presentations. The November [limit presentation correction](https://github.com/dzackgarza/lean-cas-dsl/commit/b785450)
removed an endpoint scan that picked the first definitionally equal binding
instead of the actual diagram index; its focused source regressions passed,
not the full workload. The September [sage-categories complaint](https://github.com/dzackgarza/sage-categories/commit/93c8ff41)
records an actual false decision for equal group-map composites after quotient
descent, despite pointwise agreement. Preserve the selected diagram and
compare its maps on generators; do not copy the old wrapper or equate an
undecided comparison with false.

The formal [GroupPullback](https://github.com/dzackgarza/lean-categories/blob/e38c0f277b35e6adc798db289591c1e8064543f5/LeanCategories/Algebra/GroupPullback.lean)
proves the subgroup of compatible pairs is limiting; [GroupKernel](https://github.com/dzackgarza/lean-categories/blob/e38c0f277b35e6adc798db289591c1e8064543f5/LeanCategories/Algebra/GroupKernel.lean)
covers the equalizer against the trivial homomorphism. For parallel f,g,
the agreement subset is a subgroup by preservation of identity, product
and inverse, and every equalizing homomorphism corestricts uniquely along
its inclusion. This requires a general equalizer declaration, not a
pointwise difference homomorphism (which need not exist for nonabelian
targets). The finite sign/reduction pullback has 12 elements because for
each of four residues there are three permutations of its parity; the
trivial second arrow also gives 12 but only the three even permutations
in the first projection. The kernel-product comparison is uniquely
determined by the projections in both directions. For C₄, x=-x iff
2x=0, so the independent C₂ inclusion is an isomorphism onto the equalizer.
See the [native comparison](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/013-groups/research.md)
for actual APIs and the non-epi restriction. In GAP the naive subgroup
PreImage of the whole diagonal under a nonsurjective paired map can
return an oversized subgroup: native probes returned order 24 rather
than 12 for the trivial-second-arrow pullback, 4 rather than 2 for the
C₄ equalizer, and 6 rather than 2 for the S₃ centralizer equalizer.
Intersect the diagonal with the actual image first; the same probes
then give 12, 2 and 2. This is one shared native construction: for a
homomorphism h and subgroup D of its target, h⁻¹(D)=h⁻¹(D∩im h)
pointwise. Unlike a kernel, the equalizer of id and conjugation by a
transposition in S₃ is nonnormal: only the identity and that
transposition commute with it, and its other transposition conjugates
are not in the subgroup. The independent fixture tests this case.

### Free constructions retain their actual generator unit

The [November Sage Extensions issue #407](https://github.com/dzackgarza/sage-extensions/issues/407)
and its [source-local reproduction](https://github.com/dzackgarza/sage-extensions/blob/3be7728b5a5469d62cfcd1008f9dc50429bde0cc/.tmp/qc-evidence/triage/407-free-group-images-are-keyed-by-generators-not-letters.md)
show a mismatch between the free basis labels and actual group generator
points: the constructor rejected a map keyed by the latter. This does not
make the two domains interchangeable. The actual
[free-group functor and adjunction](https://github.com/dzackgarza/sage-extensions/blob/6c2f8f9e394f6a777594d525731d27e7414f7302/src/sage_extensions/categories/functors/free_groups.py)
already express the correct index-map action via the selected target unit.
Reuse this mathematical interface and the selected
[GAP free groups and native homomorphisms](https://docs.gap-system.org/doc/ref/chap40.html)
from the group owner's comparative research: retain the correspondence
between each index point and the native generator, then supply those
generators and their images to GroupHomomorphismByImages. Native generator
ordering is private representation data; no public ranking is required.
Do not preserve a rejected implicit conversion or introduce a second
word evaluator.

In the independent free-algebraic-constructions-v0.cas fixture, the
index map h sends a to c and b to b; the other map reverses those
images. Distinct free generators imply different induced homomorphisms.
The transpose k sends b to 1 and c to 2 in the additive residue model
of C₃, so the image of ab⁻¹ under the composite is 2−1=1.
Both the composite and the direct transpose of k∘h have these same
generator images. They agree everywhere because every element is a
word in the selected generators and inverses, and homomorphisms
preserve both products and inverses. The same argument proves the
identity action. These are mathematical expectations, not evidence
that the replacement runtime executes them.

### Abelianization is a functor on selected group maps

The [September owned-element correction](https://github.com/dzackgarza/research/commit/1362c8dfeb8fad078a39464949ed7c46c521c533)
changed abelianization to apply the actual group arrow between owned points,
not assume every admitted arrow has a GAP homomorphism representation. The
[October native-arrow ownership correction](https://github.com/dzackgarza/research/commit/6431f1916dabfcf8ef66c519d2b7bdb695506087)
then moved the resulting native homomorphism behind the group-map computation
boundary; that commit explicitly did not establish execution. The
[maintained source tests](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/groups/test_functors_out_of_groups.sage)
exercise the quotient, the identity arrow and the abelian counit. The
[leaf decision](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/013-groups/research.md#free-products-free-groups-and-abelianization-complete-defining-maps)
already selects the native quotient and generator-image machinery; no new
engine or public port is needed. Strengthen the independent acceptance to
exercise nonidentity arrows and the adjunction, not merely group orders.

For f:G→H, f([x,y])=[f(x),f(y)], so f sends [G,G] into [H,H]. Thus
q_H∘f descends uniquely through q_G, by surjectivity of q_G. This proves
independence from the chosen lifts of quotient generators; uniqueness proves
identity, composition and naturality. On abelian A the commutator subgroup
is trivial, hence q_U(A) is an isomorphism and the counit is its inverse.
The adjunction's untranspose is descent and transpose is composition with
the unit. Uniqueness gives the triangle on Ab(G); the other follows from
the inverse equation. The sign quotient of S₃ is C₂ (its derived subgroup
is A₃); the map C₂→C₄ sending 1 to 2 is injective with proper image, and
the parallel zero map sends 1 to 0. This proves the expected distinct
maps, including on the actual quotient units, without assuming a native
ordering of the quotient group.

A native GAP probe on 2026-12-02 used `NaturalHomomorphismByNormalSubgroup`,
`DerivedSubgroup`, `ImagesSource`, `PreImagesRepresentative` and checked
[`GroupHomomorphismByImages`](https://docs.gap-system.org/doc/ref/chap40.html)
(on actual generator images). It produced quotient orders 2, 2, 4 and
verified that the induced inclusion has image order 2 and range the
whole target of order 4, sends the selected projected generator to the
projected square, differs from zero, and composes with the induced sign
map as specified. The GAP reference chapter 40 documents these APIs; use
representative preimages only along the surjective quotient. For each
finite quotient, take Q = ImagesSource(q) of the native quotient map q
and corestrict to Q using GroupHomomorphismByImages on the actual
generators of the original group and their q-images when needed; retain
this surjective map as the unit. This is not corestriction of the
induced homomorphism, whose target is the entire selected abelianization.

For a free group F(S), composing the two free/forgetful adjunctions
gives Hom_Ab(Ab(F(S)),A) naturally isomorphic to Maps(S,UnderlyingSet(A)).
Thus its abelianization and the free abelian group on S admit unique
mutually inverse maps preserving the generator units: each composite
fixes the generating unit and so is the identity. The projected
generators commute and are independent, since the free abelian group
has the independent integer coordinates indexed by S. A generator
relabeling acts by sending the projected generator to the projected
generator with the specified target label; different relabelings
on S = {a,b} into {b,c} give different induced maps.

The 2026-12-02 GAP probe also verified the free-group realization
selected in the linked leaf research: MaximalAbelianQuotient on
FreeGroup("a","b") and FreeGroup("b","c") returned homomorphisms;
AbelianGroup(IsFpGroup,[0,0]) supplied a separate free abelian
presentation. GroupHomomorphismByImages on the actual projected
generators and on the independent native generators constructed
both comparison maps. Both inverse composites agreed on the full
generating families, and the two distinct generator relabelings
gave the expected distinct images. This requires neither enumerating
the infinite group nor searching for arbitrary preimages. Retain
the actual maps, not merely their invariant factors.

In the leaf's
`backends/gap_groups.py`, the current `native_homomorphism` handles named,
graph and composite arrows but has no retained abelianization descent
branch. Implement the ordinary quotient/generator-image action at its
actual owner using the selected native handles, applying non-native
admitted source arrows through their actual point action. The probe is
native capability evidence, not public runtime acceptance.

### Group coequalizers use the selected source generators

The October [generated-subgroup correction](https://github.com/dzackgarza/research/commit/ea6b20a118012aa0f938e42a53034a819acb2ab9)
and [universal descent test](https://github.com/dzackgarza/research/commit/176bb0843a3e0d92196e7a67e8124390de653ce1)
repair a coequalizer that unnecessarily required a separate source
presentation despite already having the selected subgroup generators.
The same historical tests require the infinite rank-one free source
with the relation x³=x. The later [generic abelian coequalizer factor
refactor](https://github.com/dzackgarza/sage-categories/commit/52ee298c66f412e9a417906ff53e4bae502af846)
retains the generic mediator rather than a second factor path.
The present group construction is independent of the abelian special
case: if h kills f(a)g(a)⁻¹ for every generator a, the homomorphisms
h∘f and h∘g agree on generators and hence on all of A. Its kernel
therefore contains their normal closure; the quotient universal property
gives the unique factor. Conversely a factor kills those differences.
For the selected transposition subgroup of S₃, its conjugates are all
three transpositions and generate S₃. The sign map is nontrivial on the
selected generator, distinguishing invalid factor admission from a
valid quotient construction. For the rank-one free source, x³=x
imposes x²=1; reduction to C₂ shows that the quotient generator
is not the identity. The [group owner research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/013-groups/research.md)
selects the native GAP mapping path. These cases need no research-stage
arithmetic group algorithms.

### Exact finite order admission and operation restriction

The archived [whole-family operation restriction control](https://github.com/dzackgarza/lean-cas-dsl/commit/9e414c20bf3e74d1512efcd3a7d026cbd834dd2e) checked the actual independently declared `PowerSets.le_restriction`, preserving the original first binding, full route and generic object scope before applying operands. Its strict-order negative control rejected an unregistered refinement. Recover this at the ordinary order frontier using current checked declarations, not the old resolver or proof representation. The [selected-order control](https://github.com/dzackgarza/lean-cas-dsl/commit/94f3a4ca032d5c93e386ea627c17f866c168b008) distinguished two orders on one carrier; RX01 observes the relations but alone does not establish the whole-family comparison.

For finite-partial-orders-v0.cas, the order on {0,1,2} consists of the diagonal and (0,1),(0,2). It is reflexive, antisymmetric and transitive (every nonidentity arrow has source 0 and target 1 or 2). Points 1 and 2 are incomparable, have no common upper bound, and have greatest lower bound 0. The empty family has all points as upper bounds and least upper bound 0. The map 0↦0,1↦1,2↦1 to FinOrder(2) is monotone since both nonidentity arrows become 0≤1; it is not injective. Reversing both orders preserves monotonicity on exactly the same graph. The componentwise product with the two-point chain has six points; the pairing of id and this map is monotone and its two projections are id and the given map. Any map with those projections has those same ordered pairs at every point, proving uniqueness. The nontransitive table adds (1,2) after deleting (0,2), so 0≤1≤2 but not 0≤2. The identity from increasing to decreasing Fin(2) fails on 0≤1. Neither invalid input may be repaired by backend normalization.

The [Sage finite poset constructor](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/posets/posets.html#sage.combinat.posets.posets.Poset) accepts strict generating pairs and supplies their induced order; it is not an exact relation-table validator. After admission use native `is_lequal`, `relations_iterator`, `dual` and `subposet` with the actual labels, and reuse the finite-set product and relation predicates. The category-local [native comparison](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/008-partial-orders/research.md) establishes the implementation selection. No new order runtime or totalization is needed.

The maintained predecessor [induced finite subposets](https://github.com/dzackgarza/sage-categories/commit/66c52457b150f36371ddab82353d3c6b711ec9d8) retained their carrier inclusions and exact inherited relation. Its inclusion tests do not establish that all categorical monomorphisms are induced subposets. The later [divisor-poset notebook audit](https://github.com/dzackgarza/research/commit/80624ac0e0cb06157a59ffecdc394062d286038d) explicitly found order-reflection, embedding and isomorphism observations missing. Recover that distinction, not the predecessor's object framing. In Pos, injections are monic by faithfulness of the carrier functor; a noninjective map is not monic since distinct points give distinct arrows from the singleton. The identity of the carrier from a two-point antichain to a chain is bijective and monotone but its inverse is not monotone, since the chain's strict pair is absent in the antichain. Thus neither a mono nor a bijective monotone map licenses an order isomorphism.

For the fixture P on {0,1,2} with 0 below 1 and 2, j:Fin(2)→P sends 0 to 2 and 1 to 0. The induced order is exactly 1≤0 plus the diagonal. If a monotone h has image in j(S), the unique set factor k satisfies j(k(x))=h(x); monotonicity follows by the defining pulled-back relation, and uniqueness by injectivity. For h constant at 2, k is constant at 0, and for h constant at 1 no factor exists. The native [subposet API](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/posets/posets.html#sage.combinat.posets.posets.FinitePoset.subposet) computes the induced relation on ambient labels; use the actual label bijection from the selected domain and the existing set factor rather than returning those ambient labels as the selected carrier. Compare the relation on both sides of a candidate bijection before admitting an inverse. The existing formal `FiniteOrders.lean` supplies ordinary and reverse finite linear orders and their carrier isomorphisms, not arbitrary induced-order factors; add the latter at the same mathematical owner, with the pullback relation and uniqueness proof.

The September [selected poset product repair](https://github.com/dzackgarza/sage-categories/commit/e56c1f7f45c83b6ac65adcdb604d4439b054e186) corrected ambient dispatch which bypassed the local lifting declared on the selected structure functor. Preserve the genuine cone, not that predecessor's dispatch machinery.

For a finite diagram in Pos, the set limit L carries the order x ≤ y iff every coordinate projection satisfies that inequality. Reflexivity and transitivity follow coordinatewise, and antisymmetry follows because the set projections jointly distinguish points. Any monotone cone has a unique set factor, monotone by this definition. For the colimit, let S be the selected set colimit with injections q_i and let R be the reflexive transitive closure of the pairs (q_i(x),q_i(y)) for x ≤ y in the diagram. The relation a ~ b iff aRb and bRa is an equivalence relation; [a] ≤ [b] iff aRb is well-defined by transitivity and antisymmetric by definition. The composite maps into S/~ form a monotone cocone. Every monotone cocone to a poset descends to S as a set map, sends R-related pairs to ordered pairs by transitivity, and sends mutually reachable points to equal points by antisymmetry. Hence it descends uniquely as a monotone map. In particular the forgetful functor need not preserve coequalizers. Use native [Sage directed graph reachability and strongly connected components](https://doc.sagemath.org/html/en/reference/graphs/sage/graphs/digraph.html) with the existing selected set quotient; no new graph algorithm is required.

In the fixture the maps from P to Q agree precisely on 0 and 2; their induced order is 0<2. The relabeled subposet B has 1<0 and inclusion 0↦2,1↦0. The two factors of that inclusion and the equalizer inclusion are inverse by uniqueness. In the four-point chain the point maps selecting 0 and 2 give a set coequalizer with three classes, but the image chain forces the classes of 0 and 1 to be mutually reachable, so the poset coequalizer has exactly two classes, A={0,1,2}<B={3}. The monotone map sending 0,1,2 to 0 and 3 to 1 coequalizes and descends to the two-point chain; the map distinguishing 0 from 2 cannot descend. The selected quotient and its actual map, not just the two-element invariant, are needed. The section selecting 2 and 3 is monotone; its composite with the quotient is inverse to the descent, since the two quotient classes have precisely those representatives. The pullback of m and the constant-one map has the four points {1,2}×Fin(2) in the coordinatewise order, so it is the product of an antichain of two points and a chain of two points. Both actual maps to and from that product are given by the selected legs and the induced subposet factor, hence mutually inverse. The nullary limit and colimit have the singleton and empty carriers by the same constructions.

For the linear-order continuation, [PowerSets.lean at 37be45cc](https://github.com/dzackgarza/lean-categories/blob/37be45cc96b97c378dcb317053217d216778bd34/LeanCategories/Catalogue/Semantics/Foundation/PowerSets.lean) already registers `cmp.linear_orders.carrier` as an invertible natural transformation from the route via PartialOrders to the direct Sets route; its components are identities on the actual carriers and naturality is definitional. [Mathlib LinOrd](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Order/Category/LinOrd.html) uses OrderHom, not strict maps, and provides `dual`, `dualEquiv` and the commuting forget-to-lattice equality. The finite-order fixture selects 2<0<1 and sends 2,0 to 0 and 1 to 1 in FinOrder(2), followed by the label swap to ReverseFinOrder(2). Both maps are monotone on their selected orders; their composite sends 2,0 to 1 and 1 to 0. Reversing both orders retains monotonicity: x≤dual y implies y≤x and hence f(y)≤f(x). The valid fork relation 0<1,0<2 lacks totality between 1 and 2. Reuse the exact-table admission and Sage `is_chain`, `is_poset_morphism`, `dual` from the [native poset API](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/posets/posets.html); do not silently take a linear extension.

The inclusion LinOrd→PartOrd is full and faithful: both hom sets consist of the same monotone functions and composition is function composition. It does not create arbitrary finite products. In fact two two-element chains have no product in LinOrd: maps from the singleton would give unique points p and q with coordinates (0,1) and (1,0); totality would force p≤q or q≤p, contradicting monotonicity of one of the two projections. This is a mathematical obstruction, not a missing backend. Keep the existing Pos product in its actual owner. The prior [whole-family restriction repair](https://github.com/dzackgarza/lean-cas-dsl/commit/9e414c20bf3e74d1512efcd3a7d026cbd834dd2e) concerned the selected operation before application; the new carrier naturality control is complementary, not a substitute for that proof.

### Finite topology without scalar dependencies

The historical [topological coequalizer and point/owner repair](https://github.com/dzackgarza/research/commit/b9e9b68a6dbbd5aa51c28a07a562a41d980e6695) fixed two concrete defects: points of the chosen carrier were not accepted through their actual comparison, and the join with FiniteOrderedSets introduced conflicting Mor constructions. The [later coproduct](https://github.com/dzackgarza/research/commit/5a2112781256af89dbc59e4d6bc2ffc25866dae3) reused the set cocone and final-topology theorem; neither change established runtime acceptance. Recover the actual native final-topology implementation and comparison maps, not competing ambient owners. In the [pinned native source](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/src/sage_extensions/categories/topological_spaces.py), `_element_constructor_(datum, check=False)` permits unchecked arbitrary map construction; `check=True` verifies inverse images of opens. The theorem-only `_from_continuous_set_map` is appropriate for the universal factors, not unproved caller data.

The original finite-topology-v0.cas contains MetricSpace and NonnegativeReals, so demanding the entire file at Top@0 reverses the actual dependency on the underlying topology. Keep that original file unchanged at MetricSpaces@0 and use the separate ordinary topology continuation. For the Sierpiński topology S with opens ∅,{1},X, its product with itself has exactly six opens: ∅, {(1,1)}, {(0,1),(1,1)}, {(1,0),(1,1)}, their union, and X×X. The pairing of id(S) and the constant-one map has the asserted projections; every other map with these projections has the same underlying ordered pairs and is equal by faithfulness. For Y with opens ∅,{0},{0,1},Y, identify 0 and 1 by a coequalizer of two point maps. Its two classes are A={0,1} and B={2}; preimages show the quotient opens are precisely ∅,{A},{A,B}. The map h:Y→S with h(0)=h(1)=1 and h(2)=0 is continuous since the open singleton has preimage {0,1}. The unique set descent is continuous because the quotient topology is final; composing with the selected q recovers h. The invalid exact family on three points containing ∅,{0},{1},Y but not {0,1} is not closed under union. For D discrete and I indiscrete, the carrier identities D→S and S→I are continuous; these are the actual counit and unit components at S, respectively. The two adjunctions follow since all set maps out of a discrete space and into an indiscrete space are continuous, and their bijections are identity on underlying maps, hence natural. See [native interface comparison](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/082-topological-spaces/research.md) and [Mathlib TopCat limits](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Category/TopCat/Limits/Basic.html).

### Selected finite metrics and the topology action

The [Euclidean isometry repair](https://github.com/dzackgarza/sage-extensions/commit/74e216eb29f7c9d74c18e5c21f9fa48f2f82f20a) records that three placed metric categories shared a Mor constructor which refused every arrow because the actual metric owner supplied no isometry decision. The repair checks the selected Euclidean form and affine endpoints; a reflection is admitted but a shear is refused even though it is a valid affine arrow. The source's bilinear generator-pair criterion does not generalize to arbitrary metrics. Recover the distinction at the finite frontier, not the old shared Mor or a Euclidean-specific dispatcher.

In finite-metric-maps-v0.cas the two-point distances are respectively 1 and √2 off the diagonal and zero on it. Both satisfy the metric axioms: on two points every nonzero leg of a triangle is the off-diagonal distance. The carrier identity is nonexpansive from the second metric to the first because 1<√2 (both positive and 1²<2); the reverse fails. Both topologies are discrete: for a point in any finite separating metric with other points, a ball of radius the minimum positive distance is its singleton; for a singleton any positive radius works. Hence every subset is open. The topology functor therefore cannot decide the direction of the metric inequality. For the product of the larger and smaller metrics the max distance between (0,0) and (1,1) is √2, not 1 or 1+√2. The pairing of the identity and the contraction is nonexpansive because each component is, and is unique because the selected set product has unique pairing. A strict ball of radius √2 about 0 excludes 1 in the larger metric, but includes it in the smaller. The invalid three-point table has d(0,2)=3>1+1; it must not be repaired by shortest-path closure.

Use the [Sage metric category](https://doc.sagemath.org/html/en/reference/categories/sage/categories/metric_spaces.html) max-distance construction and exact real-point bindings, not a new metric evaluator. Its distance interface requires actual distance data. [Mathlib LipschitzWith](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/MetricSpace/Lipschitz.html) supplies the formal distance inequality and continuity relation; the finite computations reuse the selected native scalar comparisons. See the [metric leaf research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/083-metric-spaces/research.md).

The metric subspace port requires the same selected-mono discipline as Top@0, but with distance rather than opens. For the three-point metric in the continuation, identify labels 0,1,2 with real coordinates 0,1,3 and use absolute difference; the triangle law follows from the real triangle inequality. The selected injection j sends the new labels 0,1 to ambient labels 2,0, so the restricted distance is 3, not the ambient distance between labels 0 and 1 (which is 1). Pulling back a metric along an injection preserves separation, and the other axioms follow by substitution. If h is nonexpansive and lands in the image, its unique set lift k satisfies d_B(kx,ky)=d_M(hx,hy)≤d_H(x,y); this proves the universal factor and its uniqueness. A swap of the two selected points is an isometry, so the indicated lift is the swap, not identity. If j collapses two points, pullback distance is zero on that distinct pair; reject at admission. The constant map to the omitted middle point is nonexpansive but has no such lift. Both topological subspaces are discrete and have the same selected carrier and inclusion; the comparison also follows from pulling back each metric ball. This is the actual `MetricSpace.isometry_induced` construction in [Mathlib](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/MetricSpace/Isometry.html), not a new metric algorithm.

Native Sage AA and matrix restriction reproduce the selected submatrix [[0,3],[3,0]]; use the existing map precomposition on the selected carrier rather than require a matrix representation. The installed Sage `MetricSpaces.CartesianProducts.ParentMethods.dist` returns `max(x.dist(y) for x,y in zip(...))` without an empty default. The specified finite-product operation includes the nullary case, whose terminal singleton has distance zero and unique nonexpansive maps into it. Bind the existing singleton and zero-distance map at that case rather than invoking the partial native maximum. A bijective distance-preserving map has a distance-preserving inverse by substitution; conversely a nonexpansive inverse supplies the reverse distance inequality. Thus the swap is an isomorphism, the subspace inclusion is a proper embedding, and the bijective contraction from distance √2 to 1 is neither. The empty cone requires an explicit source for its unique factor; its selected carrier is a singleton, so all distances are zero and every map into it is unique and nonexpansive. The earlier [prototype removal](https://github.com/dzackgarza/cas-dsl/commit/86e1690) eliminated category-specific computation from the shared runtime; neither a private metric table evaluator nor a kernel max special case is a valid recovery. The archived [selected endpoint repair](https://github.com/dzackgarza/lean-cas-dsl/commit/948c66017933d82144c47a99cb3b9b03a28a0063) likewise retained actual callable endpoints at the producing boundary; its remaining endpoint-frame failure after 29 dispatches is evidence against reconstructing the subspace inclusion or its factor from the carrier alone, not against the mathematical construction.

The ordinary finite-diagram closure uses no additional metric algorithm. In the
category of finite separating metric spaces and nonexpansive arrows, let
f,g:M→N be parallel. For the selected set equalizer e:E→U(M), give E
distance d_M(e x,e y). The restriction is a metric since e is injective.
If h:H→M equalizes f,g, the unique set lift k satisfies
d_E(k x,k y)=d_M(h x,h y)≤d_H(x,y). Thus the selected set mediator
already satisfies the required metric law. For a cospan f:M→Z, g:N→Z,
the set pullback inherits the max metric from the product; for any cone
(h,k) both coordinate inequalities hold, so their maximum is ≤d_H.
This also proves the empty equalizer and empty pullback cases, with
vacuous distance laws. Together with the existing finite products this
supplies finite limits; no additional native finite-limit solver or
separate category-specific dispatch is needed. Do not infer a metric
factor merely from a set arrow: first require its cone equations and
the admitted source arrows.

The continuation of finite-metric-maps-v0.cas uses L with coordinates
0,1,3 and M with off-diagonal distance 1. The map a=(0,1,0) and constant
map b=0 are nonexpansive because distinct points of L have distance ≥1.
Their equalizer has exactly ambient labels 0,2, and its off-diagonal
distance is 3. The previously selected relabeling j0=(2,0) induces an
isometric comparison with its selected equalizer; both factors are
inverse by injectivity of their inclusions. The pair of
constant-zero/constant-one maps has empty equalizer. In the negative
fixture, the identity of M fails to equalize id(M) and the constant-zero
map at label 1. The pullback of a along the
constant-zero map N→M consists of {0,2}×U(N), hence four points. The
cone from B has first component j and second the contraction to N
with underlying identity. The distance of its two image points is
max(3,√2)=3, and its two projection equations determine its factor.
These checks distinguish the actual selected metric from a discrete
metric or a reconstructed set cone.

This recovers the reusable construction principle in the August
[sage-categories selected subset source](https://github.com/dzackgarza/sage-categories/blob/6903cc30855a18692d27ab99f1f0ef540dca74f2/src/sage_categories/sets/subobjects.py)
and September [research constructor alignment](https://github.com/dzackgarza/research/commit/2de43e20f8):
supply the structure on the retained cone, not another constructor
hierarchy. The November [archived operand-association repair](https://github.com/dzackgarza/lean-cas-dsl/commit/0abdcf8d1bc7093c959824a859a43d76c4a87c81)
demonstrates why a node with a shortened association chain was not the
selected operand. Reuse the actual typed occurrence and selected cone;
do not restore that archived runtime or rely on carrier equality.

### Ordinary group-module action and (co)invariant maps

The September [construction correction](https://github.com/dzackgarza/research/commit/358070603096713226b108b21cbd9745f620034e) removed private action-attachment routes in favour of the actual codomain constructor; the [permutation-module regression](https://github.com/dzackgarza/research/commit/bc76d278786545e319b212936ceee79d3767a7e5) documented that the purported integral automorphism group instead returned rational maps and the augmentation was missing. The old regression failed before any invariant calculation. Do not transport the action to a free rational presentation or infer equivariance from coefficient linearity. The [native group-module research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/084-group-modules/research.md) identifies the actual admission and map-returning routes and the native coinvariant map's representative-label assumption.

For the integral permutation module with swap on (a,b), the fixed submodule is the diagonal (t,t) and the coinvariant projection is the sum (a,b)↦a+b: the kernel of this sum is generated by (1,−1), exactly the image of swap−id. Thus the composite of the invariant inclusion and coinvariant projection is doubling in these coordinates. For A=ℤ/4 with negation and B=ℤ/2 with the trivial action, reduction f:A→B and g:B→A, g(1)=2, both commute with the actions. A^G={0,2}, A_G=A/2A, B^G=B_G=B. On invariants f is zero and g is nonzero; on coinvariants f is nonzero and g is zero. In particular equal cardinalities of invariant and coinvariant modules do not identify their induced arrows. These calculations also justify the adjunction factors: a map out of a trivial action factors uniquely through the fixed inclusion, and a map to a trivial action factors uniquely through the quotient. Multiplication by two on the integral line is not an action of C₂ (its square is multiplication by four); identity from the trivial to the sign action on the same integral line is not equivariant. These are independent expected outcomes, not evidence of an implemented runtime.

### Restriction of actions and source-group fibres

The October [restriction correction](https://github.com/dzackgarza/research/commit/2c9fd7040363bdcd7e90814d0cd0b84ed5463391) removed an orbit relation belonging to one acted object from the restriction functor's parameters; it now depends only on the group hom and underlying category. The [torsor nonemptiness correction](https://github.com/dzackgarza/research/commit/5bddaf2c31b515b60b5f6b7292f97f6ce8684fd4) distinguished a possibly empty acted locus from a torsor (the commit explicitly left verification outstanding). Preserve both requirements, not the historical Python refinement hierarchy. The [pinned native restriction functor](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/src/sage_extensions/categories/functors/group_actions.py) composes the selected permutation representation with the actual homomorphism and transports the underlying arrow. The [native action implementation](https://github.com/dzackgarza/sage-extensions/blob/576a2f3f/src/sage_extensions/categories/group/g_sets.py) computes the stabilizer as a preimage under that homomorphism, distinguishes a general transporter witness from a torsor transporter, and already supplies finite orbit computations. Reuse these and the existing finite pullback; no new action search or object-specific restriction factory.

For the independent finite-action-restriction-v0.cas, let q:C₄→C₂ be reduction modulo two. On the restricted regular action g·x=q(g)+x; on the restricted trivial action g·x=x. The former is transitive with no fixed point, the latter has two singleton orbits and two fixed points. Translation by 1 commutes with addition mod 2 and squares to identity, so its actual arrow is preserved by restriction; the carrier identity from the trivial to the regular action fails equivariance at g=1,x=0. The stabilizer at 0 in the restricted regular action is ker(q)={0,2}, with its subgroup inclusion into C₄. The fibres over 0 and 1 are respectively {0,2} and {1,3}, with the indicated injections from Fin(2); the trivial action's fibre from 0 to 1 is empty. Pullback uniqueness follows from the selected two legs, so a witness alone cannot fulfill this interface. The nonfree restricted regular action cannot be a torsor; the empty action fails nonemptiness. This is ordinary Groups@0 and Sets@1, not the later lattice orbit domain. See the [category-local native comparison](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/074-group-actions-sets/research.md).

### Free and cofree action adjunctions retain actual selected maps

The historical [finite G-set preimage change](https://github.com/dzackgarza/research/commit/b1ff9abe5a10dcb88ca834201b93eace87105b91) tried to recover the selected action in a forgetful adjunction by recognizing the same represented parent. The later [equivalent-data correction](https://github.com/dzackgarza/research/commit/ae81fce00143f79d81a52ed4e47613fd2947c479) centralized the unit/counit and derived the Hom transposes; both commits explicitly mark their verification outstanding. Preserve the latter mathematical relationship, not reconstruction of an action from its carrier or a separate transpose implementation. The [pinned native action functors](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/src/sage_extensions/categories/functors/g_sets.py) implement free product and cofree function points, their map actions, and both adjunction components. The [native group-adjunction tests](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/groups/test_group_adjunctions.sage) test cardinalities on C₂; those cannot discriminate the cofree multiplication order. Use the existing finite product/mapping object and group actions; the [category-local comparison](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/074-group-actions-sets/research.md) remains the native selection authority.

For left actions, (a·(b·φ))(h)=φ((ha)b)=φ(h(ab)); the action using φ(gh) instead would reverse composition. Evaluation at e of an equivariant v:X→C(S) gives k:X→S, and v(x)(h)=v(hx)(e)=k(hx), so the transpose is unique. Conversely this formula is equivariant by associativity. For the free object, equivariance forces u(g,s)=g·u(e,s), and this formula extends every set map S→U(X). These bijections are natural by composition; their unit/counit formulas yield both triangles by evaluating at e or at (e,s). For the fixture take the regular S₃ action with a=(01), b=(12) and k the indicator of ab. The cofree transpose v sends e to k; evaluating a·(b·v(e)) at e gives 1, reversing a and b gives 0, since ab≠ba. The complement map exchanges these values. The free transpose of the map 0↦a, 1↦b sends (b,0) to ba and (b,1) to e. There are two free orbits, determined by the second coordinate; swapping the two labels induces their transposition. The fixed points of the trivial action are exactly its entire carrier, so the same label transposition restricts to a nonidentity arrow on them. On C(S), invariance under right translation forces φ(g)=φ(e) for every g, so its fixed set has exactly two constant functions out of 64. Complement interchanges these two points, and evaluation commutes with complement. The same fixed functor must therefore restrict the actual cofree arrow to a proper subset, not merely forget the action. These are independent expected equations, not a claim that the public runtime already executes them.

The existing action-functor path has a concrete regression on [sage-extensions dbd1b7a](https://github.com/dzackgarza/sage-extensions/blob/dbd1b7af9486211d45f6a5170c2fb7a796b20067/src/sage_extensions/categories/functors/g_sets.py): with G=Groups.S(3), A=Sets()((0,1)), `FreeGSetUnderlyingAdjunction(G).left_adjoint()(A)` and the constructor `UnderlyingCofreeGSetAdjunction(G)` both raise “the finite set Symmetric group S_3 has no selected enumeration; supply its ordered points explicitly”. The correct [finite-order admission](https://github.com/dzackgarza/sage-extensions/blob/dbd1b7af9486211d45f6a5170c2fb7a796b20067/src/sage_extensions/categories/sets/finite_ordered_sets.py) must not be weakened. The bad callers require an order that the mathematical adjunction does not. On the installed engine `finite_ordered_set(tuple(G))` succeeds as an explicit six-element implementation layout. GAP's [finite domain and enumerator](https://gap-system.github.io/gap/doc/tut/chap7.html) and [Cartesian/Tuples](https://docs.gap-system.org/doc/ref/chap21.html) APIs also supply the finite point, product and function representations. The native Sage/libgap probe produced 12 pairs and 64 functions for S₃ and a two-point set; both multiplication-order observations and their complements remained correct after reversing the layout. Use the existing finite layout with its comparison to actual group elements and existing functors, repairing those call sites rather than asking the researcher for a ranking or introducing a new computation engine. T142 requires the red native adjunction controls to pass through the corrected actual maps; the primitive probe alone is not that regression's resolution.

### Cohomology quotient maps and ordinary scalar extension

The historical [cycle framing correction](https://github.com/dzackgarza/research/commit/5c63c0b817) shows that the chosen preimage of a cohomology class may already lie in a presented cycle module, not in its free-cover coordinates. The [cochain law correction](https://github.com/dzackgarza/research/commit/b4cd200a7c) separated the represented commuting-square predicate from map construction. Use the retained module inclusions and actual quotient maps, as specified in the [native complex research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/081-complexes-modules/research.md). The later [projective-resolution correction](https://github.com/dzackgarza/research/commit/3295605f2e) distinguishes relative exact resolutions from projective ones; it is not enough to label an ordinary presentation a derived model.

In complexes-v0.cas, let C=(ℤ —2→ ℤ) and D=(ℤ —4→ ℤ), in cochain degrees 0,1. The maps f=(1,2) and g=(2,1) have commuting squares 4·1=2·2 and 2·2=1·4. Their degree-one cohomology actions send [1] to [2] in ℤ/4 and [1] in ℤ/4 to [1] in ℤ/2, respectively. The composite g f is zero on ℤ/2 but f g is multiplication by two, nonzero on ℤ/4. On C, g f is homotopic to zero by the identity h:C¹→C⁰, since the two components of d h+h d are both multiplication by two. Extending C along ℤ→ℤ/2 takes its actual differential to zero, so both cohomology terms are ℤ/2, even though H⁰(C)=0. This distinguishes extension of a complex from extension of its cohomology, without requiring general derived-category decisions. The extended D has zero differential as well, and the two components of the extended f are respectively identity and zero modulo two. Its induced maps on degree-zero and degree-one cohomology therefore differ even though all four modules have the same cardinality. For the presented complex ℤ/4→ℤ/2, doubling on ℤ/4 and zero on ℤ/2 commute with reduction; doubling sends its nonzero kernel cycle 2 to 0, unlike the identity. This exercises descent through a nonfree cycle presentation. The invalid controls use consecutive identity differentials (composite identity), identity components between C and D (4≠2), and 1 in C⁰ (d(1)=2). The fixture is independent mathematical acceptance, not evidence of a working runtime.

### Selected gradings and nonsplit filtrations

The [October grading-owner correction](https://github.com/dzackgarza/research/commit/b54400b8a80e1bc8450a3f29904c2733b79025e9) distinguished a degree-preserving map from an underlying module arrow; the [validator correction](https://github.com/dzackgarza/research/commit/54428d72fbb4aec03d254f77bbf1758f7f0aed45) removed a Python class test that could skip degree preservation. Recover the actual selected component maps, not the former dynamic Mor hierarchy. The pinned native direct-sum source supplies an unframed realization for arbitrary module pieces; see [graded research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/078-graded-modules/research.md). In particular the ordinary associated graded of an integral filtration can have torsion, so the free-piece-only version would exclude its own required output.

For the continuation of graded-filtered-v0.cas, take the two exhaustive filtrations of ℤ with degree-zero terms 2ℤ and 4ℤ and degree-one term ℤ. Doubling sends 2ℤ into 4ℤ; the reverse carrier identity sends 4ℤ into 2ℤ. Their degree-one quotients are ℤ/2 and ℤ/4, and the induced maps send [1] to [2] and [1] respectively. Both composites multiply by two; in ℤ/2 this is zero, while in ℤ/4 the class of two is nonzero. The identity in the forward direction fails on 2∈2ℤ since 2∉4ℤ. Descent follows because the respective maps send denominators into denominators, and uniqueness follows from surjectivity of each quotient projection. No compatible free splitting exists for the first flag: every homomorphism ℤ/2→ℤ is zero. The selected quotient maps therefore cannot be replaced by coordinate projections on an ambient basis.

For the two copies of ℚ in degrees zero and one, p_i i_j is identity when i=j and zero otherwise by the direct-sum construction. The actual linear arrow i₁ (2·id) p₁ acts by two in degree one and zero in degree zero. In contrast i₁ p₀ sends the nonzero generator of degree zero to degree one; it cannot have a degree-preserving lift. This distinguishes the historical skipped admission law from ordinary linearity.

The tensor algebra on ℚ² has a word of each nonnegative length (e.g. xⁿ), so its grading is not bounded even though each element is a finite sum of words. Use the native degree-family and finite-support point interface. These corrections reuse the [actual formal graded-object category](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Modules/Graded.lean), native module maps and [filtered research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/079-filtered-modules/research.md), with no additional runtime or workflow machinery.

### Actual discriminant maps and quadratic gluing

The historical [formed cokernel implementation and probes](https://github.com/dzackgarza/lean-cas-dsl/commit/f6a60b03544fe92c695ebc761be99a99557141ca)
proved carrier generation, value relations and actual coprojection for a
positive A₂ presentation. The current formal owner's
`LeanCategories/Lattices/Integral.lean` declares rootAGram **negative**
definite, so the same order is not the same selected pairing.
The preamble [owned form/cokernel layers](https://github.com/dzackgarza/research/commit/c38e007f2f5240df5e78ffdf671b6841710ea073)
and [gluing correction](https://github.com/dzackgarza/research/commit/d2aa1a9c47fc7a2f59b962c6fe8680650d8ea0a6)
place glue inputs in the discriminant quotient, not in unnamed coordinates.
Recover the actual maps through the current typed interface, not the
historical handle realization or root-specific backend. The independent
formed-cokernel-v1.cas control uses the negative formal sign and a mixed
value relation; the exact oracle and notation are in contracts/dsl.md.
The IntegralLattice@2 specification fixes the distinct even-glue admission
and quotient comparison; the historical computation is not evidence that
the present implementation executes it.

The August [divided-ideal correction](https://github.com/dzackgarza/research/commit/d085c42515702ac2676bcb35a0f8534aac7edb47) replaced the earlier divided-power presentation with the actual divided relation ideal. The November [native generator-map repair](https://github.com/dzackgarza/sage-extensions/commit/324feeb5472583a513871b098297b73c0129d4ec) distinguished linear maps out of a divided square from quadratic-lift data; its integral generated-subalgebra regression also demonstrates why γ₂(x) must not be reconstructed as x²/2. The cyclic degree-two continuation of [module-powers-v1.cas](../../tests/category-versions/module-powers-v1.cas) now separates the universal homogeneous point, the linear induced map and homogeneous multiplication. The [category-local research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/075-associative-unital-algebras/research.md) gives the independent derivation and native interface; no new kernel arithmetic or division by factorial is needed.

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
file then named Lean 4.33.0; it now names `v4.37.0-rc1`, and the inspected
receiving formal and contract revisions use `4.37.0-rc2` ([plan](plan.md)). T160
reconciles the actual shared dependency tuple; do not create a separate
toolchain for hosting.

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

The [category specifications and engine research](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs)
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
is not the category interface. For an admitted finitely generated PID-module M, the structure theorem
gives the existence of an invariant-factor decomposition
M ≅ R^r ⊕ ⊕_i R/(d_i), with r the cardinal of a finite basis of
the free summand, not the cardinality of that summand's carrier. Use a
divisibility-ordered sequence of nonzero nonunit invariant factors,
normalizing only in the specified section; zero diagonal factors
contribute free summands and unit factors contribute zero modules.
A selected decomposition includes the actual isomorphism and inverse.
Its invariant-factor ideals/associate classes are mathematical
invariants; the normalizing section and decomposition isomorphism
are selected data, not canonical maps. A chosen free presentation
R^m --A--> R^n --> M and its selected matrix diagonalization PAQ=D
are distinct: Q is invertible so im(AQ)=im(A), and P maps im(A)
onto im(D). Thus P descends to the cokernel isomorphism with inverse
induced by P⁻¹; preserve the original projection, comparison and
zero/unit factors as required by the selected presentation.
The intrinsic interface does not demand the presentation as input;
native Smith algorithms may supply the choice internally. The [formal owner's presentation fibre](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md#definition-34-presentation-space-of-a-functor-value-def-presentation-space-functor)
and [lift/section definition](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md#definition-53-lift-and-section-def-lift-section)
distinguish existence from a choice. The [core module version specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/030-core-modules-r/spec.md)
requires the actual invariant-factor comparison and separately the selected presentation's Smith maps. Every implementation of the admitted intrinsic interface must supply the required decomposition choice; its consumer takes the selected dependent result, not an engine-specific matrix class. For choices φ_M, φ_N, the coordinate map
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
restricted instances, not counterexamples to functorial transport.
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
racing external builds with live Beam documents. Exercise repeated real
edits through current diagnostics and the original consumer, not a cold
install or an isolated compiler microbenchmark.
See [quickstart](quickstart.md#development-feedback) for the work
sequence and the existing issue for progressive verification recipes
and negative controls. This is
foundational development infrastructure co-developed with the first
real slice, not another production interpreter or a gate requiring
all mathematics to exist before meaningful feedback.

The old [formal source selection contract](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/contracts/mathematical-input.md)
continues to govern complete reading, whole-family agreement, admitted
designation, choices and dependent selected data. No old implementation or
generated metadata parser is inherited.

The November [selected pointed-construction control](https://github.com/dzackgarza/lean-cas-dsl/commit/0bc20ef58dd0805821f1bbf849d3cfb439253cf8)
checked the actual supplied identity functor and pointed object in Stab(U, point)
and rejected the missing parameter. It explicitly supplied no computation
answers. The current formal owner already defines pointed sets as
[Elements(id_Sets)](https://github.com/dzackgarza/lean-categories/blob/b759180beb3eb925d0337ac1d947e040d10427fb/LeanCategories/Catalogue/Semantics/Algebra/Automorphisms.lean#L326-L331),
with its projection and stabilizer functors. The selected terminal coslice
is its ordinary realization. Recover the selected-point requirement at
the earlier pointed-set frontier, independently of the group stabilizer:
on Fin(3), marks 0 and 1 are distinct; their swap is a pointed map but
the carrier identity is not. For h=(0,0,1) with mark 0, the pointed
kernel is {0,1} and the cokernel identifies exactly 0 and 1, leaving
2 distinct. The inclusion of {0,1} factors through the kernel, and
the map (0,0,1) to Fin(2) factors through the cokernel. Existence and
uniqueness follow respectively from inclusion of the fibre and descent
along the quotient equivalence relation. The product has 3·2=6 points
and the wedge 3+2−1=4; their defining maps and universal factors follow
from the ordinary product and terminal-point pushout. These are the
independent continuations in finite-structured-maps-v0.cas. Reuse the
already compared native finite diagram constructions, not a new algorithm.

The [September lifted-limit repair](https://github.com/dzackgarza/sage-categories/commit/b10b7b9f0dda35fc4e0ac06c40e5e3f4a38b122c)
retained both the apex and morphism lifts; its pointed-product regression
used the nonzero marks 1 and 2 and compared both actual projections on
the mediator. The [November construction control](https://github.com/dzackgarza/lean-cas-dsl/commit/0bc20ef58dd0805821f1bbf849d3cfb439253cf8)
retained the exact category, identity functor and pointed object rather
than reconstructing a parameter. Neither commit proves current DSL
delivery. The same retained-data requirement applies to all finite
pointed diagrams, not just product or stabilizer consumers.

For the additional fixture use (Fin(3),2) and (Fin(4),3) with f=(0,1,3),
g=(1,2,3). Their coequalizer classes are {0,1,2} and {3}, marked at
the latter; the pointed map (0,0,0,1) descends, and the representative
map (2,3) composed with the quotient gives its inverse. The identity
of the target is pointed but does not coequalize since f(0)≠g(0).
The pullback has exactly the pairs (1,0),(2,2) with the second marked.
The pushout of the same span has two tagged copies of Fin(4), identifying
left 0 with right 1, left 1 with right 2, left 3 with right 3, with left 2
and right 0 alone: five classes, marked at the third paired class.
Both copies of (0,0,0,1) agree on the span, yielding the stated mediator.
The empty product and coproduct of pointed sets are pointed singletons;
their comparison is the unique pointed isomorphism and any map factoring
through it is constant at the target mark. These oracles are independent
of native label choices. General finite limits are created by the
projection; finite colimits use the base-augmented diagram as in the
terminal coslice. For nonempty connected shapes the marks already agree
in the carrier colimit. This follows from the universal properties
(see [Mathlib limits in elements](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Limits/Elements.html)
and the [under category construction](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Limits/Over.html)).
The actual native APIs and realization are in the pointed leaf research.

The September [pointed-set specimen](https://github.com/dzackgarza/sage-categories/blob/92d90c23e47bca3d2b33d5f3b4e4079b28f16338/specs/pointed-sets-minimal-template.py) used the actual terminal coslice and its projection rather than defining another pointed-set map layer. The November control above also required the actual identity functor in the generic stabilizer construction. Neither established native stabilizer execution. The current formal [stabilizer ambient cell](https://github.com/dzackgarza/lean-categories/blob/b759180beb3eb925d0337ac1d947e040d10427fb/LeanCategories/Catalogue/Semantics/Algebra/Automorphisms.lean#L406-L426) compares the codomain of the selected inclusion to Aut of the forgotten pointed set. This exposes the backward version dependency: finite Aut belongs with Core(Sets)@1 and Groups@0, not only at the named/countable @2 frontier. End and its units comparison retain their later obligations.

For the independent four-symbol control, e=(a b c) carries mark a to b. Each stabilizer has order 6, since its three remaining points can be permuted freely. Conjugating (b c) by e gives (c a), which fixes b; reverse conjugation gives (a b), which moves b. The second generator (b d) of the stabilizer at a does not fix b or d; it distinguishes the two intended marks from a silently chosen common fixed point. The ambient comparison components are formally identities; the adjacent transpositions (a b), (b c), (c d) generate the whole symmetric group since every transposition is a conjugate of an adjacent transposition by a product of adjacent transpositions, and permutations decompose into transpositions. Checking their decoded images therefore determines each group-homomorphism component. A separate bijection from the four symbols to a disjoint labeled carrier tests Aut transport through both label comparisons and its inverse. The distinct symbolic labels exercise the actual native carrier comparison rather than a Fin(n)-only decoder. The empty set has exactly one bijection to itself, the empty graph; GAP SymmetricGroup(0) has order one. The subgroup square follows from restriction of ambient conjugation and its inverse from conjugation by e⁻¹. The ambient comparison is natural by the formal cell, not by native object identity. [GAP group homomorphisms](https://docs.gap-system.org/doc/ref/chap40.html) and Stabilizer provide actual maps. A native GAP probe on labels 1..4 returned both orders 6, the conjugate (1,3) and bijective restricted homomorphism, using e^-1*g*e in GAP's right-action convention. This is native capability evidence, not public DSL execution. The category-local pointed-core research owns the realization decision.

## Mathematical scaffolding

### Decision

Version 1 of the [roadmap](roadmap.md) is a vertical slice: the kernel, the
contract, the sealed tests and the separated roles are built and proved on the
few categories that one demanding statement needs, the enumeration of ℤⁿ by the
product traversal of sets. Versions 2 to 5 then grow the mathematics in order of
generality, one category or one scope of a category at a time, directed by the
complete source requirements and the recovery of the spike. A category
implementation is a versioned supported domain of its interface, stated by
claims on named regions; it does not claim every computation that is possible in
the category. Later work deepens an interface when another mathematical workload
needs it. The spike remains a minimum mathematical recovery target, not an
architecture or a list of special cases to implement.

Four strategies were compared:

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

- A vertical slice through a few categories, chosen by one statement that needs
  every mechanism (enumeration of ℤⁿ, where sets own the algorithm and modules
  only the comparison), tests transport, partial claims, isolation and the
  protection of tests before other work depends on them. It leaves every
  category thin and yields little usable mathematics by itself.

The fourth is the strategy of version 1, because the largest risk lies in the
kernel, in transport and in the way an obligation reaches a leaf author, and only
the slice tests these first. The third is the strategy of versions 2 to 5, when the
kernel is fixed and the remaining risk is the volume of mathematics. This is an
engineering choice, not a theorem that category theory
mandates one development order. The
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
or lattice algorithm. P13 requires the actual pointwise root-multiplicity
construction over its stated coefficient ring and, on admitted finite-support
domains, the multiplicity-bearing multiset with its size/support/membership
maps, rather than a new factorization result ontology or an arbitrary
coefficient-ring root enumeration. RX-LIFT requires the actual typed carrier/value morphisms,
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

### Radical, root-family and branch provenance

The current radical and root semantics restores a decision whose earlier
record was a *selected complex branch*, not an unqualified scalar radical.
The retrieved chronology is:

- July 31 issue #31 item 10 raised noncanonical field embeddings and
  disclosure at use; its [disposition](https://github.com/dzackgarza/lean-cas-dsl/issues/31#issuecomment-5140993489)
  records disclosure for the radical branch and the selected
  algebraic-closure embedding.
- The archived notebook at `9c7d438`, cell 123 (id 34be6b3c), contains an
  output disclosing the convention for a single selected root, including
  the positive imaginary branch on the negative real axis.
- The [August 6 correction `ca9798c`](https://github.com/dzackgarza/lean-cas-dsl/commit/ca9798cb285e2e696e3401aad27831b8353d6264)
  moved disclosures from an independent advisory into notation attached to
  the particular dependent result. The resulting
  [DESIGN lines 1983–2014](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L1983-L2014)
  distinguish the selected branch from the fixed embedding of an algebraic
  closure of the rationals into the complex field; the planned
  representation of choices in the family/classifier machinery was
  deferred to the foundations rewrite, not abandoned.
- The later [spike inventory N18/N18.3](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md#L297-L299)
  carried the selected-root example into the reconstructed tests. At
  `1fcf7dd`, `tests/spike/exact-algebraic.cas` lines 9–10 fixed the value of
  `sqrt(-4)` to `2i` in the complex field, and `contracts/dsl.md` retained
  the branch and disclosure requirement. Those passages do not authorize
  erasing the distinction between a root relation, its multiplicity-bearing
  multiset and an explicitly selected branch, nor representing the
  selected embedding as a disposable annotation.

The owner correction in [#28](https://github.com/dzackgarza/cas-dsl/issues/28#issuecomment-7709540510)
makes the current accepted reading explicit. For the real square-root
reading the input must be a nonnegative real and the result is its unique
nonnegative root; a negative real input is inadmissible rather than
totalized to zero. In the complex root-family reading, `sqrt(-3)` denotes
the two simple roots `i√3` and `-i√3` of `X²+3` (the complex root multiset),
not one privileged scalar. `principal_complex_sqrt(t)` is a separately
selected branch operation with its own branch/range data and retains the
historical negative-real-axis selection without becoming the default
unqualified radical. A totalized real function returning zero at negative
inputs is yet another function and is not a solution of the square
equation. The earliest retrieved implementation documents record the
selected complex branch, not an unqualified multiset or an inadmissible
negative radical; no original conversation or later historical decision
establishing the latter interpretation was located. The current owner
requirement therefore governs the accepted semantics, while the earlier
selected-branch record remains provenance for the separate explicit branch
operation, not timeless authority for an unqualified scalar default.

The loss occurred when later rewrites replaced the dependent
selected-branch/disclosure distinction with a library-totalized or
principal-branch default on an unqualified radical. The corrected DSL
contract and protected fixtures preserve the three distinct constructions
and reject both the totalized real reading and silent scalar selection;
the formal and receiving owners must propagate the same typed definitions
and acceptance (see the remaining cross-owner gaps recorded in the run
evidence).

### Historical decisions compared with the present specification

The comparison that recovered the radical decision was extended to every
decision in four historical sources, as the
[recovery requirement of #28](https://github.com/dzackgarza/cas-dsl/issues/28#issuecomment-7709955782)
asks. The present text was read at cas-dsl `90fd12c`, lean-categories
`7c03f29a` and lean-cas-dsl-leaves `3000c9d`. The later revisions that
this repository pins, lean-categories `a0b01d9f` and lean-cas-dsl-leaves
`c754eab`, change no passage that this subsection cites; lean-categories
`a0b01d9f` adds the addendum that the last part of this subsection cites.
A decision that
occurs in several sources is counted in each source.

| Source | Decisions | Preserved | In the thirteen earlier topics | Lost | Error in the source | Superseded | Implementation detail |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| lean-cas-dsl issues [#31](https://github.com/dzackgarza/lean-cas-dsl/issues/31) and [#35](https://github.com/dzackgarza/lean-cas-dsl/issues/35), their comments, and the correction commits 47bce16, dc80f25, 3ad077f, 25c9e26, 97b285a, ca9798c | 82 | 28 | 17 | 7 | 1 | 2 | 27 |
| lean-categories [#56](https://github.com/dzackgarza/lean-categories/issues/56), body and eight comments | 109 | 49 | 29 | 13 | 1 | 5 | 12 |
| [spike inventory](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md) at `db211fb` | 245 | 193 | 28 | 1 | 0 | 1 | 22 |
| [DESIGN.md](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md) and [SPEC.md](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/SPEC.md) at `32e6872` | 139 | 55 | 22 | 4 | 6 | 0 | 52 |

The table gives the first classification. Two entries changed after the
search for a later decision: the bare equality of a module with a set,
first read as superseded in the inventory comparison, is a lost decision,
and the reservation of e and i, first read as preserved, contradicts later
required acceptance. Both are treated below. The primary locators of every
decision named here are in
[Part XVI of the history evidence](../../docs/history-evidence.md#part-xvi--historical-decisions-compared-with-the-present-specification).

#### Decisions restored in this repository

**Inclusion between sets.** The source rules that, for sets X and Y, the
sentence X ⊆ Y is a proposition with a truth value: it is true exactly when
a canonical monomorphism m: X → Y identifies X with the subset m(X) of Y,
and false otherwise. A sentence is refused only when a side is not a set,
as for ℝ/O(ε), and an inclusion with an empty left side is true and is
displayed with a note
([DESIGN lines 758–772](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L758-L772), [issue #31 item 9](https://github.com/dzackgarza/lean-cas-dsl/issues/31)).
The source tests give ℤ ⊆ ℤ/5 the value false, because the selected map
ℤ → ℤ/5 is a quotient ([inventory N07](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md#L69),
[test lines 1264–1274](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/tests/test_e2e.py#L1264-L1274)). The present text had no rule for
the relation outside one power object, had no test of ℤ ⊆ ℤ/5, and its
recovery notes forbade a negative answer from the absence of a preferred
map. The two are reconciled as follows. The canonical monomorphisms are a
mathematical datum that the formal owner selects at each pinned version.
They are not the set of implemented routes. The value false states that
this family has no arrow X → Y, and a missing implementation or an
interrupted resolution is a different outcome. For ℤ and ℤ/5 a stronger
statement holds: no injective map ℤ → ℤ/5 exists, because the six integers
0,…,5 have at most five images. A truth value is stable under
category-version growth when the formal owner fixes the arrows between two
objects at the version that introduces the later object; that condition is
part of the formal input below. Restored in the
[DSL contract](contracts/dsl.md#recovered-spike-notation-and-declared-interfaces),
in `spike.N07.residue_quotient` and in the
[recovery notes](../../tests/spike/README.md).

**Category-bound equality.** The source rules that bare = inserts no
functor, so that equality between objects of different categories is false.
For the ℤ-module F on ℤ/4 the sentence F = {0,1,2,3} is false and
F ≠ {0,1,2,3} is true, because the set does not determine a module
structure, and F.set_eq({0,1,2,3}) is the question in Sets and is true
([DESIGN lines 1750–1756](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L1750-L1756), design review of 2026-07-30;
[inventory R03](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md#L276) and [feature G21](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md#L435);
[test lines 600–609](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/tests/test_e2e.py#L600-L609)). The issue #31 body lists this value
among the intended behaviours. The present text instead rejected the
sentence through a protected negative control, and attributed the earlier
value to a private sum type of the first implementation. The source records
a ruling with a mathematical reason, not an implementation detail: a
four-element set carries the non-isomorphic group structures of ℤ/4 and
(ℤ/2)², so no functor from Sets recovers the module. No later decision that
changes the value was found in the record described under Limits. Restored
in the DSL contract and in `spike.R03.category_bound`; the negative control
is removed.

**Equality in one category.** The contract gave bare = a value between
objects of different categories only. Between two objects of one category
the value has three cases. Between two sets X and Y it is X ⊆ Y together
with Y ⊆ X for the selected inclusions, and two such arrows are inverse to
each other (Lemma 12.4 of the addendum that the [concordance](#formal-catalogue-decisions-stated-at-the-formal-owner)
cites). Between two subobjects of one object Z of another category it is
their equality in the subobject order of Z, and Z is its own greatest
subobject; for modules this is the equality of two submodules
(Proposition 1.1 of the addendum). Between two other objects of one
category it is false. A family of selected monomorphisms on the objects
of a category other than Sets is not the reading, because an object does
not determine a monomorphism into another object: ℤ/2 embeds in (ℤ/2)² as
the first factor and as the second factor, so the factorizations between
subobjects give two arrows ℤ/2 → (ℤ/2)², and the family does not have at
most one arrow between two objects. Two other readings do not apply.
Isomorphism is not the reading: ℤ/6 and ℤ/2 × ℤ/3 are isomorphic ℤ-modules, an isomorphism is a
choice of a map, and bare = inserts no map. Identity of the two written
expressions is not the reading: for a linear map phi with source V and a
submodule W of V, the sentence W = phi.ker() compares two submodules of V
that different expressions denote. Stated in the DSL contract, with the
controls `spike.E03.no_reverse_inclusion` (ℕ = ℤ is false) and
`spike.R03.distinct_cyclic` (ℤ/2 = ℤ/4 is false in CyclicModules(ℤ)).

**Subobject ascription.** The source line
`let W := span_QQ{u₁, u₂} \leq ℚ³ in Mod(QQ)` declares W as a subobject of
ℚ³, with the note that \leq means subobject in a category
([SPEC lines 263–271](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/SPEC.md#L263-L271)). The relation ≤ is the subobject
ascription between a subspace and its ambient, the ambient is checked, and
the operands select between this reading and the order relation
([DESIGN lines 1054–1058](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L1054-L1058)). Mod(QQ) is the category
spelling and QQ-Mod its alias
([disposition of 2026-07-31](https://github.com/dzackgarza/lean-cas-dsl/issues/31#issuecomment-5140993489),
[test lines 1849–1871](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/tests/test_e2e.py#L1849-L1871), [inventory W01](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md#L231)).
The present text had neither the spelling nor the reading; the permanent
acceptance file declares the plane by `span({u₁, u₂})`. Restored in the DSL
contract and in `spike.W01.subobject_ascription` and
`spike.W01.module_alias`.

**A scalar before a set.** The source rules that kS is the image of S under
the scaling map: a progression scales to a progression, a finite set scales
elementwise, 2ℕ is {0,2,4,…}, and ℕ = 2ℕ is false
([DESIGN lines 774–782](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L774-L782), ruling of 2026-07-31 on issue #31
item 6; [test lines 2149–2156](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/tests/test_e2e.py#L2149-L2156);
[inventory E03](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md#L261)). The present text kept instances only and
listed 2ℕ as notation without a reading. For k ≠ 0 the image of
{a+nd | n ∈ ℕ} under x ↦ kx is {ka+n(kd) | n ∈ ℕ}. Restored in the DSL
contract and in `spike.E03.not_multiples` and `spike.E03.scaled_finite`.

**Ellipses.** The source admits exactly the progression literals {a,...},
{a,b,...}, {a,...,z} and {a,b,...,z}
([DESIGN lines 1758–1759](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L1758-L1759)). One leading term gives the
step 1, and leading terms that begin no arithmetic progression, such as
0, 2, 5, are rejected
([checked statements, lines 97–109](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/CasDslTests/Eval.lean#L97-L109)).
The present grammar admitted the one-term form, and the contract defined
only the step b−a of two leading terms. Restored in the DSL contract, in
`spike.F15.unit_step` and `spike.E01.unit_step`, and in the negative
control [nonprogression-ellipsis.cas](../../tests/spike/negative/nonprogression-ellipsis.cas).

**Cardinal of a power-series ring.** The source states that a formal power
series is an arbitrary sequence of coefficients, so ℤ[[t]] is uncountable
([DESIGN lines 731–734](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L731-L734)). The present text had no cardinal
statement for a series ring. The cardinal is |ℤ^ℕ| = ℵ₀^ℵ₀ = 2^ℵ₀, since
2^ℵ₀ ≤ ℵ₀^ℵ₀ ≤ (2^ℵ₀)^ℵ₀ = 2^(ℵ₀·ℵ₀) = 2^ℵ₀. Restored in
`ceiling.X06.series_cardinal`.

**Polynomial map of affine space.** The reference examples of issue #31
contain the map AA^3(QQ) → AA^3(QQ),
(x,y,z) ↦ (3x², y³−z², x²+3y²+z²), as the second-tier example of a
polynomial map of affine space, held with the AA^n(K) spelling for the
scheme work ([cost determination](https://github.com/dzackgarza/lean-cas-dsl/issues/31#issuecomment-5139139804),
[disposition](https://github.com/dzackgarza/lean-cas-dsl/issues/31#issuecomment-5140993489)). The present text had the
AA^n(K) notation and a one-variable spectrum map only. The reading is the
morphism over Spec ℚ whose ℚ-algebra map sends the j-th coordinate of the
target to the j-th component, and its action on a ℚ-point is evaluation of
the components: (1,1,1) ↦ (3,0,5) and (1,2,0) ↦ (3,8,13). Restored in the
DSL contract and in `ceiling.X15.affine_map`.

#### Reserved symbols and the unchanged extension questions

The source reserved e and i as Euler's number and the imaginary unit, with
no binding allowed to shadow them
([disposition of 2026-07-31, item 3](https://github.com/dzackgarza/lean-cas-dsl/issues/31#issuecomment-5140993489),
[test lines 708–723](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/tests/test_e2e.py#L708-L723), [inventory G05](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md#L419)). On the
same day this replaced the rule of commit 3ad077f that a binding wins and
that e^t is refused after a binding of e. The
[restoration commit de268f7](https://github.com/dzackgarza/cas-dsl/commit/de268f7783c17e392bdd41b6b336900db537e144)
carried the reservation into the DSL contract with two negative controls.
The specification also requires every extension assertion unchanged
(User Story 4, SC-002 and SC-003 of [spec.md](spec.md)), and these files
bind the two letters:

| Directory | Files that bind e | Files that bind i |
| --- | ---: | ---: |
| tests/acceptance/extensions | 3 | 0 |
| tests/category-versions | 15 | 11 |
| tests/spike/negative | 4 | 4 |

The three extension files are rx03-cyclic-automorphisms.cas,
rx03-complete-automorphism-arrows.cas and rx07-f9-transport.cas, where e is
a selected isomorphism. They entered the archived repository on 2026-10-24
(ed1a9ace, c34c27c1). At c34c27c1 the language specification itself
prescribes the form `let e := presentation(...)`
([SPEC line 151](https://github.com/dzackgarza/lean-cas-dsl/blob/c34c27c1c8d3799bb0f0e72453c599b1d0d49ea4/SPEC.md#L151)),
and no Lean source or test of that repository contains the reservation.
A reader cannot reject
`let e := 5 in ℤ` and admit `let e := presentation(F9translation())`. The
later required acceptance governs: e and i are registered constants with
the stated denotations, and an admitted local binding shadows them, as it
shadows d and π. The two negative controls are removed. The purpose of the
reservation was that the first-spike document reads e^t after its
set-comprehension section; the source met it by renaming the map of that
section to m2.

#### Errors in the historical text

The present text is correct or silent on each of these. The record keeps
the correct statement so that a later recovery does not restore the error.

| Source statement | Correct statement |
| --- | --- |
| Equality of functions is equality of their polynomial bodies, on every source domain ([DESIGN lines 399–401](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L399-L401), [451–455](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L451-L455)). | Equality of maps is extensional. On ℤ/5 the maps t ↦ t⁵ and t ↦ t are equal, since a⁵ = a for each of the five residues, and the polynomials t⁵ and t in (ℤ/5)[t] differ. Control: `spike.H07.extensional`. |
| The kernel of d/dx is the constants exactly where the integers are invertible in the coefficient ring ([DESIGN lines 516–519](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L516-L519)). | For a commutative ring R, the kernel of d/dx on R[x] is R exactly when multiplication by each positive integer is injective on R: the derivative of Σ aₖxᵏ is Σ k·aₖxᵏ⁻¹, and n·a = 0 with a ≠ 0 gives the nonconstant a·xⁿ in the kernel. ℤ satisfies the condition and has no invertible integer beyond ±1. |
| A value of sin at 0, or of 1/t at 2, is an approximation, so a symbolic body has no value at a point ([DESIGN lines 605–613](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L605-L613)). | sin(0) = 0 and 1/2 are exact values. Present: `ceiling.X08.sine`, `ceiling.X08.reciprocal`. |
| ℝ[[t]]/(t⁶) and ℤ[[t]]/O(t⁵) are one truncation request with no domain, membership, cardinality or inclusion ([DESIGN lines 707–711](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L707-L711)). | R[[t]]/(tⁿ) is the quotient ring by the ideal (tⁿ), free of rank n over R on the classes of 1, t, …, tⁿ⁻¹. Present: the quotient reading of the DSL contract. |
| Between ℤ/m and ℤ/n the reported fact is the absence of a canonical map between different rings ([DESIGN lines 1401–1402](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L1401-L1402)). | A ring homomorphism ℤ/m → ℤ/n exists exactly when n divides m, and it is then unique: the image of 1 is 1, so m·1 = 0 in ℤ/n. For m = 4 and n = 5 no homomorphism exists in either direction. |
| The chain ℕ ⊆ ℤ ⊆ ℚ ⊆ ℝ ⊆ ℂ consists of maps that are unique ([DESIGN lines 2012–2015](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L2012-L2015)). | The maps ℕ → ℤ, ℤ → ℚ and ℚ → ℝ are the unique homomorphisms of semirings or rings between their endpoints. A ring homomorphism ℝ → ℂ is not unique: with the axiom of choice, the nonreal embedding of ℚ(∛2) extends to ℝ, because ℝ is algebraic over a purely transcendental extension of ℚ and ℂ is algebraically closed. The standard inclusion is the unique continuous one. Present: the selected inclusions. |
| FintypeCat is the variant of FinSet with chosen data, the same split as an enumeration ([#56 body §10.1, §11](https://github.com/dzackgarza/lean-categories/issues/56)). | A Fintype structure on a type is unique when it exists (Mathlib `Subsingleton (Fintype α)`), so it is property-like. An enumeration Fin n ≃ X has n! choices. |

#### Decisions superseded by later binding text

| Source decision | Later text |
| --- | --- |
| A method found by inclusion wins unconditionally over a method reached through a functor ([DESIGN line 1162](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L1162), [lines 1309–1310](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/DESIGN.md#L1309-L1310)). | [Constitution III](../../.specify/memory/constitution.md): compute the complete first-binding candidate family and establish agreement for the whole family; priority does not replace a mathematical comparison. |
| A single object is a declaration site as its one-object full subcategory ([#56 body §0, §2](https://github.com/dzackgarza/lean-categories/issues/56)). | lean-categories [FOUNDATIONS](https://github.com/dzackgarza/lean-categories/blob/7c03f29a1f799d0b40788e0bc38a7b9792c64ea9/FOUNDATIONS.md#L3643-L3648): a selected object is a point 1 → C, and its operations are fibres over that point. The one-object full subcategory keeps all endomorphisms and is a different construction. |
| The coefficientwise coercion is a cartesian lift ([#56 body §4](https://github.com/dzackgarza/lean-categories/issues/56)). | [#56 correction, row 1](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-6474179905): the coercion along R → S is a cocartesian lift; restriction of scalars is cartesian. |
| The Grothendieck construction of the matrix functor is its straightening ([#56 body §4](https://github.com/dzackgarza/lean-categories/issues/56)). | [#56 correction, row 2](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-6474179905): the Grothendieck construction is unstraightening. |
| One generic assembly engine with cartesian structure serves every family ([#56 body §9, §13](https://github.com/dzackgarza/lean-categories/issues/56)). | [#56 correction, row 4](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-6474823452): each family declares its variance. |
| Global dimension at most one makes the first framing stage sufficient ([#56 comment, the row for global dimension](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-5219205124)). | [#56 correction, row 5](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-6474823452): the relation module is then projective, and the second stage is still needed. |

#### Formal-catalogue decisions stated at the formal owner

Thirteen decisions of lean-categories #56 had no statement in
FOUNDATIONS.md, the specifications or the catalogue of lean-categories at
`7c03f29a`, nor in the leaves specifications at `3000c9d`. The formal
owner now states them, with their proofs or sources, in the
[catalogue-decision addendum of FOUNDATIONS.md](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9683-L10042)
at `a0b01d9f`. Each statement below is the smallest correct form of the
decision, and the last column gives its place in the addendum. The formal
declarations are the work of
[lean-categories#262](https://github.com/dzackgarza/lean-categories/issues/262).

| Decision | Statement | Addendum |
| --- | --- | --- |
| Subobject lattices (#56 §10.6, T-21) | Sets and R-modules are well-powered: subobjects of X are its subsets and subobjects of M its submodules. The subsets form a Boolean algebra. For submodules A ≤ C and any B, A+(B∩C) = (A+B)∩C. The submodule lattice is not distributive: for the three lines A, B, C of 𝔽₂², (A+B)∩C = C and (A∩C)+(B∩C) = 0. | [§1](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9699-L9722) |
| Fields as Euclidean domains (#56 §3, §10.3) | A field K is a Euclidean domain with a = (a/b)·b + 0 for b ≠ 0 (Mathlib `Field.toEuclideanDomain`). This gives a functor from fields to Euclidean domains that is the identity on maps. | [§2](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9724-L9734) |
| Polynomial, series, matrix and vector families (#56 §4, §9, §13) | Each of R ↦ R[x], R[x₀,…,xₙ], R[[t]], Mat_{m×n}(R) and R^N is a functor on commutative rings by coefficientwise or entrywise transport. Its category of elements is a discrete opfibration over commutative rings, and the opcartesian lift of f: R → S at (R,p) is (R,p) → (S,f_*p). This lift is the coercion `map p to S[x]`. The registered fibrations are those of modules, bilinear forms and quadratic forms. | [§5](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9767-L9789) |
| Structure on matrices (#56 §4) | Mat_{m×n}(R) is an R-module under entrywise operations. Mat_n(R) is an R-algebra through r ↦ rI, and rI is central. | [§3](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9736-L9742) |
| Naturality of det and tr (#56 §4, §6, §10.8) | For each ring map f: R → S and M in Mat_n(R), det(f(M)) = f(det M) and tr(f(M)) = f(tr M). | [Proposition 6.1](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9793-L9803) |
| Characteristic polynomial (#56 §4; §10.1 and §10.6, T-9) | charpoly maps Mat_n(R) to M_n(R) = {p ∈ R[t] : coeff_n p = 1, coeff_k p = 0 for k > n} and commutes with each ring map. M_n is represented by ℤ[a₀,…,aₙ₋₁]. The present subtype of monic polynomials of natural degree n is empty over the zero ring for n > 0, where M_n has one point. | [§7](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9815-L9837) |
| De Rham algebra (#56 §4, §10.1, §10.7) | Ω•_{S/R} = Λ•_S Ω¹_{S/R} with the unique differential that extends the universal derivation S → Ω¹_{S/R}, satisfies d∘d = 0 and the graded Leibniz rule. It is a differential graded R-algebra with Ω¹_{S/R} in degree one. | [§8](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9839-L9862) |
| Naturality of the derivative (#56 §10.5, §10.8) | For each ring map f: R → S and p in R[x], (f_*p)′ = f_*(p′) (Mathlib `Polynomial.derivative_map`), and the derivative is R-linear. | [Proposition 6.2](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9805-L9813) |
| Star rings (#56 §6, §10.1) | Conjugation is the star operation of the star ring ℂ, a ring automorphism of order two that fixes ℝ, and ℝ with the trivial star is a star ring. re z = (z+z̄)/2, im z = (z−z̄)/(2i) and |z|² = z·z̄. | [§4](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9744-L9763) |
| Schemes over Spec ℤ (#56 §12) | Spec ℤ is terminal in schemes, because a morphism X → Spec ℤ is a ring map ℤ → O_X(X) and exactly one exists. The forgetful functor from schemes over Spec ℤ to schemes is an isomorphism of categories. | [Proposition 9.1](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9868-L9876) |
| Projective space over a base (#56 §12) | ℙⁿ_S is the pullback of ℙⁿ_ℤ along S → Spec ℤ. | [Definition 9.2 and Proposition 9.3](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9878-L9892) |
| Uncountable rings (#56 §10.4, §10.6 T-14) | ℂ[x] is uncountable, since it contains ℂ. R[[t]] is uncountable for each nonzero ring R, since ε ↦ Σ εₖtᵏ is an injection of {0,1}^ℕ. The leaves specification states the case of ℝ only. | [Corollary 10.2](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9904-L9910) |
| Polarization when 2 is injective ([#56 comment, the row for 2 injective](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-5219205124)) | If multiplication by 2 is injective on W, the polarization Q ↦ b_Q, b_Q(x,y) = Q(x+y)−Q(x)−Q(y), is injective on quadratic maps M → W. Its image is the symmetric forms with b(x,x) ∈ 2W for each x, and such a form has the one refinement Q(x) = b(x,x)/2. Proof: b_Q(x,x) = 2Q(x); conversely, for b(x,x) = 2q(x), 2q(rx) = 2r²q(x) and 2(q(x+y)−q(x)−q(y)) = 2b(x,y). FOUNDATIONS states the cases of 2 invertible and of W = ℤ. | [§11](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9914-L9940) |

The addendum also states the formal inputs of the readings restored above.

| Reading | Formal input in the addendum |
| --- | --- |
| Inclusion between sets | [§12](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9944-L9978): Definition 12.1, Convention 12.2, Remark 12.3 and Example 12.5. The two proof obligations of Convention 12.2 are open at lean-categories#262. |
| Equality in one category, for two sets | [Lemma 12.4](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9970-L9974) |
| Equality in one category, for two submodules of one module | [Proposition 1.1](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9701-L9709) |
| Ellipses | [§13](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9980-L9996): Definition 13.1, Remark 13.2 and Example 13.3 |
| A scalar before a set | [§14](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9998-L10016): Definition 14.1, Proposition 14.2 and Example 14.3 |
| Subobject ascription | [§15](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L10018-L10026): Definition 15.1 and Example 15.2 |
| Polynomial map of affine space | [§16](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L10028-L10042): Proposition 16.1 and Example 16.2 |
| Cardinal of a power-series ring | [Proposition 10.1](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9898-L9902) |

#### Recovery from the operative sources

A worker with no knowledge of the project answered seventeen questions on
the historical failures. Its sources were the working tree of this
repository and lean-categories at `382658d9`. HISTORY.md, the history
evidence, the archived repository and GitHub were excluded. The questions
were: radicals; polynomial roots; prime elements; the greatest common
divisor; matrices and Hom; rank, cardinality and dimension; differentials
and primitives; approximation; empty folds; enumeration; resolutions; an
operation with no realization; modules with equal invariants; invariant
factors and Smith form; the radicals of a bilinear form; quotient ring,
residue field and fraction field; a classifier outcome that is unknown.

Normative text determined 37 of the 38 parts, and each of these recovered
statements agrees with the decision of its historical source. The exercise
found three defects of the [literal DSL](contracts/dsl.md). They are
corrected there.

- **Indexing of the integers.** No source determined the
  [original line](https://github.com/dzackgarza/lean-cas-dsl/blob/32e68723b7ee5938624f0108ebd249f279795cb0/tests/test_e2e.py#L542)
  ℤ[3]. The two spikes indexed the integers in different orders
  ([What recovery means](#what-recovery-means)), so the atom ℤ selects no
  ranking. The line is rejected, and RankedIntegers()[3] is −2 in the
  selected order 0, −1, 1, −2, 2, …. The control is
  [unranked-integers-index.cas](../../tests/spike/negative/unranked-integers-index.cas).
- **Dimension.** The contract admitted dim on every span. Dimension is the
  name of the rank over a field only (formal row
  028-subobjects-modules-r-A03). The ℤ-module ℤ/4 has rank 0, because 4
  kills each element, and it has no dimension. The controls are the rank in
  [modules.cas](../../tests/spike/modules.cas) and
  [integer-module-dimension.cas](../../tests/spike/negative/integer-module-dimension.cas).
- **Polynomial derivative.** The contract admitted
  PolynomialDerivativeLinearMap(K) for a field K of characteristic zero
  only, and the same passage states the kernel over 𝔽_p. The derivative is
  K-linear on K[x] for each commutative ring K (formal FR-044). Its kernel
  is the constants exactly when multiplication by each positive integer is
  injective on K, because the derivative of Σ aₙxⁿ is Σ n·aₙxⁿ⁻¹.

Three declarations of lean-categories at `382658d9` differ from the
statements that its own obligations fix. Open tasks of the formal owner
publish the corrections.

| Declaration at the pin | Fixed statement | Formal task |
| --- | --- | --- |
| `mor.sets.real_sqrt` with surface name sqrt is the totalized Real.sqrt | Row 001-sets-A58: the radical is the inverse of squaring on ℝ≥0, and the totalized map has its own name | 001 T377–T379 |
| `isPrime` on the points of a unique factorization domain | FR-037: the prime-element predicate on each commutative ring | 001 T069 |
| `IsFiniteRank` and `FiniteRankModuleCat` name finite freeness | Row 059-finite-rank-modules-A01: the names IsFiniteFree and FiniteFreeModuleCat | 005 T150–T152 |

#### Checks

These instances were computed with Sage in the research container on
2026-12-16: a⁵ = a for each a in ℤ/5 and t⁵ ≠ t in (ℤ/5)[t]; the two
values of the affine map; dimension two and the two memberships of the
plane; five classes for the integers 0,…,5; the dimensions 1 and 0 of
(A+B)∩C and (A∩C)+(B∩C) for the lines of 𝔽₂²; one cyclic and one noncyclic
group of order four; reduction of the characteristic polynomial, the
determinant and the trace of a 2×2 integer matrix modulo 5; reduction of
the derivative modulo 3; 3·{1,2} = {3,6}. The cardinal identities, the
statements about homomorphisms and the general statements of the tables
are proved in the text or are standard; Sage did not compute them.

#### Limits

No implementation exists, so every classification compares source text and
expected values, not executed behaviour. An absence holds in the searched
slice only: the feature directory, tests and constitution of cas-dsl;
FOUNDATIONS.md, specs and the catalogue of lean-categories; the specs of
lean-cas-dsl-leaves. lean-cas-dsl-leaf-contracts was not searched. The
original conversations of 2026-07-29 to 2026-08-02 are not in the
transcript store, whose records begin in September 2026; the rulings of
those days are known through DESIGN.md, the issue #31 record and the
source tests. A search of the later owner messages in the stored sessions
found no decision on inclusion or on equality across categories. Three
clauses of #56 were not established and are not in the statements above:
that an even form is integral for a general value module, the topological
module structure on matrices, and the scope of the genus hypothesis.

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

### Localization: selected coefficients and noninjective factors

The original misc.sage at research 889f214f requires ZZ.localize(5),
ZZ.fraction_field() and the distinction from completion. The Oct 25–26
history [567b152352](https://github.com/dzackgarza/research/commit/567b152352),
[d534a988f9](https://github.com/dzackgarza/research/commit/d534a988f9)
and [f262151731](https://github.com/dzackgarza/research/commit/f262151731)
documents a lost scalar map, an auxiliary-cover ownership defect and
the zero-localization requirement. The sage-categories
[8e23118](https://github.com/dzackgarza/sage-categories/commit/8e23118)
construction and [4c7408f](https://github.com/dzackgarza/sage-categories/commit/4c7408f)
test preserve actual stalk map endpoints; the latter did not have a
runtime verification. The archived lean-cas-dsl history contained no
localization-named commit in the inspected refs; this does not imply
that the mathematical requirement was abandoned. At the current
CommutativeRings owner use the [native research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/022-commutative-rings/research.md)
rather than reviving old ownership wrappers.

The @0 oracle is independent: 5 is a unit in ℚ and in ℤ/2, but not
in ℤ/5; a ring map out of ℤ[1/5] must send 1/5 to the inverse of 5.
The residue factor kills 2, which is nonzero in the subring
ℤ[1/5] of ℚ, so this map is noninjective. The factor to ℚ sends 1/5 to the rational 1/5.
Inverting zero forces 1=0 by the defining relation. For the @3
oracle, in A=ℚ[x]/(x²−x), the class e of x is neither zero nor one
as evaluations x=1 and x=0 show. In A[1/e], e²=e and e is
invertible, so e=1; the map to ℚ given by x=1 factors, proving
that the localization is nonzero. In B=ℚ[x]/(x²), the class of x
is nonzero by degree and square-zero, so its localization is
zero. These calculations justify the literal independent controls
without consulting the native answer. The required induced local
map at a prime is the same factor applied to the selected
localization composite, not a new evaluator.

The actual [4c7408f regression](https://github.com/dzackgarza/sage-categories/blob/4c7408f15f62bb54e64019055902b23d8a55a903/tests/algebra/test_commutative_ring_presentations.sage)
asserted that the induced target local ring was a *different occurrence*
from the separately selected target, and checked no square or denominator.
The current interface instead factors through the two selected projections.
For R=ℚ[x,z], S=ℚ[y,w], f(x)=1+y², f(z)=w and q=(y), the map
R→S/q=ℚ[w] is evaluation x=1 followed by renaming z to w, so its kernel
is p=(x−1), not (x). In R_p the image of x is invertible; its inverse
maps to the inverse of 1+y² in S_q. The nonzero numerator x−1 maps to y²,
so (x−1)/x maps to y²/(1+y²), nonzero in the domain S_q. At the wrong
prime (x), x−1 is inverted but f(x−1)=y² belongs to q, so the requested
factor cannot exist. For the correct contraction, every b∉p maps outside
q and therefore to a unit; uniqueness is the ordinary localization
universal property. Moreover r/b is in pR_p iff r∈p iff f(r)∈q, proving
the induced map is local. See [Stacks, Local rings](https://stacks.math.columbia.edu/tag/07BH)
and the [Oscar localization API](https://docs.oscar-system.org/stable/CommutativeAlgebra/localizations/):
`complement_of_prime_ideal` and `localization` return the multiplicative
set and the selected parent/map, including quotient parents. The native
`hom(RL::MPolyLocRing,S::Ring,phi::Map)` (and its quotient-localized
analogue) constructs the extension from a supplied base map. For a
quotient localization the native map starts at the presenting polynomial
ring: precompose the quotient-ring map with its selected projection, so
that the composite kills the defining ideal. Oscar
explicitly does not check the unit condition for general multiplicative
sets. Discharge that condition before invocation; reuse the selected
localizations rather than construct fresh endpoints. Both nonzero images
of x−1 and y² are nonunits, so the positive control excludes fraction-field
substitution. The existing
[Sage bridge tests](https://github.com/dzackgarza/sage-julia-bridge/blob/36393847c8e5f0ef8ddd23a5eba952a14967cdc1/tests/test_bridge.py#L619-L711)
exercise actual parent identity, noncoordinate prime complements and unit
inverses. Use those native constructions and the existing ideal comap
and universal map at the selected endpoints, not the old endpoint-only
wrapper. The integration fixture is the independent mathematical obligation,
not evidence that this entire DSL path is already implemented.

### Fitting ideals and local rank: presentation-independent transport

The original integral Fitting tests at research [bf51620f85](https://github.com/dzackgarza/research/commit/bf51620f856ba1da71db9145874b926a16d291c6) precede geometric consumers; the reported rank/cardinality typing failures are distinct from the ideal calculation. Research [65fe44e6a4](https://github.com/dzackgarza/research/commit/65fe44e6a4ca3b3b4f59a6e6f1dbf955dbda1972), [7c2c68f1ec](https://github.com/dzackgarza/research/commit/7c2c68f1ec0ac929f980beddace5d1a5047da1de) and [d9fac9ed28](https://github.com/dzackgarza/research/commit/d9fac9ed28a725281679454a2740ec1423a2141c) preserve actual localization, rank-stratum and trivialization demands. The later sage-categories consolidation 2c0c97e and archived lean-cas-dsl a42bc59 concern the ownership and functor-action boundary; neither proves the current numerical API. Retain the actual native presentation in the [category-local research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/030-core-modules-r/research.md), not the earlier Python owner wrappers.

For ℤ⊕ℤ/6 the diagonal relation (0,6) has Fitt_0=0, Fitt_1=(6), Fitt_2=ℤ by minors. For ℤ/6 the single relation (6) gives Fitt_0=(6) and Fitt_1=ℤ. The actual module product ℤ/2×ℤ/3 has invariant factor (6) and free rank zero: the map (a,b)↦3a+4b mod 6 is inverse to reduction modulo 2 and 3. The diagonal relation module has free rank one and the same nonunit invariant-factor family. Thus the two controls distinguish the factor data from free rank, and the inverse equations test the selected decomposition maps rather than prescribe the CRT map. Presentation independence ([Stacks, Lemmas 15.8.2 and 15.8.4](https://stacks.math.columbia.edu/tag/07Z6)) justifies the same ideal values at each selected decomposition target. The public residue and product constructors do not supply a presentation to either intrinsic query; Sage may choose one privately. Over R=ℚ[x,y], the row (x,y) presents R/(x,y). Adding a generator and its unit relation gives the matrix with rows (x,y,0),(0,0,1); its two-row minors are x,y,0, its one-row minors include 1. The projection and first-coordinate inclusion descend to inverse module maps. Both Fitt_0 ideals are (x,y), both Fitt_1 ideals are R. Under the quotient q:R→B=R/(x²,y), extension of the ideal is (n) where n=q(x) is nonzero with n²=0. The extended module is B/(n); Fitt_0=(n), Fitt_1=B. Its only prime is (n), its residue fibre has dimension one, yet the module is not free there: B is local and n is a nonzero annihilator of B/(n). Over the complementary ordinary open D(x) of R the original module localizes to zero, hence is free of rank zero. These independent computations and [Stacks 07Z6](https://stacks.math.columbia.edu/tag/07Z6) justify the controls. The comparison uses image/ideal extension, since tensoring an ideal inclusion along an arbitrary scalar map is not necessarily injective. The fibre-dimension criterion and local freeness criterion are different even for finite presentations ([Stacks 07ZD](https://stacks.math.columbia.edu/tag/07ZD)).


### Infinite integer images: exact extensional decisions and retained maps

[#7](https://github.com/dzackgarza/cas-dsl/issues/7) explicitly requires the
images of 2x, −2x and 2x+1, not equality of their source maps.
Research [0c9618e16c](https://github.com/dzackgarza/research/commit/0c9618e16c8a1a1bdd9223975cf90f53caf2aed1)
corrected the earlier infinite image membership assertion: absent an inverse
or finite enumeration, existence of a preimage remains a proposition.
Sage-categories [aebc935](https://github.com/dzackgarza/sage-categories/commit/aebc9358bb080ac8333b5781a5d6fcdfd84ce8e2)
separates undecided membership from false; archived lean-cas-dsl
[2ac11c2](https://github.com/dzackgarza/lean-cas-dsl/commit/2ac11c293d3ccbb87cb7e743836559e706fdf1cc)
records the regression from retaining closures to comparing provider answers.
The old wrapper is not required. See the [native comparison](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/001-sets/research.md#comparative-selection-symbolic-sets-calculus-and-series).

The new independent control uses f(n)=2n, g(n)=−2n, h(n)=2n+1,
k(n)=4n and the constant map z(n)=7. Negation is its own inverse, hence
im(g)=im(f), but f(1)≠g(1). Zero distinguishes im(h), and 2 distinguishes
4ℤ⊂2ℤ. The direct image f[2ℤ]=4ℤ and preimage f⁻¹[4ℤ]=2ℤ follow
from cancellation in ℤ; f⁻¹[2ℤ+1]=∅ by parity. These give both positive
and negative instances of f[A]⊆B iff A⊆f⁻¹[B]. The constant map sends a
nonempty subset to {7}, empty to empty; its preimage is all ℤ iff 7
belongs to the target and empty otherwise. The proof uses no CAS answer.
The selected source maps, ambient, inclusions and actual power-object
actions are retained even if the private extent representation is normalized.

### Scalar-change map actions: the two adjoints are not interchangeable

Research [5ad9314cad](https://github.com/dzackgarza/research/commit/5ad9314cad55f44bf8feec463d23509d20db091d) introduced coextension as the actual Hom with postcomposition rather than extension of generators. The later [df72550915](https://github.com/dzackgarza/research/commit/df72550915615d56e052e2b459d58e70d615bffb) adjunction test was explicitly unverified. Sage-categories [31e7e1c](https://github.com/dzackgarza/sage-categories/commit/31e7e1c1ace4ec628f8e26f8d6e97ee7aeaf77a3) pinned restriction ownership; archived lean-cas-dsl [969953f](https://github.com/dzackgarza/lean-cas-dsl/commit/969953fda8ae7189ccc5bd45c5f9d31391bcffb9) removed expression-metadata reconstruction of the selected cartesian arrow. Preserve the actual selected map, not either historical wrapper. The ordinary adjunctions are also formalized in [Mathlib change_of_rings](https://leanprover-community.github.io/mathlib_docs/algebra/category/Module/change_of_rings.html).

For q:ℤ→𝔽₂, write A=ℤ/4 and P=𝔽₂, h:P→A with h(1)=2 and g:A→P with g(1)=1. The left adjoint identifies with M/2M; its action on h kills 2 and its action on g sends the surviving generator to 1. The right adjoint identifies by evaluation at 1 with M[2]; its action on h sends 1 to 2, while g sends 2 to 0. Both identifications follow from the tensor universal property and the relation 2·1=0 in P. Under these identifications, evaluation is the actual inclusion of M[2]; hence the two counit naturality equations hold by restriction of the source maps. The composite h∘g is doubling on A; both adjoints kill it, as do the corresponding composites. Identity postcomposition is identity. These independent expectations distinguish the adjoints despite all four objects having cardinality two. See the [native map comparison](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/026-modules-total/research.md).


### Internal Hom: independent variance and algebraic versus rigid duality

Research [c1467035d8](https://github.com/dzackgarza/research/commit/c1467035d85c9880f0b69ce3f3e216b279b36284) separated unframed tensor classification from basis-dependent computation; that general quotient implementation was explicitly unverified. Sage-categories [a945ac2](https://github.com/dzackgarza/sage-categories/commit/a945ac24e7cc9e81802f3695a2a416307738621c) required actual induced tensor arrows and composition through the selected quotient. Archived lean-cas-dsl 4c6be22 removed apex recognition from selected limit-leg reading, preserving the actual cone; it did not establish all dependent endpoint comparisons. Apply the same lesson to internal Hom: keep the selected source and target Hom modules and the actual pre/postcomposition maps, rather than restoring wrappers or reconstructing them from ranks.

Let A=ℤ/4 and P=ℤ/2; h:P→A sends 1 to 2 and g:A→P sends 1 to 1. Every map A→A is multiplication by a residue class. Precomposing id_A with h yields h, nonzero; postcomposing it with g yields g, nonzero. Their composite g∘h is zero because 2 maps to 0 in P. For every endomorphism φ of A, g∘φ∘h=0 by the same computation. Thus the simultaneous Hom action is the zero map although each intermediate action is nonzero. The two orders agree by associativity, not by identifying the intermediate Hom modules. Hom(A,ℤ)=0 since 4a=0 in ℤ implies a=0, while A is nonzero. The canonical map A→A** is consequently zero, not an isomorphism. No coevaluation for this dual can satisfy the triangle identity on A: the tensor with its zero dual is zero, so the triangle would be zero rather than id_A. This is a direct independent oracle, with the native implementation comparison at [Modules(R) research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/025-modules-r/research.md).


### Noncentral tensor: retained middle and outer actions

The original research release [866b47006e](https://github.com/dzackgarza/research/commit/866b47006e5f8f9b874feebc9bc15c3b893fe081) explicitly distinguished the native relative tensor dependency from full delivery. Sage-categories [58039a6](https://github.com/dzackgarza/sage-categories/commit/58039a68ea85df780743f9ac9d0100724f47f5f5) gave a concrete Morita row/column quotient, its mediator and outer actions; its commit removed a leaf-local map record that failed for composed maps. [f325fe1](https://github.com/dzackgarza/sage-categories/commit/f325fe12d59c465a4a197f18b2f48b9a74209ed7) reproduced admission of noncommuting action endpoints (the repair was not yet independently verified); [08266c3](https://github.com/dzackgarza/sage-categories/commit/08266c39ba8997f171767a4485e49eab2898824d) restored the actual associator factors. The archived Lean restart [4c6be22](https://github.com/dzackgarza/lean-cas-dsl/commit/4c6be22) removed apex-based recognition of selected cones. Preserve the quotient and its factor maps rather than recreate the old map record or recognize the tensor from its apex.

For K=ℚ(j), j²=−1, σ(j)=−j, let B={}_K K_σ. On B⊗_K B the relation is xσ(a)⊗y=x⊗ay. The biadditive rule xσ(y) respects it since σ is multiplicative; the outer right action becomes ordinary multiplication since σ²=id, while the outer left action is already ordinary multiplication. The inverse sends z to z⊗1: x⊗y=xσ(y)⊗1 by balancing, so both composites are identities. In particular j⊗1=−1⊗j and these are unequal because their images j and −j in K differ. Both outer actions of j on 1⊗1 give j⊗1. In contrast the proposed multiplication rule into B is biadditive and outer-linear but evaluates the balancing relation −j⊗1=1⊗j to −j and j. The carrier identity B→{}_K K_K is left-linear but fails the right-action test at (1,j). These are separate mathematical admission failures. The [native rational quotient and field-map evidence](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/077-bimodules/research.md) supports the same generic quotient implementation; no central K-tensor or new twist-specific operation is warranted.

### Signed cones and actual free augmentations

The research [resolution correction](https://github.com/dzackgarza/research/commit/3295605f2ea1045709bc39988faa3ee5f69386d3)
distinguished ordinary free resolutions from exact relative bar resolutions;
the [later minimal-resolution correction](https://github.com/dzackgarza/research/commit/567e4f226bdf380fd7bf3ace45e70bf2213445b7)
also limits splitting claims. Sage-categories [c47d7fb](https://github.com/dzackgarza/sage-categories/commit/c47d7fb2306510b5e0a4c4f6945670cd1a4025ea)
required the owned cone to retain its diagram and universal maps (an
unverified checkpoint, not delivery). Archived lean-cas-dsl
[54c5efa](https://github.com/dzackgarza/lean-cas-dsl/commit/54c5efa163cc88ce0a4d15707ebd237816e355fc)
reproduced a selected cone's endpoint being reconstructed as a new
occurrence. Preserve the chosen model and maps, not an apex recognizer.
The formal owner's [ChainComplexModel](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Modules/ChainComplexModel.lean)
now actually provides the reversed cochain augmentation and its distinguished
cone triangle; its old introductory caveat about missing reversal is
superseded by the definitions below it. [StableEnhancement](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Modules/StableEnhancement.lean)
locates that triangle in the homotopy category, not directly in the ordinary
category or the derived localization.

For the map of cochain complexes [ℤ --2→ ℤ] → [ℤ --4→ ℤ]
with components 1 and 2, the cone in degrees −1,0,1 has maps
(1,−2)^t and (4,2). Their composite is zero; the first is injective,
the kernel of the second is generated by (1,−2), and the image of
the second is 2ℤ. Thus its cohomology is zero except for ℤ/2 in
degree one. The summand equations in the fixture distinguish the
negative shifted differential and the off-diagonal component of the
actual arrow; observing only the cohomology would not do so.

For P=[ℤ --2→ ℤ] in degrees −1,0, the augmentation to ℤ/2 in degree
zero is reduction, inducing the quotient isomorphism and vanishing
cohomology elsewhere. Its cone is the exact three-term complex
ℤ --(−2)→ ℤ --red→ ℤ/2. It is not contractible: a contraction would
give a section ℤ/2→ℤ of reduction, but every such homomorphism is zero.
Degreewise reduction of P along ℤ→𝔽₂ gives two copies of 𝔽₂ with
zero differential, hence 𝔽₂ cohomology in both degrees −1 and 0.
Because P is bounded free and the augmentation is a quasi-isomorphism,
this computes the derived extension of the augmented module; extending
the module directly loses degree −1. The two resolution admissions separate nonfree terms from a free complex
with a wrong augmentation; the supplied contraction of the exact cone
is independently rejected by its terminal component equation.
See [Stacks, Definition 12.13.10](https://stacks.math.columbia.edu/tag/0115)
and Weibel, *An Introduction to Homological Algebra*, §§1.5, 2.2, 2.7.
The native comparison is at the [complexes leaf](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/081-complexes-modules/research.md).

### Filtered tensors: image convolution rather than tensor inclusions

Research [ff6d2ac015](https://github.com/dzackgarza/research/commit/ff6d2ac01543f2a55ec5191c396eccd2977f2f57) introduced the finite decreasing filtration but explicitly left the preserving morphism families undeclared. [e724c3c6b1](https://github.com/dzackgarza/research/commit/e724c3c6b1c31696e4d44716eef8da1539a93bdd) then specified convolution on split weight data; that does not imply that arbitrary integral flags split. The current increasing convention and actual quotient maps were recovered in cas-dsl 98ecf8c. Keep the ordinary filtered tensor at this frontier, without importing the specialized Hodge machinery.

For selected increasing finite flags, put H_k = Σ_{i+j≤k} im(F_i⊗G_j→M⊗N). The bilinear map on F_i×G_j followed by H_{i+j}→H_{i+j}/H_{i+j−1} kills F_{i−1}×G_j and F_i×G_{j−1}; it therefore descends to the tensor of the two successive quotients. Summing gives the canonical degree-k map from gr(F)⊗gr(G) to gr(H). The images with i+j<k vanish and the remaining images generate the quotient, proving surjectivity. Naturality follows on the pure tensor generators. For selected split filtrations of the ambient modules (including a complementary summand for a nonexhaustive flag), the direct-sum tensor decomposition identifies each degree and proves invertibility; no such conclusion follows for arbitrary integral flags.

For F_0=2ℤ⊂F_1=ℤ and G concentrated at degree zero on C=ℤ/2, the inclusion F_0→ℤ is multiplication by two in the generator 2. Its tensor with C is zero, while ℤ⊗C≅C by multiplication. Hence H_0=0 and H_1=C. The degree-zero source of the comparison is 2ℤ⊗C≅C, whose generator maps to zero; degree one is C⊗C≅C, and the class of 1⊗1 maps to the nonzero class. These identifications follow from the cyclic presentations, not from backend output. A native Macaulay2 probe of `map(ZZ^1,ZZ^1,matrix{{2_ZZ}})**map(C,C,1)` returned the zero map with zero image and nonzero ambient tensor. Reuse the [native module tensor](https://macaulay2.com/doc/Macaulay2-1.24.11/share/doc/Macaulay2/Macaulay2Doc/html/_tensor_lp__Module_cm__Module_rp.html) and ordinary selected image/sum/quotient interfaces; no separate filtration evaluator is needed.

### Cyclic refinements and selected rank-one covers

The archived [August cyclic-module correction](https://github.com/dzackgarza/lean-cas-dsl/commit/c6c3cfa0a28351b19235557ec019cf495a6952b2) established full inclusion and inherited annihilator as mathematical requirements, distinct from the then-supported cyclic computation domain. Its implementation matched receiver profiles and parent-name closure; recover the mathematical requirement using actual typed inclusion, not that mechanism. The [September cover-coordinate repair](https://github.com/dzackgarza/research/commit/280392df58ff0b784f148f1996517ac4f6dbe758) removed a fraction-field membership computation from reading selected cover coefficients. A normalized native generator is likewise not the selected source point. In the ordinary residue domain of Modules@0, multiplication by 3 on ℤ/4 sends 3 to 1, and its square is identity since 9≡1 mod 4. Reduction ℤ/4→ℤ/2 and the map ℤ/2→ℤ/4 sending 1 to 2 are well-defined by their source relations. Their composites send 1 to 2 and to 0 respectively, so these are noninvertible arrows of the full property subcategory, not core arrows. In contrast, identity and multiplication by 3 agree on 2 but differ on 1; specifying the image of 2 cannot determine a unique map. Sending 1 of ℤ/2 to 1 of ℤ/4 violates the relation 2·1=0. This supplies the independent oracle for the existing modules.cas continuation and two separate mathematical admission failures. More generally a selected generator x yields an epi q_x:R→M, and a unique map sending x to y exists exactly when ker(q_x)⊆ker(q_y), by the ordinary module quotient universal property. Reuse the existing module-map and free-cover interfaces; the [Sage FGP hom API](https://doc.sagemath.org/html/en/reference/modules/sage/modules/fg_pid/fgp_module.html#sage.modules.fg_pid.fgp_module.FGP_Module_class.hom) provides generator-image maps on the integral quotient model, while the selected generator is transported by the actual presentation comparison. No general Smith classification or internal Hom calculation is necessary for these named residues.

The [sage-categories finite-free selection refactor](https://github.com/dzackgarza/sage-categories/commit/57b4b1d0292ece4a62f8746c119974b1b1b979bf) removed duplicate pairing/projection records and read the maps from the retained universal construction (the commit reported runtime validation blocked at that revision). The analogous requirement here is one actual rank-one cover and its generic factor, not a parallel cyclic map registry. A direct Sage FGP probe on the quotient of the rank-one free integer module by 4ℤ and by 2ℤ confirmed native generator-image maps for multiplication by 3, reduction and inclusion by multiplication by 2, with the specified composites; the subgroup generated by 2 in ℤ/4 has order 2, and constructing the map from ℤ/2 sending 1 to 1 in ℤ/4 raises ValueError because the relation submodule is not carried into the target relation submodule. This verifies the native operation choice, not the public kernel acceptance.


### Fixed-value quotient versus variable-value quotient

The October [research radical ingress correction](https://github.com/dzackgarza/research/commit/24dc7a6146de06b5c2a1ee56de0c4bbadf4150c5) records that the existing presented quotient already carried its descended form; the actual missing behavior was the typed projection and lattice specialization. The November [isotropic-reduction proof correction](https://github.com/dzackgarza/research/commit/fc20b5900b) explicitly distinguishes vanishing on an isotropic subspace from vanishing in both arguments of the restricted orthogonal form. Recover the selected quotient and maps, not another quotient representation or an assertion that isotropy in the ambient suffices.

The independent ordinary-field control uses b(x,y)=x₁y₂ on ℚ³. Its left radical is span(e₂,e₃), its right radical span(e₁,e₃), by testing y=e₂ and x=e₁ respectively. The common radical is span(e₃). Both supplied inclusions from ℚ² are isomorphisms onto their indicated kernels; the quotient by e₃ retains ℚ as value and the nonsymmetric pairing on the first two coordinates. Projection onto these coordinates and its negative both preserve b, kill e₃ and induce distinct invertible factors. By contrast e₁ in ℚ² is isotropic and right-radical but b(e₁,e₂)=1, so no fixed-value coequalizing arrow can kill it. The positive and negative controls do not assume the backend's basis or quotient representative. The variable-value quotient can kill 1 in the value module instead; that is a different category and cannot be substituted. The proof of the general criterion is in the DSL contract. The [native research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/032-bilin-module/research.md) reuses existing curried map and quotient operations.


### Literal isotropic quotient versus primitive lattice reduction

The October [frame-independence repair](https://github.com/dzackgarza/research/commit/6c806990c32a4939ed89b54f882e32e176c0c60a)
made equality independent of the chosen quotient lift while retaining its
projection. The [integral splitting change](https://github.com/dzackgarza/research/commit/642cab124c69408d90a197034a9270d679f7400a)
explicitly requires divisibility one for an integral hyperbolic partner,
not for the reduction itself; its docstring specimens were then unexecuted.
The formal owner's [IsotropicReductionData](https://github.com/dzackgarza/lean-categories/blob/b759180beb3eb925d0337ac1d947e040d10427fb/LeanCategories/Lattices/Valued/IsotropicReduction.lean)
requires primitive totally isotropic submodule and nondegenerate ambient,
and [EvenReduction](https://github.com/dzackgarza/lean-categories/blob/b759180beb3eb925d0337ac1d947e040d10427fb/LeanCategories/Lattices/Valued/EvenReduction.lean)
proves torsion-freeness and projectivity. For an arbitrary isotropic relation
the ordinary fixed-value quotient still exists; do not apply that
primitive-only interface or silently replace the chosen submodule.

Let L=U(2)⊥⟨2⟩ on e,f,g. For P=ℤe or N=2ℤe the orthogonal W is
ℤe⊕ℤg since b(ae+bf+cg,e)=2b and b(ae+bf+cg,2e)=4b.
P is primitive (the ambient quotient is free); e has divisibility two.
The primitive quotient W/P is ℤg with pairing 2, and projection to
the g-coordinate is its isomorphism. No integral partner pairs with e
to 1. In contrast W/N≅ℤ/2⊕ℤ with pairing
((a,c),(a',c'))↦2cc'; the class of e is nonzero of order two, lies in
the radical, and g has norm 2. Thus the same perpendicular does not
imply the same quotient. More generally for a symmetric nondegenerate
rational extension and totally isotropic integral P, the radical of
P^⊥ is its saturation P_sat: over ℚ the double orthogonal is P_ℚ,
and intersecting with L gives P_sat. Consequently the radical of
the literal quotient is P_sat/P, exactly its torsion subgroup:
a class x+P is torsion iff nx∈P for some nonzero integer n. Only
primitive P gives the nondegenerate free reduction. The quotient map
is surjective, so its factor to the g-line is unique; in the nonsaturated
case its kernel contains the nonzero class of e and it is not an
isomorphism. This proves the fixture without assuming any backend basis.

The [maintained Sage Extensions source](https://github.com/dzackgarza/sage-extensions/blob/dbd1b7af9486211d45f6a5170c2fb7a796b20067/src/sage_extensions/categories/lattices.py)
distinguishes vector isotropic_reduction (primitive only) from
isotropic_quotient (literal formed quotient) and supplies the selected
primitive quotient's projection. A native Sage matrix-kernel and
integer-module quotient probe on these inputs gives W basis e,g and
invariant factors (0) and (2,0), respectively, with the actual projection
killing 2e but not e in the second case. Bind the existing generic
restriction and quotient maps, including the factor of the supplied
embedding through W. Do not use the primitive-span constructor as
the formed quotient; it would erase the torsion. The native vector
isotropic_quotient returns a formed object; obtain the projection
through the existing presentation quotient map, not inferred coordinates.


### Nonmaximal glue and selected discriminant action

The August [orthogonal-subquotient repair](https://github.com/dzackgarza/research/commit/27ce8a45e7f2a55e0c55b161abf94367999b6e55)
found that forming a cokernel on only the new relation matrix discarded
existing codomain relations. It also repaired the A₄⊕A₄ example to use
actual summand discriminant inclusions rather than unpack a presentation's
generators. Recover those mathematical obligations, not the old module
framing. The [October inverse-transport repair](https://github.com/dzackgarza/research/commit/beebf8da05dc4c20c66f126788e6673ae3a03b1e)
likewise retains the actual inverse across glue. The existing formal
[OverlatticeDiscriminant](https://github.com/dzackgarza/lean-categories/blob/b759180beb3eb925d0337ac1d947e040d10427fb/LeanCategories/Lattices/Valued/OverlatticeDiscriminant.lean)
proves the kernel and image of the class map but explicitly records the
missing quotient isomorphism due to an instance-path mismatch. Complete
that interface at its owner using the ordinary quotient theorem; do not
claim that the existing two lemmas already expose an executable comparison.

In the nonmaximal control, L# has basis e/2,f/2,u/2,v/2; the integrality
condition against e/2 excludes odd f/2 coefficient. Thus M has basis
e/2,f,u,v and M# has basis e/2,f,u/2,v/2. In A=(ℤ/2)^4, K is the span
of the first, third and fourth classes and K/H has the third and fourth
classes as a basis. Their mixed pairing is 2(1/2)(1/2)=1/2 and their sum
has norm 1. The map of the dual inclusion followed by π descends to these
same classes, with kernel M after quotienting H. This proves the
comparison and both inverse equations without assuming a native Smith
basis. Swapping u,v preserves M and M#, exchanges the two classes and
commutes with the quotient comparison; swapping e,f sends e/2 outside
M. More generally a stabilizing isometry preserves the pullback by its
commuting discriminant square, and the two quotient maps prove naturality
by surjectivity. This is the selected-map version of Nikulin's
*Integral symmetric bilinear forms and some of their applications*,
Math. USSR Izv. 14 (1980), Prop. 1.4.1.

A native Sage probe of `IntegralLatticeGluing([L],[[A(e/2)]],return_embeddings=True)`
returned Gram U⊥U(2), embedding diag(2,1,1,1), the above basis and dual
basis, with discriminant orders 16 and 4 and H order 2; the mixed native
pairing on the two surviving classes was 1/2. This supports the already
selected Sage native construction, not public delivery. Reuse the actual
ambient dual embeddings and finite subgroup/quotient APIs. The
[maintained overlattice implementation](https://github.com/dzackgarza/sage-extensions/blob/dbd1b7af9486211d45f6a5170c2fb7a796b20067/src/sage_extensions/categories/lattices.py#L8892-L9036)
returns an integral embedding, not the full discriminant comparison;
compose existing native maps rather than recreate the HNF calculation.


### Diagonal tensor and coefficient transport of group modules

Research [c445aa0386](https://github.com/dzackgarza/research/commit/c445aa0386602a9c16f4609838009e7319825722)
replaced the separate group-module scalar-change algorithm by transport of
the admitted BG-action through ordinary module scalar change, including
the sign/trivial characteristic-two regression; that commit explicitly
did not execute the tests. [2837540c43](https://github.com/dzackgarza/research/commit/2837540c43016ee40749216e5fd5ef84f8de1e0f)
later corrected equivariant arrow evaluation to read module data rather than
an absent set-function datum. Sage-categories
[898fe5b](https://github.com/dzackgarza/sage-categories/commit/898fe5b)
established the selected monoid action and its actual restriction
functor, rather than an identification of objects sharing a carrier.
Archived lean-cas-dsl [6d91463](https://github.com/dzackgarza/lean-cas-dsl/commit/6d91463c880dc932bcb7bbceb6cd2aeef3af8fed)
retained source occurrences through extensive feedback machinery; none
of that machinery establishes equivariant tensor or base-change laws.
Retain the selected mathematical actions instead, with the
[actual native interface](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/084-group-modules/research.md).

Let the nonidentity element of C₂ act by −1 on the integral line L,
and by +1 on the trivial line. On pure tensors the diagonal action of
the nonidentity element is (+1) on sign⊗sign and (−1) on sign⊗trivial.
The generator 1⊗1 is nonzero since multiplication induces an inverse
to ℤ→ℤ⊗ℤ, 1↦1⊗1. The tensor map negation⊗identity sends it to its
negative and squares to identity. These formulas follow from the
ordinary tensor universal property and apply to the selected tensors,
not a chosen character value. The transported action along ℤ→𝔽₂ is
identity since −1=1 in 𝔽₂. The original doubling arrow is nonzero
and transports to zero; the extension unit sends 1 to the nonzero
tensor generator and is natural. Before extension the fixed module
is zero, since 2x=0 implies x=0 over ℤ; after extension it is the
entire nonzero line. Thus extension of the original fixed inclusion
factors through the new fixed inclusion (equivariance), but that
factor has singleton source and two-element target, so is not
surjective. This independent control needs finite-free scalar change
and the existing invariant factor, not a new invariant solver or an
exactness assumption.


### Finite Top diagrams retain the initial and final topology

The September [sage-categories topology change](https://github.com/dzackgarza/sage-categories/commit/19c9a07cb7fdbb099ace309e5f945904fd3bd324)
retained an actual inverse-image functor with selected open-category endpoints,
rather than requiring enumeration of every open category; runtime validation
was unavailable at that revision. The archived [selected-occurrence regression](https://github.com/dzackgarza/lean-cas-dsl/commit/0abdcf8d1bc7093c959824a859a43d76c4a87c81)
shows that sharing a node alone did not preserve a consuming application's
identity. Retain the selected set cone and actual topological legs instead
of re-identifying a space from its carrier or its open count.

For a finite diagram, equip its selected set limit with the topology
generated by preimages of opens under all projections. A set mediator is
continuous exactly when each component is: preimages commute with unions
and finite intersections. Dually equip the set colimit with the topology
of subsets having open preimages along all injections; the set mediator
out is continuous exactly when its components are. The set universal
properties give uniqueness. This also proves preservation by the
forgetful functor, as in [Mathlib TopCat limits and colimits](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Topology/Category/TopCat/Limits/Basic.html).
Use the existing native finite set diagram operations and the repaired
subspace/final-topology routines; no independent diagram solver or metric
realization is necessary.

In the three-point chain T of the fixture, the maps to S with inverse
images of its open singleton {0,1} and {0} are continuous. Their equalizer
is {0,2}, whose opens are empty, {0}, whole. Under the selected relabeling
0→2, 1→0 it is S, not discrete. The equalizer of the two constant maps
is empty with one open. Pulling the first map back along the constant-one
map S→S gives {0,1}×S with the product of two two-point chain topologies.
Its six opens are the upsets of the product order (empty, top singleton,
two distinct two-element upsets, their union, whole), so a discrete
four-point or indiscrete substitute is wrong. The selected mediator from S
has components the reversed-label inclusion into T and identity into S,
hence is continuous and unique. The product comparison maps are the unique factors with those coordinate projections and their inverse relabeling; both composites are identities by the product and pullback universal properties. The identity of T is continuous but does
not equalize the pair at 1. These expectations are independent of the
native enumeration or quotient labels.
The native Sage finite-set oracle (Set intersections, Cartesian product, unions of restricted basic opens and preimages of quotient subsets) verified E={0,2}, four pullback points and six opens, and the exact three pushout opens; this does not establish public execution.

The pushout identifies the zero point of S with the zero point of I.
An open not containing the glued point can only be empty or the singleton
of the remaining S point. An open containing the glued point must contain
all of both summands, hence there are three opens. The carrier identities
from S and I to I agree on that point and factor by the same two universal
properties. The singleton and empty carriers admit unique topologies and
the required unique maps, proving the nullary controls.

### Finite action diagrams are created by the selected set functor

The historical [research 1660d21e81](https://github.com/dzackgarza/research/commit/1660d21e81f8ed9ecb8b895ebe1d3d0e6769f793) retained the defining point action alongside its permutation representation instead of reconstructing permutations for each evaluation. The archived [lean-cas-dsl 561696f](https://github.com/dzackgarza/lean-cas-dsl/commit/561696f9fb6b2a7456d72c8d79e6f748f61e29a8) checkpoint replaced expression metadata with actual selected diagram legs and owner data; its own message does not claim the aggregate acceptance passed. Apply both lessons to the ordinary action calculus, without reviving the old runtime.

For a finite diagram of G-sets, form the selected underlying set limit L or colimit Q as in [Stacks 002U](https://stacks.math.columbia.edu/tag/002U). Acting componentwise preserves every compatibility equation because the diagram arrows are equivariant. On the colimit, acting on a representative preserves each generating relation and hence its equivalence closure. These actions satisfy the group laws by the corresponding laws on each object. For a compatible family of equivariant maps the unique underlying set mediator is equivariant: compare its compositions with each projection (limit), or precompositions with each injection (colimit); both agree by equivariance of the family, and the universal property forces equality. This proves creation, including the empty diagram, and uniqueness of the selected comparison under restriction along any group homomorphism. Compare [Stacks 00VB](https://stacks.math.columbia.edu/tag/00VB) for the pointwise construction in presheaves (use the opposite of BG).

In the independent fixture, C₄ acts on X=C₂ by reduction, on Y=C₂ trivially, and on W=C₄ regularly. In X×X the diagonal and antidiagonal are two distinct orbits, since simultaneous addition of 1 preserves the difference. The coproduct X⊔Y carries an involution swapping the X summand and fixing Y; the equalizer with identity is precisely Y. On W the equivariant translation t(w)=w+2 generates the coequalizer equivalence classes {0,2} and {1,3}. Reduction to X is the quotient: it identifies exactly those pairs, and its induced bijection and inverse are equivariant by the quotient equation. The quotient is not W/G, which is a singleton. On C₈ the parallel pair with translation by 2 generates two four-cycles; 0 and 4, and 1 and 5, are not directly paired even after symmetrization, but are identified by transitivity. This rules out retaining merely the supplied symmetric relation. The product comparison to its actual image set cone is obtained by the universal factor of the forgotten projections; its inverse is admitted because both cones are limits of the same diagram. Restriction along the trivial map leaves the carrier product intact and makes each of its four points fixed; the comparison and its inverse follow from the same universal equations. The pullback of the reduction with itself has eight pairs (two choices of second coordinate for each first), split by second-minus-first equal to 0 or 2; each part is a regular orbit. The pushout of the two reductions identifies the two tagged copies of each residue and no others: its two maps to the quotient are equivariant bijections, and the common map induced by swapping both copies swaps the quotient classes. Restrict along the trivial endomorphism C₄→C₄: all actions become trivial and the coequalizer comparison still identifies the same two classes. These computations fix the expectations independently of a backend.

### Retain selected functor and transformation endpoints

The [sage-categories repair 3a038704](https://github.com/dzackgarza/sage-categories/commit/3a038704637117844579262d80915f51782db0a5) explicitly passed selected source and target diagrams into identity, whiskering and vertical composition instead of reconstructing them from their public endpoints. Retain that mathematical selection, not the former diagram engine. The later [research nullary-functor regression 58b0a9c315](https://github.com/dzackgarza/research/commit/58b0a9c315) records that even successful power-set object construction did not establish all named functor actions; the accepted domain must be tested on actual maps. The formal [ListFunctor](https://github.com/dzackgarza/lean-categories/blob/b759180beb3eb925d0337ac1d947e040d10427fb/LeanCategories/Foundation/ListFunctor.lean) supplies a genuinely nonidentity natural involution and monad cells. Do not substitute finite diagrams for the full set functor category: List of a singleton contains one distinct list of each natural length. Its finite sequence operations depend on Sets@2, not the finite @1 operations.

In the finite fixture, P of the parity-like f sends {0,2} to {0} and P(P(f)) sends the two distinct singleton subsets {0} and {2} to the same singleton. The horizontal composite of the singleton cell with itself maps x to {{x}}, in contrast with the identity or bare singleton. Pointwise universal maps are determined by their actual components; a product pair's projections are the supplied maps, and a coproduct mediator's restrictions are those maps. The naturality equations follow by uniqueness and the component naturality squares. The list fixture uses [0,2,1,0] so the noninjective action, reversal and join preserve order and multiplicity; the monad equations follow from singleton insertion and associativity of concatenation. See the [formal list laws](https://github.com/dzackgarza/lean-categories/blob/b759180beb3eb925d0337ac1d947e040d10427fb/LeanCategories/Foundation/ListFunctor.lean) and the leaf owner's native comparison. These expected results do not depend on enumeration or a specific handle representation. The native Sage probe passed with FiniteSetMaps.from_dict on distinct-value finite parents, Subsets, Cartesian product projections and tagged coproduct actions; raw unordered Set factors failed native point construction. The Sets owner now specifies the supported parent path. Native list map, reversal and flatten checks passed; these are not execution of the literal DSL.


### Fixed-cardinality subset actions retain their source category

The October [research correction 3908910](https://github.com/dzackgarza/research/commit/3908910ac862c7b496529637f342ad037d2ddffe) preserved undecided ambient membership rather than treating it as a host Boolean. The [maintained native test](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/sets/test_construction_functors.sage) distinguishes actual injection admission from arbitrary direct image. At formal revision [b759180](https://github.com/dzackgarza/lean-categories/blob/b759180beb3eb925d0337ac1d947e040d10427fb/LeanCategories/Catalogue/Semantics/Foundation/TwoSubsets.lean), the registered action is on Core(Sets), although its underlying map already accepts embeddings. Use [Mathlib Set.powersetCard.map](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Set/PowersetCard.html) at arbitrary finite n and retain the selected wide mono category, not a duplicate two-subset representation. [Sage Subsets(S,k)](https://doc.sagemath.org/html/en/reference/combinat/sage/combinat/subset.html) supplies the finite fixed-size parent; the existing finite map interface supplies direct image. Neither requires the infinite natural carrier.

For an injection f, its restriction to any A is a bijection onto f[A], so the fixed-size action has the stated codomain. If f[A]=f[B], injectivity gives A=B. The equation (g∘f)[A]=g[f[A]] and identity image prove the functor laws; inclusion into the power object sends the same subset on either path of the naturality square. For n=0 the family consists of the empty subset alone, even on the empty carrier; n greater than the finite carrier size gives the empty family. The parity graph Fin(3)→Fin(2) still fails mono admission at n=0 although its direct image on the singleton family would be a bijection. This distinguishes admission of the supplied arrow from observation of one result. For the two successive injections in finite-functor-actions-v1.cas, the pair {0,2} maps first to {1,3}, then to {2,4}; reversal on Fin(3) fixes {0,2} but takes {0,1} to {1,2}. These are independent expected values. The selected inclusion and entire map equations are required, not cardinality-only output.

### Mixed abelian coequalizers retain the chosen relation and comparison

The [native CAP correction 1801d1d4](https://github.com/dzackgarza/sage-categories/commit/1801d1d4acfd07ad17e4addeac76b9fe30545e33) used the actual native difference and cokernel projection; [554dcf81](https://github.com/dzackgarza/sage-categories/commit/554dcf8143627b1b44138c3764c708df505fbcf4) retained the competing cone apex and legs. This is a selected-map requirement, not a new wrapper. The finite coequalizer regression alone does not establish the existing mixed biproduct domain. In additive notation, take B=ℤ² with selected generators x,y and f,g:ℤ→B taking 1 to 3x+2y,x, respectively. Their difference is 2(x+y). The common image q(x) is nonzero: the vector (1,0) is not a multiple of (2,2). This distinguishes the coequalizer from quotienting by either individual image. The quotient is B/⟨2(x+y)⟩. The homomorphism (m,n)↦(m mod 2,m−n) kills precisely that subgroup: if m is even and m=n then (m,n) is an integral multiple of (2,2), and conversely. Its inverse on the quotient sends the torsion generator to q(x+y) and the free generator to −q(y). Substitution on both generating families proves both inverse equations. The identity of B is not coequalizing since (3,2)≠(1,0). The selected coproduct supplies the inverse map and its two actual injection equations. The native Sage FGP image/quotient and lift-based descent and both comparisons passed on the same presentation. This is a mathematical control of the entire map comparison, not a claim that the common DSL already executes. The native details and competing presentation APIs are at the [abelian group owner](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/088-abelian-groups/research.md#mixed-freetorsion-quotients).


The mixed equalizer supplies the dual parallel-pair construction on the same integral presentation domain. The [September lean-cas-dsl selected-fork experiment](https://github.com/dzackgarza/lean-cas-dsl/commit/c83837b6b6de4e65bfb0dd1f203f60c354f4e132) retained the actual inclusion of the kernel of sign and a competing fork, but used only a finite group table; that is not evidence for mixed presentations. The [Sage-category coequalizer refactoring](https://github.com/dzackgarza/sage-categories/commit/52ee298c66f412e9a417906ff53e4bae502af846) removed a separate mediator reconstruction in favor of the retained presentation. Carry this lesson through the existing generic diagram interface, not the old wrapper or table runtime. The mixed equalizer of f(a,n)=2a+3n and g(a,n)=n from C₂⊕ℤ to C₄ is the graph of reduction modulo two: their difference vanishes precisely when a≡n mod 2. The selected free generator map to (1,1) and the second projection restrict to mutually inverse comparisons, with nonzero common image 1. The [abelian group owner research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/6eb36e2d4eb75e015dd6c33ca55e2802ab768f22/specs/088-abelian-groups/research.md#mixed-freetorsion-equalizers) gives the verified native kernel inclusion and lift and alternative APIs. No separate abelian diagram solver or infinite carrier enumeration is required.

## False research-consumer source assertions and their replacements

The [#7](https://github.com/dzackgarza/cas-dsl/issues/7), [#8](https://github.com/dzackgarza/cas-dsl/issues/8) and [#9](https://github.com/dzackgarza/cas-dsl/issues/9) sources, at research revision 5ca185bc unless an entry links another source, contain the false or ill-typed assertions below. The recovered acceptance asserts the stated replacement, retains the named objects and maps, and keeps the named negative control; it never adopts the original expectation. Every other valid source assertion remains due.

The entries below transcribe the replacements in the owner's comments of 2026-12-12, which complete or correct earlier recovered acceptance comments: on #7, [the rectangular coordinate maps](https://github.com/dzackgarza/cas-dsl/issues/7#issuecomment-7651629202); on #8, [the integral isometry of the rank-five pair](https://github.com/dzackgarza/cas-dsl/issues/8#issuecomment-7651042290); on #9, [the positive del Pezzo fixtures and the embedded cusp resolution](https://github.com/dzackgarza/cas-dsl/issues/9#issuecomment-7651090010), [the semistable K3 and Lefschetz families](https://github.com/dzackgarza/cas-dsl/issues/9#issuecomment-7651327465), [the K3 automorphisms and the Fermat automorphism group](https://github.com/dzackgarza/cas-dsl/issues/9#issuecomment-7651437619), [the bigness of the nine-point anticanonical divisor, linear systems and root lattices](https://github.com/dzackgarza/cas-dsl/issues/9#issuecomment-7651450160), [the singular-curve invariants and normalizations](https://github.com/dzackgarza/cas-dsl/issues/9#issuecomment-7651462055), [curve stability and log pairs](https://github.com/dzackgarza/cas-dsl/issues/9#issuecomment-7651500300), [the surface double-cover formula](https://github.com/dzackgarza/cas-dsl/issues/9#issuecomment-7651562248) and [the projectivity of fans](https://github.com/dzackgarza/cas-dsl/issues/9#issuecomment-7651580454).

### Issue 7: module sources

**Even-coordinate-sum submodule** ([module_methods.sage L193–211](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage#L193-L211)). For M=ℤ² with basis a,b the source predicate defines S=ker(M→ℤ/2, (x,y)↦x+y mod 2), with its inclusion S↪M. The assertion that a−b∉S is false: its coordinate sum is 1−1=0. Assert a,3a∉S and 2a,a+b,a−b∈S. The vectors (1,1),(1,−1) form a basis of S with determinant −2, so [M:S]=2, and an even-sum (x,y) has the integral coordinates ((x+y)/2,(x−y)/2) in it. The saturation assertion of the source holds: 2M⊆S, so the saturation of S is M.

**Tensor product versus direct sum** ([misc.sage L28–41](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/misc.sage#L28-L41)). Let M₁=F₁⊕T₁ and M₂=F₂⊕T₂ with F₁=ℤ², T₁=ℤ/5, F₂=ℤ³, T₂=ℤ/7. The source equates M₁⊕M₂ with (F₁⊗F₂)⊕(F₁⊗T₂)⊕(T₁⊗F₂)⊕(T₁⊗T₂), and the free part of M₁⊕M₂ with F₁⊗F₂. Both are false: after ⊗ℚ the two sides have ranks 5 and 6. The distributivity isomorphism of ⊗ over ⊕ ([Stacks, §22.12](https://stacks.math.columbia.edu/tag/09LL)) applies to the tensor product: M₁⊗M₂≅(F₁⊗F₂)⊕(F₁⊗T₂)⊕(T₁⊗F₂)⊕(T₁⊗T₂)≅ℤ⁶⊕(ℤ/7)²⊕(ℤ/5)³, because T₁⊗T₂ is killed by both 5 and 7 and hence is zero. Assert this comparison through the formal distributivity isomorphism with its maps, and the rank 6 of M₁⊗M₂. Keep M₁⊕M₂ as a separate rank-five specimen with its injections and projections.

**Doubling on ℤ/4** ([misc.sage L147–159](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/misc.sage#L147-L159)). For h:ℤ/4→ℤ/4, x↦2x, the assertion that ker h is the zero submodule is false: 2≠0 and h(2)=4=0. Assert ker h=im h={0,2}, each with its inclusion into ℤ/4, the nonzero kernel element 2, and coker h=ℤ/2 with projection x↦x mod 2. The equality ker h=im h of subobjects does not make h an inclusion: h(1)=2 and ker h≠0.

**Rectangular coordinate maps** ([lattice-research module_methods.sage L236–239](https://github.com/dzackgarza/lattice-research/blob/cc87614a417a9e8b782943442e06ac8148396a00/tests/sage_spec/module_methods.sage#L236-L239)). The source specifies coordinate generators of Rⁿ and Rᵐ; these data define the rectangular coordinate map of the ordered bases, not a basis-independent selection on unbased modules, which does not exist. Its literal fixture has n=m=1; its comment n=m=3 is an indexing typo. For a commutative ring R, finite free R-modules M and N with ordered bases b₁,…,bₙ and c₁,…,cₘ, and r=min(m,n), the map C_{m,n}^{c,b}:M→N, Σa_ib_i↦Σ_{i≤r}a_ic_i, is by uniqueness of coordinates the R-linear map with b_i↦c_i for i≤r and b_i↦0 for i>r: for n≥m the coordinate projection, for n≤m the coordinate inclusion. On Rⁿ and Rᵐ with their standard bases its matrix is the m×n matrix with entries δ_{ij}. Retain ker C_{m,n}^{c,b}=Rb_{r+1}⊕⋯⊕Rbₙ, im C_{m,n}^{c,b}=Rc₁⊕⋯⊕Rc_r and the isomorphism coker C_{m,n}^{c,b}→R^{m−r}, [Σa_ic_i]↦(a_{r+1},…,aₘ), whose inverse sends a coordinate tuple to the class of the corresponding combination of c_{r+1},…,cₘ; for n≥m the section c_i↦b_i, and for n≤m the retraction c_i↦b_i for i≤n and c_i↦0 otherwise. These hold over every R, including rings with torsion and zero divisors. For a ring homomorphism φ:R→S, applying φ to coordinates commutes with C_{m,n}, whose entries are 0 and 1: the base-change identification of S⊗M (tensor over R) with Sⁿ, s⊗Σa_ib_i↦(sφ(a₁),…,sφ(aₙ)), with inverse (s₁,…,sₙ)↦Σs_i⊗b_i by the balancing relation, and the analogous one for N identify 1⊗C_{m,n}^{c,b} with the same rectangular coordinate matrix over S ([Stacks, Section 10.14](https://stacks.math.columbia.edu/tag/05G3)). If u:M→M′ and v:N→N′ carry the selected bases to selected bases b′ᵢ=u(bᵢ) and c′ⱼ=v(cⱼ), then v∘C_{m,n}^{c,b}=C_{m,n}^{c′,b′}∘u, both sides having the same value on every b_i: the construction is natural for basis-preserving isomorphisms. With the coordinate isomorphisms β_b:Rⁿ→M and β_c:Rᵐ→N, C_{m,n}^{c,b}=β_cC_{m,n}β_b^{−1}; changing them to β_bA and β_cB, A∈GL_n(R) and B∈GL_m(R), selects β_cBC_{m,n}A^{−1}β_b^{−1}, whereas a fixed linear map with matrix F in the bases b and c has matrix B^{−1}FA in the new bases, a different operation to keep distinct. Negative controls: C_{1,2}(x,y)=x changes to y when the source basis is swapped, so the map is not invariant under source automorphisms; and composition retains the intermediate rank: with standard bases C_{ℓ,m}C_{m,n} sends e_i to e_i exactly for i≤min(n,m,ℓ) and to 0 otherwise, so it equals C_{ℓ,n} when m≥min(n,ℓ), and for R≠0 only then, since for m<min(n,ℓ) the vector e_{m+1} maps to 0 through Rᵐ but to e_{m+1}≠0 under C_{ℓ,n}. In particular C_{2,1}C_{1,2}=[[1,0],[0,0]]≠I₂ and C_{1,2}C_{2,1}=I₁; coordinate inclusions compose along increasing dimensions and coordinate projections along decreasing ones, and no assertion makes these maps compose independently of the intermediate rank.

**Tensor of two maps** ([module_methods.sage L236–250](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage#L236-L250)). The source modules M₁,M₂,M₃ are ℤ¹, but f₂ is defined on a second generator and called a swap; that map is ill-typed. Keep a rank-one specimen f₁:M₁→M₃ separate from the swap on ℤ² with e₁↦e₂ and e₂↦e₁. For f₁:M₁→M₃ and f₂:M₂→M₃, f₁⊗f₂:M₁⊗M₂→M₃⊗M₃ sends x⊗y to f₁(x)⊗f₂(y); the codomain M₃ of the source is false. A map to M₃ is the composite with a separately selected μ:M₃⊗M₃→M₃, for example the multiplication ℤ⊗ℤ≅ℤ with its comparison; the rank-two swap supplies no such μ. The copairing [f₁,f₂]:M₁⊕M₂→M₃ is distinct from the direct-sum arrow f₁⊕f₂:M₁⊕M₂→M₃⊕M₃.

**Exterior algebra sign** ([module_methods.sage L341–353](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec/module_methods.sage#L341-L353)). On the unital exterior algebra Λ(ℤ³) with generators a,b,c, the predicate is_anticommutative, read as xy=−yx for all x,y, is false: x=y=1 gives 1≠−1. Λ(ℤ³) is graded commutative with alternating generators: homogeneous u,v of degrees p,q satisfy uv=(−1)^{pq}vu ([Stacks, §17.21](https://stacks.math.columbia.edu/tag/01CF)). Assert ab=−ba, (ab)c=c(ab), 1a=a1=a and a²=0 with the actual grading.

### Issue 8: lattice sources

Let U=ℤe⊕ℤf with B(e,e)=B(f,f)=0 and B(e,f)=1.

**Reflection** ([lattice_methods.sage L122–130](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/lattice_spec/lattice_methods.sage#L122-L130), [interface_extensions.sage L139–169](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/lattice_spec/interface_extensions.sage#L139-L169)). r=e−f is a vector with B(r,r)=−2; the assertion r=−2 confuses r with its norm. The reflection is s_r(x)=x−2B(r,x)r/B(r,r) ([Scharlau–Walhorn, Integral lattices and hyperbolic reflection groups, §1, p. 279](https://www.numdam.org/item/AST_1992__209__279_0.pdf)). Since B(r,e)=−1 and B(r,f)=1, s_r(e)=f, s_r(f)=e and s_r(r)=−r; s_r preserves B, and it is the integral isometry arrow with the swap matrix. The source formula x−B(r,x)r/B(r,r) omits the factor 2: it sends e to (e+f)/2, outside U and of square 1/2 rather than 0, and sends r to 0, so it is neither an isometry nor an involution.

**Twist and 2-adic base change** ([lattice_methods.sage L1–23](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/lattice_spec/lattice_methods.sage#L1-L23)). The input L is U(2), with Gram matrix [[0,2],[2,0]]. In the same frame over ℤ₂ the off-diagonal entries stay 2, not 1. An invertible frame change P over ℤ₂ multiplies the determinant by det(P)², a unit, so it preserves the 2-adic valuation; det U(2)=−4 and det U=−1 have valuations 2 and 0, so U(2)⊗ℤ₂ is not isometric to U⊗ℤ₂. Keep U(2), the selected map to its base change L₂ and the Gram matrix [[0,2],[2,0]] of L₂; the determinant valuation is the negative control against U over ℤ₂. The source asserts on L rather than on L₂: test the base-changed object.

**Quotient by ℤ(e−f)** ([interface_extensions.sage L139–156](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/lattice_spec/interface_extensions.sage#L139-L156), [lattice_methods.sage L81–89](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/lattice_spec/lattice_methods.sage#L81-L89)). The quotient U/ℤ(e−f) is ℤ by ae+bf↦a+b. The generator e+f maps to 2, so the restriction ℤ(e+f)→U/ℤ(e−f) has image of index two and is not an isomorphism. The formed equality U/ℤ(e−f)=ℤ(e+f) also fails for a pairing descended with fixed value ring ℤ: descent needs B(e−f,e)=0, but B(e−f,e)=−1. Likewise U/(ℤ(e+f)⊕ℤ(e−f))≅ℤ/2 does not inherit a ℤ-valued form, since B(e+f,e)=1. Assert the quotient maps, the index-two comparison and the failure of fixed-value descent. A variable-value formed quotient retains its value-map component; here it kills B(e−f,U)=ℤ, so its value module is zero. A separately selected zero form on ℤ/2 is not a descended pairing. The isotropic reduction e^⊥/ℤe of an isotropic e keeps its induced pairing, because B(e,y)=0 for every y∈e^⊥ ([Literal isotropic quotient versus primitive lattice reduction](#literal-isotropic-quotient-versus-primitive-lattice-reduction)).

**Swap subgroup and O(U)** ([lattice_methods.sage L65–82, L91–107](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/lattice_spec/lattice_methods.sage#L65-L107), [interface_extensions.sage L99–117](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/lattice_spec/interface_extensions.sage#L99-L117)). G is the subgroup generated by the swap involution, so G={I,swap}. The bare expression G == MatrixGroup(−I,swap) does not rebind G, and the following assertion O(U)=G is false, since −I∉G. O(U)={I,−I,swap,−swap}: the columns of an integral isometry are primitive isotropic vectors with mutual pairing 1, hence ±e and ±f with equal signs on distinct axes. Keep both subgroup objects, the inclusion of G into O(U) of index two, and the orbit and stabilizer computations of O(U) with O(U) as the acting group. Do not change the selected involution subgroup to make the equality hold.

**Rank-five pair `U_I3_mat1` and `U_I3_mat2`** ([recovered pair](https://github.com/dzackgarza/cas-dsl/issues/8#issuecomment-7549703364)). An existence proof leaves the required isometry unspecified; assert the actual map. In column coordinates G₁=[[0,1,0,0,0],[1,0,0,0,0],[0,0,−1,0,0],[0,0,0,−1,0],[0,0,0,0,−1]], the Gram matrix of U⊕⟨−1⟩³, and G₂=[[−3729,464,−792,−930,805],[464,−58,99,116,−99],[−792,99,−169,−198,169],[−930,116,−198,−232,201],[805,−99,169,201,−170]]. For Q=[[−4,−2,−3,0,4],[−38,−56,−58,−10,31],[−32,−46,−46,−7,29],[25,23,25,1,−26],[0,3,2,0,0]], det Q=−1 and QᵀG₂Q=G₁, so f:(ℤ⁵,G₁)→(ℤ⁵,G₂), f(x)=Qx, is an integral isometry, with integral inverse Q^{−1}=[[−1069,137,−233,−261,273],[−622,80,−136,−152,159],[933,−120,204,228,−238],[26,−3,5,6,−8],[−680,87,−148,−166,174]]. For the row convention of the recovered pair, W=Q^{−T}=[[−1069,−622,933,26,−680],[137,80,−120,−3,87],[−233,−136,204,5,−148],[−261,−152,228,6,−166],[273,159,−238,−8,174]] has det W=−1 and WG₁Wᵀ=G₂. The intermediate product G₂Q=[[−622,−1069,−933,−26,680],[80,137,120,3,−87],[−136,−233,−204,−5,148],[−152,−261,−228,−6,166],[159,273,238,8,−174]] gives G₁ when multiplied on the left by Qᵀ. These exact integer identities, with QQ^{−1}=I, are a finite certificate of the integral isomorphism; no genus-to-class inference or unchecked solver answer is needed.

**Negative definite even unimodular lattice of rank eight** ([recovered named lattices, item 4](https://github.com/dzackgarza/cas-dsl/issues/8#issuecomment-7550037299)). The identification II(0,8)≅E₈(−1), in the source's convention that the first signature entry counts positive directions, rests on the definite classification theorem: if L is even, unimodular and negative definite of rank eight, then L(−1) is even, unimodular and positive definite of rank eight, hence isometric to E₈ by [Griess, Positive definite lattices of rank at most 8, Theorem 3.4](https://sites.lsa.umich.edu/rlg/wp-content/uploads/sites/1335/2024/09/uniqe8.pdf) (J. Number Theory 103 (2003), 77–84, [DOI](https://doi.org/10.1016/S0022-314X(03)00107-0)), so L≅E₈(−1).

**E₈⊕E₈ and D₁₆⁺** ([recovered named lattices, item 18](https://github.com/dzackgarza/cas-dsl/issues/8#issuecomment-7550037299)). The two lattices have one genus and distinct integral isometry classes. In Euclidean ℚⁿ, n=8,16, put D_n={x∈ℤⁿ: Σx_i∈2ℤ}, s_n=½(1,…,1) and D_n⁺=D_n+ℤs_n. The dot product is integral on D_n⁺, since s_n·x=½Σx_i∈ℤ for x∈D_n and s_n²=n/4∈2ℤ, and even, since x²≡Σx_i≡0 mod 2 on D_n and the cross term 2s_n·x is even; [ℤⁿ:D_n]=[D_n⁺:D_n]=2 gives det D_n⁺=det D_n/2²=1, and D₈⁺=E₈ is the half-spin model of Griess, Definition 4.3. For p≠2, D_n⊗ℤ_p=D_n⁺⊗ℤ_p=ℤ_pⁿ inside ℚ_pⁿ with the standard dot product, since D_n has index two in ℤⁿ and the added generator s_n has denominator two, so both rank-sixteen lattices become ℤ_p¹⁶. At 2, let M be an even unimodular ℤ₂-lattice of even rank at least four, with form (·,·). Then q̄(x̄)=(x,x)/2 mod 2 is well defined on M/2M, with nondegenerate alternating polar form (x,y) mod 2, and has a nonzero isotropic vector: a nonzero x̄ with q̄(x̄)=0 serves; otherwise some ȳ∈x̄^⊥∖⟨x̄⟩ exists since the rank is at least four, and q̄(ȳ)=0 or q̄(x̄+ȳ)=1+1+0=0. For a lift x₀ of an isotropic vector and y₀ with (x₀,y₀) odd, F(t)=(x₀+ty₀,x₀+ty₀)/2 has F(0)≡0 mod 2 and F′(0)=(x₀,y₀) odd, so choosing successive binary digits of t, starting with t≡0 mod 2, solves F(t)≡0 mod 2^k for every k, and completeness gives a root t∈2ℤ₂ and a primitive isotropic x=x₀+ty₀. Unimodularity gives y with (x,y)=1, and y−((y,y)/2)x is isotropic with (x,y)=1, so x and y span U_{ℤ₂}=[[0,1],[1,0]], which splits off orthogonally by z↦z−(z,y)x−(z,x)y, with even unimodular complement. Seven splittings of either rank-sixteen lattice give U_{ℤ₂}⁷⊥N with N of rank two, determinant square class −1 and Gram matrix [[2a,u],[u,2b]], u∈ℤ₂^×; as odd squares are 1 mod 8, 4ab−u²≡7 mod 8 forces ab≡0 mod 2, so a basis vector of N is isotropic for q̄, and the same lifting and splitting give N≅U_{ℤ₂}. Hence (E₈⊕E₈)⊗ℤ₂≅U_{ℤ₂}⁸≅D₁₆⁺⊗ℤ₂, and over ℝ both forms are positive definite of rank sixteen, so the two lattices are locally isometric at every prime and at the real place. They are not isometric: every vector of s₁₆+D₁₆ has norm at least 16/4=4, so the norm-two vectors of D₁₆⁺ lie in D₁₆ and span it, of index two, whereas the roots of D₈ and the norm-two vector s₈ span D₈⁺, so the roots of E₈⊕E₈ span the whole lattice; an isometry preserves the index of the sublattice generated by norm-two vectors.

### Issue 9: geometry sources

**del Pezzo point configurations** ([del_pezzo.sage L75–112](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/del_pezzo.sage#L75-L112), [blowups.sage L74–118](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/blowups.sage#L74-L118)). Every listed specimen for n=6,7,8 contains [1:0:0], [0:1:0] and [1:1:0] on z=0. The strict transform of that line has class H−E₁−E₂−E₄ and −K·(H−E₁−E₂−E₄)=3−3=0, so the asserted ample anticanonical class and the del Pezzo and Fano predicates are false. Keep these configurations as negative ampleness and del Pezzo cases, with that strict transform and intersection number. For the positive cases use P_i=(i:1:i³) over ℚ, and hence over ℂ, 1≤i≤8, and the first r points for degree 9−r, 1≤r≤8; the degree 3, 2 and 1 cases of [del_pezzo.sage L75–132](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/del_pezzo.sage#L75-L132) then have specified rational coordinates, and the six-point specimen of blowups.sage uses P₁,…,P₆. These points satisfy the general-position conditions of [Poonen, Rational Points on Varieties, Definition 9.4.3](https://math.mit.edu/~poonen/papers/Qpoints.pdf#page=290), by restriction of forms to ν(t)=(t:1:t³) on the irreducible cubic E:X³−Y²Z=0. Restriction of linear forms is injective into ⟨1,t,t³⟩, and vanishing at three chosen parameters a,b,c would make the restriction a nonzero multiple of (t−a)(t−b)(t−c), whose t² coefficient −(a+b+c) is nonzero; so no three points are collinear. Quadratic forms restrict into ⟨1,t,t²,t³,t⁴,t⁶⟩, these six monomial images being independent, and vanishing at six chosen parameters would make the nonzero restriction a multiple of their monic product, whose t⁵ coefficient is minus their positive sum; so no six lie on a conic. Cubic forms restrict into the span of 1,t,…,t⁷,t⁹. A cubic through all eight points singular at P_i has first derivatives vanishing at (i,i³) in the chart Y=1, so its restriction vanishes to order at least two at t=i; if nonzero, the restriction would be c(t−i)(t−1)(t−2)⋯(t−8), c≠0, whose t⁸ coefficient −c(36+i) is nonzero; if zero, the cubic would be a multiple of X³−Y²Z, the image of ν being dense in that irreducible cubic, and X³−Y²Z is smooth at every P_i, since its Z-derivative −Y² is −1 there. Ampleness is checked directly. On S_r=Bl_{P₁,…,P_r}ℙ², A=−K_{S_r}=3H−ΣE_i has A²=9−r>0 and A·E_i=1. Any other integral curve C is the strict transform of an integral plane curve of degree d with multiplicities m_i≥0; if A·C≤0, write Σm_i=3d+t with an integer t≥0. Adjunction and p_a(C)≥0 give Σm_i²≤d²+t+2, and Cauchy–Schwarz for the multiplicities padded by zeros to eight entries gives (3d+t)²≤8(d²+t+2), that is d²−16+(6d−8)t+t²≤0. This is impossible for d≥5; for d=4 it forces t=0 and equality in Cauchy–Schwarz, so all eight multiplicities would be 3/2; for d=3 it forces t=0, so Σm_i=9 and Σm_i²≤11, hence Σm_i(m_i−1)≤2, one multiplicity two and seven equal to one: the excluded cubic; and an integral line or conic over ℂ is smooth, with multiplicities 0 or 1, so d=1 or 2 would put three points on a line or six on a conic. Hence A·C>0 for every integral curve, and the surface Nakai–Moishezon criterion (Hartshorne, Algebraic Geometry, Theorem V.1.10) proves A ample: S_r is del Pezzo and Fano of degree 9−r. Ampleness descends from ℂ to ℚ ([Stacks, Tag 0D2P](https://stacks.math.columbia.edu/tag/0D2P)). Do not infer ampleness from K²>0 or replace the points by unspecified general ones.

**Anticanonical maps** ([del_pezzo.sage L114–132](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/del_pezzo.sage#L114-L132), [linear_systems.sage, section 4](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/linear_systems.sage#L124-L150)). The target dimension 9−n−1 of the source is never the dimension 9−n of the ambient ℙ^{9−n}; it equals the dimension of the image, 2 for n≤7 and 1 for n=8, only for n=6. For a smooth complex del Pezzo surface S of degree d, h⁰(−K)=d+1 and dim|−K|=d; the comment h⁰(−K)=d of linear_systems.sage contradicts its correct projective dimension. For d≥3 the anticanonical map is an embedding S↪ℙ^d with two-dimensional image, so the blanket embedding assertion at the start of section 4 requires d≥3; for d=2 it is a double cover of ℙ² branched over a smooth quartic, not an embedding ([Gugiatti–Rota, Full Exceptional Collections for Anticanonical Log del Pezzo Surfaces, §2.2.1](https://academic.oup.com/imrn/article/2023/21/18803/7296488); see the double plane entry below); for d=1, h⁰(−K)=2 (a pencil, not 1) with one base point, and its rational map differs from the morphism on the blowup at that point. Retain the complete linear series, its section space, the ambient ℙ^d and the image with its map. The points (i:(i+1) mod 5:1) of linear_systems.sage are special: those with i=0,1,2,3 lie on the line y=x+z. For n=3 the strict transform H−E₀−E₁−E₂ has (−K)·L=0, and for n≥4 the strict transform L=H−E₀−E₁−E₂−E₃ has (−K)·L=3−4=−1 and L²=−3, so every anticanonical cubic contains the line, and the asserted base-point-free system has the fixed curve L for the four-, five- and six-point inputs. Use the points P_i=(i:1:i³) of the entry above instead, for which the surface of degree d=9−r≥3 has h⁰(−K)=d+1, dim|−K|=d and its anticanonical embedding in ℙ^d.

**Nine-point anticanonical divisor** ([del_pezzo.sage, section 4](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/del_pezzo.sage)). Section 4 blows up P_i=(i:(i²+1) mod 11:1), 0≤i≤8, over ℂ, the remainder being an integer coordinate, not a reduction of the ground field; its assertion that −K is not big on this blowup S is false. Let D=−K_S=3H−E₀−⋯−E₈. The seven points with indices 0, 1, 2, 4, 5, 6, 8 lie on the smooth conic q=x²+11xy−55xz−11y²+65yz−54z²=0, whose Hessian matrix has determinant −2730, while q takes the values −330 and 66 at the remaining points (3:10:1) and (7:6:1). The strict transform Q=2H−E₀−E₁−E₂−E₄−E₅−E₆−E₈ of the conic has Q²=−3 and D·Q=−1, and D²=0. For P=3D−Q, P²=3 and H·P=7. For every positive integer m, H·(K_S−mP)=−3−7m<0 with H nef, so K_S−mP is not effective and h²(S,mP)=0 by Serre duality, and Riemann–Roch gives h⁰(S,mP)≥χ(𝒪_S(mP))=1+½(m²P²−mP·K_S)=(3/2)m²+O(m); so P is big, and multiplication by the section defining mQ injects H⁰(S,mP) into H⁰(S,3mD), so D is big. Reverse the bigness assertion for this input: the implication from D²=0 to non-bigness requires D nef, and D·Q=−1. The non-del-Pezzo, non-Fano and non-weak-del-Pezzo assertions remain true, with these intersection reasons. The intended nef, square-zero, non-big anticanonical fixture is the blowup S′ of the nine points (i:1:i³), 1≤i≤9: the strict transform D′=−K of E:X³−Y²Z=0 is an integral curve with D′²=0, hence nef, having nonnegative intersection with every other integral curve and zero with itself, and h⁰(S′,nD′)=1 for every n≥0. For n>0 a section is a form F of degree 3n vanishing to order at least n at each marked point; F(t,1,t³) has degree at most 9n and zero coefficient of t^{9n−1}, since no monomial X^aY^bZ^c with a+b+c=3n has a+3c=9n−1, whereas a nonzero restriction would be c((t−1)(t−2)⋯(t−9))^n, c≠0, with coefficient −45nc of t^{9n−1}. So F vanishes on E and is divisible by X³−Y²Z; as E is smooth at each marked point, division lowers every required multiplicity by one, and induction gives F=c(X³−Y²Z)^n, which proves non-bigness without a genericity condition.

**del Pezzo root system** ([del_pezzo.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/del_pezzo.sage)). The final root-system assertion applies the finite types A₁+A₂, A₄, D₅, E₆, E₇, E₈ to the whole Picard lattice, but in I_{1,r}, r≥3, the vectors v_t=tH−tE₁−E₂−E₃, t∈ℤ, are infinitely many of square −2, with K·v_t=2−2t. The finite system requires the distinguished canonical class and the equation K·α=0. For 3≤r≤8, α₀=H−E₁−E₂−E₃ and α_i=E_i−E_{i+1}, 1≤i≤r−1, form an integral basis of K^⊥: if aH+Σb_iE_i is orthogonal to K then Σb_i=−3a, and subtracting aα₀ leaves an exceptional-coordinate vector with coefficient sum zero, generated by the α_i. Their Gram matrix is the negative Cartan matrix of exactly the listed types, and since K²=9−r>0 in the Lorentzian Picard lattice, K^⊥ is negative definite and its square −2 vectors form the finite root system. These are root classes, not effective (−2)-curves, which on an ample-anticanonical surface would have (−K)·C=0.

**Linear systems on a K3 surface** ([linear_systems.sage, section 5](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/linear_systems.sage)). Section 5 asserts a section count and a degree-two map for a curve class C merely satisfying C²=2g−2>0; the Fermat quartic gives counterexamples. Let H be its hyperplane class and, for α⁴=β⁴=−1, R the line u=αv, s=βw on it: H²=4, H·R=1 and R²=−2 by adjunction. Put L=2H+R and C=2H+3R=L+2R. The hypersurface restriction sequence gives h⁰(2H)=10 and h¹(2H)=0; since 𝒪_R(L) has degree 2−2=0 on R≅ℙ¹, the sequence 0→𝒪(2H)→𝒪(L)→𝒪_R→0 gives h⁰(L)=11 and a surjective restriction to H⁰(𝒪_R). Since C·R=−4 and (C−R)·R=−2, every divisor in |C| contains 2R, so multiplication by its equation gives H⁰(L)≅H⁰(C): C²=10=2·6−2, but h⁰(C)=11, not 6+1=7, and as Riemann–Roch gives χ(C)=7 and h²(C)=0, h¹(C)=4; the asserted automatic vanishing is false. The complete system |L| is base-point-free: off R use the sections of the very ample 2H multiplied by the equation of R, and on R the surjective restriction to 𝒪_R. Its morphism contracts R, the restriction of L to R being trivial, and is injective off R, where the subsystem recovers the 2H embedding; so it is birational onto its image and not very ample, and failure of very ampleness does not imply degree two. For the positive specimens H and 2H assert h⁰(H)=4, dim|H|=3, h⁰(2H)=10 and dim|2H|=9, both very ample, the 2H image having degree (2H)²=16; the source's explanation h⁰(2H)=11 is incorrect. For a big and nef K3 line bundle the section formula follows from vanishing, but base-point-freeness needs further hypotheses, and a base-point-free system can contract (−2)-curves ([Huybrechts, Lectures on K3 Surfaces, §2.3, Proposition 3.1 and Remark 3.8](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=29)).

**Cusp resolution** ([blowups.sage L216–237](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/blowups.sage#L216-L237)). For C: f=y²−x³=0, blow up the ambient smooth surface and write E_j for the exceptional curve of the jth blowup and for its later strict transforms. One blowup resolves the curve: in the chart y=xu, f=x²(u²−x) with smooth strict transform C₁:x=u², and in the chart x=yv the strict transform 1−yv³=0 of f=y²(1−yv³) is smooth with no point on y=0. The singular locus of C₁ is empty, so the source's intermediate node, an A₁ point, and its proposed blowup center are false, and the ordinary resolution of the curve takes one blowup. Embedded resolution of the reduced total transform is a separate notion, whose minimal sequence of point blowups has length three. After blowup 1, C₁ is tangent to E₁:x=0 at (x,u)=(0,0). Blowup 2 of that point gives, in the chart x=uv, f=u³v²(u−v): E₂:u=0, E₁:v=0 and C₂:u=v are smooth with three distinct tangent lines through one point, which is not SNC, since SNC on a surface permits at most two components through a point; the other chart adds no further non-SNC point. Blowup 3 of the triple point gives, in the charts u=a,v=ab and u=cd,v=d, f=a⁶b²(1−b) and f=c³d⁶(c−1); E₃ meets E₁, C₃ and E₂ transversely at the three distinct directions [u:v]=[1:0],[1:1],[0:1], there are no further intersections among these strict transforms near the exceptional locus, and away from it the cusp was smooth, so the reduced total transform is SNC. Then div(π*f)=C₃+2E₁+3E₂+6E₃, E₁²=−3, E₂²=−2 and E₃²=−1, each exceptional self-intersection starting at −1 and decreasing by one for every later blowup centered on that curve, and E₁·E₃=E₂·E₃=C₃·E₃=1 at three distinct points, with no other pairwise intersections among these four components. Assert the selected resolution notion with these maps and centers.

**Singular loci and Jacobian schemes** ([singular_curves.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/singular_curves.sage), [affine_varieties.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/affine_varieties.sage)). For the affine example X=V(x²−y²) the Jacobian ideal is (x,y), so Sing(X)=Spec ℂ is a smooth zero-dimensional scheme, and the assertions that this locus is intrinsically singular are false: the local ring of the curve at its origin has dimension one and a two-dimensional cotangent space, so the origin is a singular point of X, whereas the local ring of the singular locus is the regular field ℂ. The same distinction corrects the nodal cubic's `N_sing.is_smooth()` assertion: its Jacobian singular scheme is one reduced point. For the cusp y²=x³ the Jacobian scheme is Spec ℂ[x]/(x²), while its reduced support is one smooth point. Specify the reduced locus or the Jacobian scheme; neither makes every object supported at a singular point intrinsically singular.

**Normalizations of the nodal and cuspidal cubics** ([singular_curves.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/singular_curves.sage), [affine_varieties.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/affine_varieties.sage)). The displayed projective formula of section 6 has coordinates of different degrees and defines no morphism from ℙ¹. For the specified nodal cubic use ν_N([s:t])=[t(s²+t²):s(s²+t²):t³]: its coordinates have degree three and no common zero, the middle one being nonzero when t=0 and the last when t≠0, and y²z=s²t³(s²+t²)²=x²(x−z). On x≠0 its rational inverse is s/t=y/x, so it is birational; its fibres are finite, and a proper quasi-finite morphism is finite, so, ℙ¹ being normal, it is the normalization, and the node has exactly the two preimages s/t=±i. For the cusp the corresponding map ν_C([s:t])=[s²t:s³:t³] is likewise a finite birational morphism, and the cusp has the single preimage s=0. These counts concern normalization fibres, not exceptional curves of a surface resolution.

**Dualizing and normalization invariants of plane curves** ([singular_curves.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/singular_curves.sage), [affine_varieties.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/affine_varieties.sage)). The source's rational-normalization arrays do not compute the coherent and dualizing invariants of the singular projective curves themselves. For an integral plane curve C of degree d, singular or not, h¹(C,𝒪_C)=p_a(C)=(d−1)(d−2)/2, by 0→𝒪_{ℙ²}(−d)→𝒪_{ℙ²}→𝒪_C→0, and ω_C≅𝒪_C(d−3), by applying ℋom(−,ω_{ℙ²}) and the dualizing adjunction formula for a Cartier divisor ([Stacks, Lemma 53.9.3](https://stacks.math.columbia.edu/tag/0BYA); [Dolgachev, Classical Algebraic Geometry, §4.2.4, p. 187](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/CAG.21.pdf#page=199)). So the nodal and the cuspidal cubic have h¹(𝒪_C)=1, ω_C≅𝒪_C, h⁰(ω_C^{⊗m})=1 for m≥1 and ω_C of Iitaka dimension 0, and an integral rational nodal sextic has h¹(𝒪_C)=10, ω_C≅𝒪_C(3) of degree 18, h⁰(ω_C^{⊗m})=10 for m=1 and 18m−9 for m≥2, since Riemann–Roch and Serre duality give h¹(ω_C^{⊗m})=h⁰(ω_C^{⊗(1−m)})=0 for m≥2, and Iitaka dimension 1. Each normalization C̃≅ℙ¹ has h¹(𝒪_{C̃})=0, h⁰(ω_{C̃}^{⊗m})=0 for m≥1 and Kodaira dimension −∞. The existing values hold as normalization invariants, not as the dualizing invariants of C: compute both sets exactly and do not interchange them. Topologically a rational curve with δ ordinary nodes is S² with δ disjoint pairs of points identified, homotopy equivalent to S²∨S¹∨⋯∨S¹ with δ circles: the nodal cubic has Betti numbers (1,1,1) and the rational ten-nodal sextic (1,10,1), unlike ℙ¹. The cusp normalization is a continuous bijection from a compact space to a Hausdorff space, hence a homeomorphism, so the cuspidal cubic has Betti numbers (1,0,1) although h¹(𝒪_C)=1; no single smooth-variety Hodge-diamond rule identifies all these invariants on singular curves.

**Singularities of a rational sextic** ([singular_curves.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/singular_curves.sage), [affine_varieties.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/affine_varieties.sage)). The valid formula is p_a(C)−g(C̃)=Σ_{p∈Sing C}δ_p, from the normalization sequence 0→𝒪_C→ν_*𝒪_{C̃}→Q→0 with length Q_p=δ_p; for an integral rational sextic it gives Σδ_p=10, so the inference of ten nodes in section 3 is false. The counterexample is C: Y⁵Z=X⁶ with ν([s:t])=[s⁵t:s⁶:t⁶], which has no common zero and, in the affine chart Z=1, the rational inverse Y/X on XY≠0, so C is rational. Its only singular point is [0:0:1], the point [0:1:0] at infinity being smooth since F_Z=Y⁵≠0 there; its completed local ring is ℂ[[u⁵,u⁶]], and the semigroup generated by 5 and 6 misses 1, 2, 3, 4, 7, 8, 9, 13, 14, 19, so δ=dim_ℂ(ℂ[[u]]/ℂ[[u⁵,u⁶]])=10, with one unibranch cusp and no nodes. The separate ten-node assertion for the displayed Coble sextic is unchanged.

**Du Val surface inputs** ([singular_curves.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/singular_curves.sage), [affine_varieties.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/affine_varieties.sage)). Section 8 invokes the Du Val surface theorem but passes the plane curves `cuspidal_cubic`, `nodal_cubic`, `C_D4` and `C_E6`. A resolution of an integral curve by a smooth curve is its finite normalization, whose exceptional fibres are zero-dimensional and so cannot be configurations of exceptional ℙ¹'s of self-intersection −2; an embedded resolution of a plane curve is a morphism of ambient surfaces, with different exceptional curves and multiplicities, given for the cusp in the cusp resolution entry above. Pass the surfaces in 𝔸³ over ℂ: A_n: uv=x^{n+1}; D_n, n≥4: z²+x^{n−1}+xy²=0; E₆: z²+x³+y⁴=0; E₇: z²+x³+xy³=0; E₈: z²+x³+y⁵=0, whose minimal resolutions have exactly the intended negative-Cartan exceptional configurations ([Reid, The Du Val singularities, Table 1 and §1.5](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf)). For A₁ the resolution of the quadratic cone is the total space of 𝒪_{ℙ¹}(−2), whose zero section is one (−2)-curve. For A₂ blow up the origin of uv=x³: in the x chart u=xa, v=xb the strict transform ab=x is smooth with exceptional divisor ab=0; in the u chart x=uc, v=ud it is d=uc³, also smooth; the v chart is symmetric. The exceptional divisor is the projectivized tangent cone uv=0 in ℙ², two lines meeting once, transversely, in the first chart, and the blowup is crepant, the ambient canonical divisor gaining 2E and the strict transform of the multiplicity-two hypersurface subtracting 2E, so adjunction gives each line self-intersection −2: one blowup gives the A₂ graph, in the correct dimension, and two separate blowups are not required for this surface. Keep the plane-curve Milnor-fibre tests of section 5: for an isolated hypersurface singularity of complex dimension d the Milnor fibre is a wedge of μ spheres S^d ([Milnor, Singular Points of Complex Hypersurfaces, Theorems 6.5 and 7.2](https://press.princeton.edu/books/paperback/9780691080659/singular-points-of-complex-hypersurfaces)), circles for the plane curves and two-spheres for the surface replacements; adding z² preserves μ, its Jacobian quotient setting z=0.

**Cycles of rational curves** ([singular_curves.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/singular_curves.sage), [affine_varieties.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/affine_varieties.sage)). For a connected nodal curve with normalization components of genera g_v and dual graph Γ, the normalization sequence gives p_a(C)=Σg_v+b₁(Γ), so a cycle of n rational components with n nodes has arithmetic genus one, and for n≥2 its graph is Ã_{n−1}, not Ã_n: the triangle is Ã₂ and the two-edge banana Ã₁. A cycle of (−2)-curves has negative semidefinite intersection matrix, the sum Z of its components having Z²=0, so it is not the exceptional divisor of a resolution of an isolated normal surface singularity, whose intersection form is negative definite: on projective compactifications the pullback M of an ample divisor from the target has M²>0 and M·Z=0, and by the Hodge index theorem Z²=0 makes Z numerically trivial, impossible for a nonzero effective divisor on the smooth source. Cyclic rational configurations occur in other singularity resolutions with different self-intersections, but the claimed extended-Cartan (−2) configuration is a fibre configuration, not an entry of the Du Val classification. Replace the inconsistent two-fibre and two-line suggestions by the projective banana V(z(xy−z²)): the line z=0 and the smooth conic xy−z²=0, each isomorphic to ℙ¹, meet transversely exactly at [1:0:0] and [0:1:0], realizing the two-component, two-node, genus-one tests.

**Family fibres and sections** ([families.sage L30–66](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/families.sage#L30-L66), [L219–249](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/families.sage#L219-L249)). The Legendre fibre at t=1 is nodal, not cuspidal: with u=x−1, y²=(1+u)u² has tangent cone y²−u². Keep both nodal fibres at t=0 and t=1, with their singular points and their different based loops. For the cusp smoothing x³−y²+t=0, (x,y)=(0,0) is not a section over the affine t-line: substitution gives t=0. Reject it. A section specializing to the cusp exists after the base change t=s²: x=0, y=s is a section of the pullback family, not of the original one. The point at infinity of the projective completion is distinct from an affine point.

**Type II K3 degeneration** ([families.sage, section 2](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/families.sage)). Section 2 specializes a⁴+b⁴+c⁴+d⁴+t(a²b²+c²d²) at t=0 and asserts a singular fibre and nonidentity local monodromy. Its central fibre is the smooth Fermat quartic, whose four partial derivatives vanish together only at the zero vector; smoothness is open and properness gives a disc about 0 over which the family is smooth, so its integral cohomology local system extends across the disc and the monodromy about 0 is the identity: this equation is no Type II degeneration. Also h^{1,1}=20 for every smooth K3 fibre; a jump in Picard number is not a jump in this Hodge number. The replacement is 𝒳: q₁q₂+tf=0 in ℙ³×𝔸¹_t, with q₁=a²+b²+c²+d², q₂=a²+2b²+3c²+4d² and f=a⁴+b⁴+c⁴+d⁴. Its central fibre is Q₁∪Q₂, with Q_i=V(q_i) smooth rational quadrics meeting in the smooth genus-one curve E=V(q₁,q₂): a dependence between the gradients would force every nonzero coordinate to have the same coefficient among 1, 2, 3, 4, hence only one nonzero coordinate, contradicting q₁=0, and the genus follows by adjunction for a smooth complete intersection of two quadrics. Z=V(q₁,q₂,f) is sixteen distinct points with transverse intersection: with (A,B,C,D)=(a²,b²,c²,d²), the line A+B+C+D=A+2B+3C+4D=0 is (u+2v,−2u−3v,u,v), on which f becomes 6u²+16uv+14v², of discriminant −80, with two distinct roots in ℙ¹ at neither of which a coordinate vanishes, and coordinate squaring on the projective coordinate torus is étale of degree eight, so f restricted to E vanishes simply at sixteen points. The member f=0 of the pencil at parameter infinity is smooth, so the pencil has smooth general member, and on a small disc about t=0 with no other singular fibre every noncentral fibre is a smooth quartic K3 surface. The total space over this disc is singular only at Z: away from E one of q₂dq₁ and q₁dq₂ is nonzero, on E∖Z the derivative in t is nonzero, and at a point of Z, u=q₁, v=q₂, w=f are local analytic coordinates after local trivializations, in which the equation is uv+tw=0. Blow up the ideal sheaf locally generated by (q₁,t), which is globally defined, q₁ giving an ideal sheaf through 𝒪(−2) and t a second generator; away from Z the ideal is invertible, so the blowup is an isomorphism there, and at a double point its charts u=tα, w=−αv and t=uβ, v=−βw are smooth, with coordinates (t,α,v) and (u,β,w), the central fibre being uβ=0 in the second chart and the first chart covering the remaining part of one component: a small resolution, with one exceptional ℙ¹ over each double point and no exceptional divisor. The resolved central fibre is Q̃₁∪Q₂ with Q̃₁=Bl_ZQ₁, smooth rational surfaces meeting transversely along the smooth elliptic curve E, which has self-intersection 8−16=−8 on Q̃₁ and 8 on Q₂; the product of its two normal bundles is trivial, both being 𝒪_E(2H) before the blowup and 𝒪_E(Z)=𝒪_E(4H), Z being the divisor of f restricted to E. The family is flat, being torsion-free over the smooth one-dimensional base, adjunction gives ω_{𝒳/Δ}≅𝒪_𝒳, and the small resolution is crepant, being an isomorphism in codimension one, so the resolved family has trivial relative canonical bundle and reduced SNC central fibre: a Type II Kulikov degeneration. Its monodromy T on H² satisfies (T−I)²=0 and T≠I, equivalently log T≠0 and (log T)²=0, by the equivalence of central-fibre type and nilpotency index in [Huybrechts, Lectures on K3 Surfaces, Theorems 6.5.2–6.5.3](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=122), whose hypotheses the charts above verify. Type III has a two-dimensional dual complex homeomorphic to S², not a chain of rational surfaces as the source's introductory description suggests.

**Elliptic Lefschetz fibration** ([families.sage, section 5](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/families.sage)). The equation sY²Z−X(X−Z)(X−tZ)=0 of section 5 is not bihomogeneous in [s:t], having terms of parameter degrees zero and one, so it defines no subvariety of ℙ²×ℙ¹. Use the projective Weierstrass family Y²Z=X³−3XZ²+τ⁶Z³ on the chart s=1 of ℙ¹_{[s:t]}, τ=t/s, and Y′²Z′=X′³−3r⁴X′Z′²+Z′³ on the chart r=s/t, glued by [X′:Y′:Z′]=[r²X:r³Y:Z], r=τ^{−1}, which also glues the section [0:1:0]; equivalently A=−3s⁴ and B=t⁶ with fundamental line bundle 𝒪_{ℙ¹}(1). Its discriminant Δ=−16(4A³+27B²)=432(4s¹²−t¹²) has twelve simple zeros, τ¹²=4 on the affine chart, and does not vanish at s=0. For τ⁶=2 the fibre y²=(x−1)²(x+2) is singular at (1,0), and for τ⁶=−2 the fibre y²=(x+1)²(x−2) at (−1,0); each is an irreducible nodal cubic, whose quadratic part y²−3ε(x−ε)² at x=ε, ε=±1, has distinct linear factors. The total surface is smooth at each critical point, its τ-derivative being −6τ⁵≠0, and its local projection is a complex Morse singularity; it is smooth along the section at infinity, where the Z-derivative is nonzero; and all other fibres, including r=0, are smooth. So this is a proper elliptic Lefschetz fibration with an actual global section and one node in each of twelve singular fibres, flat by its constant plane-cubic Hilbert polynomial or by the nonzero-divisor criterion over a smooth base curve. A smooth elliptic fibre has Euler characteristic 0 and a nodal cubic 1, its normalization being ℙ¹ with two points identified, so additivity over the smooth base stratum and the twelve singular fibres gives χ_top(ℰ)=12, the exact nodal-fibre count and Euler characteristic intended in section 5.

**Cuspidal period ratio** ([families.sage, section 7](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/families.sage)). The existing correction of the cuspidal monodromy of y²=x³−t on [#9](https://github.com/dzackgarza/cas-dsl/issues/9) still applies; independently, section 7 asserts that the period ratio of this family tends to infinity, which is false. After the base change t=s⁶, x=s²X and y=s³Y identify every nonzero fibre with Y²=X³−1, and dx/y=s^{−1}dX/Y along each fibre, so both basis periods are multiplied by the same factor and their ratio is constant for a transported basis on this cover: j=0 throughout and does not approach j=∞. For a proper elliptic curve use the projective completion Y²Z=X³−tZ³ with identity section [0:1:0]; the affine equation omits this point, its smooth affine fibres are punctured elliptic curves, and the plane-projective arithmetic-genus formula belongs to the completion, not to an unspecified invariant of the affine open.

**Enriques covering involution** ([automorphisms.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/automorphisms.sage)). Over ℂ, let ι be the deck involution of the K3 cover X→Y of an Enriques surface. The asserted trace 22−2 on H² and the explanation that ι fixes all of H^{1,1} are false. As ι is fixed-point-free its Lefschetz number is zero, and since H¹=H³=0 on a K3 surface and ι acts as 1 on H⁰ and H⁴, 0=1+Tr(ι*|H²(X,ℚ))+1, so the trace is −2 and the +1 and −1 eigenspaces in the 22-dimensional H² have dimensions 10 and 12. The holomorphic two-form is anti-invariant, since an invariant one would descend through the étale cover to a nonzero two-form on Y, contradicting p_g(Y)=0, and so is its complex conjugate; hence the +1 and −1 eigenspaces in H^{1,1}(X) both have dimension 10. Keep the source's Lefschetz number zero with these traces.

**Kummer involution** ([automorphisms.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/automorphisms.sage)). Negation on an abelian surface A becomes the identity on A/{±1}, and its induced map on the minimal resolution Km(A) is the identity, being so on a dense open set; it cannot give the asserted eight-point fixed locus. Use instead a∈A[2]∖{0} and τ_a(x)=x+a: since a=−a, τ_a commutes with negation and descends to an involution τ̄_a of the quotient and of Km(A). For a smooth quotient point, τ̄_a([x])=[x] if and only if x+a=−x, that is 2x=a, which has exactly sixteen solutions, multiplication by two on the complex two-dimensional torus having kernel (ℤ/2)⁴; none is two-torsion, and negation pairs them without fixed points, so there are exactly eight fixed smooth quotient points. Translation permutes the sixteen quotient nodes by p↦p+a without fixing one, so no further fixed point lies on an exceptional curve. τ̄_a is symplectic, translation preserving the translation-invariant two-form, whose descent extends over the Kummer resolution. Near each fixed point the quotient action is v↦−v, translation taking a neighborhood of x to one of −x that negation identifies back, so the fixed points are nondegenerate. Its Lefschetz number is 8, its trace on H² is 6 and its +1 and −1 eigenspaces have dimensions 14 and 8.

**Automorphisms of quartic K3 surfaces** ([automorphisms.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/automorphisms.sage)). For a smooth quartic F=0 and a linear transformation g with F∘g=cF, the residue two-form satisfies g*ω=(det g/c)ω: the numerator Σ(−1)^ix_idx₀∧⋯∧dx̂_i∧⋯∧dx₃ transforms by det g, the denominator by c, and residue commutes with pullback. On the Fermat quartic X₄: u⁴+v⁴+s⁴+w⁴=0 the proposed diag(1,ζ₃,1,1) is not an automorphism: at (α:1:0:0), α⁴=−1, the transformed equation has value ζ₃−1≠0. The replacements retaining the intended orders are: diag(1,i,1,1), of order four and character i, whose fixed locus is the smooth genus-three plane quartic v=0, the other fixed projective eigenspace (0:1:0:0) not lying on X₄; the nonsymplectic involution diag(1,1,1,−1), whose fixed locus is exactly the smooth plane quartic w=0, the remaining coordinate eigenpoint not lying on X₄; the symplectic involution diag(−1,−1,1,1), whose projective eigenspaces, the lines u=v=0 and s=w=0, each meet X₄ in four distinct points, so that its fixed locus is eight points without an unspecified automorphism constructor; and, of order three, X₃: u³v+v⁴+s⁴+w⁴=0 with σ(u:v:s:w)=(ζ₃u:v:s:w). X₃ is smooth, since vanishing of all four partial derivatives forces s=w=0, then u²v=0 and u³+4v³=0, hence u=v=0, so it is a K3 surface by quartic adjunction and H¹(𝒪_{X₃})=0; σ has order three and character ζ₃, and its fixed locus is the smooth genus-three plane quartic u=0 and the isolated point (1:0:0:0), of Euler characteristic −3, so its trace on H² is −5. These fixed loci belong to the specified examples, not to all nonsymplectic automorphisms of the same order: the Enriques covering involution is a fixed-point-free nonsymplectic involution, and an order-three nonsymplectic automorphism can have exactly three isolated fixed points and no fixed curve, the pair (n,k)=(3,0) of isolated points and fixed curves being given and realized in [Artebani–Sarti, Non-symplectic automorphisms of order 3 on K3 surfaces, Table 1 and Theorem 3.3](https://arxiv.org/pdf/0801.3101); so the universal fixed-curve assertions of the source are false. The source's definition for composite order needs the word purely, since a nonsymplectic automorphism of order n need not act by a primitive nth root of unity: on X₄, g=diag(i,−i,−1,1) has order four and character −1, while g²=diag(−1,−1,1,1) is symplectic, so g is nonsymplectic but not purely nonsymplectic.

**Automorphism group of the Fermat quartic** ([automorphisms.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/automorphisms.sage)). For F=u⁴+v⁴+s⁴+w⁴, the group preserving the hyperplane polarization is Aut(X₄,𝒪_{X₄}(1))=(μ₄⁴/μ₄)⋊S₄, of order 1536, and it is the whole polarized group: such an automorphism acts on H⁰(X₄,𝒪(1)) and so extends to a projective linear transformation g with F∘g=cF; the Hessian determinant of F is a nonzero constant times (uvsw)², so by the Hessian transformation formula g preserves the union of the four coordinate hyperplanes and is monomial; its nonzero entries a_j satisfy a_j⁴=c, so after a common scalar they are fourth roots of unity, and dividing by common scalars gives the displayed group. Its two-form character is surjective onto μ₄, so its symplectic kernel has order 1536/4=384. The full group Aut(X₄) is infinite, so the asserted full-group finiteness is false. With NS(X₄)≅U⊕E₈(−1)^{⊕2}⊕⟨−8⟩^{⊕2}, a primitive isotropic generator of U, made nef by reflections in effective (−2)-curves, is the class of an elliptic pencil by the K3 elliptic-pencil criterion, and the other generator of U has intersection one with it, so the fibration has a section, its effective representative having a horizontal component of degree one. The orthogonal complement of the fibre class modulo the fibre class is E₈(−1)^{⊕2}⊕⟨−8⟩^{⊕2}, whose vectors of square −2 lie in the E₈(−1) factors and span rank 16, the rank of the fibre root lattice: by Riemann–Roch one sign of each such root is effective, intersection zero with the nef fibre makes all its components vertical, and conversely the components of reducible fibres are such roots modulo the fibre. Shioda–Tate gives rank MW=20−2−16=2, and fibrewise translation by a nontorsion section has infinite order and extends to the smooth minimal elliptic K3 surface. The lattice, the elliptic-pencil criterion and the Shioda–Tate formula are in [Huybrechts, Lectures on K3 Surfaces](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), §§3.2.6, 2.3 and 11.3 respectively, and §15.3, Example 3.2 records this infinitude; the general maximal-Picard-rank result is Shioda–Inose, On singular K3 surfaces (1977), Theorem 5. Mukai's theorem concerns finite subgroups of the symplectic automorphism group, which embed in M₂₃ with at least five orbits on its standard 24-point set; it does not make the full symplectic automorphism group finite ([Brandhorst–Hofmann, Finite subgroups of automorphisms of K3 surfaces, Theorem 1.1](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/finite-subgroups-of-automorphisms-of-k3-surfaces/8554D829F71416839B2E89BEB18E5B46)). The finite enumeration of the original fixture applies to the displayed polarized group or a specified finite subgroup.

**Projectivity of complete smooth fans** ([toric.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/toric.sage)). The opening fan characterization of toric.sage needs a further condition to reconstruct the smooth projective toric varieties: a complete smooth fan gives a smooth proper toric variety, and projectivity additionally requires a strictly convex rational piecewise-linear support function, linear on each cone, which an integer multiple makes integral; equivalently the fan is the normal fan of a lattice polytope ([Fujino–Sato, Lemma 2.7](https://www.math.kyoto-u.ac.jp/~fujino/toric-projectivity09.pdf#page=5)). The negative test is [Fujino–Sato, Example 4.1](https://www.math.kyoto-u.ac.jp/~fujino/toric-projectivity09.pdf#page=7) in N=ℤ³, with primitive rays v₁=(1,0,0), v₂=(0,1,0), v₃=(0,0,1), v₄=(−1,−1,−1), v₅=(−1,−1,0), v₆=(0,−1,−1), v₇=(−1,0,−1) and maximal cones 123, 127, 136, 167, 235, 257, 356, 456, 457, 467, by ray indices. It refines the complete fan of ℙ³ on v₁,…,v₄, where v₅=v₃+v₄, v₆=v₁+v₄ and v₇=v₂+v₄: it keeps 123 and subdivides 124 into 127, 167, 467, 134 into 136, 356, 456, and 234 into 235, 257, 457. On the affine plane taking value one on the three original primitive rays of a subdivided cone, the new rays meet its triangle at midpoints of two edges, the three smaller triangles partition it, and the subdivisions agree on shared faces, so the cones form a fan with support ℝ³. The determinants of the ten triples, in the displayed order, are 1, −1, 1, 1, −1, −1, 1, −1, 1, −1, so every maximal cone is generated by a lattice basis. The fan is not projective: an ample line bundle would give, after a sufficiently large power, a torus-eigenvector section with effective divisor D=Σd_iD_i, and the relations v₁+v₅=v₃+v₆, v₂+v₆=v₁+v₇ and v₃+v₇=v₂+v₅, in each of which the right pair spans a cone and the left pair does not, would require by strict convexity d₁+d₅>d₃+d₆, d₂+d₆>d₁+d₇ and d₃+d₇>d₂+d₅, the primitive-relation inequalities of Fujino–Sato, Lemma 2.9, whose sum is 0>0. Keep all the projective-space and Hirzebruch-surface positive examples.

**Torus orbits of ℙ(1,1,2)** ([toric.sage L119–133](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/toric.sage#L119-L133)). Over ℂ the torus orbits are the loci of the seven nonempty supports of (x:y:z), of dimensions 2,1,1,1,0,0,0, corresponding to the zero cone, the three rays and the three two-dimensional cones of the fan ([Cox–Little–Schenck, Toric Varieties, Theorem 3.2.6](https://pi.math.cornell.edu/~tsh/cornell-only/cox-little-schenck-toric.pdf)); the source count of 4 is false. Retain the dimensions, the closures and the cone–orbit correspondence; assert the three torus-fixed points separately from the orbit count, and keep the singular point specimen [0:0:1].

**Moment polytopes and polarizations** ([toric.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/toric.sage)). For a torus-invariant ample Cartier divisor D=Σa_ρD_ρ the polytope is P_D={m∈M_ℝ: ⟨m,v_ρ⟩≥−a_ρ for every ray ρ}; another linearization translates it by a lattice vector, and another ample line bundle can change its shape and size, so the abstract variety has no polarization-independent moment polytope. The standard polytopes of the file hold for these polarizations: (ℙⁿ,𝒪(1)) has Conv(0,e₁,…,eₙ) and n+1 sections; (ℙⁿ,𝒪(d)), d>0, has dConv(0,e₁,…,eₙ) and C(n+d,n) sections; (ℙ¹×ℙ¹,𝒪(a,b)), a,b>0, has [0,a]×[0,b] and (a+1)(b+1) sections, the characters being given by the homogeneous monomials, whose exponents satisfy m_i≥0 and Σm_i≤d on ℙⁿ and 0≤m₁≤a, 0≤m₂≤b on the product. The same ℙ¹×ℙ¹ has the unit square for 𝒪(1,1) and the 2-by-1 rectangle for 𝒪(2,1), with four and six lattice points. A default standard polarization of these constructors suffices when it is the polarization used in the calculation. Weighted projective spaces are toric because their open set with all coordinates nonzero is the quotient torus (𝔾_m)^{n+1}/𝔾_m and the coordinate-torus action extends to the whole space. Cyclic quotient singularities are no criterion of toricity for an arbitrary variety: a smooth elliptic curve has no non-cyclic quotient singularities but cannot contain 𝔾_m as a dense open set, which would make its function field rational and its genus zero. The existing weighted-projective examples are positive cases for the dense-torus reason.

**Top self-intersection on ℙ¹** ([projective_spaces.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/projective_spaces.sage)). The comment `Pic(PP^1) = ZZ*H, H^2 = 1` mixes the degree of a curve with a surface intersection number. On ℙ¹, deg H=1 and H²=0∈A²(ℙ¹)=0, since two distinct points represent H and have empty intersection; on ℙ² two general hyperplanes meet in one point, so deg H²=1, and in general n transverse hyperplanes in ℙⁿ meet in one point and n+1 have empty intersection. If the method `self_intersection()` is to return the top self-intersection in every dimension, its value one on ℙ¹ is deg H, with one factor, and must not be read as a bilinear Picard-lattice form.

**Cyclic covers and infinity** ([riemann_hurwitz.sage L99–124](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/riemann_hurwitz.sage#L99-L124)). For z^n=∏_{i=0}^{r−1}(x−i) the right side has valuation −r at infinity. A local equation z^n=u^m·(unit) gives gcd(n,m) points, each of ramification index n/gcd(n,m). Hence deg R=r(n−1)+n−gcd(n,r), not r(n−1), and 2g−2=−2n+deg R. For n∈{2,3,4} and r∈{2,4,6} the genera are 0,1,2 (n=2), 1,3,4 (n=3) and 1,3,7 (n=4); the source formula g=1+n(r−2)/2−r/2 holds exactly when n divides r, for example n=3, r=2 gives deg R=4+2 and g=1, not 0. Specify the function, the smooth projective model of the cover and the local exponents, and keep all nine cases with the corrected branch locus, deg R and genus. If total ramification at exactly the r listed points is intended, use z^n=∏_{j=0}^{r/2−1}(x−2j)/∏_{j=0}^{r/2−1}(x−(2j+1)), whose valuations are ±1 at those points and 0 at infinity; it is irreducible by the Eisenstein criterion at x=0, and the source formula holds for it. Keep the two constructions distinct.

**Branch cycles** ([riemann_hurwitz.sage L166–186](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/riemann_hurwitz.sage#L166-L186)). (123), (23) and (13) have deficits 2,1,1, total 4, so a connected degree-three cover of ℙ¹ with these cycle types and no other branch points has 2g−2=−6+4 and g=0, not 1. Under right-to-left composition their product in the displayed order is (132), not the identity. Fix the loop order and the composition convention, for example (132),(23),(13) for right-to-left composition, with genus 0. Keep the intended genus-one specimen as (123),(123),(123): product 1, transitive, deficits summing to 6. Check the product relation and transitivity of the actual tuple: (12),(12) on three sheets satisfies the product relation but gives a disconnected cover. Riemann–Hurwitz alone does not give existence ([Harbater, Riemann's Existence Theorem, §1, pp. 1–2](https://www2.math.upenn.edu/~harbater/RETppr.pdf#page=2)), and the source curve of the genus-one cover is not ℙ¹.

**Double covers of surfaces** ([riemann_hurwitz.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/riemann_hurwitz.sage)). Over ℂ, let T be a smooth projective surface, L a line bundle and s∈H⁰(T,L^{⊗2}) with smooth zero divisor B. The double cover is f:S=Spec_T(𝒪_T⊕L^{−1})→T with multiplication L^{−2}→𝒪_T given by s, locally w²=s; it is finite flat of degree two, and smooth, since over B the differential of s is nonzero and away from B the derivative 2w is nonzero ([Kollár, Families of varieties of general type, §1.88](https://web.math.princeton.edu/~kollar/book/modbook20170720-hyper.pdf#page=54), n=2). Finite pushforward is exact, so 𝒪_S pushes forward to 𝒪_T⊕L^{−1} and χ(𝒪_S)=χ(𝒪_T)+χ(L^{−1}), and surface Riemann–Roch gives χ(𝒪_S)=2χ(𝒪_T)+½L·(L+K_T)=2χ(𝒪_T)+B²/8+K_T·B/4. The source's coefficient 1/4 of B² is false: a sextic branch divisor on ℙ² has B²=36 and K_T·B=−18, so χ(𝒪_S)=2, where the printed formula gives the impossible value 13/2. The canonical bundle is ω_S≅f*(ω_T⊗L), so K_S²=2(K_T+L)², by adjunction for S as the hypersurface w²−s=0 in the total space of L, whose canonical bundle is pulled back from ω_T⊗L^{−1}, the equation being a section of the pullback of L²; and e(S)=2e(T)−e(B), by additivity of compactly supported Euler characteristic, the cover being unramified of degree two over T∖B and one-to-one over B. The line bundle and its square-root identification are part of the data of a double cover; B/2 in numerical formulas abbreviates L and constructs no square root of an arbitrary branch divisor.

**Smooth (4,4) branch curve** ([riemann_hurwitz.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/riemann_hurwitz.sage)). The expression (a⁴+b⁴)(c⁴+d⁴)+abcd has summands of bidegrees (4,4) and (2,2), so it defines no divisor of ℙ¹×ℙ¹. Use B: F=(a⁴+b⁴)c⁴+(a⁴+2b⁴)d⁴=0, of bidegree (4,4). It is smooth: its partial derivatives are 4a³(c⁴+d⁴), 4b³(c⁴+2d⁴), 4c³(a⁴+b⁴) and 4d³(a⁴+2b⁴); if all four coordinates are nonzero, the first two vanish together only if d=0; if a=0, then b≠0 and the equation forces c,d≠0, so F_c≠0, and likewise if b=0; if c=0 or d=0, the equation forces a,b≠0, so F_a≠0. With fibre classes F₁ and F₂, B=4F₁+4F₂, K_T=−2F₁−2F₂, B²=32 and K_T·B=−16. B is connected, since H¹(𝒪_T(−4,−4))=0 by Künneth, so 0→𝒪_T(−4,−4)→𝒪_T→𝒪_B→0 gives H⁰(𝒪_B)=ℂ, and adjunction gives 2g(B)−2=B·(B+K_T)=16, so g(B)=9. With L=𝒪_T(2,2) the double cover is smooth and connected, as also h⁰(𝒪_T⊕𝒪_T(−2,−2))=1 shows, with trivial canonical bundle and H¹(S,𝒪_S)=H¹(T,𝒪_T)⊕H¹(T,𝒪_T(−2,−2))=0 by Künneth; so it is a K3 surface with χ(𝒪_S)=2 and e(S)=2·4−(2−2·9)=24.

**Double plane branched over a smooth quartic** ([riemann_hurwitz.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/riemann_hurwitz.sage)). For the fixture B₄: u⁴+v⁴+w⁴=0 take L=𝒪_{ℙ²}(2). The cover S is smooth with K_S=f*(−H), −K_S=f*H and K_S²=2, and −K_S is ample, as the finite pullback of an ample line bundle and directly by Nakai–Moishezon, since (−K_S)²=2>0 and every integral curve C⊂S maps finitely onto a curve, so that (−K_S)·C=H·f_*C>0. So S is a del Pezzo surface of degree two, and the source's sentence denying the del Pezzo property is false; seven is the number of plane points blown up in a plane-blowup presentation, not the anticanonical degree. Also χ(𝒪_S)=2+½(2H)·(−H)=1, e(S)=2·3−(2−2·3)=10, and by the projection formula H⁰(S,−K_S)=H⁰(ℙ²,𝒪(1))⊕H⁰(ℙ²,𝒪(−1))≅ℂ³, so the complete anticanonical morphism is exactly this degree-two map to ℙ², not an embedding; this proves the degree-two exception to the embedding assertion of linear_systems.sage.

**Enriques K3 cover data** ([enriques_coble.sage L24–46, L62–80](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/enriques_coble.sage#L24-L80)). An empty branch divisor does not determine a double cover: the trivial bundle gives 𝒪_Y[t]/(t²−1)≅𝒪_Y×𝒪_Y over ℂ, a disconnected cover. For a smooth complex Enriques surface Y the canonical K3 cover is Spec_Y(𝒪_Y⊕ω_Y), from the nontrivial two-torsion bundle ω_Y and a trivialization ω_Y^{⊗2}≅𝒪_Y ([Reede, Remark 2.2](https://doi.org/10.1007/s10231-024-01437-z)); h⁰(𝒪_Y)=1 and h⁰(ω_Y)=0. Retain an actual Enriques specimen or a quantified construction with its hypotheses; supply the torsion bundle and its multiplication, the projection and the deck involution, and check connectedness, étaleness, the K3 property and the quotient. The trivial double cover is the distinguishing negative control. The invariant-lattice and Coble requirements remain.

**Coble sextic and its K3 double cover** ([enriques_coble.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/enriques_coble.sage)). The displayed sextic F, with coefficient 137 on x⁶, satisfies the hypotheses of the Coble assertions by an exact certificate rather than by assumption; [the comment](https://github.com/dzackgarza/cas-dsl/issues/9#issuecomment-7651562248) gives a sympy script that checks the identities below for precisely this coefficient array in exact rational arithmetic, without approximate roots. Its coefficient of x^{6−h−j}y^jz^h is entry j, counted from 0, of row h, for h=0,…,6: (137,−79,−244,−438,−279,−137,9), (−61,−423,−585,−606,−386,−54), (−134,−128,−395,−550,−256), (19,−61,−479,−385), (7,−212,−276), (−34,−97), (−13). For f(x,y)=F(x,y,1), the reduced lexicographic Gröbner basis of (f,f_x,f_y) over ℚ, with x>y, is {x−a(y),h(y)} with h squarefree of degree 10, and the Hessian determinant f_{xx}f_{yy}−f_{xy}², reduced after setting x=a(y), is coprime to h; so the affine singular scheme is ten distinct points with nondegenerate quadratic part, ordinary nodes. F, F_x, F_y and F_z at y=1, z=0 have no common root in x, and F(1,0,0)=137, so there is no singular point on z=0. F is irreducible over ℚ: f(x,0)=137x⁶−61x⁵−134x⁴+19x³+7x²−34x−13 reduces modulo two to q=x⁶+x⁵+x³+x²+1, and in 𝔽₂[x], q=(x²+x)(x⁴+x)+1 and x⁸+x≡1 mod q; as x⁴+x and x⁸+x contain every irreducible polynomial of degree 1, 2 or 3, q has no factor of degree at most three and is irreducible of degree six, so f(x,0) is irreducible over ℚ, and since the leading x-coefficient of f is the nonzero constant 137, both factors of a nontrivial factorization in ℚ[y][x] would keep positive x-degree at y=0. F is geometrically irreducible: k>1 components over ℚ̄ would have equal degrees by Galois transitivity, so k=2, 3 or 6; all singularities being ordinary nodes, distinct components are smooth where they meet, meet transversely and no three meet, so Bézout gives at least 3·4=12 nodes for k=3 and C(6,2)=15 for k=6, and for k=2 two conjugate cubics with nine intersection nodes and m self-nodes each give 9+2m nodes, never ten. Blowing up the ten nodes gives a smooth rational surface T in which the strict transform B is smooth, of normalization genus (6−1)(6−2)/2−10=0, so B≅ℙ¹, with K_T=−3H+E₁+⋯+E₁₀, B=6H−2(E₁+⋯+E₁₀)=−2K_T and B²=−4. There is no anticanonical section: a cubic through the ten nodes would share no component with the integral sextic C=V(F), so Bézout gives total intersection 18, whereas each node contributes at least two, giving at least 20; thus h⁰(T,−K_T)=0. The bi-anticanonical section is unique up to scalar: an effective B′ linearly equivalent to B has B′·B=−4, so contains B, and the residual effective divisor is linearly equivalent to zero, hence zero, since a nonzero effective divisor has positive intersection with an ample divisor; so |B|={B} and h⁰(T,−2K_T)=1. With L=𝒪_T(−K_T) and its section of L^{⊗2} cutting out B, the double cover S is smooth with trivial canonical bundle, H¹(S,𝒪_S)=H¹(T,𝒪_T)⊕H¹(T,ω_T)=0 by rationality of T and Serre duality, and connected, since H⁰(ω_T)=0 and H⁰(𝒪_T)=ℂ; so S is a K3 surface, with e(S)=2e(T)−e(B)=2(3+10)−2=24. The involution w↦−w has quotient T and fixed locus exactly the ramification curve, which maps isomorphically to B. This proves the Coble and covering assertions from the ten-node hypothesis without a genericity assumption.

**Stability of pointed nodal curves** ([stability.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/stability.sage)). Over ℂ, let C be a proper connected nodal curve with distinct marked smooth points p_i, and for each normalization component C_v let g_v be its genus and n_v the number of marked points on it plus preimages of all nodes, a self-node contributing two. Then the restriction of ν*ω_C(Σp_i) to C_v has degree 2g_v−2+n_v, since a dualizing differential at a node pulls back to differentials with simple poles at its two branches and opposite residues ([Deligne–Mumford, §1, p. 77](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1969c--IrredModCurves-Deligne-Numdam.pdf#page=4)). The log dualizing bundle is ample exactly when every such degree is positive and nef exactly when every one is nonnegative ([Stacks, Lemma 33.44.15](https://stacks.math.columbia.edu/tag/0AYQ)), so stability requires n_v≥3 when g_v=0, n_v≥1 when g_v=1 and nothing further when g_v≥2. These conditions give finite automorphism groups: a rational component fixing at least three points has finitely many automorphisms preserving its finite special-point set, an elliptic component with a nonempty special-point set has finite stabilizer, a component of genus at least two has finite automorphism group, and permutations of components and special points add only a finite extension; conversely an insufficiently marked rational component or an unmarked smooth elliptic curve has a positive-dimensional automorphism group. The source's criterion mentions only rational components, which misses the unmarked elliptic case, and its condition that a component meet the rest of the curve misses self-nodes. The self-node test is C: x²y²+y²z²+z²x²=0 in ℙ², with exactly three ordinary nodes, at the coordinate points, by its partial derivatives and nondegenerate quadratic terms there; on the coordinate torus the quadratic Cremona map identifies it birationally with the smooth conic U²+V²+W²=0, and no coordinate line is a component, so C is integral and rational, with six node preimages on its normalization. It has no other component to meet but is stable, since adjunction gives the ample ω_C=𝒪_C(1), consistent with −2+6=4 on its normalization.

**Automorphisms of the triangle and of elliptic curves** ([stability.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/stability.sage)). For the triangle of three projective lines as an abstract nodal curve, Aut⁰(C_tri)≅(𝔾_m)³: placing the two node preimages of each normalized component at 0 and ∞, the independent multiplications t_i↦a_it_i fix both branch points and descend through the gluing, with no relation among the a_i, and conversely a connected family of automorphisms fixes the finite sets of components and nodes and so has this form. The torus (𝔾_m)² is instead the connected group induced by projective transformations of the plane: a transformation preserving the three coordinate lines is monomial, and its diagonal subgroup has dimension two after dividing by common scalars. For a smooth unmarked elliptic curve E, ω_E≅𝒪_E is nef, but Aut⁰(E)=E is an abelian variety, not a reductive linear algebraic group, since a positive-dimensional proper variety cannot be affine while reductive groups are affine; so the source's proposed equivalence of a nef dualizing sheaf with a reductive automorphism group fails for its own unmarked elliptic fixture, and the numerical semistability condition tested there is the nonnegative-degree condition above. For the pointed curve E: y²=x³−1 with its point O at infinity, Aut(E,O)=μ₆, acting by (x,y)↦(u²x,u³y), u⁶=1: by pole orders at O an automorphism fixing O has x↦ax+b and y↦cy+dx+e with a,c≠0, and substitution into y²=x³−1 gives d=e=0 from the coefficient of y, then b=0 from the x² coefficient, and finally a³=c²=1, so (a,c)=(u²,u³) with u∈μ₆. A translation fixes O only if it is the identity, so torsion translations do not describe this pointed automorphism group.

**Hilbert polynomials need the polarization** ([stability.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/stability.sage)). For the plane quartic as embedded in the source, P_{C,𝒪_C(1)}(m)=4m+1−3=4m−2, not 12m−2, which is the polynomial after embedding by ω_C^{⊗3}=𝒪_C(3). For a stable unpointed curve of genus g the tricanonical bundle is very ample with vanishing H¹ ([Stacks, Lemma 53.25.3](https://stacks.math.columbia.edu/tag/0E8X); Deligne–Mumford, Theorem 1.2), and Riemann–Roch gives h⁰(ω_C^{⊗3})=5g−5 and P_{C,ω_C^{⊗3}}(m)=(6g−6)m+1−g=(6m−1)(g−1). Use the complete tricanonical embedding: the genus-three curve goes into ℙ⁹ with degree 12 and polynomial 12m−2, and the genus-two hyperelliptic curve into ℙ⁴ with degree 6 and polynomial 6m−1. The abstract curve constructor alone does not specify this polarization.

**slc and lc on a normal ambient surface** ([variety_pairs.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/variety_pairs.sage)). Over ℂ and with rational boundary coefficients, as in the source's ℚ-divisor convention, slc for a demi-normal pair (X,Δ) means that K_X+Δ is ℚ-Cartier and that (X̄,Δ̄+B̄) is lc, where B̄ is the conductor divisor on the normalization ([Kollár, Families of varieties of general type, Definition 1.85](https://web.math.princeton.edu/~kollar/book/modbook20170720-hyper.pdf#page=53)); if X is normal, the normalization is the identity and the conductor is zero, so (X,Δ) is slc if and only if it is lc. All the smooth ambient surfaces of variety_pairs.sage satisfy this equivalence, and a nodal boundary leaves the ambient surface normal, so it cannot create an "slc but not lc" example there. If D has ordinary nodes on a smooth surface X, (X,aD) is klt for 0≤a<1 and lc for a=1: blowing up a node once, with D′ the strict transform and E the exceptional curve, K_{X′}+aD′=π*(K_X+aD)+(1−2a)E, so the boundary on the resolution is aD′+(2a−1)E, with simple normal crossings and coefficients below one when a<1 and at most one when a=1, and further point blowups preserve these inequalities, the new boundary coefficient being the sum of the coefficients through the center minus one. In particular the fixture with coefficient 1/2 is klt, hence lc and slc, and its lc test has a definite positive answer.

**Coefficient 9/10 and a threshold crossing** ([variety_pairs.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/variety_pairs.sage)). On the smooth Fermat sextic surface S⊂ℙ³, the explicit smooth hyperplane section D=S∩{w=0} has K_S=2H and D∼H by adjunction. A smooth boundary has log canonical threshold one, the boundary component itself having discrepancy −a and the simple-normal-crossing calculation of the previous entry giving sufficiency for a≤1, so (S,aD) is stable for every 0≤a≤1, with K_S+aD=(2+a)H ample; at a=1/2 and at a=9/10 the pair is klt and stable, and the increase proposed in section 4 crosses no threshold for this specified divisor. The replacement realizing the intended stable-to-unstable change is (ℙ²,Δ_a), Δ_a=B+aC, with C: y²z=x³ and B: x⁴+y⁴+z⁴=0. The quartic B is smooth and avoids the cusp; on the cusp normalization [s:t]↦[s²t:s³:t³] its equation becomes s¹²+s⁸t⁴+t¹²=0, which has no zero at t=0, and q(u)=u¹²+u⁸+1 has no common zero with q′(u)=4u⁷(3u⁴+2), q being 1 at u=0 and 31/27 at u⁴=−2/3; so B meets C transversely in twelve distinct smooth points. The three point blowups resolving the cusp, as in the cusp resolution entry, the second centered on E₁ and the strict cusp and the third on E₁, E₂ and the strict cusp, have exceptional multiplicities 2, 3, 6 in the total transform of C and relative canonical coefficients 1, 2, 4, so the exceptional boundary coefficients on the final log resolution are 2a−1, 3a−2 and 6a−4. The resolved support has simple normal crossings, so all boundary coefficients are at most one exactly when a≤5/6, and for a>5/6 the last exceptional divisor has discrepancy below −1; away from the cusp B+C is simple normal crossing with coefficients 1 and a; and K_{ℙ²}+Δ_a=(1+3a)H is ample for every a≥0. Hence for 0≤a≤1, (ℙ²,B+aC) is stable exactly when a≤5/6: it is stable at a=1/2 and not lc, hence unstable, at a=9/10, with ampleness retained in both cases.

**Integral and rational divisors** ([variety_pairs.sage](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec/variety_pairs.sage)). A prime Weil divisor is an integral codimension-one subvariety and a Weil divisor a finite integer linear combination of prime Weil divisors; fractional multiples such as (1/2)L are ℚ-Weil divisors. On a smooth variety an integral Weil divisor is Cartier, while rational combinations are ℚ-Cartier and need not be integral Cartier divisors: (1/2)L on ℙ² has degree 1/2, whereas integral Cartier classes have integer degree. The assertions on the prime components and on the rational boundary need these distinct statements. For the three-component example of section 6, Δ=(1/3)L₁+(1/2)L₂+(1/4)Q∼(1/3+1/2+2/4)H=(4/3)H and K+Δ=−(5/3)H. Its SNC claim holds for the supplied equations: the two lines meet at [−3:1:2], which is not on Q since 9+1−4=6, and Q restricts to the two lines as 2y(y+z) and 2y²−4yz+3z², each with distinct roots, so there are no triple intersections or tangencies. All three coefficients are below one, so the pair is klt; it is nevertheless unstable, its log canonical class being anti-ample by the corrected arithmetic.
