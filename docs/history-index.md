# Historical topic and source index

[Readable history](../HISTORY.md) · [Complete recovered evidence](history-evidence.md) · [Standing historical issue #18](https://github.com/dzackgarza/cas-dsl/issues/18)

This is a navigation index, not an additional source of mathematical requirements or a work queue. It connects the earlier decisions and actual implementation revisions to the existing current owners. The source register is the deduplicated explicit GitHub locators in the recovered historical documents, the October prior-art review, and the current comparative-research section, plus the important commits recovered in the December 11 audit. Source-line links locate the surrounding evidence; the original commit, file and issue locators retain their own revision or access scope. A cited historical assertion is not necessarily a verified current result. Original private archive locators remain access-controlled.

## Current technical reference

The reorganized HISTORY is indexed by architectural mechanism. The earlier line-by-line register below links to the exact prior Git revision, so none of its original source locators or their historical context is lost.

- [The original objective](../HISTORY.md?plain=1#L9)
- [Mathematical ownership](../HISTORY.md?plain=1#L37)
- [Products, coproducts and fibre products](../HISTORY.md?plain=1#L51)
- [Equality, Hom and isomorphisms](../HISTORY.md?plain=1#L69)
- [research — constructor and inheritance experiments](../HISTORY.md?plain=1#L102)
- [Temporal implementation history: why elementary requirements consumed months](../HISTORY.md?plain=1#L137)
- [sage-categories — design and stall](../HISTORY.md?plain=1#L156)
- [Why the kernel and leaf grew together anyway](../HISTORY.md?plain=1#L185)
- [Dependency ownership versus the code that was written](../HISTORY.md?plain=1#L221)
- [What the native-engine remediation actually changed](../HISTORY.md?plain=1#L248)
- [Test failures and independent acceptance](../HISTORY.md?plain=1#L277)
- [Formal authority and the one-way firewall](../HISTORY.md?plain=1#L297)
- [Workflow and fixed interfaces](../HISTORY.md?plain=1#L305)
- [How the first Lean CAS tried to enforce the firewall](../HISTORY.md?plain=1#L326)
- [Repository genealogy](../HISTORY.md?plain=1#L350)

## Original mathematical problems — primary source routes

The [original mathematical requirements](../HISTORY.md#the-motivating-failures-in-the-original-mathematics) and [selected-map case histories](../HISTORY.md#the-actual-selected-maps-not-merely-isomorphism-types) are the entry points. The [complete primary-source investigation](history-evidence.md#part-xiv--the-original-mathematical-requirements-recovered-from-primary-conversations), recovered from the laptop transcript archive and pinned Git source, preserves the original user turns and the successive attempted implementations. The original discussion is [supplement XII of #18](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7631514411). These archive locators are not new operative requirements.

| Original mathematical problem and dated conversation | Actual source and evidence |
| --- | --- |
| February 18, Lattice Interface Design (69960472, U1/U8): incompatible lattice, module, vector, discriminant and group types | [February–April record](history-evidence.md?plain=1#L2787-L2797); [original lattice-engine investigation](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/INDEX.md) |
| April 16, Enhancing Sage Ring Behavior (69e05cb6): make R^n construct the intended free modules through the existing category mechanism | [Sage ring power](https://github.com/sagemath/sage/blob/5473e598/src/sage/categories/rings.py#L910); [April 21 ring implementation](https://github.com/dzackgarza/research/commit/7a2bac1e4733af742e526a76990f164e2bc0021a); [May 22 constructor redirection](https://github.com/dzackgarza/research/commit/c699fd0b93880e6364d877389f77d14e124253e9) |
| May 18, Spec Enforcement in Sage (6a0af937, U1): discover and satisfy inherited cardinality and enumeration through the actual set construction | [Original requirement and exact implementation](history-evidence.md?plain=1#L2799-L2862); [vertical-slice pivot](https://github.com/dzackgarza/research/commit/2f0249e7e2df57ecac85f6d8476401a68e17866c); [actual witness implementation](https://github.com/dzackgarza/research/blob/2b8a3e9ec5daccd543c5c3c56cc8dee4154b0634/category_specs/modules/free_module_witnesses.py); [tests](https://github.com/dzackgarza/research/blob/2b8a3e9ec5daccd543c5c3c56cc8dee4154b0634/tests/category_specs/test_free_module_witnesses.py); [current consumer contract #10](https://github.com/dzackgarza/cas-dsl/issues/10) |
| July 13–16, Category-Theoretic Lattice Design (6a552928), Categorical Spike vs DSL (6a588dd6): actual product numbering, selected functors, scheme-point computations | [Finite-pair numbering](https://github.com/dzackgarza/research/commit/73fee4d1052bc5d0da95286ec2df892f6c7e78e9); [formal proof source](https://github.com/dzackgarza/research/blob/73fee4d1052bc5d0da95286ec2df892f6c7e78e9/computations/experiments/lean_category_dsl_spike/LeanCategoryDslSpike/AristotleFinitePairNumbering.lean) |
| August–October: enumeration requirement recurs despite locally correct cardinality and traversal | [August 20 checkpoint](https://github.com/dzackgarza/research/commit/83b25ed40398ad85c183865923457595a4148231); [September ranking](https://github.com/dzackgarza/research/commit/83ac799816295e2d6d65b61a8374a21f14e500a0); [infinite-factor refusal and false generalization](https://github.com/dzackgarza/research/commit/5bd03974d735792ddde4866b72dcb77f21f930ae); [September 24 failing consumer](https://github.com/dzackgarza/research/commit/28ce147edaf990544db6ad8927f050a2e3297dd9); [October 23 module iterator](https://github.com/dzackgarza/research/commit/b775b513306dd529a00b8685391acb8b61643a3c) |
| April 18 Smith normal form (69e3e6e6, U11–15) and June 29 Lattice and Discriminant Groups Spec (6a42203c): actual quotient maps and intrinsic versus ambient coordinates | [Source reconstruction](history-evidence.md?plain=1#L2864-L2878); [original reproducer #100](https://github.com/dzackgarza/research/issues/100); [ambient removal](https://github.com/dzackgarza/research/commit/99dad289dfc803e4076159ee1a2497a9abee5ee4); [index repair](https://github.com/dzackgarza/research/commit/d125012bed55c67c590e3062dd653118db02f50b); [descent repair](https://github.com/dzackgarza/research/commit/bbcafc1b8aadae87a6f2ecdb3fa35fb66f29fe0f) |
| April 18 Lattice Bilinear Forms (69e414e0), July 31 Lattice Coinvariants and Cokernels (6a6c8fda), August 9 Category of W-valued modules (6a7854fe): actual dual, quotient pairing, and change of values | [Original mathematical discussion and qualifications](history-evidence.md?plain=1#L2880-L2888) |
| September 1 Sage Tensor Shapes (6a965916, U10–19): coherent Hom/End/Aut required by de Rham calculus | [Primary-source record](history-evidence.md?plain=1#L2890-L2902); [duplicate Hom family repair](https://github.com/dzackgarza/research/commit/9dd1cca6fb36c0690e09b567c2968c4d787d2e18); [fourteen Hom implementations](https://github.com/dzackgarza/research/commit/be8a14c19a6c2f10eca1b951bdc0d4d5e7484f0d); [formed Hom convergence](https://github.com/dzackgarza/research/commit/a67c907cae094d291e27009d9c9d35f0ce35d345) |
| October 25 Lean CAS DSL MVP progress (6addd784, U14): on-demand functor images through public target constructors, not eager underlying-object storage | [Original discussion reconstructed in XII](history-evidence.md?plain=1#L2856-L2862); [technical history](../HISTORY.md#mathematical-ownership); [October 26 public addendum](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6411752376) |

## Technical failure analysis: the inherited-operation mechanism

- [Mathematical delta of a category implementation](../HISTORY.md#the-mathematical-delta-of-a-category-implementation): ring products and pullbacks, general colimits, Hom enrichment, isomorphism decisions, and finite-presentation hypotheses.
- [What the implementation coupled](../HISTORY.md#what-the-implementation-coupled-that-the-mathematics-did-not): from dynamic method providers through constructor threading; general ModuleMorphism representation restrictions.
- [The actual compiler contract](../HISTORY.md#the-actual-compiler-contract-and-its-unresolved-implementation-cost): selected functor actions, per-owner initialization and shared host-state collisions.
- [Concrete boundary failures](../HISTORY.md#concrete-boundary-failures-and-attempted-repairs): relation predicates, ring product lift, sheaf product/mediator, Ab coequalizer factorization and full-subcategory dispatch.
- [Dependency substitution](../HISTORY.md#the-actual-dependency-allocation-and-the-substitution-around-it): native coproduct and object-identification calls versus remaining local colimit assembly, duplicate native diagram lowering and recipe registries.
- [Why core acceptance could not close](../HISTORY.md#why-core-acceptance-could-not-be-closed-independently-of-the-leaves): actual production boundary audit, reopening and false equality of parallel abelian maps.
- [Test failures](../HISTORY.md#test-failures-and-independent-acceptance): exact deleted mathematical tests and weakened coequalizer consumer.
- [Formal authority and independent acceptance](../HISTORY.md#formal-authority-and-the-one-way-firewall): the mathematical consequences of each enforced authority boundary.

| Primary code or record | Technical result |
| --- | --- |
| [May 31 provider enforcement](https://github.com/dzackgarza/research/commit/75cfa0c7888ec3dcb4bbb8fc99e5a0d05ba6f03e) | Abstract declarations versus actual runtime providers |
| [ModuleMorphism source](https://github.com/dzackgarza/research/blob/1c11f3a9e05797de32735f4f254af193b745257c/src/dzack_research/preamble/categories/modules/module_morphisms/module_morphisms.py#L896-L1094) | General module operation restricted by chosen native presentations |
| [Runtime specification](https://github.com/dzackgarza/sage-categories/blob/90145924d2f160abb4aa84c1aa47d31adfa68ffd/specs/resolution.md), [actual compiler](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/src/sage_categories/kernel/compiler.py) | Intended functorial constructor threading versus actual shared mutable state |
| [Ring limit lift](https://github.com/dzackgarza/sage-categories/commit/4fa06febc861f0e4c492ea00cac2df4667116e49), [sheaf product deletion](https://github.com/dzackgarza/sage-categories/commit/20ddb1a792ae54b86b4a416b6a3b3be3fe820fe1), [Ab factor deletion](https://github.com/dzackgarza/sage-categories/commit/52ee298c66f412e9a417906ff53e4bae502af846) | Real recovery of mathematical ownership, not arbitrary code relocation |
| [Generic limit/colimit basis](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/src/sage_categories/cat/limit_basis.py#L290-L321), [factor operations](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/src/sage_categories/cat/limit_basis.py#L129-L190) | Common mathematical construction with retained universal maps |
| [Poset lift](https://github.com/dzackgarza/sage-categories/commit/e56c1f7f45c83b6ac65adcdb604d4439b054e186), [module colimit lift](https://github.com/dzackgarza/sage-categories/commit/3bdf204724946acf8405c7fb11529e31bb4882ad) | Full-subcategory dispatch bypassed selected structure |
| [Native coproduct integration](https://github.com/dzackgarza/sage-categories/commit/0f89547d5b42e233db16cf879bfa317301355a6d), [phase refactors 1](https://github.com/dzackgarza/sage-categories/commit/57ba98bb619ad7bacade88c0ad9d2cf022803096), [2](https://github.com/dzackgarza/sage-categories/commit/909fa77bda6bdc2120e04502017c746625677efd), [3](https://github.com/dzackgarza/sage-categories/commit/9a0468a3c2f0fd8f2def5aa618bf89f71b354a26), [remaining source](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/src/sage_categories/cat/presented_colimits.py) | Partial native substitution and subsequent refactoring of retained assembly |
| [Native diagram lowering](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/COMPLAINTS.md#L864-L888), [redundant registries](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/COMPLAINTS.md#L2174-L2240) | Duplication recreated inside the adapters |
| [Production boundary audit](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/COMPLAINTS.md#L31-L140), [reopen](https://github.com/dzackgarza/sage-categories/commit/e0944077da60a7331ba8ee903afc2320e3a15952), [false equality reproducer](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/COMPLAINTS.md#L2328) | Unfulfilled black-box premise and decisive failure of the common calculus |
| [Deleted construction tests](https://github.com/dzackgarza/sage-categories/commit/5f8cf9d2cc803c9e2325bb4d757026b76de0fe60), [changed coequalizer consumer](https://github.com/dzackgarza/sage-categories/commit/78916fe84ed6e86cdb59a731f79c9563f335cbd4) | Concrete mathematical questions that implementation authors could remove or substitute |

Original owner turns: August 22 *Architectural Plan Write* (6a899db5 U1–3); August 25 *Build Functorial Core Kernel* (6a8d2809 U1/U5/U10); August 30 *Sage Categories R1 Blocker* (6a94557a U5–13); September 7 *Review Remediation Plan* (6a9e78b2 U1–6); September 16 *Work Status Update* (6aaaaa3d U8–10); September 29 [Lean CAS DSL Intent](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md) (6abb738f U4–7). The original transcripts remain access-controlled. The code references locate the actual mechanisms, rather than relying on retrospective claims of completion.

## Current architectural source register

Direct source locators for the current technical reference. Historical locators retain their original scope. These references identify source changes and recorded results, not newly run tests.

| Source | Current history |
| --- | --- |
| [the algebraic-geometric research programme](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/current-work.md) | [L13](../HISTORY.md?plain=1#L13) |
| [original computational programme](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md) | [L13](../HISTORY.md?plain=1#L13) |
| [unpolarized Coble computation](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/heegner-report/coble-heegner-research-report/baily-borel-boundary-and-integral-cusp-problems.md#L1-L35) | [L15](../HISTORY.md?plain=1#L15) |
| [degree-two computation](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L540-L553) | [L15](../HISTORY.md?plain=1#L15) |
| [geometric objective and mathematical evolution](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md#the-geometric-objective-compactifying-moduli-of-surfaces) | [L15](../HISTORY.md?plain=1#L15) |
| [open mathematical questions](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/open-questions.md#L44-L99) | [L15](../HISTORY.md?plain=1#L15) |
| [native lattice-engine investigation](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/INDEX.md) | [L17](../HISTORY.md?plain=1#L17) |
| [May 3 universal-algorithms requirement](https://github.com/dzackgarza/lattice-research/blob/f3c2a1b81df279439ff632d351ce791059c16cce/GOAL.md#L46-L55) | [L17](../HISTORY.md?plain=1#L17) |
| [Sage 10.9's FreeModule_generic.__iter__](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/free_module.py#L2489-L2594) | [L49](../HISTORY.md?plain=1#L67) |
| [generic Cartesian-product set traversal](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/sets_cat.py#L2234) | [L49](../HISTORY.md?plain=1#L67) |
| [basis-dependent isomorphism to an ordinary free module](https://github.com/sagemath/sage/blob/10.9/src/sage/tensor/modules/finite_rank_free_module.py#L735-L1001) | [L49](../HISTORY.md?plain=1#L67) |
| [the September 29 discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L131-L304) | [L61](../HISTORY.md?plain=1#L79) |
| [the explicit group/subgroup/stabilizer containment requirement](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L774-L781) | [L61](../HISTORY.md?plain=1#L79), [L194](../HISTORY.md?plain=1#L303) |
| [May 5 provider repair](https://github.com/dzackgarza/lattice-research/commit/c9e84331ddef314d09b44de2419486eb00437d54) | [L73](../HISTORY.md?plain=1#L112) |
| [May 18 witness report](https://github.com/dzackgarza/research/commit/2b8a3e9ec5daccd543c5c3c56cc8dee4154b0634) | [L73](../HISTORY.md?plain=1#L112) |
| [first-class functor kernel](https://github.com/dzackgarza/research/commit/bbea1c84b7351baff89ce00464c9c940d27abfab) | [L74](../HISTORY.md?plain=1#L113) |
| [set constructions](https://github.com/dzackgarza/research/commit/7f6e8f490eb68b86a1ac505f1ededf680512d42f) | [L74](../HISTORY.md?plain=1#L113) |
| [module spine](https://github.com/dzackgarza/research/commit/bd6d786b1d66df3394539e720c8ea66e10bb46c2) | [L74](../HISTORY.md?plain=1#L113) |
| [generated forwarding](https://github.com/dzackgarza/research/commit/49b08952fc3b44d82b1a55e582eb56fccfda947d) | [L75](../HISTORY.md?plain=1#L114) |
| [remove enrichment mechanism](https://github.com/dzackgarza/research/commit/c3bfa825abba9d7d825edae9768736ddb71ea07a) | [L75](../HISTORY.md?plain=1#L114) |
| [category-is-the-class flip](https://github.com/dzackgarza/research/commit/e7028a13c5b34c9792c9bfb7fc7a7614aec03a3a) | [L76](../HISTORY.md?plain=1#L115) |
| [lattice counting through set level](https://github.com/dzackgarza/research/commit/e38a169bd339f0462521a8ed9f21c26ea3d68faa) | [L77](../HISTORY.md?plain=1#L116) |
| [move products](https://github.com/dzackgarza/research/commit/e114fa95b14e5c03dd01d83b855303547014dfe6) | [L77](../HISTORY.md?plain=1#L116) |
| [revert](https://github.com/dzackgarza/research/commit/66f874c9e2444000ddd8c7682080a6d85e7e22e8) | [L77](../HISTORY.md?plain=1#L116) |
| [selective move](https://github.com/dzackgarza/research/commit/4c5d4775789e63cdc114848618d5cd1dbc4ae3d0) | [L77](../HISTORY.md?plain=1#L116) |
| [category-generated product types](https://github.com/dzackgarza/research/commit/73e47b16e24d9f18bb4d282d91ba307656f0f3db) | [L78](../HISTORY.md?plain=1#L117) |
| [run newly reached construction hooks](https://github.com/dzackgarza/research/commit/3787d8ff3099d7a4148b18b6698573b29c43c502) | [L78](../HISTORY.md?plain=1#L117) |
| [own the class linearizer](https://github.com/dzackgarza/research/commit/a81e963c5ed4c5acede5905daafcb222c0f66544) | [L79](../HISTORY.md?plain=1#L118) |
| [actual MRO and owned mixin](https://github.com/dzackgarza/research/blob/a81e963c5ed4c5acede5905daafcb222c0f66544/src/dzack_research/preamble/owned_category.py#L95-L160) | [L79](../HISTORY.md?plain=1#L118) |
| [constructor-history audit](https://github.com/dzackgarza/research/blob/a3f09b04f4e89a23da6dc855d530392bbf72ff34/docs/constructor-architecture.md) | [L80](../HISTORY.md?plain=1#L119) |
| [typed constructor analysis](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/docs/constructor-architecture.md) | [L82](../HISTORY.md?plain=1#L121) |
| [mypy-plugin #14](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/14) | [L84](../HISTORY.md?plain=1#L123) |
| [May diagnostic restoration](https://github.com/dzackgarza/research/commit/2488ec93c74134306540d7f36d0a82c84eb0dced) | [L84](../HISTORY.md?plain=1#L123) |
| [lattice-local forwarding](https://github.com/dzackgarza/research/commit/706e1f1dc7b7a1888e4e059422ccf62179429641) | [L90](../HISTORY.md?plain=1#L141) |
| [35421aef](https://github.com/dzackgarza/research/commit/35421aef96b679a5983dfd683595936fab5e8683) | [L91](../HISTORY.md?plain=1#L142) |
| [83b25ed4](https://github.com/dzackgarza/research/commit/83b25ed40398ad85c183865923457595a4148231) | [L91](../HISTORY.md?plain=1#L142) |
| [ad064e21](https://github.com/dzackgarza/research/commit/ad064e21aca46ff39d3ee3a87de265306feb1fc6) | [L91](../HISTORY.md?plain=1#L142) |
| [83ac7998](https://github.com/dzackgarza/research/commit/83ac799816295e2d6d65b61a8374a21f14e500a0) | [L92](../HISTORY.md?plain=1#L143) |
| [5bd03974](https://github.com/dzackgarza/research/commit/5bd03974d735792ddde4866b72dcb77f21f930ae) | [L92](../HISTORY.md?plain=1#L143) |
| [28ce147e](https://github.com/dzackgarza/research/commit/28ce147edaf990544db6ad8927f050a2e3297dd9) | [L92](../HISTORY.md?plain=1#L143) |
| [b775b513](https://github.com/dzackgarza/research/commit/b775b513306dd529a00b8685391acb8b61643a3c) | [L93](../HISTORY.md?plain=1#L144) |
| [519c5da6](https://github.com/dzackgarza/sage-extensions/commit/519c5da6dcf17eca33625e46d1cb8ff30482a32f) | [L93](../HISTORY.md?plain=1#L144) |
| [d56f8ea7](https://github.com/dzackgarza/research/commit/d56f8ea7dd28e3c2eec7151188b6f9be4a2217c9) | [L94](../HISTORY.md?plain=1#L145) |
| [5d75f186](https://github.com/dzackgarza/research/commit/5d75f186b22044600f21bc33f90250ab15a1d539) | [L94](../HISTORY.md?plain=1#L145) |
| [d8c356f9](https://github.com/dzackgarza/research/commit/d8c356f955e5317a907d0f8b6b6b4bad921fd041) | [L95](../HISTORY.md?plain=1#L146) |
| [0210aef4](https://github.com/dzackgarza/research/commit/0210aef4fcd42227221b9ce3bc955d029ef45acf) | [L95](../HISTORY.md?plain=1#L146) |
| [a32f096f](https://github.com/dzackgarza/research/commit/a32f096f7fb74ef5f86cc36d42d4994393a0d37f) | [L95](../HISTORY.md?plain=1#L146) |
| [actual ModuleMorphism source](https://github.com/dzackgarza/research/blob/1c11f3a9e05797de32735f4f254af193b745257c/src/dzack_research/preamble/categories/modules/module_morphisms/module_morphisms.py#L1015-L1083) | [L96](../HISTORY.md?plain=1#L147) |
| [f3d52494](https://github.com/dzackgarza/research/commit/f3d524942ee1fb3550f03e75c1aee0d0a4ff4db0) | [L96](../HISTORY.md?plain=1#L147) |
| [a0772f95](https://github.com/dzackgarza/research/commit/a0772f954df2b2930b273d5660a20ed362689c65) | [L96](../HISTORY.md?plain=1#L147) |
| [03bb5fc8](https://github.com/dzackgarza/research/commit/03bb5fc8af7f4db26e7eae776a5a18faa4004623) | [L97](../HISTORY.md?plain=1#L148) |
| [b51f077d](https://github.com/dzackgarza/research/commit/b51f077daca34edeaa80429defcce3d5e9881f4c) | [L97](../HISTORY.md?plain=1#L148) |
| [bisected Coble regression](https://github.com/dzackgarza/sage-extensions/commit/353418f784644cc3ed722796611d2d4bd0e324bd) | [L101](../HISTORY.md?plain=1#L152) |
| [finite product interning](https://github.com/dzackgarza/sage-extensions/commit/2291235e3d2c04d7ca5effb4b9c0f8b6cfaa5537) | [L101](../HISTORY.md?plain=1#L152) |
| [subsequent measurements](https://github.com/dzackgarza/sage-extensions/commit/5871adf4e4add8668ab6bf4f253ffb45a80eabda) | [L101](../HISTORY.md?plain=1#L152) |
| [full enumeration, inheritance and Hom case histories](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md#temporal-implementation-history-why-elementary-requirements-consumed-months) | [L103](../HISTORY.md?plain=1#L154) |
| [system specification](https://github.com/dzackgarza/sage-categories/blob/de31eec22f8495bf92d084a5bb17e4406192639a/specs/system.md#L7-L69) | [L109](../HISTORY.md?plain=1#L160) |
| [leaf contract](https://github.com/dzackgarza/sage-categories/blob/90145924d2f160abb4aa84c1aa47d31adfa68ffd/specs/leaves.md#L24-L199) | [L118](../HISTORY.md?plain=1#L169) |
| [_initialize_graph and actual functor image data](https://github.com/dzackgarza/sage-categories/blob/563ed089b9ceb0283da7c08f4e939a9a9b27c73b/src/sage_categories/kernel/compiler.py#L570-L655) | [L121](../HISTORY.md?plain=1#L172) |
| [re-entrant initializer rejection](https://github.com/dzackgarza/sage-categories/blob/563ed089b9ceb0283da7c08f4e939a9a9b27c73b/src/sage_categories/kernel/compiler.py#L761-L810) | [L121](../HISTORY.md?plain=1#L172) |
| [e20b412f](https://github.com/dzackgarza/sage-categories/commit/e20b412ffa5c397b91354d032dedc2965c2c7905) | [L128](../HISTORY.md?plain=1#L189) |
| [8546cb1b](https://github.com/dzackgarza/sage-categories/commit/8546cb1b8a3d23c957e9bff5cfd37352e154ce1c) | [L128](../HISTORY.md?plain=1#L189) |
| [92181bec](https://github.com/dzackgarza/sage-categories/commit/92181bec2176038713846e566a41ecbd4652d79b) | [L128](../HISTORY.md?plain=1#L189) |
| [917f8860](https://github.com/dzackgarza/sage-categories/commit/917f886015ec066b472870269a41271548827ad9) | [L128](../HISTORY.md?plain=1#L189) |
| [5a53c92f](https://github.com/dzackgarza/sage-categories/commit/5a53c92fbf7b4413dcff079f2b573a37ee693b5f) | [L129](../HISTORY.md?plain=1#L190) |
| [7e10dd6d](https://github.com/dzackgarza/sage-categories/commit/7e10dd6dee002df2f44dd48d04f419cbcb66eb4d) | [L129](../HISTORY.md?plain=1#L190) |
| [563ed089](https://github.com/dzackgarza/sage-categories/commit/563ed089b9ceb0283da7c08f4e939a9a9b27c73b) | [L129](../HISTORY.md?plain=1#L190) |
| [D137 purge of pre-acceptance leaves](https://github.com/dzackgarza/sage-categories/commit/78dcdb42f4fc1edb0b7f24775a7b9a5bd3a8cbc2) | [L130](../HISTORY.md?plain=1#L191) |
| [leaf-authoring complaint](https://github.com/dzackgarza/sage-categories/blob/90145924d2f160abb4aa84c1aa47d31adfa68ffd/COMPLAINTS.md#L6-L102) | [L131](../HISTORY.md?plain=1#L192) |
| [structured point equality](https://github.com/dzackgarza/sage-categories/commit/82967a58c12b68bbc8fffd173a7806b82e0d1839) | [L132](../HISTORY.md?plain=1#L193) |
| [black-box boundary repair](https://github.com/dzackgarza/sage-categories/commit/c2e75eebec1956866df1ba734ca565583c4e6c17) | [L133](../HISTORY.md?plain=1#L194) |
| [f724f6e2](https://github.com/dzackgarza/sage-categories/commit/f724f6e261c4e8da3a01af31dd9b424d3e144dc3) | [L134](../HISTORY.md?plain=1#L195) |
| [20ddb1a7](https://github.com/dzackgarza/sage-categories/commit/20ddb1a792ae54b86b4a416b6a3b3be3fe820fe1) | [L134](../HISTORY.md?plain=1#L195), [L166](../HISTORY.md?plain=1#L259) |
| [52ee298c](https://github.com/dzackgarza/sage-categories/commit/52ee298c66f412e9a417906ff53e4bae502af846) | [L134](../HISTORY.md?plain=1#L195), [L166](../HISTORY.md?plain=1#L259) |
| [e56c1f7f](https://github.com/dzackgarza/sage-categories/commit/e56c1f7f45c83b6ac65adcdb604d4439b054e186) | [L134](../HISTORY.md?plain=1#L195) |
| [fixed dependency inventory](https://github.com/dzackgarza/sage-categories/blob/90145924d2f160abb4aa84c1aa47d31adfa68ffd/specs/resolution.md#L43-L80) | [L142](../HISTORY.md?plain=1#L223) |
| [September 7 CAP/hand-rolled-algorithm complaint](https://github.com/dzackgarza/sage-categories/blob/90145924d2f160abb4aa84c1aa47d31adfa68ffd/COMPLAINTS.md#L104-L196) | [L142](../HISTORY.md?plain=1#L223) |
| [Catlab complaint](https://github.com/dzackgarza/sage-categories/commit/eaae7fd55e0814cb9199c6afd7fbce09458e8faa) | [L142](../HISTORY.md?plain=1#L223) |
| [a40f2ea1](https://github.com/dzackgarza/sage-categories/commit/a40f2ea1d1d1c8807282912c4df3167803d7bc49) | [L159](../HISTORY.md?plain=1#L252) |
| [7a6aadad](https://github.com/dzackgarza/sage-categories/commit/7a6aadadc89f3fc1b6dd3c22de844368f798c760) | [L159](../HISTORY.md?plain=1#L252) |
| [90145924](https://github.com/dzackgarza/sage-categories/commit/90145924d2f160abb4aa84c1aa47d31adfa68ffd) | [L160](../HISTORY.md?plain=1#L253) |
| [78e48e58](https://github.com/dzackgarza/sage-categories/commit/78e48e58e228f84abe378c2596d5014be79631f3) | [L161](../HISTORY.md?plain=1#L254) |
| [da9059e0](https://github.com/dzackgarza/sage-categories/commit/da9059e06d74315efc72b31ae237a8b4b6e4f221) | [L161](../HISTORY.md?plain=1#L254) |
| [same-day generality review](https://github.com/dzackgarza/sage-categories/commit/f37647af4f59d8f3505e1b18b11dab30bf3edf84) | [L161](../HISTORY.md?plain=1#L254), [L181](../HISTORY.md?plain=1#L286) |
| [66c09436](https://github.com/dzackgarza/sage-categories/commit/66c09436e26a6cc667f35e425139e33746e61a84) | [L161](../HISTORY.md?plain=1#L254) |
| [704970f5](https://github.com/dzackgarza/sage-categories/commit/704970f54180059b1742a51255afdf8cb641d51e) | [L162](../HISTORY.md?plain=1#L255) |
| [58552505](https://github.com/dzackgarza/sage-categories/commit/58552505218b7f127220f467a1f971d4f4879417) | [L162](../HISTORY.md?plain=1#L255) |
| [f8fbeea6](https://github.com/dzackgarza/sage-categories/commit/f8fbeea65583a0be35103714be7fdff749caffab) | [L162](../HISTORY.md?plain=1#L255) |
| [0f89547d](https://github.com/dzackgarza/sage-categories/commit/0f89547d5b42e233db16cf879bfa317301355a6d) | [L163](../HISTORY.md?plain=1#L256) |
| [6b8601a6](https://github.com/dzackgarza/sage-categories/commit/6b8601a6517c7ea4775b70eb04136ead21825d4b) | [L164](../HISTORY.md?plain=1#L257) |
| [d2649db7](https://github.com/dzackgarza/sage-categories/commit/d2649db73950f932d6819d2f40564aa18d246bbc) | [L164](../HISTORY.md?plain=1#L257) |
| [53f3f6ed](https://github.com/dzackgarza/sage-categories/commit/53f3f6ed90c65ea45f96de97f904256833f92716) | [L164](../HISTORY.md?plain=1#L257) |
| [c707ff46](https://github.com/dzackgarza/sage-categories/commit/c707ff4663c464af85440b0bfcc1407235e11fe9) | [L165](../HISTORY.md?plain=1#L258) |
| [4ac415dd](https://github.com/dzackgarza/sage-categories/commit/4ac415dd48481c98dc185e03672084de57a96483) | [L165](../HISTORY.md?plain=1#L258) |
| [9726d745](https://github.com/dzackgarza/sage-categories/commit/9726d745cf88ec6ca23769356c78fb7d299123b7) | [L165](../HISTORY.md?plain=1#L258) |
| [ba239aec](https://github.com/dzackgarza/sage-categories/commit/ba239aec4093a0db19686d02aa9ba678a3b52b04) | [L165](../HISTORY.md?plain=1#L258) |
| [reopen core acceptance](https://github.com/dzackgarza/sage-categories/commit/e0944077da60a7331ba8ee903afc2320e3a15952) | [L166](../HISTORY.md?plain=1#L259) |
| [final completion DAG](https://github.com/dzackgarza/sage-categories/blob/de31eec22f8495bf92d084a5bb17e4406192639a/TODO.md) | [L166](../HISTORY.md?plain=1#L259), [L255](../HISTORY.md?plain=1#L370) |
| [CAP, CompilerForCAP and Catlab provenance](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md#cap-compilerforcap-and-gatlabcatlab-prior-art-already-used) | [L170](../HISTORY.md?plain=1#L263) |
| [CompilerForCAP](https://github.com/dzackgarza/lean-cas-dsl/issues/79) | [L170](../HISTORY.md?plain=1#L263), [L231](../HISTORY.md?plain=1#L346) |
| [cross-repository execution prior art](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md) | [L170](../HISTORY.md?plain=1#L263) |
| [a23ee30e](https://github.com/dzackgarza/lean-cas-dsl/commit/a23ee30e0c6908ac78ff3636298bacfdacb8ad04) | [L178](../HISTORY.md?plain=1#L283) |
| [282a9773](https://github.com/dzackgarza/sage-categories/commit/282a9773a816f1f078ef2950e3d11222bda890b1) | [L179](../HISTORY.md?plain=1#L284) |
| [5f8cf9d2](https://github.com/dzackgarza/sage-categories/commit/5f8cf9d2cc803c9e2325bb4d757026b76de0fe60) | [L179](../HISTORY.md?plain=1#L284) |
| [9356f84c](https://github.com/dzackgarza/research/commit/9356f84c1d20f181e0fcb3f422148246cea81436) | [L180](../HISTORY.md?plain=1#L285) |
| [78916fe8](https://github.com/dzackgarza/sage-categories/commit/78916fe84ed6e86cdb59a731f79c9563f335cbd4) | [L182](../HISTORY.md?plain=1#L287) |
| [b9b95bab](https://github.com/dzackgarza/research/commit/b9b95babeab700a25a8390310ee579b8adb8f99d) | [L183](../HISTORY.md?plain=1#L288) |
| [68cb85ac](https://github.com/dzackgarza/research/commit/68cb85ac517f6f177b25e476aacbf8367e70f8f1) | [L183](../HISTORY.md?plain=1#L288) |
| [73b33077](https://github.com/dzackgarza/research/commit/73b33077e71103fb9cba26ba8f3a3d90df810f17) | [L184](../HISTORY.md?plain=1#L289) |
| [the original owner correction](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1060-L1064) | [L186](../HISTORY.md?plain=1#L295), [L209](../HISTORY.md?plain=1#L324) |
| [the required blind multi-author workflow](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1367-L1373) | [L186](../HISTORY.md?plain=1#L295), [L194](../HISTORY.md?plain=1#L303) |
| [July 22 neutral CategoryGraph extraction](https://github.com/dzackgarza/lean-categories/commit/4e861d62f857cf8650b847014a3520f87f230461) | [L192](../HISTORY.md?plain=1#L301) |
| [September 28 computational-core specification](https://github.com/dzackgarza/lean-categories/commit/07b4895d9c4ac2cfdc85f6372b5853231a53a394) | [L192](../HISTORY.md?plain=1#L301) |
| [zero leaf mathematical authority and permanent tests](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1058-L1064) | [L194](../HISTORY.md?plain=1#L303) |
| [the September 29 ownership contract](https://github.com/dzackgarza/lean-cas-dsl/blob/a0741de265e5220402138e3ccc476e7ab6a11136/specs/architecture.md) | [L194](../HISTORY.md?plain=1#L303) |
| [separate authors ruling](https://github.com/dzackgarza/lean-cas-dsl/commit/ce4b43376a7927a4babd37bfe49f38e8a63c7688) | [L194](../HISTORY.md?plain=1#L303) |
| [12a46ad0](https://github.com/dzackgarza/lean-cas-dsl/commit/12a46ad00ed2515dd3328762c457f22e8bc0973e) | [L217](../HISTORY.md?plain=1#L332) |
| [6f4e19ba](https://github.com/dzackgarza/lean-cas-dsl/commit/6f4e19ba166e0b7f412d827b861e2680df272f3c) | [L217](../HISTORY.md?plain=1#L332) |
| [8637dfdd](https://github.com/dzackgarza/lean-cas-dsl/commit/8637dfddb69a2f064d11a2aa568a641fa4fed4a2) | [L218](../HISTORY.md?plain=1#L333) |
| [1edb65da](https://github.com/dzackgarza/lean-cas-dsl/commit/1edb65da6ecaf311355ba9aab779c32aeda272de) | [L219](../HISTORY.md?plain=1#L334) |
| [8ca10a5f](https://github.com/dzackgarza/lean-cas-dsl/commit/8ca10a5f32ca231682e9c899cf864b43543e9125) | [L220](../HISTORY.md?plain=1#L335) |
| [b2cfc6dd](https://github.com/dzackgarza/lean-cas-dsl/commit/b2cfc6dde367db08ae845e5e9c9a689b5c0eff39) | [L220](../HISTORY.md?plain=1#L335) |
| [b214a193](https://github.com/dzackgarza/lean-cas-dsl/commit/b214a1938b821488b791af545a413a91885465c6) | [L221](../HISTORY.md?plain=1#L336) |
| [d62a3214](https://github.com/dzackgarza/lean-cas-dsl/commit/d62a3214c9dc3318e6fb01b1a9b1dd919d95a791) | [L221](../HISTORY.md?plain=1#L336) |
| [130b7548](https://github.com/dzackgarza/lean-cas-dsl/commit/130b75487d3cd35c440c9d7eeb0bee2dc55a0d02) | [L222](../HISTORY.md?plain=1#L337) |
| [eea8085c](https://github.com/dzackgarza/lean-cas-dsl/commit/eea8085c7c8e1fb32c23cfe1400334b2fa755c5a) | [L223](../HISTORY.md?plain=1#L338) |
| [3cc74e0d](https://github.com/dzackgarza/lean-cas-dsl/commit/3cc74e0d2b8e9a497f3b5a4ceebcd329ab44e49a) | [L223](../HISTORY.md?plain=1#L338) |
| [c5aa80e3](https://github.com/dzackgarza/lean-cas-dsl/commit/c5aa80e3ecc9ef91646ec53b471268d6350c2ed5) | [L224](../HISTORY.md?plain=1#L339) |
| [f284b1eb](https://github.com/dzackgarza/lean-cas-dsl/commit/f284b1eb6b5e155b628ae2ce2e412d71fb2f164a) | [L224](../HISTORY.md?plain=1#L339) |
| [84e3da19](https://github.com/dzackgarza/lean-cas-dsl/commit/84e3da193c87d6a9977da6b09a5bd11e00ef942c) | [L225](../HISTORY.md?plain=1#L340) |
| [#66 interpretation](https://github.com/dzackgarza/lean-cas-dsl/issues/66) | [L231](../HISTORY.md?plain=1#L346) |
| [#69 realization](https://github.com/dzackgarza/lean-cas-dsl/issues/69) | [L231](../HISTORY.md?plain=1#L346) |
| [#85 reconstruction critique](https://github.com/dzackgarza/lean-cas-dsl/issues/85) | [L231](../HISTORY.md?plain=1#L346) |
| [#91 owner-design reconstruction](https://github.com/dzackgarza/lean-cas-dsl/issues/91) | [L231](../HISTORY.md?plain=1#L346) |
| [previous detailed implementation history](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md#why-the-successive-implementations-stalled) | [L231](../HISTORY.md?plain=1#L346) |
| [purge of the rejected implementation](https://github.com/dzackgarza/cas-dsl/commit/86e169012e568fa364b7a11ad91e73e80ee33280) | [L231](../HISTORY.md?plain=1#L346) |
| [formal foundations](https://github.com/dzackgarza/lean-categories/blob/91328d012d59cc49a40b05496e01fa389d4808b3/FOUNDATIONS.md) | [L233](../HISTORY.md?plain=1#L348) |
| [lattice-research archive](https://github.com/dzackgarza/research/tree/main/archives/provenance/lattice-research) | [L239](../HISTORY.md?plain=1#L354) |
| [category-specs](https://github.com/dzackgarza/category-specs) | [L239](../HISTORY.md?plain=1#L354) |
| [lattice-impl](https://github.com/dzackgarza/lattice-impl) | [L239](../HISTORY.md?plain=1#L354) |
| [#17](https://github.com/dzackgarza/cas-dsl/issues/17) | [L239](../HISTORY.md?plain=1#L354), [L256](../HISTORY.md?plain=1#L371) |
| [research](https://github.com/dzackgarza/research) | [L240](../HISTORY.md?plain=1#L355) |
| [sage-categories](https://github.com/dzackgarza/sage-categories) | [L241](../HISTORY.md?plain=1#L356) |
| [sage-extensions](https://github.com/dzackgarza/sage-extensions) | [L242](../HISTORY.md?plain=1#L357) |
| [import](https://github.com/dzackgarza/sage-extensions/commit/c731175410f577aee47485890907ca97eae0a89f) | [L242](../HISTORY.md?plain=1#L357) |
| [lean-categories](https://github.com/dzackgarza/lean-categories) | [L243](../HISTORY.md?plain=1#L358) |
| [lean-cas-dsl](https://github.com/dzackgarza/lean-cas-dsl) | [L244](../HISTORY.md?plain=1#L359) |
| [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts) | [L245](../HISTORY.md?plain=1#L360) |
| [leaves](https://github.com/dzackgarza/lean-cas-dsl-leaves) | [L245](../HISTORY.md?plain=1#L360) |
| [Pinned previous historical synthesis](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md) | [L253](../HISTORY.md?plain=1#L368) |
| [September 29 owner discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md) | [L254](../HISTORY.md?plain=1#L369) |
| [sage-categories decision archive](https://github.com/dzackgarza/sage-categories/blob/90145924d2f160abb4aa84c1aa47d31adfa68ffd/specs/decisions.md) | [L255](../HISTORY.md?plain=1#L370) |
| [Historical issue #18](https://github.com/dzackgarza/cas-dsl/issues/18) | [L256](../HISTORY.md?plain=1#L371) |

## Earlier topic register (pinned synthesis)

| Subject | History | Detailed evidence | Original and current sources |
| --- | --- | --- | --- |
| Longitudinal implementation thrash: elementary operations implemented repeatedly | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L444) | [Primary conversation supplement](history-evidence.md?plain=1#L2777) | [Temporal source register](#temporal-source-register) |
| Enumeration, cardinality and ranking across sets, rings, modules and lattices | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L456) | [Primary conversation supplement](history-evidence.md?plain=1#L2777) | [Temporal source register](#temporal-source-register) |
| Successive inheritance mechanisms, destructive migrations and kernel regressions | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L534) | [Primary conversation supplement](history-evidence.md?plain=1#L2777) | [Temporal source register](#temporal-source-register) |
| Repeated reinvention of Hom, composition and Aut implementations | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L631) | [Primary conversation supplement](history-evidence.md?plain=1#L2777) | [Temporal source register](#temporal-source-register) |
| Measured obstruction of Coble computations by generic infrastructure | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L671) | [Primary conversation supplement](history-evidence.md?plain=1#L2777) | [Temporal source register](#temporal-source-register) |
| Formal redesign and the prohibition on duplicate pulled-back operations | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L736) | [Primary conversation supplement](history-evidence.md?plain=1#L2777) | [Temporal source register](#temporal-source-register) |
| Original geometric objective: KSBA compactifications and explicit surface limits | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L32) | [Original research goals](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md) | [Enriques paper](https://doi.org/10.1017/nmj.2025.10); [research statement](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/ResearchStatement.md); [original goals](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md) |
| Why period-domain comparisons require integral group and cusp computations | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L73) | [Original research goals](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md) | [integral comparison](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L5-L22); [BB boundary](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/heegner-report/coble-heegner-research-report/baily-borel-boundary-and-integral-cusp-problems.md#L1-L35); [restricted stabilizers](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/lattices-and-moduli/lattices/restricted-stabilizers-and-normalization.md#L47-L93) |
| Evolution: distinct moduli groups, integral cusp classification, polarization and stable limits | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L834) | [Original research goals](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md) | [geometric monodromy](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/lattices-and-moduli/lattices/restricted-stabilizers-and-normalization.md#L178-L206); [cusp theorem](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L540-L553); [polarizing divisors](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md); [open questions](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/open-questions.md#L44-L99) |
| Future geometric research generates new mathematical interfaces | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L834) | [Original research goals](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md) | [further surface families](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/future-work.md); [current research](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/current-work.md) |
| Original mathematical DSL and independent consumer requirements | [The original objective](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L30) | [1. April–May 2026: original research language and mathematical ownership](history-evidence.md?plain=1#L34) | [Original April 13 source](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/written-spec/lattice_methods_recovered_from_codex_transcript_2026_04_13.sage); [original CAS SPEC](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb1110eb319ff6a6689ac5b01e3b2b1ee049d/SPEC.md); [#7–#10](https://github.com/dzackgarza/cas-dsl/issues/7) |
| The original Sage mathematical research problems | [The actual mathematical problems came first](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L131) | [Historical issue #18](https://github.com/dzackgarza/cas-dsl/issues/18) | [Coble sextic](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/task1_1_sextic.sage); [primitive embedding](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/task1_3_embeddings_primitive.sage); [isotropic orbits](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/task2_1_isotropic_orbits.sage#L170-L274); [isotropic planes](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/archive/task3_2_isotropic_planes.sage) |
| February lattice wrapper and native-engine mapping | [February onward: improve the actual Sage lattice library](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L195) | [Historical issue #18](https://github.com/dzackgarza/cas-dsl/issues/18) | [February 15 plan](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/design/plan-2026-02-15-lattice-wrapper-tdd.md); [engine corpus](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/INDEX.md); [capabilities](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/method-inventories/lattice_wrapper_capability_checklist.md); [113-method refactor](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/integral-lattice-refactor/free_quadratic_module_integer_symmetric_refactor_checklist.md) |
| Early mathematical category ordering and method ownership | [April–June: the mathematical ordering and method-ownership project](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L238) | [Historical issue #18](https://github.com/dzackgarza/cas-dsl/issues/18) | [918-line inventory](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/plans/features/FEATURE-CATEGORY-SPECS-AND-SAGE-SURFACES/specs/SPEC-CATEGORY-LITERAL-METHOD-OWNERSHIP-INVENTORY.md); [module mapping](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/plans/features/FEATURE-CATEGORY-SPECS-AND-SAGE-SURFACES/specs/SPEC-MODULE-ROOT-METHOD-OWNERSHIP-MAPPING.md); [Picard decision](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/plans/features/FEATURE-CATEGORY-SPECS-AND-SAGE-SURFACES/decisions/DECISION-CATEGORY-METHOD-INVENTORY-PICARD-GROUP-LATTICE-OWNER.md); [immediate parents](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/agents/memories/category-spec-graph-minimality.md); [June Hom/End/Aut review](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/reports/workstreams/spec-mapping-lattices-agent-review-2026-06-05.md) |
| Actual Sage framework and the motivation for generative execution | [From extending Sage to a separate generic categorical framework](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L290) | [Historical issue #18](https://github.com/dzackgarza/cas-dsl/issues/18) | [July 16 functor kernel](https://github.com/dzackgarza/research/commit/bbea1c84b7351baff89ce00464c9c940d27abfab); [prior constructor analysis](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/docs/constructor-architecture.md); [Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518); [Supplement VII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) |
| Why the mathematical interface must grow automatically | [Why the investment has to pay off in mathematical research](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L780) | [Historical issue #18](https://github.com/dzackgarza/cas-dsl/issues/18) | [September 29 owner diagnosis](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L612-L619); [containment requirement](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L774-L781); [mathematical/native responsibility](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1058-L1065) |
| Standalone category-specs / lattice-impl and archival reconciliation | [Repository genealogy](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L949) | [9.1 Earlier standalone history now recovered (restricted-source locators)](history-evidence.md?plain=1#L1010) | [#17](https://github.com/dzackgarza/cas-dsl/issues/17); [research archive](https://github.com/dzackgarza/research/tree/main/archives/provenance/lattice-research) |
| Sage preamble, dynamic placement and owned category kernel | [Chronology: what changed and why](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L993) | [2. The Sage implementation lineage: July–August](history-evidence.md?plain=1#L63) | [preamble architecture](https://github.com/dzackgarza/research/blob/main/references/preamble-architecture.md); [sage-categories system](https://github.com/dzackgarza/sage-categories/blob/main/specs/system.md) |
| Mathematical authority and formal library extraction | [Repository genealogy](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L949) | [3. The formal mathematical lineage: July 22–August 10](history-evidence.md?plain=1#L114) | [CategoryGraph commit](https://github.com/dzackgarza/lean-categories/commit/4e861d62f857cf8650b847014a3520f87f230461); [formal foundations](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md) |
| CAP finite diagrams, native modules and selected mediators | [September 2026: actual integrations in sage-categories](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1017) | [3. sage-categories: correct mathematics for inheritance, but incomplete containment of the machinery](history-evidence.md?plain=1#L476) | [finite diagram commit](https://github.com/dzackgarza/sage-categories/commit/da9059e06d74315efc72b31ae237a8b4b6e4f221); [Sets research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/research.md) |
| Catlab / GATlab explicit models, functors and cells | [September 2026: actual integrations in sage-categories](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1017) | [5. sage-categories: August–September, general categorical framework in Sage](history-evidence.md?plain=1#L130) | [native bridge](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/src/sage_categories/engines/SageCategoriesBridge.jl); [October prior-art review](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md) |
| CompilerForCAP, generated categories and formal derivation closure | [October–November: transfer, comparison, and rejected alternatives](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1056) | [Major correction to the historical chronology: category-as-leaf was already explained October 25–26](history-evidence.md?plain=1#L1345) | [#79](https://github.com/dzackgarza/lean-cas-dsl/issues/79#issuecomment-6473776460); [checked derivations](https://github.com/dzackgarza/lean-categories/commit/f657b90ce37e1fcd8a21c9ec8399ea6a7c5414e1); [December consolidation](https://github.com/dzackgarza/cas-dsl/commit/4831d85c17e68fccb039ab2d5f1c87d6ecf26c83) |
| Isofibrations, competing structural routes, actual coherence | [Chronology: what changed and why](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L993) | [Isofibrations, placement, actual transport, and coherence](history-evidence.md?plain=1#L145) | [sage-categories functor specification](https://github.com/dzackgarza/sage-categories/blob/main/specs/functor.md); [lean-categories #99](https://github.com/dzackgarza/lean-categories/issues/99); [operation agreement](https://github.com/dzackgarza/lean-categories/blob/91328d012d59cc49a40b05496e01fa389d4808b3/LeanCategories/Catalogue/Registry/operation-agreement.md) |
| September 29 separation of mathematical authority and native execution | [Why the successive implementations stalled](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1136) | [6. September 29: the fundamental redirection](history-evidence.md?plain=1#L165) | [owner-design discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md); [constitution](../.specify/memory/constitution.md) |
| Research library extraction and sage-extensions ownership | [Repository genealogy](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L949) | [7. October 26: research mathematics extracted to sage-extensions](history-evidence.md?plain=1#L197) | [library import](https://github.com/dzackgarza/sage-extensions/commit/c731175410f577aee47485890907ca97eae0a89f); [restore independent expectations](https://github.com/dzackgarza/research/commit/ea138dc50fc9a5ff1d81e0eeaabea803dd53c3e4) |
| Formal but mathematically empty objects, false evidence and incorrect acceptance | [Why the successive implementations stalled](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1136) | [1. Mathematically empty constructions passed acceptance, September 1](history-evidence.md?plain=1#L895) | [groups #21](https://github.com/dzackgarza/sage-categories/issues/21); [modules #22](https://github.com/dzackgarza/sage-categories/issues/22); [algebras #23](https://github.com/dzackgarza/sage-categories/issues/23) |
| Reconstruction failures, selected data, forward realization | [Why the successive implementations stalled](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1136) | [8. October–November: lean-cas-dsl's own architectural failures](history-evidence.md?plain=1#L215) | [#66](https://github.com/dzackgarza/lean-cas-dsl/issues/66); [#69](https://github.com/dzackgarza/lean-cas-dsl/issues/69); [C23](https://github.com/dzackgarza/lean-cas-dsl/commit/fe0469f92e12460f0056c741a4d70752f9b8eca7); [current data model](../specs/001-categorical-research-language/data-model.md) |
| Custodian enforcement, B0 and self-blocking gates | [Remediation attempts before and after the architectural reset](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1171) | [1. October 1–3 — B0 and the self-blocking governance problem](history-evidence.md?plain=1#L1290) | [design research](../specs/001-categorical-research-language/research.md#why-the-replacement-and-workflow-exist); [archived roadmap](https://github.com/dzackgarza/lean-cas-dsl/issues/10) |
| Agent thrash, October CI stall and verification starvation | [Why the successive implementations stalled](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1136) | [5. October 21–28: the Lean implementation reproduces the old mechanisms internally](history-evidence.md?plain=1#L506) | [#72](https://github.com/dzackgarza/lean-cas-dsl/issues/72); [#73](https://github.com/dzackgarza/lean-cas-dsl/issues/73); [November stall audit](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6727148705) |
| Earlier planning, static analysis and convergence remedies | [Remediation attempts before and after the architectural reset](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1171) | [Historical supplement IV — Remediation attempts, April–September 2026](history-evidence.md?plain=1#L1074) | [Supplement IV](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350); [Supplement V](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| Spec Kit adoption, missing owner design, November reset | [Remediation attempts before and after the architectural reset](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1171) | [11. November 17: the agents were not always given the mathematical design](history-evidence.md?plain=1#L735) | [#85](https://github.com/dzackgarza/lean-cas-dsl/issues/85); [#91](https://github.com/dzackgarza/lean-cas-dsl/issues/91); [reset](https://github.com/dzackgarza/cas-dsl/commit/86e169012e568fa364b7a11ad91e73e80ee33280) |
| Native development feedback and December convergence | [Remediation attempts before and after the architectural reset](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1171) | [6. November 30–December 10 — The successor's remediation mechanisms were themselves tested by recurrence of old failures](history-evidence.md?plain=1#L1427) | [cas-dsl #16](https://github.com/dzackgarza/cas-dsl/issues/16); [lean-categories #248](https://github.com/dzackgarza/lean-categories/issues/248) |
| Endash assessment and earlier prior-art rediscovery | [Current disposition](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1095) | [Historical research #27](https://github.com/dzackgarza/cas-dsl/issues/27) | [#27](https://github.com/dzackgarza/cas-dsl/issues/27); [current competing-architectures research](../specs/001-categorical-research-language/research.md#what-the-competing-architectures-actually-establish-december-2026) |
| Successor requirements, full B0 and original parity | [What remains owed](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1219) | [11. Original requirements preserved beyond the initial acceptance corpus](history-evidence.md?plain=1#L307) | [#1](https://github.com/dzackgarza/cas-dsl/issues/1); [#19](https://github.com/dzackgarza/cas-dsl/issues/19); [spec](../specs/001-categorical-research-language/spec.md); [category versions](../specs/001-categorical-research-language/category-versions.md) |

| Sage category mechanisms, typing, functors, coercion and chosen data | [Actual Sage growth mechanism](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L333) | [Mathematical and software problems](history-evidence.md?plain=1#L2111) | [plugin #14](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/14); [July functor implementation](https://github.com/dzackgarza/research/blob/bbea1c84b7351baff89ce00464c9c940d27abfab/computations/experiments/sage_lattice_category_spike/objects/functors.py); [Supplement IX](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7620225163) |
| Formal graph and first Lean prototypes; independent mathematics rather than JSON | [Sage growth mechanism](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L333) | [Earlier mathematical design](history-evidence.md?plain=1#L1502) | [research PR #278](https://github.com/dzackgarza/research/pull/278); [Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518) |
| Nimbalyst, RealSet, Goalcraft, original commits and working sessions | [Actual remediation attempts](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1198) | [Forensic case histories](history-evidence.md?plain=1#L1862) | [Supplement VIII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619671452) |
| Indefinite-lattice source-faithful port, downstream consumer and feedback | [Native port example](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1198) | [Pacing and native work](history-evidence.md?plain=1#L1683) | [sage-indefinite-port](https://github.com/dzackgarza/sage-indefinite-port); [research #79](https://github.com/dzackgarza/research/issues/79); [Supplement VII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) |
| February: original method coverage, independent oracles, early worker failures | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L185) | [Original-source findings](history-evidence.md?plain=1#L2661) | [Original wrapper plan](https://github.com/dzackgarza/lattice_interface/blob/89719211c9f0864f969946c098f974d5274e48bf/docs/plans/2026-02-15-lattice-wrapper-tdd-implementation.md); [February behavior audit](https://github.com/dzackgarza/lattice_interface/commit/609212c225c084ee3f8db7b97ef560535c79a0a8) |
| March: actual Coble calculations, faulty audits, altered ambient lattice | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L185) | [Original-source findings](history-evidence.md?plain=1#L2687) | [Original audit](https://github.com/dzackgarza/lattice-research/commit/920c3faacc4cd8cfc8f6ee7f4c9757824f8c2446); [circular verification correction](https://github.com/dzackgarza/lattice-research/commit/eab2ff4ce6ac69542ac240bceef941c49b9dabdf); [ambient-form change](https://github.com/dzackgarza/lattice-research/commit/8f729ab072fca922fda56d857831b042355335ae) |
| April: duals, scaling, restricted Sage ring behavior | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L238) | [Original-source findings](history-evidence.md?plain=1#L2715) | [Sage rings category](https://github.com/sagemath/sage/blob/5473e598/src/sage/categories/rings.py#L910) |
| September: actual unit action, transport, scalar restriction and commuting-law equifier | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L769) | [Original-source findings](history-evidence.md?plain=1#L2723) | [Transport](https://github.com/dzackgarza/sage-categories/commit/f0e4cc66ecb8bd05a8c6e76a5a9dbfd76450ef29); [restriction](https://github.com/dzackgarza/sage-categories/commit/39c6617b659a7ec3929d164d767534fdf7370fb2); [bimodules](https://github.com/dzackgarza/sage-categories/commit/f325fe12d59c465a4a197f18b2f48b9a74209ed7) |
| October: measured useful feedback versus unresolved mathematical realization | [History](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1171) | [Original-source findings](history-evidence.md?plain=1#L2749) | [Lean CAS #83](https://github.com/dzackgarza/lean-cas-dsl/issues/83); [measured report](https://github.com/dzackgarza/lean-cas-dsl/issues/83#issuecomment-6508178895) |

## Key commit metadata recovered from Git

These author dates, titles and source revisions were recovered from the GitHub commit records or path histories. Commit contents and current execution evidence are separate.

| Author date | Repository | Commit | Recorded change |
| --- | --- | --- | --- |
| 2026-07-22 | lean-categories | [4e861d62f8](https://github.com/dzackgarza/lean-categories/commit/4e861d62f857cf8650b847014a3520f87f230461) | Establish neutral CategoryGraph foundation |
| 2026-08-09 | lean-categories | [59b78137ec](https://github.com/dzackgarza/lean-categories/commit/59b78137ec1d49dda6bb068be7480d0dd28c1fc8) | Merge CategoryGraph into LeanCategories (author date; historical discussion records August 10) |
| 2026-09-08 | sage-categories | [6b8601a651](https://github.com/dzackgarza/sage-categories/commit/6b8601a6517c7ea4775b70eb04136ead21825d4b) | Catlab functor calculus; checkpoint explicitly records red gates |
| 2026-09-08 | sage-categories | [da9059e06d](https://github.com/dzackgarza/sage-categories/commit/da9059e06d74315efc72b31ae237a8b4b6e4f221) | CAP finite diagrams; recorded three-vertex consumer pass, other gates still red |
| 2026-09-19 | sage-categories | [81153e102e](https://github.com/dzackgarza/sage-categories/commit/81153e102e33e7383503ee2d8f2294329eff5627) | Transport, coherence, generic construction ownership and private engines |
| 2026-09-19 | sage-categories | [1ee4883aa7](https://github.com/dzackgarza/sage-categories/commit/1ee4883aa7749aeb7f85504ea4864d349b99262b) | Correct novelty claim: already-existing cell/Catlab integration |
| 2026-10-25 | lean-cas-dsl | [0a686e3b2e](https://github.com/dzackgarza/lean-cas-dsl/commit/0a686e3b2e513c959c635639c094988cc104dc44) | Record CAP, explicit models and Catlab/homotopy prior art |
| 2026-10-25 | lean-cas-dsl | [8d49d33434](https://github.com/dzackgarza/lean-cas-dsl/commit/8d49d33434cc938865b942d8a98afe6af598b3cb) | Typed deferred requests with actual retained operands |
| 2026-10-26 | lean-categories | [f657b90ce3](https://github.com/dzackgarza/lean-categories/commit/f657b90ce37e1fcd8a21c9ec8399ea6a7c5414e1) | Publish checked whole-family computational derivations |
| 2026-10-26 | lean-cas-dsl | [9af2a50792](https://github.com/dzackgarza/lean-cas-dsl/commit/9af2a5079288b86e50766bd4ed1b9b68f6a2bd3a) | Integrate checked derivations and retained execution interfaces; source checkpoint |
| 2026-10-31 | sage-extensions | [3362ccec0e](https://github.com/dzackgarza/sage-extensions/commit/3362ccec0e26d599916c0d0becb76aa94d051cce) | Repair public lattice isometry as complete formed-module arrow |
| 2026-11-18 | lean-categories | [01cb946bec](https://github.com/dzackgarza/lean-categories/commit/01cb946beced1d4a3366a61f74be37c580c556fe) | RouteDiscovery finite-edge enclosure; named finiteness hypothesis |
| 2026-11-27 | lean-cas-dsl | [42e58732d1](https://github.com/dzackgarza/lean-cas-dsl/commit/42e58732d11d0b62b43ada0dc5911825cc6c335d) | Re-cut milestones and feedback loop |
| 2026-11-27 | lean-cas-dsl | [4b50dc5a28](https://github.com/dzackgarza/lean-cas-dsl/commit/4b50dc5a28b3083ea703800ff043a3742e7c6128) | Remove whole acceptance files from routine task loops |
| 2026-11-28 | cas-dsl | [55ca79913b](https://github.com/dzackgarza/cas-dsl/commit/55ca79913b00dbe50db2a2ae3b1ad67913275984) | Rejected interrupted Slice 1 prototype |
| 2026-11-28 | cas-dsl | [13d7e85ac7](https://github.com/dzackgarza/cas-dsl/commit/13d7e85ac7fa4da255231c7c641d6ab61f20f052) | Adopt native Frontier Simplify extension |
| 2026-12-04 | cas-dsl | [4831d85c17](https://github.com/dzackgarza/cas-dsl/commit/4831d85c17e68fccb039ab2d5f1c87d6ecf26c83) | Consolidate categorical inheritance, CAS prior art, and native feedback across specification artifacts |
| 2026-12-11 | cas-dsl | [ebbaeecda1](https://github.com/dzackgarza/cas-dsl/commit/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25) | Publish repository history and archived issue evidence |

## Conversation provenance in the historical issue

These are already-published archive locators from supplements IV onward. The original private conversations are not reproduced or linked as if publicly available. The dated topic and corresponding public historical discussion identify the evidence. See the original archive with appropriate access.

| Historical topic | Conversation source locator(s) | Public evidence |
| --- | --- | --- |
| April 1 — Computational proof and validation | Agent Proof Failures, 69cd1b06. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| Early May — Planning systems, semantic tools, and frontier-model consultation | Improving Agent Capabilities, 69f6e90f; Codex Skill Audit, 69f8461c; AI Coding Agent Guidance, 69f8493c; Information architecture guidance, 69f9879a; Feature Plan Guidance, 69f9aa3f; Jerryboree and Agent Review, 69fc4a91. The manifest also identifies the early Nimbalyst planning discussions on May 2. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| May 18 — Attempt to enforce the category system statically rather than through prose | Mypy Plugin for Sage, 6a0ae204; Spec Enforcement in Sage, 6a0af937. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| May 28–29 — Direct attempt to replace ledger work with mathematical thought | Agent Failures and Repo Guidelines, 6a18612c; Agent Pathology Analysis, 6a1967a0. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| June 5 — Goalcraft repeatedly recreated the unwanted substitute task | Workflow Analysis and Issues, 6a226dda. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| June 7–12 — Separate evaluation and implementation; reduce owned logic | Adversarial Reward-Hacking Control, 6a256f8b; CI Agent Failures, 6a25ded5; General Agent Workflow, 6a2c6920; LLM Memory System Design, 6a2c708c. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| June 21 — Instructions themselves became a subject of attempted empirical remediation | AB Testing AGENTS.md Files, 6a37b32b. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| June 28 — Language choice | Mathematical Workflow Language Choice, 6a40e6fe. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| July 4–8 — Sage vocabulary versus a mathematically restrictive DSL | Sage DSL Vocabulary, 6a497e30; Designing Mathematical DSL, 6a4e77cf. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| July 16–29 — Resolve the apparent conflict between Sage's computational category system and Lean's authority | Categorical Spike vs DSL, 6a588dd6; Sagemath as DSL, 6a5ba4b9; DSL Specification Consolidation, 6a5bace5; Rewriting Sage in Lean, 6a69dae0; Jupyter kernel for DSL, 6a69d2ae. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| August 25–30 — Generic functorial core, not Sage-specific patches | Build Functorial Core Kernel, 6a8d2809; Sage Categories R1 Blocker, 6a94557a; Update category kernel plan, 6a947669. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| September 7 — Delegate the mathematical algorithms rather than reinvent them | Review Remediation Plan, 6a9e78b2; Run tree sage categories, 6a9e97c9. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| September 16 and 26 — Structural import checks and independent kernel review | Work Status Update, 6aaaaa3d; Review kernel completion, 6ab80637, 6ab80e8b, 6ab8122b, 6ab812c3; related formalization realization-stub review 6ab7bcc3. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| E. September — The convergence steward was another remediation, and another source of failure | Complete categorical actions work, 6a9e503a; Convergence Steward, 6aa6c4a1; Preamble Work Hourly, 6aaa20f7; Convergence Steward :20, 6aae97e1; Check rack progression, 6ab4d87a. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| F. Result of this entire period | The September 29 Lean Cas DSL Intent conversation (6abb738f) marks a distinct change. The accumulated Python category and management experience led to a design in which the authoritative mathematical universe, the generic interpreter, and independently supplied native computations are distinct responsibilities, with the strongest guarantees enforced by their actual contracts rather than inferred from an implementation's good intentions. The formal mathematics is independent of the leaf code; an untrusted backend supplies a typed answer, not a proof that defines the meaning of its own answer. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) |
| 1. October 1–3 — B0 and the self-blocking governance problem | Assess Repo Progress, 6abe6ff4, 31 user turns. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| 2. October 3–10 — Static and lexical enforcement began to obstruct the architecture it was supposed to protect | typing workers 6ac0f426 and 6ac0f43b; Gate resolution ruling, 6aca5d61; independent leaf workers 6aca1c1d and 6aca1c3c. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| Define the MVP by what it unlocks | Define Kernel MVP Readiness, 6adb3372; Kernel MVP Integration, 6adb3f9a; Finish Kernel MVP Work, 6adc8d51. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| Major correction to the historical chronology: category-as-leaf was already explained October 25–26 | Lean CAS DSL MVP progress, 6addd784, 20 user turns. Public corroboration: lean-cas-dsl #69, Addendum V (2026-10-26), re-read during this investigation. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| October 27–28 — Reducers/state machines as a remedy to the kernel, not more management tooling | Kernel Refactor CI, 6ae07a52; Kernel Implementation Plan, 6ae0f2b3; Architecture assessment, 6ae1aa6d. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| October 29 — Preserve higher mathematical structure, but do not invent requirements unrelated to the product | Revised categorical specifications, 6ae328ee; #81 and #82. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| November 2 — Actual Spec Kit, precise invariants, independent mathematical planning | Analyze Lean CAS DSL Architecture, 6ae82a39, 43 user turns. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| November 17 — Directly examine whether the proposed architecture makes the correct work the easy work | Analyze Architecture Failures, 6afbaccc, 29 user turns; public issue #91 and associated later decisions. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| 5. November 25–28 — The feedback loop became a measurable obstruction in its own right | Lean CAS DSL advancement check, 6b06716a; Lean Cas DSL Progress Check, 6b08c940; Continue Lean CAS DSL Workstream, 6b0a78f2; related conversation 6b0a77ff. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| November 30 — Automated convergence of the actual specification | Schedule hourly CAS convergence, 6b0d6309. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| December 4 — Native feedback infrastructure, not a performance benchmarking project | Cas Dsl Feedback Loop Analysis, 6b12af66; cas-dsl #16, lean-categories #248. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| December 4 — Native feedback infrastructure, not a performance benchmarking project | The November 28 control-plane conversation (6b0a82f6) provides a parallel example outside the CAS repository: the owner objected to an ungrounded warm-attach timing gate, but also rejected gutting Spec Kit or deleting useful timing evidence. The general lesson is not "never measure" or "never use a workflow". It is to require the actual helpful facility and keep measurements and controls proportionate to the observed problem. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| December 7–10 — Recurrence through machine authorization and connector failures | CAS DSL Spec Convergence, 6b16e984; Investigate Laptop Automation, 6b1af2b3. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |
| 7. December 9 — Research into mathematically informed workflows and the risk of repeating the earlier control mistakes | Mathematical Workflow Reconstruction, 6b198494; Research Agent Workflows, 6b1929d4. Public mathematical-research-session retrospective. | [Historical supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) |

| 1. The May planning system was itself an attempted remedy for earlier uncontrolled work | May 2, **Sprint Tasks for Compliance**, 69f62e7f; **Nimbalyst Task Management**, 69f68242; **Organizing Agent Projects**, 69f687eb and 69f6899a; **Nimbalyst Agent Project System**, 69f689aa; May 4, **DAG for Sprint Planning**, 69f84d87; May 5, **Feature Plan Guidance**, 69f9aa3f. | [Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518) |
| 2. The Goalcraft remedy itself underwent adversarial redesign | June 5, **Workflow Analysis and Issues**, 6a226dda; **How Goals Work in Codex**, 6a229fa6; **Mathematical Goal for Lattice**, 6a22a47d. These follow the May 28–29 pathology discussions already covered in supplement IV. | [Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518) |
| 3. June mathematical design: the specification itself should express why an operation exists | June 5, **Mathematical Goal for Lattice**, 6a22a47d, especially turns 2–12. Related June 21 **Local Agents in Math Research**, 6a3806cd, and June 23 **Feedback Incorporation Plan**, 6a3ab041. | [Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518) |
| 4. May 27 static-typing reclassification was also a failure of mathematical judgment and pacing | **Progress on Stubs Completion**, 6a16ce9f, 26 user turns, beginning May 27. Related public sources [sage-stubs #5](https://github.com/dzackgarza/sage-stubs/issues/5), [lattice-research #6](https://github.com/dzackgarza/lattice-research/issues/6), and the mypy-plugin history discussed in supplement III. | [Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518) |
| 5. July 3–14: actual mathematical interfaces, not merely better implementation names | July 3, **SageMath Lattice Theory Issues**, 6a47fc4c; July 13, **Category-Theoretic Lattice Design**, 6a552928; July 14, **DSL for Homotopy Type Theory**, 6a56842f. | [Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518) |
| 6. July 20–23: the normalized category graph and the original JSON-authority failure | **LeanSage Bridge**, 6a5e6755, 31 user turns; **Project Foundations Review**, 6a615d23, 19 user turns. Public historical implementation: [research PR #278](https://github.com/dzackgarza/research/pull/278). See also the original Sage category inventory and [research #18 history's preceding provenance sections]. | [Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518) |
| 7. August 22–29: the supposedly simple first-class functor interface, and the optimistic readiness assessment | **Architectural Plan Write**, 6a899db5; August 29, **Audit Sage Internals**, 6a927f8c; **Audit Sage Machinery**, 6a927f95; **Dependency Review Verdict**, 6a9337c6. | [Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518) |
| 1. September: automatic continuation and the actual cost of its control mechanism | **Commit and Push Sync Plan**, 6aa980fc (September 15); **Set Up Hourly Task**, 6aaa1aa0 (September 16); **Auto-Continuation Steward**, 6ab023fe (September 20), and its continuation 6ab0a139 (September 21); **Schedule Repository Stewardship**, 6ab93547 (September 27). These extend the stewardship history in supplement IV. | [Supplement VII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) |
| 2. September–October: ungrounded timing gates were already obstructing the Sage substrate | **Research progress audit**, 6ad5b624, beginning October 19. This is a substantive predecessor of the October Lean feedback-loop analyses, the November KM0 timing work and the December Lean Beam correction. | [Supplement VII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) |
| 3. September 1: the indefinite-lattice port was a direct experiment in the intended research/computation boundary | **Plan lattice algorithm extraction**, 6a9696a7, 13 user turns. The associated lineage is [sage-indefinite-port](https://github.com/dzackgarza/sage-indefinite-port); this is a research consumer/native computation project, not the generic CAS kernel. | [Supplement VII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) |
| 4. October: when a mathematical consumer finally began using the substrate, the exact architectural deficiencies became visible | **Finish sage indefinite port**, 6ad23c3b; **Sage Indefinite Port Worker**, 6ad273dd; **Sage Port Steward :30**, 6ad5039c; **Sage Indefinite Port Worker**, 6ad5c4cc; **Sage Port Steward :00**, 6ad7a2f0; **Kernel flipping failure**, 6add3ae9. | [Supplement VII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) |
| 5. October 1: the bootstrap/steady-state correction had a second important error | **Assess Repo Progress**, 6abe6ff4, turn 10. | [Supplement VII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) |
| 6. October 28: the original alternative execution architecture, and the subsequent choice to keep Lean as the single interpreter | **Lean CAS Progress Analysis**, 6ae1a30d, final reassessment (the distinct conversation preceding the longer Architecture assessment, 6ae1aa6d). | [Supplement VII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) |
| 7. November 22: comparison with Sagebrush and passagemath refined what modularity actually means | **Sagebrush Porting Progress**, 6b02945c, nine user turns. It extends the November 17 comparison discussed in supplement V. | [Supplement VII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) |
| 8. November–December: the broader state-machine/orchestration remediation also needs to be understood historically | **OpenMath supervision setup**, 6b03d2a3; **OpenMath orchestration status**, 6b047711; **Implement remediation checks**, 6b0993c5. This is a related mathematical-agent orchestration experiment rather than the CAS's mathematical kernel itself. It belongs in this history only insofar as it is another actual attempt to eliminate repeated agent failures through explicit execution control. | [Supplement VII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) |

## Git and issue source register

Entries are grouped by repository and kind. Short commit locators resolved during this audit are expanded to their full SHA here. Other source URLs are retained as cited; this is not an assertion that every link or every historical claim was independently reverified. Pinned files, moving-branch files and discussion anchors have different evidentiary status. For current work, use the current constitution, specification and roadmap.

Repositories: [cas-dsl](#dzackgarzacas-dsl) · [research](#dzackgarzaresearch) · [category-specs](#dzackgarzacategory-specs) · [lattice-impl](#dzackgarzalattice-impl) · [lattice-research](#dzackgarzalattice-research) · [sage-categories](#dzackgarzasage-categories) · [sage-extensions](#dzackgarzasage-extensions) · [lean-categories](#dzackgarzalean-categories) · [lean-cas-dsl](#dzackgarzalean-cas-dsl) · [lean-cas-dsl-leaf-contracts](#dzackgarzalean-cas-dsl-leaf-contracts) · [lean-cas-dsl-leaves](#dzackgarzalean-cas-dsl-leaves) · [AlgebraicJulia/GATlab.jl](#algebraicjuliagatlab.jl) · [Verified-zkEVM/CompPoly](#verified-zkevmcomppoly) · [alkahest-cas/alkahest](#alkahest-casalkahest) · [deepai-org/catlab](#deepai-orgcatlab) · [ai](#dzackgarzaai) · [sage-stubs](#dzackgarzasage-stubs) · [sagemath-mypy-plugin](#dzackgarzasagemath-mypy-plugin) · [github/spec-kit](#githubspec-kit) · [homalg-project/CAP_project](#homalg-projectcap_project) · [homalg-project/CategoricalTowers](#homalg-projectcategoricaltowers) · [kim-em/hex-dev](#kim-emhex-dev) · [lean-dojo/SymLean](#lean-dojosymlean) · [leanprover/hex](#leanproverhex) · [nthiery/sage-gap-semantic-interface](#nthierysage-gap-semantic-interface) · [pishleback/Algebraeon](#pishlebackalgebraeon)

### dzackgarza/cas-dsl

**Commits**

- [initial cas-dsl commit 0bc965c8](https://github.com/dzackgarza/cas-dsl/commit/0bc965c829484e53d1c334611d8ee67c820d7d64) — [History L661](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1006), [Evidence L231](history-evidence.md?plain=1#L231), [Evidence L805](history-evidence.md?plain=1#L805)
- [2026-11-28: Adopt native Frontier Simplify extension (13d7e85a)](https://github.com/dzackgarza/cas-dsl/commit/13d7e85ac7fa4da255231c7c641d6ab61f20f052)
- [all-Lean kernel correction 303359ac](https://github.com/dzackgarza/cas-dsl/commit/303359acf43f48528235913429c351c143885649) — [History L661](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1006), [Evidence L235](history-evidence.md?plain=1#L235), [Evidence L820](history-evidence.md?plain=1#L820)
- [Co-development correction 3064b4ba](https://github.com/dzackgarza/cas-dsl/commit/3064b4ba1c5924b3c34bb60d9e134300740748ed) — [History L662](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1007), [Evidence L237](history-evidence.md?plain=1#L237), [Evidence L820](history-evidence.md?plain=1#L820)
- [December 4 consolidation (4831d85c)](https://github.com/dzackgarza/cas-dsl/commit/4831d85c17e68fccb039ab2d5f1c87d6ecf26c83) — [History L764](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1109)
- [2026-11-28: Rejected interrupted Slice 1 prototype (55ca7991)](https://github.com/dzackgarza/cas-dsl/commit/55ca79913b00dbe50db2a2ae3b1ad67913275984)
- [remove rejected prototype 86e16901](https://github.com/dzackgarza/cas-dsl/commit/86e169012e568fa364b7a11ad91e73e80ee33280) — [History L661](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1006), [History L808](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1153), [Evidence L236](history-evidence.md?plain=1#L236) (+2 other mentions)
- [category-as-leaf 95b00035](https://github.com/dzackgarza/cas-dsl/commit/95b00035787c8e74968162fe7cc21d69088d6460) — [History L662](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1007), [Evidence L238](history-evidence.md?plain=1#L238), [Evidence L820](history-evidence.md?plain=1#L820)
- [December 6 workflow correction (bf535a65)](https://github.com/dzackgarza/cas-dsl/commit/bf535a656fee34c3efdf4af4b9d37fc6cc688ef0) — [Evidence L824](history-evidence.md?plain=1#L824)
- [commit/d6dea2e496485fc873d8bab97999a638c31dd9b7](https://github.com/dzackgarza/cas-dsl/commit/d6dea2e496485fc873d8bab97999a638c31dd9b7) — [Evidence L822](history-evidence.md?plain=1#L822)
- [2026-12-11: Publish repository history and archived issue evidence (ebbaeecd)](https://github.com/dzackgarza/cas-dsl/commit/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25)
- [owner-approved reset/resumption record f11582e (f11582e9)](https://github.com/dzackgarza/cas-dsl/commit/f11582e9dd9610dc6eaafe51674a1d06541c56fd) — [Evidence L805](history-evidence.md?plain=1#L805)

**Issues and pull requests**

- [current roadmap #1](https://github.com/dzackgarza/cas-dsl/issues/1) — [History L877](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1222), [Evidence L24](history-evidence.md?plain=1#L24)
- [December 4 first-slice audit on cas-dsl #2](https://github.com/dzackgarza/cas-dsl/issues/2#issuecomment-7237460984) — [Evidence L834](history-evidence.md?plain=1#L834)
- [Recovery record (#2)](https://github.com/dzackgarza/cas-dsl/issues/2#issuecomment-7237848415) — [Evidence L370](history-evidence.md?plain=1#L370), [Evidence L809](history-evidence.md?plain=1#L809)
- [#7](https://github.com/dzackgarza/cas-dsl/issues/7) — [History L887](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1232)
- [#8](https://github.com/dzackgarza/cas-dsl/issues/8) — [History L888](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1233)
- [#9](https://github.com/dzackgarza/cas-dsl/issues/9) — [History L889](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1234)
- [Object-directed specification inspection (#10)](https://github.com/dzackgarza/cas-dsl/issues/10) — [History L466](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L811), [History L890](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1235)
- [cas-dsl #16](https://github.com/dzackgarza/cas-dsl/issues/16) — [Evidence L1445](history-evidence.md?plain=1#L1445)
- [December 5 feedback audit (#16)](https://github.com/dzackgarza/cas-dsl/issues/16#issuecomment-7411921233) — [Evidence L834](history-evidence.md?plain=1#L834)
- [#17](https://github.com/dzackgarza/cas-dsl/issues/17) — [History L632](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L977), [History L891](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1236)
- [#17's earlier closing comment](https://github.com/dzackgarza/cas-dsl/issues/17#issuecomment-7556125967) — [Evidence L1068](history-evidence.md?plain=1#L1068)
- [Its explicit correction (#17)](https://github.com/dzackgarza/cas-dsl/issues/17#issuecomment-7559319731) — [Evidence L1068](history-evidence.md?plain=1#L1068)
- [#17's recovered-source and owner index](https://github.com/dzackgarza/cas-dsl/issues/17#issuecomment-7617995389) — [Evidence L354](history-evidence.md?plain=1#L354)
- [The complete historical issue body (#18)](https://github.com/dzackgarza/cas-dsl/issues/18) — [History L15](https://github.com/dzackgarza/cas-dsl/blob/d511fd15c400de1f9080a7e4e2f8a912b6955d76/HISTORY.md?plain=1#L15), [History L908](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1253), [Evidence L3](history-evidence.md?plain=1#L3) (+1 other mentions)
- [Supplement I: early failures, Sage containment and the October stall (#18)](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617132555) — [History L909](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1254), [Evidence L349](history-evidence.md?plain=1#L349), [Evidence L386](history-evidence.md?plain=1#L386) (+1 other mentions)
- [Supplement II: November failed redesigns, planning and the reset (#18)](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617203015) — [History L910](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1255), [Evidence L350](history-evidence.md?plain=1#L350), [Evidence L640](history-evidence.md?plain=1#L640)
- [Supplement III: overlooked mathematical and verification defects, archival recovery (#18)](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617851772) — [History L911](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1256), [Evidence L352](history-evidence.md?plain=1#L352), [Evidence L889](history-evidence.md?plain=1#L889)
- [Supplement IV (#18)](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350) — [History L830](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1175), [History L912](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1257), [Evidence L1072](history-evidence.md?plain=1#L1072) (+1 other mentions)
- [Supplement V (#18)](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711) — [History L831](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1176), [History L913](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1258), [Evidence L1284](history-evidence.md?plain=1#L1284)
- [Research #27](https://github.com/dzackgarza/cas-dsl/issues/27) — [History L781](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1126)

**Source files and trees**

- [constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md) — [Evidence L24](history-evidence.md?plain=1#L24), [Evidence L163](history-evidence.md?plain=1#L163), [Evidence L295](history-evidence.md?plain=1#L295)
- [constitution, principle II](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md#ii-mathematical-meaning-has-one-independent-authority) — [Evidence L305](history-evidence.md?plain=1#L305)
- [category-version milestones](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/category-versions.md) — [Evidence L330](history-evidence.md?plain=1#L330)
- [current CAS feature specification](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/spec.md) — [Evidence L330](history-evidence.md?plain=1#L330)

**Other repository locators**

- [cas-dsl](https://github.com/dzackgarza/cas-dsl) — [Evidence L278](history-evidence.md?plain=1#L278)

### dzackgarza/research

**Commits**

- [commit/047e84dbacf9a37fbfac742add14c13b018e1126](https://github.com/dzackgarza/research/commit/047e84dbacf9a37fbfac742add14c13b018e1126) — [Evidence L83](history-evidence.md?plain=1#L83)
- [research extraction 279bde69](https://github.com/dzackgarza/research/commit/279bde696de69dee3c9feafd4cdea4e93c74a9ad) — [History L659](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1004), [Evidence L203](history-evidence.md?plain=1#L203)
- [commit/425fc384807215758d79b28f1579eb92592ef8d7](https://github.com/dzackgarza/research/commit/425fc384807215758d79b28f1579eb92592ef8d7) — [Evidence L80](history-evidence.md?plain=1#L80)
- [commit/44ef95def3e874474c2da9045447127d03c370fb](https://github.com/dzackgarza/research/commit/44ef95def3e874474c2da9045447127d03c370fb) — [Evidence L88](history-evidence.md?plain=1#L88)
- [commit/49b08952fc3b44d82b1a55e582eb56fccfda947d](https://github.com/dzackgarza/research/commit/49b08952fc3b44d82b1a55e582eb56fccfda947d) — [Evidence L88](history-evidence.md?plain=1#L88)
- [commit/513ac1a657f8a6f689d8ddd416b0763fb540399d](https://github.com/dzackgarza/research/commit/513ac1a657f8a6f689d8ddd416b0763fb540399d) — [Evidence L367](history-evidence.md?plain=1#L367), [Evidence L496](history-evidence.md?plain=1#L496)
- [commit/6fc45528ab17a57fcead08b55ef0dff5a19e2248](https://github.com/dzackgarza/research/commit/6fc45528ab17a57fcead08b55ef0dff5a19e2248) — [Evidence L85](history-evidence.md?plain=1#L85)
- [commit/9c9b85f79be624071f3c5275213c6ea12ffb85b8](https://github.com/dzackgarza/research/commit/9c9b85f79be624071f3c5275213c6ea12ffb85b8) — [Evidence L82](history-evidence.md?plain=1#L82)
- [September 13 commit (9d10b491)](https://github.com/dzackgarza/research/commit/9d10b4918c103c4061f1ed93c3bc4036cb7055c9) — [Evidence L364](history-evidence.md?plain=1#L364), [Evidence L492](history-evidence.md?plain=1#L492)
- [commit/acc072b6f4f4c66d483899cabf84cd2fdcfa822a](https://github.com/dzackgarza/research/commit/acc072b6f4f4c66d483899cabf84cd2fdcfa822a) — [Evidence L84](history-evidence.md?plain=1#L84)
- [Research first-class functor kernel bbea1c84](https://github.com/dzackgarza/research/commit/bbea1c84b7351baff89ce00464c9c940d27abfab) — [History L653](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L998), [Evidence L73](history-evidence.md?plain=1#L73)
- [commit/bf4c5bd9f8e6e7a0a212838c505daf77c4ce61b9](https://github.com/dzackgarza/research/commit/bf4c5bd9f8e6e7a0a212838c505daf77c4ce61b9) — [Evidence L205](history-evidence.md?plain=1#L205)
- [commit/c066f10beb76522733f85a135dc740c06c572537](https://github.com/dzackgarza/research/commit/c066f10beb76522733f85a135dc740c06c572537) — [Evidence L208](history-evidence.md?plain=1#L208)
- [commit/d56fe691d59e52588340c62b8b114f8973ffbcb8](https://github.com/dzackgarza/research/commit/d56fe691d59e52588340c62b8b114f8973ffbcb8) — [Evidence L204](history-evidence.md?plain=1#L204)
- [commit/d62f3445421a9f3579ca78bc4cd6742270035e1f](https://github.com/dzackgarza/research/commit/d62f3445421a9f3579ca78bc4cd6742270035e1f) — [Evidence L207](history-evidence.md?plain=1#L207)
- [commit/d65f87bb230df90fe9e198f52eaeb8a9f794bbb1](https://github.com/dzackgarza/research/commit/d65f87bb230df90fe9e198f52eaeb8a9f794bbb1) — [Evidence L86](history-evidence.md?plain=1#L86)
- [commit/d69f7583f031bcec8596863aac4bba781ab89dd1](https://github.com/dzackgarza/research/commit/d69f7583f031bcec8596863aac4bba781ab89dd1) — [Evidence L81](history-evidence.md?plain=1#L81)
- [commit/e7028a13c5b34c9792c9bfb7fc7a7614aec03a3a](https://github.com/dzackgarza/research/commit/e7028a13c5b34c9792c9bfb7fc7a7614aec03a3a) — [Evidence L88](history-evidence.md?plain=1#L88)
- [commit/e8866fb1f232deed6c105e80cbbfc580732c90ed](https://github.com/dzackgarza/research/commit/e8866fb1f232deed6c105e80cbbfc580732c90ed) — [Evidence L446](history-evidence.md?plain=1#L446)
- [restore independent expectations ea138dc5](https://github.com/dzackgarza/research/commit/ea138dc50fc9a5ff1d81e0eeaabea803dd53c3e4) — [History L659](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1004), [Evidence L206](history-evidence.md?plain=1#L206)
- [commit/ea26f1d13115edcdd7142c00a47770e12a3a73aa](https://github.com/dzackgarza/research/commit/ea26f1d13115edcdd7142c00a47770e12a3a73aa) — [Evidence L209](history-evidence.md?plain=1#L209)
- [spike absorption (fce77d58)](https://github.com/dzackgarza/research/commit/fce77d581cc7bf00e00cafae58df42859cbfec17) — [History L653](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L998), [Evidence L79](history-evidence.md?plain=1#L79)

**Issues and pull requests**

- [research programme (#46)](https://github.com/dzackgarza/research/issues/46) — [Evidence L211](history-evidence.md?plain=1#L211)
- [Research #79](https://github.com/dzackgarza/research/issues/79) — [History L461](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L806), [Evidence L71](history-evidence.md?plain=1#L71)
- [Research #197](https://github.com/dzackgarza/research/issues/197) — [Evidence L935](history-evidence.md?plain=1#L935), [October prior-art review L72](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md?plain=1#L72)
- [follow-up on research #197](https://github.com/dzackgarza/research/issues/197#issuecomment-6399764728) — [Evidence L1042](history-evidence.md?plain=1#L1042)
- [research PR #278](https://github.com/dzackgarza/research/pull/278) — [Evidence L116](history-evidence.md?plain=1#L116)
- [Research #310, August 5](https://github.com/dzackgarza/research/issues/310) — [Evidence L937](history-evidence.md?plain=1#L937)
- [#310](https://github.com/dzackgarza/research/issues/310#issuecomment-6632217510) — [Evidence L941](history-evidence.md?plain=1#L941)
- [Research #332](https://github.com/dzackgarza/research/issues/332) — [Evidence L939](history-evidence.md?plain=1#L939)
- [#332](https://github.com/dzackgarza/research/issues/332#issuecomment-6632272261) — [Evidence L941](history-evidence.md?plain=1#L941)
- [October 24 redirection of research #384](https://github.com/dzackgarza/research/issues/384#issuecomment-6386752509) — [Evidence L504](history-evidence.md?plain=1#L504)
- [November 4 closure (#384)](https://github.com/dzackgarza/research/issues/384#issuecomment-6635730709) — [Evidence L504](history-evidence.md?plain=1#L504)
- [Research #928, December 9](https://github.com/dzackgarza/research/issues/928) — [Evidence L996](history-evidence.md?plain=1#L996)
- [research #933](https://github.com/dzackgarza/research/issues/933) — [Evidence L998](history-evidence.md?plain=1#L998)
- [#935](https://github.com/dzackgarza/research/issues/935) — [Evidence L998](history-evidence.md?plain=1#L998)

**Source files and trees**

- [April 13 lattice language](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/written-spec/lattice_methods_recovered_from_codex_transcript_2026_04_13.sage) — [History L458](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L803), [History L116](https://github.com/dzackgarza/cas-dsl/blob/d511fd15c400de1f9080a7e4e2f8a912b6955d76/HISTORY.md?plain=1#L116), [Evidence L36](history-evidence.md?plain=1#L36)
- [tensor product with universal bilinear map and factorization](https://github.com/dzackgarza/research/blob/681c152ed44b67849e54eed80aa5fc1832307ae6/tests/constructions/test_tensor_product_modules_construct.sage) — [Evidence L606](history-evidence.md?plain=1#L606)
- [wide equalizer/coequalizer with actual inclusions and quotient projections](https://github.com/dzackgarza/research/blob/681c152ed44b67849e54eed80aa5fc1832307ae6/tests/constructions/test_wide_equalizer_coequalizer_constructions_construct.sage) — [Evidence L606](history-evidence.md?plain=1#L606)
- [formed-module Mono complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#formed-module-mono-has-a-first-component-only-definition) — [Evidence L990](history-evidence.md?plain=1#L990)
- [October 16 Hodge-isometry planning complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#hodge-isometry-planning-did-not-assign-the-general-hodge-categories) — [Evidence L984](history-evidence.md?plain=1#L984)
- [singular-cohomology complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#integral_singular_cohomology-names-two-spaces-on-schemes) — [Evidence L1060](history-evidence.md?plain=1#L1060)
- [formed-map expectation complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#protected-formed-map-expectations-conflate-two-preservation-laws) — [Evidence L988](history-evidence.md?plain=1#L988)
- [lattice-dispatch complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#semantic-lattice-dispatch-must-retain-the-represented-orbit-flag-and-sign-data) — [Evidence L1062](history-evidence.md?plain=1#L1062)
- [parameterized-category graph collapsing fibres to self-edges](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#source-category-graph-slices-collapse-parameterized-fibres-into-self-edges) — [Evidence L1044](history-evidence.md?plain=1#L1044)
- [same ledger](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#the-live-todo-has-dependency-edges-to-absent-nodes) — [Evidence L962](history-evidence.md?plain=1#L962)
- [October 16 complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#the-required-reading-does-not-fit-a-worker-context) — [Evidence L962](history-evidence.md?plain=1#L962)
- [toric base-change complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#toric-scalar-base-change-drops-the-toric-construction-data) — [Evidence L1060](history-evidence.md?plain=1#L1060)
- [research design at d5b8b78](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/docs/constructor-architecture.md) — [October prior-art review L12](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md?plain=1#L12)
- [historical constructor-architecture record](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/docs/constructor-architecture.md#what-the-history-requires) — [Evidence L441](history-evidence.md?plain=1#L441)
- [May 29 object-before-artifact rule](https://github.com/dzackgarza/research/blob/e97780e442e6c6dd4ef3c4b436c3c156929eb555/.agents/memories/category-spec-epistemic-foundation.md) — [History L116](https://github.com/dzackgarza/cas-dsl/blob/d511fd15c400de1f9080a7e4e2f8a912b6955d76/HISTORY.md?plain=1#L116), [Evidence L54](history-evidence.md?plain=1#L54)
- [Research AGENTS.md](https://github.com/dzackgarza/research/blob/main/AGENTS.md) — [Evidence L493](history-evidence.md?plain=1#L493), [Evidence L494](history-evidence.md?plain=1#L494)
- [Research AGENTS.md, Architecture before tests](https://github.com/dzackgarza/research/blob/main/AGENTS.md#architecture-before-tests-always-on) — [Evidence L187](history-evidence.md?plain=1#L187), [Evidence L364](history-evidence.md?plain=1#L364), [Evidence L495](history-evidence.md?plain=1#L495)
- [Research AGENTS.md's evidence model](https://github.com/dzackgarza/research/blob/main/AGENTS.md#the-evidence-model-nothing-from-a-leaf-is-trusted) — [Evidence L1001](history-evidence.md?plain=1#L1001)
- [archived preamble](https://github.com/dzackgarza/research/blob/main/archives/preamble/README.md) — [History L653](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L998), [Evidence L90](history-evidence.md?plain=1#L90)
- [GitHub conversations](https://github.com/dzackgarza/research/blob/main/archives/provenance/lattice-research/github-conversations.json) — [Evidence L408](history-evidence.md?plain=1#L408)
- [Coble programme](https://github.com/dzackgarza/research/blob/main/archives/provenance/lattice-research/GOAL.md) — [Evidence L394](history-evidence.md?plain=1#L394)
- [Original QC report](https://github.com/dzackgarza/research/blob/main/archives/provenance/lattice-research/QC_REPORT.md) — [Evidence L362](history-evidence.md?plain=1#L362), [Evidence L396](history-evidence.md?plain=1#L396)
- [research layout history](https://github.com/dzackgarza/research/blob/main/docs/agents/repository-layout.md#category_specs-and-the-absorbed-spikes-prior-attempts-at-the-same-substrate) — [Evidence L65](history-evidence.md?plain=1#L65)
- [research foundations §47 and §51](https://github.com/dzackgarza/research/blob/main/references/mathematical-theory-foundations.md) — [History L483](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L828), [Evidence L305](history-evidence.md?plain=1#L305), [Current research L680](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L680)
- [research foundations §47](https://github.com/dzackgarza/research/blob/main/references/mathematical-theory-foundations.md#proposition-471-inheritance-by-composition-prop-inheritance-composition) — [Current research L679](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L679)
- [conditional rewriting result in §53.5](https://github.com/dzackgarza/research/blob/main/references/mathematical-theory-foundations.md#proposition-535-conditional-decision-by-convergent-rewriting-prop-rewriting-decision) — [Current research L703](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L703)
- [research architecture history](https://github.com/dzackgarza/research/blob/main/references/preamble-architecture.md) — [History L657](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1002)
- [historical preamble architecture analysis](https://github.com/dzackgarza/research/blob/main/references/preamble-architecture.md#what-recent-changes-establish) — [Evidence L94](history-evidence.md?plain=1#L94), [Evidence L439](history-evidence.md?plain=1#L439)
- [lattice specifications](https://github.com/dzackgarza/research/tree/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/lattice_spec) — [Evidence L36](history-evidence.md?plain=1#L36)
- [general Sage specifications](https://github.com/dzackgarza/research/tree/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec) — [Evidence L36](history-evidence.md?plain=1#L36)
- [literature tests](https://github.com/dzackgarza/research/tree/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/tests) — [Evidence L36](history-evidence.md?plain=1#L36)
- [17 variety specifications](https://github.com/dzackgarza/research/tree/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec) — [Evidence L36](history-evidence.md?plain=1#L36)
- [lattice-research archive](https://github.com/dzackgarza/research/tree/main/archives/provenance/lattice-research) — [History L632](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L977), [History L881](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1226), [Evidence L309](history-evidence.md?plain=1#L309)
- [Spec Core Query Workflow](https://github.com/dzackgarza/research/tree/main/archives/provenance/lattice-research/source-main/category_specs/spec_core) — [Evidence L40](history-evidence.md?plain=1#L40)

**Other repository locators**

- [research](https://github.com/dzackgarza/research) — [History L633](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L978), [Evidence L272](history-evidence.md?plain=1#L272)

### dzackgarza/category-specs

**Commits**

- [commit/1548b95702a644d433c3574d9b2b8ed99ffb11a9](https://github.com/dzackgarza/category-specs/commit/1548b95702a644d433c3574d9b2b8ed99ffb11a9) — [Evidence L1021](history-evidence.md?plain=1#L1021)
- [commit/1881a30753e99f34a3cf435ff6f7e9072030de64](https://github.com/dzackgarza/category-specs/commit/1881a30753e99f34a3cf435ff6f7e9072030de64) — [Evidence L1020](history-evidence.md?plain=1#L1020)
- [commit/2357910408486ae7bde562f8b84d371433881ed3](https://github.com/dzackgarza/category-specs/commit/2357910408486ae7bde562f8b84d371433881ed3) — [Evidence L1021](history-evidence.md?plain=1#L1021)
- [commit/84851f81c740bd832eca1eee332b4998260b4922](https://github.com/dzackgarza/category-specs/commit/84851f81c740bd832eca1eee332b4998260b4922) — [Evidence L1021](history-evidence.md?plain=1#L1021)
- [category-specs c456800 (c4568006)](https://github.com/dzackgarza/category-specs/commit/c456800674c9752eaff6f0b895921d70c19d164c) — [Evidence L1022](history-evidence.md?plain=1#L1022)
- [category-specs f5fd9de (f5fd9de8)](https://github.com/dzackgarza/category-specs/commit/f5fd9de8a8969bed69ed47bcb7f22827ca3c62b9) — [Evidence L1020](history-evidence.md?plain=1#L1020)

**Issues and pull requests**

- [restricted June category-spec audit (#1)](https://github.com/dzackgarza/category-specs/issues/1) — [History L116](https://github.com/dzackgarza/cas-dsl/blob/d511fd15c400de1f9080a7e4e2f8a912b6955d76/HISTORY.md?plain=1#L116), [Evidence L1026](history-evidence.md?plain=1#L1026)
- [December 6 category-specs reassessment (#1)](https://github.com/dzackgarza/category-specs/issues/1#issuecomment-7070098054) — [Evidence L1026](history-evidence.md?plain=1#L1026)
- [#2](https://github.com/dzackgarza/category-specs/issues/2) — [Evidence L1026](history-evidence.md?plain=1#L1026)
- [category-specs #5](https://github.com/dzackgarza/category-specs/issues/5#issuecomment-7546095335) — [Evidence L1030](history-evidence.md?plain=1#L1030)

**Source files and trees**

- [specification package metadata](https://github.com/dzackgarza/category-specs/blob/115f3ffc8e046f9a58f58adb171e0ce28b3136c8/pyproject.toml) — [Evidence L1022](history-evidence.md?plain=1#L1022)

**Other repository locators**

- [category-specs](https://github.com/dzackgarza/category-specs) — [History L632](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L977)

### dzackgarza/lattice-impl

**Commits**

- [lattice-impl 025235b (025235ba)](https://github.com/dzackgarza/lattice-impl/commit/025235ba7a20a7f02c3d15348ee9c677eb0e6b6b) — [Evidence L1022](history-evidence.md?plain=1#L1022)
- [lattice-impl checkpoint 337e04e (337e04e2)](https://github.com/dzackgarza/lattice-impl/commit/337e04e2e9c3b9025c75cb9e9aebec37077af85f) — [Evidence L1016](history-evidence.md?plain=1#L1016)
- [commit/4fd5ec1b4925cf47d909308a4cb4fc141cbf4be0](https://github.com/dzackgarza/lattice-impl/commit/4fd5ec1b4925cf47d909308a4cb4fc141cbf4be0) — [Evidence L1017](history-evidence.md?plain=1#L1017)
- [commit/5f3ede81760813ac3dec73e853a266e14a861f2d](https://github.com/dzackgarza/lattice-impl/commit/5f3ede81760813ac3dec73e853a266e14a861f2d) — [Evidence L1019](history-evidence.md?plain=1#L1019)
- [commit/a06d1d71272eb1e5598ac8338f2c93e0824661de](https://github.com/dzackgarza/lattice-impl/commit/a06d1d71272eb1e5598ac8338f2c93e0824661de) — [Evidence L1016](history-evidence.md?plain=1#L1016)
- [commit/c04ad2c2d0f565f71fec484751c584ef64534a78](https://github.com/dzackgarza/lattice-impl/commit/c04ad2c2d0f565f71fec484751c584ef64534a78) — [Evidence L1018](history-evidence.md?plain=1#L1018)
- [commit/c1be4f565a7686b877c1ac7825bfe3f7683a3420](https://github.com/dzackgarza/lattice-impl/commit/c1be4f565a7686b877c1ac7825bfe3f7683a3420) — [Evidence L1019](history-evidence.md?plain=1#L1019)
- [commit/e74473d0955b091cc90664545378ad4e53c2d67f](https://github.com/dzackgarza/lattice-impl/commit/e74473d0955b091cc90664545378ad4e53c2d67f) — [Evidence L1019](history-evidence.md?plain=1#L1019)

**Issues and pull requests**

- [lattice-impl #1](https://github.com/dzackgarza/lattice-impl/issues/1) — [Evidence L1026](history-evidence.md?plain=1#L1026)
- [lattice-impl reassessment (#1)](https://github.com/dzackgarza/lattice-impl/issues/1#issuecomment-7151147726) — [Evidence L1026](history-evidence.md?plain=1#L1026)
- [lattice-impl #4](https://github.com/dzackgarza/lattice-impl/issues/4#issuecomment-7546097381) — [Evidence L1030](history-evidence.md?plain=1#L1030)

**Source files and trees**

- [implementation package metadata](https://github.com/dzackgarza/lattice-impl/blob/fb6ad96d561f5440a846143cbcd2c2ab8a5dcc89/pyproject.toml) — [Evidence L1022](history-evidence.md?plain=1#L1022)

**Other repository locators**

- [lattice-impl](https://github.com/dzackgarza/lattice-impl) — [History L632](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L977)

### dzackgarza/lattice-research

**Issues and pull requests**

- [spec-core pivot (PR 2)](https://github.com/dzackgarza/lattice-research/pull/2) — [Evidence L408](history-evidence.md?plain=1#L408)
- [report kernel (PR 3)](https://github.com/dzackgarza/lattice-research/pull/3) — [Evidence L408](history-evidence.md?plain=1#L408)
- [lattice-research #6, May 27](https://github.com/dzackgarza/lattice-research/issues/6) — [Evidence L398](history-evidence.md?plain=1#L398)
- [#7](https://github.com/dzackgarza/lattice-research/issues/7) — [Evidence L400](history-evidence.md?plain=1#L400)
- [#8](https://github.com/dzackgarza/lattice-research/issues/8) — [Evidence L400](history-evidence.md?plain=1#L400)

**Other repository locators**

- [lattice-research](https://github.com/dzackgarza/lattice-research) — [Evidence L273](history-evidence.md?plain=1#L273)

### dzackgarza/sage-categories

**Commits**

- [commit/0f89547d5b42e233db16cf879bfa317301355a6d](https://github.com/dzackgarza/sage-categories/commit/0f89547d5b42e233db16cf879bfa317301355a6d) — [History L681](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1026)
- [2026-09-19: Correct novelty claim: already-existing cell/Catlab integration (1ee4883a)](https://github.com/dzackgarza/sage-categories/commit/1ee4883aa7749aeb7f85504ea4864d349b99262b) — [History L755](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1100)
- [D00 cleanup commit 20fd474 (20fd474c)](https://github.com/dzackgarza/sage-categories/commit/20fd474c1778f2540f64f39516b4de80b866277a) — [Evidence L1036](history-evidence.md?plain=1#L1036)
- [commit/3a8074538c5d6e9eae9357a6ada54747f10163f6](https://github.com/dzackgarza/sage-categories/commit/3a8074538c5d6e9eae9357a6ada54747f10163f6) — [Evidence L132](history-evidence.md?plain=1#L132)
- [commit/3fa33323cb70977ae12b05c04b0bff2974ee48](https://github.com/dzackgarza/sage-categories/commit/3fa33323cb70977ae12b05c04b0bff2974ee48) — [History L680](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1025)
- [commit/412b56fb025408f5e120e836c732b3fab4eed4cf](https://github.com/dzackgarza/sage-categories/commit/412b56fb025408f5e120e836c732b3fab4eed4cf) — [History L682](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1027)
- [commit/5e061f7d4852e4805f0daf23f85fb7e89527b246](https://github.com/dzackgarza/sage-categories/commit/5e061f7d4852e4805f0daf23f85fb7e89527b246) — [History L683](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1028)
- [2026-09-08: Catlab functor calculus; checkpoint explicitly records red gates (6b8601a6)](https://github.com/dzackgarza/sage-categories/commit/6b8601a6517c7ea4775b70eb04136ead21825d4b) — [History L679](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1024)
- [commit/78e48e58e228f84abe378c2596d5014be79631f3](https://github.com/dzackgarza/sage-categories/commit/78e48e58e228f84abe378c2596d5014be79631f3) — [History L680](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1025)
- [2026-09-19: Transport, coherence, generic construction ownership and private engines (81153e10)](https://github.com/dzackgarza/sage-categories/commit/81153e102e33e7383503ee2d8f2294329eff5627) — [History L753](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1098)
- [commit/8cc225deefd36fee609c719ea1e20f26bcda2ac6](https://github.com/dzackgarza/sage-categories/commit/8cc225deefd36fee609c719ea1e20f26bcda2ac6) — [Evidence L132](history-evidence.md?plain=1#L132)
- [commit/b68988a3e3c439e5b07f59165d8e19d5e591a412](https://github.com/dzackgarza/sage-categories/commit/b68988a3e3c439e5b07f59165d8e19d5e591a412) — [Evidence L132](history-evidence.md?plain=1#L132)
- [commit/b8763bd4478d2ae751824783a4c34704f8ab9fba](https://github.com/dzackgarza/sage-categories/commit/b8763bd4478d2ae751824783a4c34704f8ab9fba) — [History L682](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1027)
- [commit/bcd290588afcd0326f20791d739ddffc7908a79d](https://github.com/dzackgarza/sage-categories/commit/bcd290588afcd0326f20791d739ddffc7908a79d) — [History L681](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1026)
- [2026-09-08: CAP finite diagrams; recorded three-vertex consumer pass, other gates still red (da9059e0)](https://github.com/dzackgarza/sage-categories/commit/da9059e06d74315efc72b31ae237a8b4b6e4f221) — [History L680](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1025)

**Issues and pull requests**

- [sage-categories #4](https://github.com/dzackgarza/sage-categories/issues/4) — [Evidence L935](history-evidence.md?plain=1#L935)
- [sage-categories #10](https://github.com/dzackgarza/sage-categories/issues/10) — [Evidence L1036](history-evidence.md?plain=1#L1036)
- [later re-audit of #10](https://github.com/dzackgarza/sage-categories/issues/10#issuecomment-7158843521) — [Evidence L1038](history-evidence.md?plain=1#L1038)
- [sage-categories #21 (groups)](https://github.com/dzackgarza/sage-categories/issues/21) — [History L804](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1149), [Evidence L897](history-evidence.md?plain=1#L897)
- [#21](https://github.com/dzackgarza/sage-categories/issues/21#issuecomment-7353637634) — [Evidence L903](history-evidence.md?plain=1#L903)
- [#22 (modules)](https://github.com/dzackgarza/sage-categories/issues/22) — [History L804](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1149), [Evidence L897](history-evidence.md?plain=1#L897)
- [#22](https://github.com/dzackgarza/sage-categories/issues/22#issuecomment-7353646080) — [Evidence L903](history-evidence.md?plain=1#L903)
- [algebras #23](https://github.com/dzackgarza/sage-categories/issues/23) — [History L804](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1149), [Evidence L897](history-evidence.md?plain=1#L897)
- [#23](https://github.com/dzackgarza/sage-categories/issues/23#issuecomment-7352442159) — [Evidence L903](history-evidence.md?plain=1#L903)
- [#30](https://github.com/dzackgarza/sage-categories/issues/30) — [Evidence L925](history-evidence.md?plain=1#L925)
- [red public specimen (#31)](https://github.com/dzackgarza/sage-categories/issues/31#issuecomment-5558801197) — [Evidence L913](history-evidence.md?plain=1#L913)
- [September 16 repair record (#31)](https://github.com/dzackgarza/sage-categories/issues/31#issuecomment-5698952207) — [Evidence L913](history-evidence.md?plain=1#L913)
- [#32](https://github.com/dzackgarza/sage-categories/issues/32) — [Evidence L919](history-evidence.md?plain=1#L919)
- [sage-categories #33](https://github.com/dzackgarza/sage-categories/issues/33) — [Evidence L480](history-evidence.md?plain=1#L480)
- [September 7 source investigation (#33)](https://github.com/dzackgarza/sage-categories/issues/33#issuecomment-5563959264) — [Evidence L480](history-evidence.md?plain=1#L480)
- [September 16 closure record (#33)](https://github.com/dzackgarza/sage-categories/issues/33#issuecomment-5698952709) — [Evidence L480](history-evidence.md?plain=1#L480)
- [ownership/construction audit, sage-categories #34](https://github.com/dzackgarza/sage-categories/issues/34) — [Evidence L909](history-evidence.md?plain=1#L909)
- [#35](https://github.com/dzackgarza/sage-categories/issues/35#issuecomment-5698953275) — [Evidence L927](history-evidence.md?plain=1#L927)
- [#39](https://github.com/dzackgarza/sage-categories/issues/39) — [Evidence L927](history-evidence.md?plain=1#L927)
- [#44](https://github.com/dzackgarza/sage-categories/issues/44) — [Evidence L929](history-evidence.md?plain=1#L929)
- [sage-categories #56, November 27](https://github.com/dzackgarza/sage-categories/issues/56) — [Evidence L1056](history-evidence.md?plain=1#L1056)
- [subsequent source audit (#56)](https://github.com/dzackgarza/sage-categories/issues/56#issuecomment-7385476695) — [Evidence L1056](history-evidence.md?plain=1#L1056)

**Source files and trees**

- [selected declarations](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/src/sage_categories/cat_kernel/functor_declarations.py) — [October prior-art review L61](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md?plain=1#L61)
- [Python adapter](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/src/sage_categories/engines/catlab.py) — [History L691](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1036), [October prior-art review L62](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md?plain=1#L62)
- [cell adapter](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/src/sage_categories/engines/cells.py) — [October prior-art review L63](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md?plain=1#L63)
- [CAP-backed equalizer](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/src/sage_categories/engines/finite_sets.py#L506-L543) — [History L697](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1042)
- [Julia bridge](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/src/sage_categories/engines/SageCategoriesBridge.jl) — [History L686](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1031)
- [functor cache](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/src/sage_categories/kernel/functor_cache.py) — [History L729](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1074), [October prior-art review L60](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md?plain=1#L60)
- [CAP biproduct](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/algebra/test_abelian_biproduct_cap.sage) — [History L702](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1047)
- [coequalizer](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/algebra/test_abelian_coequalizer_cap.sage) — [History L703](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1048)
- [tensor](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/algebra/test_abelian_tensor_cap.sage) — [History L704](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1049)
- [polynomial-module kernel](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/algebra/test_polynomial_module_kernel_cap.sage) — [History L705](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1050)
- [The native functor-calculus tests](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/engines/test_catlab_functor_calculus.sage) — [History L693](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1038)
- [Its tests](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/sets/test_native_finite_diagrams.sage#L92-L120) — [History L700](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1045)
- [current execution obligations](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/TODO.md) — [October prior-art review L64](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md?plain=1#L64)
- [computational generality](https://github.com/dzackgarza/sage-categories/blob/f37647af4f59d8f3505e1b18b11dab30bf3edf84/specs/computational-generality.md) — [History L656](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1001), [Evidence L134](history-evidence.md?plain=1#L134)
- [COMPLAINTS.md](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md) — [History L657](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1002), [History L803](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1148), [Evidence L143](history-evidence.md?plain=1#L143) (+1 other mentions)
- [actual Catlab/OSCAR resolver conflict](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#catlab-and-oscar-cannot-share-the-repository-juliapkg-environment) — [Evidence L968](history-evidence.md?plain=1#L968)
- [CAP delegation](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#concrete-category-delegation-to-gapcap-packages) — [Evidence L966](history-evidence.md?plain=1#L966)
- [Catlab integration](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#failure-to-integrate-catlabjl-for-finite-diagrams-and-presentations) — [Evidence L966](history-evidence.md?plain=1#L966)
- [September 5 leaf-authoring report](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#leaf-authoring-friction--production-tower-scaffolds) — [Evidence L964](history-evidence.md?plain=1#L964)
- [September 10–11 runtime exhaustion report](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#recovered-python-314-sage-runtime-exhausts-host-headroom-under-public-consumers) — [Evidence L968](history-evidence.md?plain=1#L968)
- [GAP–Julia pretext](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#spurious-claim-of-missing-gap-julia-bridge-as-pretext-to-drop-dependencies) — [Evidence L966](history-evidence.md?plain=1#L966)
- [decision history](https://github.com/dzackgarza/sage-categories/blob/main/specs/decisions.md) — [Evidence L134](history-evidence.md?plain=1#L134)
- [functor specification](https://github.com/dzackgarza/sage-categories/blob/main/specs/functor.md) — [History L656](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1001)
- [sage-categories functor specification](https://github.com/dzackgarza/sage-categories/blob/main/specs/functor.md#structure-functors-and-inherited-classes) — [Evidence L147](history-evidence.md?plain=1#L147)
- [leaf boundary](https://github.com/dzackgarza/sage-categories/blob/main/specs/leaves.md) — [History L656](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1001), [Evidence L134](history-evidence.md?plain=1#L134)
- [diamond/coherence specification](https://github.com/dzackgarza/sage-categories/blob/main/specs/resolution.md#diamond-diagnostics-and-future-coherence) — [Evidence L161](history-evidence.md?plain=1#L161)
- [sage-categories system](https://github.com/dzackgarza/sage-categories/blob/main/specs/system.md) — [History L656](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1001), [Evidence L134](history-evidence.md?plain=1#L134), [Current research L694](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L694)
- [September/October predecessor snapshot](https://github.com/dzackgarza/sage-categories/tree/37ec1642fe19f24fb00f402fe45350341ebf6920) — [History L685](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1030)

**Other repository locators**

- [sage-categories](https://github.com/dzackgarza/sage-categories) — [History L634](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L979), [Evidence L274](history-evidence.md?plain=1#L274)

### dzackgarza/sage-extensions

**Commits**

- [October 31 isometry defect (3362ccec)](https://github.com/dzackgarza/sage-extensions/commit/3362ccec0e26d599916c0d0becb76aa94d051cce) — [Evidence L112](history-evidence.md?plain=1#L112), [Evidence L464](history-evidence.md?plain=1#L464)
- [sage-extensions initial import c7311754](https://github.com/dzackgarza/sage-extensions/commit/c731175410f577aee47485890907ca97eae0a89f) — [History L659](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1004), [Evidence L199](history-evidence.md?plain=1#L199)

**Issues and pull requests**

- [Sage lineage audit (#2)](https://github.com/dzackgarza/sage-extensions/issues/2) — [Evidence L363](history-evidence.md?plain=1#L363), [Evidence L414](history-evidence.md?plain=1#L414), [Evidence L634](history-evidence.md?plain=1#L634)
- [Correction on Markdown ratios (#2)](https://github.com/dzackgarza/sage-extensions/issues/2#issuecomment-6464764319) — [Evidence L472](history-evidence.md?plain=1#L472)
- [Correction on route resolution (#2)](https://github.com/dzackgarza/sage-extensions/issues/2#issuecomment-6464859360) — [Evidence L473](history-evidence.md?plain=1#L473)
- [Correction on language and deletion (#2)](https://github.com/dzackgarza/sage-extensions/issues/2#issuecomment-6465188851) — [Evidence L474](history-evidence.md?plain=1#L474)
- [sage-extensions issue ledger (#14)](https://github.com/dzackgarza/sage-extensions/issues/14) — [Evidence L211](history-evidence.md?plain=1#L211)
- [sage-extensions #27](https://github.com/dzackgarza/sage-extensions/issues/27) — [Evidence L484](history-evidence.md?plain=1#L484)
- [sage-extensions #93](https://github.com/dzackgarza/sage-extensions/issues/93) — [Evidence L1000](history-evidence.md?plain=1#L1000)
- [submodule equality/hash #105](https://github.com/dzackgarza/sage-extensions/issues/105) — [Evidence L450](history-evidence.md?plain=1#L450)
- [sage-extensions #109](https://github.com/dzackgarza/sage-extensions/issues/109) — [Evidence L1066](history-evidence.md?plain=1#L1066)
- [closed-subscheme equality #120](https://github.com/dzackgarza/sage-extensions/issues/120) — [Evidence L450](history-evidence.md?plain=1#L450)
- [rational/integer equality #135](https://github.com/dzackgarza/sage-extensions/issues/135) — [Evidence L450](history-evidence.md?plain=1#L450)
- [engine-wiring audit #222](https://github.com/dzackgarza/sage-extensions/issues/222) — [Evidence L1052](history-evidence.md?plain=1#L1052)
- [sage-extensions #228 architecture-remediation aggregate](https://github.com/dzackgarza/sage-extensions/issues/228) — [Evidence L1048](history-evidence.md?plain=1#L1048)
- [#229 core usability](https://github.com/dzackgarza/sage-extensions/issues/229) — [Evidence L1048](history-evidence.md?plain=1#L1048)
- [#230 constructor discovery](https://github.com/dzackgarza/sage-extensions/issues/230) — [Evidence L1048](history-evidence.md?plain=1#L1048)
- [#238 terminal session](https://github.com/dzackgarza/sage-extensions/issues/238) — [Evidence L1050](history-evidence.md?plain=1#L1050)
- [November 5 closure explanation (#238)](https://github.com/dzackgarza/sage-extensions/issues/238#issuecomment-6668534992) — [Evidence L1050](history-evidence.md?plain=1#L1050)
- [#440](https://github.com/dzackgarza/sage-extensions/issues/440) — [Evidence L1000](history-evidence.md?plain=1#L1000)
- [computational reconciliation #664](https://github.com/dzackgarza/sage-extensions/issues/664) — [Evidence L1066](history-evidence.md?plain=1#L1066)

**Source files and trees**

- [sage-extensions AGENTS.md](https://github.com/dzackgarza/sage-extensions/blob/main/AGENTS.md) — [Evidence L112](history-evidence.md?plain=1#L112), [Evidence L448](history-evidence.md?plain=1#L448)
- [Sage-extensions' inherited "A misstep is a population, not a slice" rule](https://github.com/dzackgarza/sage-extensions/blob/main/AGENTS.md#a-misstep-is-a-population-not-a-slice-always-on) — [Evidence L190](history-evidence.md?plain=1#L190)
- [design philosophy](https://github.com/dzackgarza/sage-extensions/blob/main/CONTRIBUTING.md#preamble-design-philosophy) — [Evidence L211](history-evidence.md?plain=1#L211)
- [package metadata](https://github.com/dzackgarza/sage-extensions/blob/main/pyproject.toml) — [Evidence L211](history-evidence.md?plain=1#L211)
- [maintained TRAPS record](https://github.com/dzackgarza/sage-extensions/blob/main/TRAPS.md) — [Evidence L112](history-evidence.md?plain=1#L112), [Evidence L466](history-evidence.md?plain=1#L466)

**Other repository locators**

- [sage-extensions](https://github.com/dzackgarza/sage-extensions) — [History L635](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L980), [Evidence L275](history-evidence.md?plain=1#L275)

### dzackgarza/lean-categories

**Commits**

- [2026-11-18: RouteDiscovery finite-edge enclosure; named finiteness hypothesis (01cb946b)](https://github.com/dzackgarza/lean-categories/commit/01cb946beced1d4a3366a61f74be37c580c556fe)
- [CategoryGraph extraction (4e861d62)](https://github.com/dzackgarza/lean-categories/commit/4e861d62f857cf8650b847014a3520f87f230461) — [History L654](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L999), [Evidence L116](history-evidence.md?plain=1#L116)
- [namespace merge (59b78137)](https://github.com/dzackgarza/lean-categories/commit/59b78137ec1d49dda6bb068be7480d0dd28c1fc8) — [History L654](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L999), [Evidence L118](history-evidence.md?plain=1#L118)
- [the October 26 checked-derivation publication (f657b90c)](https://github.com/dzackgarza/lean-categories/commit/f657b90ce37e1fcd8a21c9ec8399ea6a7c5414e1) — [History L763](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1108), [History L842](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1187)

**Issues and pull requests**

- [Lean-categories #56](https://github.com/dzackgarza/lean-categories/issues/56) — [Evidence L974](history-evidence.md?plain=1#L974)
- [variance audit (#56)](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-6474179905) — [Evidence L974](history-evidence.md?plain=1#L974)
- [first design audit (#56)](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-6474823452) — [Evidence L974](history-evidence.md?plain=1#L974)
- [second design audit (#56)](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-6475808260) — [Evidence L974](history-evidence.md?plain=1#L974)
- [rename/reorganization PR #57](https://github.com/dzackgarza/lean-categories/pull/57) — [History L654](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L999), [Evidence L118](history-evidence.md?plain=1#L118)
- [lean-categories #228](https://github.com/dzackgarza/lean-categories/issues/228) — [Evidence L328](history-evidence.md?plain=1#L328)
- [#243](https://github.com/dzackgarza/lean-categories/issues/243) — [Evidence L328](history-evidence.md?plain=1#L328)
- [lean-categories #248](https://github.com/dzackgarza/lean-categories/issues/248) — [Evidence L1445](history-evidence.md?plain=1#L1445)
- [formal reconciliation #252](https://github.com/dzackgarza/lean-categories/issues/252) — [Evidence L1066](history-evidence.md?plain=1#L1066)

**Source files and trees**

- [formal owner's intent document](https://github.com/dzackgarza/lean-categories/blob/63e9f620f4f5722bc6d5e73249597deba8f23dd5/INTENT.md) — [Evidence L167](history-evidence.md?plain=1#L167)
- [Computation.lean](https://github.com/dzackgarza/lean-categories/blob/91328d012d59cc49a40b05496e01fa389d4808b3/LeanCategories/Catalogue/Registry/Computation.lean) — [History L726](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1071)
- [FOUNDATIONS.md](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md) — [History L895](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1240), [Evidence L305](history-evidence.md?plain=1#L305)
- [formal owner's presentation fibre](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md#definition-34-presentation-space-of-a-functor-value-def-presentation-space-functor) — [Current research L713](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L713)
- [lift/section definition](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md#definition-53-lift-and-section-def-lift-section) — [Current research L714](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L714)

**Other repository locators**

- [lean-categories](https://github.com/dzackgarza/lean-categories) — [History L636](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L981), [Evidence L276](history-evidence.md?plain=1#L276)

### dzackgarza/lean-cas-dsl

**Commits**

- [the October 25 prior-art commit (0a686e3b)](https://github.com/dzackgarza/lean-cas-dsl/commit/0a686e3b2e513c959c635639c094988cc104dc44) — [History L758](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1103), [History L842](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1187)
- [commit/17e1029571e793375c52dceb94462ef324411130](https://github.com/dzackgarza/lean-cas-dsl/commit/17e1029571e793375c52dceb94462ef324411130) — [Evidence L557](history-evidence.md?plain=1#L557)
- [commit/1eda53c8e422971c3dbcd317e25e75c2836372f7](https://github.com/dzackgarza/lean-cas-dsl/commit/1eda53c8e422971c3dbcd317e25e75c2836372f7) — [Evidence L219](history-evidence.md?plain=1#L219)
- [commit/304f10480be964041d9adc28fcb76d843b61fc57](https://github.com/dzackgarza/lean-cas-dsl/commit/304f10480be964041d9adc28fcb76d843b61fc57) — [Evidence L555](history-evidence.md?plain=1#L555)
- [November 11 commit 37b87a7 (37b87a7b)](https://github.com/dzackgarza/lean-cas-dsl/commit/37b87a7bdea0756bd86e571a0813a718f53c4742) — [Evidence L703](history-evidence.md?plain=1#L703)
- [commit/39c1b0c1e75f5ec20ca0dd636f64ad164a93fe0c](https://github.com/dzackgarza/lean-cas-dsl/commit/39c1b0c1e75f5ec20ca0dd636f64ad164a93fe0c) — [Evidence L781](history-evidence.md?plain=1#L781)
- [commit/3a4b84e18d644662ee75238716c4861097b2f9dc](https://github.com/dzackgarza/lean-cas-dsl/commit/3a4b84e18d644662ee75238716c4861097b2f9dc) — [Evidence L561](history-evidence.md?plain=1#L561)
- [later correction (3d8ba66f)](https://github.com/dzackgarza/lean-cas-dsl/commit/3d8ba66f357e8ccfb90f397567e404ce3e15d3b7) — [Evidence L568](history-evidence.md?plain=1#L568)
- [504-second first statement and feedback evidence (42e58732)](https://github.com/dzackgarza/lean-cas-dsl/commit/42e58732d11d0b62b43ada0dc5911825cc6c335d) — [History L661](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1006), [Evidence L369](history-evidence.md?plain=1#L369), [Evidence L801](history-evidence.md?plain=1#L801)
- [commit/4b2c898560a38e362b7bc84278ee730cfb1121f5](https://github.com/dzackgarza/lean-cas-dsl/commit/4b2c898560a38e362b7bc84278ee730cfb1121f5) — [Evidence L567](history-evidence.md?plain=1#L567)
- [2026-11-27: Remove whole acceptance files from routine task loops (4b50dc5a)](https://github.com/dzackgarza/lean-cas-dsl/commit/4b50dc5a28b3083ea703800ff043a3742e7c6128) — [Evidence L369](history-evidence.md?plain=1#L369), [Evidence L801](history-evidence.md?plain=1#L801)
- [commit/825fa63f8fb40b1b88f73c6d7f6bf61c4407d3ae](https://github.com/dzackgarza/lean-cas-dsl/commit/825fa63f8fb40b1b88f73c6d7f6bf61c4407d3ae) — [Evidence L556](history-evidence.md?plain=1#L556)
- [commit/86a3d4e475e716cd37105fc6d44009bd1de9adca](https://github.com/dzackgarza/lean-cas-dsl/commit/86a3d4e475e716cd37105fc6d44009bd1de9adca) — [Evidence L561](history-evidence.md?plain=1#L561)
- [2026-10-25: Typed deferred requests with actual retained operands (8d49d334)](https://github.com/dzackgarza/lean-cas-dsl/commit/8d49d33434cc938865b942d8a98afe6af598b3cb) — [History L759](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1104)
- [commit/92916e1a067b5406bcd77b9238a1103ef1a34624](https://github.com/dzackgarza/lean-cas-dsl/commit/92916e1a067b5406bcd77b9238a1103ef1a34624) — [Evidence L565](history-evidence.md?plain=1#L565)
- [commit/970ecc4480b110f23ceab32da6c15e99ae7c1e0d](https://github.com/dzackgarza/lean-cas-dsl/commit/970ecc4480b110f23ceab32da6c15e99ae7c1e0d) — [Evidence L565](history-evidence.md?plain=1#L565)
- [2026-10-26: Integrate checked derivations and retained execution interfaces; source checkpoint (9af2a507)](https://github.com/dzackgarza/lean-cas-dsl/commit/9af2a5079288b86e50766bd4ed1b9b68f6a2bd3a) — [History L760](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1105)
- [commit/a6f02889207c4e4ed7ddc4832c95b4387c31787b](https://github.com/dzackgarza/lean-cas-dsl/commit/a6f02889207c4e4ed7ddc4832c95b4387c31787b) — [Evidence L554](history-evidence.md?plain=1#L554)
- [commit/e5924428296ba8571828a51dc8b80dda69713046](https://github.com/dzackgarza/lean-cas-dsl/commit/e5924428296ba8571828a51dc8b80dda69713046) — [Evidence L567](history-evidence.md?plain=1#L567)
- [vertical slice (eca90bea)](https://github.com/dzackgarza/lean-cas-dsl/commit/eca90bead8a52ea452fa15398ff30124ee9dc5a0) — [History L655](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1000), [Evidence L124](history-evidence.md?plain=1#L124)
- [C23 fe0469f9](https://github.com/dzackgarza/lean-cas-dsl/commit/fe0469f92e12460f0056c741a4d70752f9b8eca7) — [History L660](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1005), [Evidence L219](history-evidence.md?plain=1#L219)

**Issues and pull requests**

- [lean-cas-dsl #1](https://github.com/dzackgarza/lean-cas-dsl/issues/1) — [Evidence L128](history-evidence.md?plain=1#L128)
- [#2](https://github.com/dzackgarza/lean-cas-dsl/issues/2) — [Evidence L128](history-evidence.md?plain=1#L128)
- [#9](https://github.com/dzackgarza/lean-cas-dsl/issues/9) — [Evidence L128](history-evidence.md?plain=1#L128)
- [issues/10#issuecomment-6478639276 (#10)](https://github.com/dzackgarza/lean-cas-dsl/issues/10#issuecomment-6478639276) — [Evidence L1375](history-evidence.md?plain=1#L1375)
- [handoff (#10)](https://github.com/dzackgarza/lean-cas-dsl/issues/10#issuecomment-6726232237) — [Evidence L697](history-evidence.md?plain=1#L697)
- [lean-cas-dsl #19](https://github.com/dzackgarza/lean-cas-dsl/issues/19) — [Evidence L227](history-evidence.md?plain=1#L227)
- [#20](https://github.com/dzackgarza/lean-cas-dsl/issues/20) — [Evidence L227](history-evidence.md?plain=1#L227)
- [#22](https://github.com/dzackgarza/lean-cas-dsl/issues/22) — [Evidence L227](history-evidence.md?plain=1#L227)
- [before-V1 construction-coverage review #23](https://github.com/dzackgarza/lean-cas-dsl/issues/23) — [Evidence L606](history-evidence.md?plain=1#L606)
- [#66 interpretation](https://github.com/dzackgarza/lean-cas-dsl/issues/66) — [History L658](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1003), [History L805](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1150), [Evidence L219](history-evidence.md?plain=1#L219)
- [Reading report (#66)](https://github.com/dzackgarza/lean-cas-dsl/issues/66#issuecomment-6725744178) — [Evidence L697](history-evidence.md?plain=1#L697)
- [#69 realization](https://github.com/dzackgarza/lean-cas-dsl/issues/69) — [History L658](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1003), [History L805](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1150), [Evidence L219](history-evidence.md?plain=1#L219)
- [October 25 Addendum IV (#69)](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6402830212) — [History L715](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1060), [October prior-art review L5](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md?plain=1#L5)
- [the October 26 owner-design addendum (#69)](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6411752376) — [History L842](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1187), [Evidence L1347](history-evidence.md?plain=1#L1347)
- [T013 interpreter checkpoint (#69)](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6698953260) — [Evidence L692](history-evidence.md?plain=1#L692)
- [Native interpreter checkpoint (#69)](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6705442850) — [Evidence L693](history-evidence.md?plain=1#L693)
- [Closure encoding correction (#69)](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6711996915) — [Evidence L694](history-evidence.md?plain=1#L694)
- [Sage process startup (#69)](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6723667077) — [Evidence L695](history-evidence.md?plain=1#L695)
- [Manifest-runner wiring (#69)](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6723903492) — [Evidence L696](history-evidence.md?plain=1#L696)
- [#71 architectural reassessment](https://github.com/dzackgarza/lean-cas-dsl/issues/71) — [History L658](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1003), [Evidence L534](history-evidence.md?plain=1#L534), [Evidence L634](history-evidence.md?plain=1#L634)
- [October 28 work-allocation audit on #71](https://github.com/dzackgarza/lean-cas-dsl/issues/71#issuecomment-6465569485) — [Evidence L596](history-evidence.md?plain=1#L596)
- [October 28 detailed comparison (#71)](https://github.com/dzackgarza/lean-cas-dsl/issues/71#issuecomment-6475224799) — [History L717](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1062)
- [follow-up disposition (#71)](https://github.com/dzackgarza/lean-cas-dsl/issues/71#issuecomment-6475380370) — [History L718](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1063)
- [October stall audit #72](https://github.com/dzackgarza/lean-cas-dsl/issues/72) — [History L806](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1151), [Evidence L366](history-evidence.md?plain=1#L366), [Evidence L508](history-evidence.md?plain=1#L508) (+1 other mentions)
- [independent source review (#72)](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6468267640) — [Evidence L508](history-evidence.md?plain=1#L508)
- [Historical timeline (#72)](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6468329269) — [Evidence L365](history-evidence.md?plain=1#L365), [Evidence L478](history-evidence.md?plain=1#L478), [Evidence L580](history-evidence.md?plain=1#L580)
- [route-selection correction (#72)](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6474173660) — [Evidence L544](history-evidence.md?plain=1#L544)
- [design correction (#72)](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6474813085) — [Evidence L544](history-evidence.md?plain=1#L544)
- [October 29 correction (#72)](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6475917709) — [Evidence L604](history-evidence.md?plain=1#L604)
- [feedback audit #73](https://github.com/dzackgarza/lean-cas-dsl/issues/73) — [History L806](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1151), [Evidence L366](history-evidence.md?plain=1#L366), [Evidence L508](history-evidence.md?plain=1#L508) (+2 other mentions)
- [source corrections (#73)](https://github.com/dzackgarza/lean-cas-dsl/issues/73#issuecomment-6474174365) — [Evidence L366](history-evidence.md?plain=1#L366), [Evidence L544](history-evidence.md?plain=1#L544)
- [feedback proposals #74](https://github.com/dzackgarza/lean-cas-dsl/issues/74) — [Evidence L634](history-evidence.md?plain=1#L634)
- [source-checked correction to #74](https://github.com/dzackgarza/lean-cas-dsl/issues/74#issuecomment-6468597360) — [Evidence L622](history-evidence.md?plain=1#L622)
- [#74](https://github.com/dzackgarza/lean-cas-dsl/issues/74#issuecomment-6471650146) — [Evidence L592](history-evidence.md?plain=1#L592)
- [optionality/failure classification #75](https://github.com/dzackgarza/lean-cas-dsl/issues/75) — [Evidence L634](history-evidence.md?plain=1#L634)
- [source-checked failure-model review on #75](https://github.com/dzackgarza/lean-cas-dsl/issues/75#issuecomment-6469145591) — [Evidence L610](history-evidence.md?plain=1#L610)
- [realization alternatives #76](https://github.com/dzackgarza/lean-cas-dsl/issues/76) — [Evidence L634](history-evidence.md?plain=1#L634)
- [#76's owner ruling](https://github.com/dzackgarza/lean-cas-dsl/issues/76#issuecomment-6474871765) — [Evidence L570](history-evidence.md?plain=1#L570)
- [#77's linter package](https://github.com/dzackgarza/lean-cas-dsl/issues/77) — [Evidence L618](history-evidence.md?plain=1#L618), [Evidence L634](history-evidence.md?plain=1#L634)
- [#78's broader containment proposals](https://github.com/dzackgarza/lean-cas-dsl/issues/78) — [Evidence L569](history-evidence.md?plain=1#L569), [Evidence L618](history-evidence.md?plain=1#L618), [Evidence L634](history-evidence.md?plain=1#L634)
- [#79 compositional realization](https://github.com/dzackgarza/lean-cas-dsl/issues/79) — [History L658](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1003), [Evidence L634](history-evidence.md?plain=1#L634)
- [#79's categorical-tower discussion](https://github.com/dzackgarza/lean-cas-dsl/issues/79#issuecomment-6473776460) — [History L719](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1064)
- [reuse evidence #80](https://github.com/dzackgarza/lean-cas-dsl/issues/80) — [Evidence L566](history-evidence.md?plain=1#L566), [Evidence L634](history-evidence.md?plain=1#L634)
- [feedback #83](https://github.com/dzackgarza/lean-cas-dsl/issues/83) — [Evidence L546](history-evidence.md?plain=1#L546), [Evidence L634](history-evidence.md?plain=1#L634)
- [#83's recorded correction](https://github.com/dzackgarza/lean-cas-dsl/issues/83#issuecomment-6509244748) — [Evidence L570](history-evidence.md?plain=1#L570)
- [#84](https://github.com/dzackgarza/lean-cas-dsl/issues/84) — [Evidence L546](history-evidence.md?plain=1#L546), [Evidence L634](history-evidence.md?plain=1#L634)
- [November 17 T016 result in #84](https://github.com/dzackgarza/lean-cas-dsl/issues/84#issuecomment-6955963192) — [Evidence L779](history-evidence.md?plain=1#L779)
- [November 22 T114/M0 completion evidence (#84)](https://github.com/dzackgarza/lean-cas-dsl/issues/84#issuecomment-7080349164) — [Evidence L781](history-evidence.md?plain=1#L781)
- [#85 reconstruction critique](https://github.com/dzackgarza/lean-cas-dsl/issues/85) — [History L660](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1005), [Evidence L634](history-evidence.md?plain=1#L634), [Evidence L652](history-evidence.md?plain=1#L652)
- [November 2 reconstruction analysis (#85)](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6570686947) — [History L720](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1065), [History L728](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1073)
- [November 2 commit-level analysis (#85)](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6570799422) — [Evidence L550](history-evidence.md?plain=1#L550)
- [behavioural audit (#85)](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6571081161) — [Evidence L563](history-evidence.md?plain=1#L563)
- [November 4 authority correction (#85)](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6629038594) — [History L660](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1005), [History L807](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1152), [Evidence L654](history-evidence.md?plain=1#L654)
- [November 5 adversarial plan review (#85)](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6664324222) — [Evidence L672](history-evidence.md?plain=1#L672)
- [superseded G1 record (#85)](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6705342373) — [Evidence L660](history-evidence.md?plain=1#L660)
- [November 7–8 decision (#85)](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6708266418) — [Evidence L670](history-evidence.md?plain=1#L670)
- [48-hour forensic audit (#85)](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6727148705) — [Evidence L368](history-evidence.md?plain=1#L368), [Evidence L676](history-evidence.md?plain=1#L676)
- [November 9 planning correction (#85)](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6737120228) — [History L660](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1005), [History L806](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1151), [Evidence L368](history-evidence.md?plain=1#L368) (+1 other mentions)
- [PR #87](https://github.com/dzackgarza/lean-cas-dsl/pull/87) — [Evidence L828](history-evidence.md?plain=1#L828)
- [PR #89](https://github.com/dzackgarza/lean-cas-dsl/pull/89) — [Evidence L709](history-evidence.md?plain=1#L709)
- [November 27 owner instruction in #90](https://github.com/dzackgarza/lean-cas-dsl/issues/90) — [Evidence L828](history-evidence.md?plain=1#L828)
- [#91 owner-design reconstruction](https://github.com/dzackgarza/lean-cas-dsl/issues/91) — [History L660](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1005), [Evidence L376](history-evidence.md?plain=1#L376), [Evidence L737](history-evidence.md?plain=1#L737)
- [The 29-turn owner-design reconstruction (#91)](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6941908752) — [History L807](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1152), [Evidence L376](history-evidence.md?plain=1#L376), [Evidence L741](history-evidence.md?plain=1#L741)
- [Record A: owner statements (#91)](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6942015918) — [Evidence L742](history-evidence.md?plain=1#L742)
- [Record B: mathematical model, derivations and obligations (#91)](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6942060158) — [Evidence L743](history-evidence.md?plain=1#L743)
- [Record C: source mapping and actual remaining gaps (#91)](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6942116552) — [Evidence L744](history-evidence.md?plain=1#L744)
- [November 18 formalization-backed decisions (#91)](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6966807286) — [Evidence L745](history-evidence.md?plain=1#L745)

**Source files and trees**

- [ContextualHomFramingProbes](https://github.com/dzackgarza/lean-cas-dsl/blob/25d63090ca7ab929ce2d2cc6e933b607f5102b19/CasAcceptance/Kernel/ContextualHomFramingProbes.lean#L33-L59) — [Evidence L568](history-evidence.md?plain=1#L568)
- [published timing corpus](https://github.com/dzackgarza/lean-cas-dsl/blob/404fff3be1935d86e17bb7c9310b14b6243102a9/timing/README.md) — [Evidence L781](history-evidence.md?plain=1#L781)
- [September 29 replacement audit](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/kernel-replacement-audit.md) — [Evidence L534](history-evidence.md?plain=1#L534)
- [Cross-repository execution prior art](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md) — [History L658](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1003), [History L714](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1059)
- [TestSuite.lean](https://github.com/dzackgarza/lean-cas-dsl/blob/6c04704ebe6e94e74bc935f07e6ad7578b3b13da/CasCatalogue/TestSuite.lean) — [Evidence L684](history-evidence.md?plain=1#L684)
- [Program.lean](https://github.com/dzackgarza/lean-cas-dsl/blob/6c04704ebe6e94e74bc935f07e6ad7578b3b13da/CasCompiler/Program.lean) — [Evidence L682](history-evidence.md?plain=1#L682)
- [Read.lean](https://github.com/dzackgarza/lean-cas-dsl/blob/6c04704ebe6e94e74bc935f07e6ad7578b3b13da/CasCompiler/Read.lean) — [Evidence L682](history-evidence.md?plain=1#L682)
- [Execute.lean](https://github.com/dzackgarza/lean-cas-dsl/blob/6c04704ebe6e94e74bc935f07e6ad7578b3b13da/CasRuntime/Execute.lean) — [Evidence L683](history-evidence.md?plain=1#L683)
- [Reply.lean](https://github.com/dzackgarza/lean-cas-dsl/blob/6c04704ebe6e94e74bc935f07e6ad7578b3b13da/CasRuntime/Reply.lean) — [Evidence L685](history-evidence.md?plain=1#L685)
- [original literal SPEC](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb1110eb319ff6a6689ac5b01e3b2b1ee049d/SPEC.md) — [History L463](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L808), [Evidence L124](history-evidence.md?plain=1#L124)
- [plainTypeAux](https://github.com/dzackgarza/lean-cas-dsl/blob/a1056917ea1ecc1fb5cc2a2996473ee9d09ee39c/CasCatalogue/ComputationalData.lean#L19-L46) — [Evidence L614](history-evidence.md?plain=1#L614)
- [pointSchema](https://github.com/dzackgarza/lean-cas-dsl/blob/a1056917ea1ecc1fb5cc2a2996473ee9d09ee39c/CasCatalogue/ComputationalData.lean#L317-L381) — [Evidence L614](history-evidence.md?plain=1#L614)
- [supplied-application checks](https://github.com/dzackgarza/lean-cas-dsl/blob/a1056917ea1ecc1fb5cc2a2996473ee9d09ee39c/CasCatalogue/Language.lean#L5107-L5133) — [Evidence L612](history-evidence.md?plain=1#L612)
- [candidate trial](https://github.com/dzackgarza/lean-cas-dsl/blob/a1056917ea1ecc1fb5cc2a2996473ee9d09ee39c/CasCatalogue/Language.lean#L8225-L8258) — [Evidence L612](history-evidence.md?plain=1#L612)
- [First Lean CAS README](https://github.com/dzackgarza/lean-cas-dsl/blob/a206552ca315726c5d8cca356cebc65f617d4d7a/README.md) — [History L655](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1000), [Evidence L124](history-evidence.md?plain=1#L124)
- [StagedNumeralDataProbes](https://github.com/dzackgarza/lean-cas-dsl/blob/aeb0b3900a40ffd948b2bda16a36595d977c02ff/CasAcceptance/Kernel/StagedNumeralDataProbes.lean#L51-L62) — [Evidence L568](history-evidence.md?plain=1#L568)
- [actual QuestionIdentity source at the cited c280a6e revision](https://github.com/dzackgarza/lean-cas-dsl/blob/c280a6e/CasCatalogue/QuestionIdentity.lean#L23-L89) — [Evidence L569](history-evidence.md?plain=1#L569)
- [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/specs/001-categorical-research-language/research/engine-survey.md) — [History L773](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1118)
- [September 29 owner discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md) — [History L657](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1002)
- [17:27](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1058) — [Evidence L284](history-evidence.md?plain=1#L284)
- [September 29 discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L131) — [History L803](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1148), [Evidence L96](history-evidence.md?plain=1#L96), [Evidence L157](history-evidence.md?plain=1#L157)
- [17:34](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1367) — [Evidence L284](history-evidence.md?plain=1#L284)
- [16:51 owner discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L339) — [Evidence L185](history-evidence.md?plain=1#L185), [Evidence L502](history-evidence.md?plain=1#L502)
- [preserved September 29 owner discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L612) — [Evidence L167](history-evidence.md?plain=1#L167)
- [17:10 owner correction](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L774) — [Evidence L195](history-evidence.md?plain=1#L195)
- [functorial execution model](https://github.com/dzackgarza/lean-cas-dsl/blob/main/specs/architecture.md) — [Current research L695](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L695)

**Other repository locators**

- [lean-cas-dsl](https://github.com/dzackgarza/lean-cas-dsl) — [History L637](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L982), [Evidence L277](history-evidence.md?plain=1#L277)
- [comparison](https://github.com/dzackgarza/lean-cas-dsl/compare/cc4be997137e975685e7c5de833a79671a8eeb19...6c04704ebe6e94e74bc935f07e6ad7578b3b13da) — [Evidence L676](history-evidence.md?plain=1#L676)

### dzackgarza/lean-cas-dsl-leaf-contracts

**Source files and trees**

- [published API reference](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/api/README.md) — [Current research L725](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L725)
- [public leaf contract](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/README.md) — [Evidence L295](history-evidence.md?plain=1#L295)

**Other repository locators**

- [lean-cas-dsl-leaf-contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts) — [History L639](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L984), [Evidence L279](history-evidence.md?plain=1#L279)

### dzackgarza/lean-cas-dsl-leaves

**Commits**

- [leaf owner alignment (8fbf3952)](https://github.com/dzackgarza/lean-cas-dsl-leaves/commit/8fbf3952fd76870ce71956af53cafe1cab21b36b) — [History L662](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1007), [Evidence L239](history-evidence.md?plain=1#L239)

**Source files and trees**

- [Sets research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/research.md#foundational-finite-construction-calculus) — [History L776](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1121)
- [module research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/025-modules-r/research.md) — [History L778](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1123)
- [core module version specification](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/030-core-modules-r/spec.md) — [Current research L715](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L715)
- [current category-local comparisons](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs) — [History L774](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1119), [Current research L647](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L647)

**Other repository locators**

- [lean-cas-dsl-leaves](https://github.com/dzackgarza/lean-cas-dsl-leaves) — [History L640](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L985), [Evidence L280](history-evidence.md?plain=1#L280)

### AlgebraicJulia/GATlab.jl

**Source files and trees**

- [concrete model interface](https://github.com/AlgebraicJulia/GATlab.jl/blob/main/src/models/ModelInterface.jl) — [Current research L797](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L797)

### Verified-zkEVM/CompPoly

**Other repository locators**

- [CompPoly](https://github.com/Verified-zkEVM/CompPoly) — [Current research L799](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L799)

### alkahest-cas/alkahest

**Other repository locators**

- [Alkahest](https://github.com/alkahest-cas/alkahest) — [Current research L799](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L799)

### deepai-org/catlab

**Source files and trees**

- [DeepAI CatLab](https://github.com/deepai-org/catlab/blob/main/Catlab/Operators/TheoryFamily.lean) — [Current research L799](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L799)

### dzackgarza/ai

**Issues and pull requests**

- [ai #61](https://github.com/dzackgarza/ai/issues/61#issuecomment-7616643067) — [Evidence L1469](history-evidence.md?plain=1#L1469)

**Source files and trees**

- [Public mathematical-research-session retrospective](https://github.com/dzackgarza/ai/blob/main/spec-kit/mathematical-research-session-retrospective.md) — [Evidence L1463](history-evidence.md?plain=1#L1463)

### dzackgarza/sage-stubs

**Issues and pull requests**

- [sage-stubs #4](https://github.com/dzackgarza/sage-stubs/issues/4) — [Evidence L945](history-evidence.md?plain=1#L945)
- [#5](https://github.com/dzackgarza/sage-stubs/issues/5) — [Evidence L945](history-evidence.md?plain=1#L945)
- [May 27 owner correction in sage-stubs #5](https://github.com/dzackgarza/sage-stubs/issues/5#issuecomment-4554495471) — [Evidence L954](history-evidence.md?plain=1#L954)
- [later #5 re-audit](https://github.com/dzackgarza/sage-stubs/issues/5#issuecomment-7469226023) — [Evidence L956](history-evidence.md?plain=1#L956)

### dzackgarza/sagemath-mypy-plugin

**Issues and pull requests**

- [sagemath-mypy-plugin #2](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/2) — [Evidence L945](history-evidence.md?plain=1#L945)
- [Plugin #2's reopening](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/2#issuecomment-4526507464) — [Evidence L952](history-evidence.md?plain=1#L952)
- [PR #4's audit addendum (#2)](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/2#issuecomment-4526558649) — [Evidence L952](history-evidence.md?plain=1#L952)
- [Plugin #14](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/14) — [Evidence L958](history-evidence.md?plain=1#L958)

### github/spec-kit

**Source files and trees**

- [analyze command](https://github.com/github/spec-kit/blob/34a0d388eac671d656eb05b125ad3ed6056168ed/templates/commands/analyze.md) — [Evidence L717](history-evidence.md?plain=1#L717)
- [implement command](https://github.com/github/spec-kit/blob/34a0d388eac671d656eb05b125ad3ed6056168ed/templates/commands/implement.md) — [Evidence L717](history-evidence.md?plain=1#L717)
- [tasks command](https://github.com/github/spec-kit/blob/34a0d388eac671d656eb05b125ad3ed6056168ed/templates/commands/tasks.md) — [Evidence L717](history-evidence.md?plain=1#L717)
- [tasks template](https://github.com/github/spec-kit/blob/34a0d388eac671d656eb05b125ad3ed6056168ed/templates/tasks-template.md) — [Evidence L717](history-evidence.md?plain=1#L717)

### homalg-project/CAP_project

**Source files and trees**

- [CAP derivations](https://github.com/homalg-project/CAP_project/blob/master/CAP/gap/Derivations.gd) — [Current research L796](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L796)

### homalg-project/CategoricalTowers

**Source files and trees**

- [internal symmetric-algebra modules in graded S4 representations](https://github.com/homalg-project/CategoricalTowers/blob/master/InternalModules/examples/RepS4InternalSymmetricAlgebraModules.g) — [Current research L796](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L796)

**Other repository locators**

- [CAP categorical towers](https://github.com/homalg-project/CategoricalTowers) — [History L727](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1072), [Current research L796](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L796)

### kim-em/hex-dev

**Commits**

- [commit/2d4948df77c72df4556b22304fdc53569a268503](https://github.com/kim-em/hex-dev/commit/2d4948df77c72df4556b22304fdc53569a268503) — [Current research L808](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L808)
- [#8473 (6ca15de6)](https://github.com/kim-em/hex-dev/commit/6ca15de629ecd456d446fe990cc67e6649e17dde) — [Current research L806](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L806)
- [#9193 (f0899e8b)](https://github.com/kim-em/hex-dev/commit/f0899e8ba06158356af9a7ce8e157ff098d36497) — [Current research L807](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L807)

**Source files and trees**

- [finite fields](https://github.com/kim-em/hex-dev/blob/main/HexGFqField/Basic.lean) — [Current research L804](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L804)
- [matrices](https://github.com/kim-em/hex-dev/blob/main/HexMatrix/Basic.lean) — [Current research L803](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L803)
- [tower flattening maps](https://github.com/kim-em/hex-dev/blob/main/HexNumberFieldTower/Flatten.lean) — [Current research L805](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L805)
- [design](https://github.com/kim-em/hex-dev/blob/main/SPEC/design-principles.md) — [Current research L801](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L801)

### lean-dojo/SymLean

**Other repository locators**

- [SymLean](https://github.com/lean-dojo/SymLean) — [Current research L799](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L799)

### leanprover/hex

**Other repository locators**

- [Hex](https://github.com/leanprover/hex) — [Current research L799](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L799)

### nthiery/sage-gap-semantic-interface

**Other repository locators**

- [Thiéry's 2016 Sage–GAP semantic handle prototype](https://github.com/nthiery/sage-gap-semantic-interface) — [Current research L760](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L760)

### pishleback/Algebraeon

**Source files and trees**

- [Algebraeon free modules](https://github.com/pishleback/Algebraeon/blob/main/rings/src/linear/finitely_free_module.rs) — [Current research L798](https://github.com/dzackgarza/cas-dsl/blob/ebbaeecda1ef1b7cbca8e8a9e4c5a5410fa86b25/specs/001-categorical-research-language/research.md?plain=1#L798)


The preceding register contained 408 locators across 26 repositories, including 94 commit references and 172 issue/PR or discussion anchors, before the motivation-audit additions below. Its scope is the recovered source corpus named above, not every commit in the programme's repositories.

## Earlier Sage research sources recovered in the motivation audit

The original lattice-engine corpora, real Sage scripts and method-ordering records supplement the historical-source register above. These links distinguish primary source and preserved historical output from later reconstruction.

- [sextic](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/task1_1_sextic.sage) — [history L149](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L149)
- [emb](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/task1_3_embeddings_primitive.sage) — [history L150](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L150)
- [orbit](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/task2_1_isotropic_orbits.sage#L170-L274) — [history L151](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L151)
- [orbitOut](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/task2_1_output.txt) — [history L151](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L151)
- [plane](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/archive/task3_2_isotropic_planes.sage) — [history L152](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L152)
- [orbSpec](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/plans/features/FEATURE-COBLE-CUSP-ORBIT-CLASSIFICATION/specs/SPEC-COBLE-ISOTROPIC-ORBIT-ENUMERATION.md) — [history L160](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L160)
- [early](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/design/plan-2026-02-15-lattice-wrapper-tdd.md) — [history L187](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L197)
- [eng](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/INDEX.md) — [history L188](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L198)
- [scope](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/design/corpus-scope-and-priorities.md) — [history L193](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L203)
- [cap](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/method-inventories/lattice_wrapper_capability_checklist.md) — [history L200](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L210)
- [refactor](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/integral-lattice-refactor/free_quadratic_module_integer_symmetric_refactor_checklist.md) — [history L211](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L221)
- [inventory](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/plans/features/FEATURE-CATEGORY-SPECS-AND-SAGE-SURFACES/specs/SPEC-CATEGORY-LITERAL-METHOD-OWNERSHIP-INVENTORY.md) — [history L239](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L249)
- [owner](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/agents/memories/category-spec-methods-live-at-most-general-owner.md) — [history L246](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L256)
- [module](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/plans/features/FEATURE-CATEGORY-SPECS-AND-SAGE-SURFACES/specs/SPEC-MODULE-ROOT-METHOD-OWNERSHIP-MAPPING.md) — [history L257](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L267)
- [picard](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/plans/features/FEATURE-CATEGORY-SPECS-AND-SAGE-SURFACES/decisions/DECISION-CATEGORY-METHOD-INVENTORY-PICARD-GROUP-LATTICE-OWNER.md) — [history L258](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L268)
- [minimal](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/agents/memories/category-spec-graph-minimality.md) — [history L259](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L269)
- [review](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/reports/workstreams/spec-mapping-lattices-agent-review-2026-06-05.md) — [history L260](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L270)
- [june](https://github.com/dzackgarza/research/commit/2e2b78e0ac646f257566f4a22cb007e4a8d3d3f4) — [history L261](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L271)
- [reals](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619671452) — [history L261](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L271)
- [placement](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/src/dzack_research/utilities/placement.py) — [history L268](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L278)
- [placecommit](https://github.com/dzackgarza/research/commit/61011b141b11be888e8b1331ca241280839d6e7f) — [history L272](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L282)
- [survey](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/docs/preamble-megadoc.md) — [history L274](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L284)
- [vi](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518) — [history L285](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L295)
- [vii](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) — [history L315](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L325)
- [sept](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L612-L619) — [history L419](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L785)
- [imposs](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L774-L781) — [history L424](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L790)
- [trust](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1058-L1065) — [history L430](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L796)
- [4e861d62f](https://github.com/dzackgarza/lean-categories/commit/4e861d62f) — [history L633](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L999)
- [59b78137e](https://github.com/dzackgarza/lean-categories/commit/59b78137e) — [history L633](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L999)
- [42e58732d11d](https://github.com/dzackgarza/lean-cas-dsl/commit/42e58732d11d) — [history L640](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1006)

## Additional source cross-references from the later investigations

These entries index new evidence and further occurrences of already indexed sources. They identify original source locations and the surrounding evidence, not present-day implementation readiness.

### dzackgarza/ai — additional evidence

- [ai commit e3d6f6d](https://github.com/dzackgarza/ai/commit/e3d6f6d) — [Evidence L1540](history-evidence.md?plain=1#L1540)

### dzackgarza/cas-dsl — additional evidence

- [corrected history on main](https://github.com/dzackgarza/cas-dsl/blob/4cb595a91235e8f9e79fa09fefb1ad3fd1f69088/HISTORY.md#the-original-objective) — [Evidence L32](history-evidence.md?plain=1#L32)
- [Full evidence record](https://github.com/dzackgarza/cas-dsl/blob/main/docs/history-evidence.md) — [Evidence L22](history-evidence.md?plain=1#L22)
- [Topic/source index](https://github.com/dzackgarza/cas-dsl/blob/main/docs/history-index.md) — [Evidence L22](history-evidence.md?plain=1#L22)
- [History](https://github.com/dzackgarza/cas-dsl/blob/main/HISTORY.md) — [Evidence L22](history-evidence.md?plain=1#L22)
- [Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518) — [History L869](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1214), [Evidence L1504](history-evidence.md?plain=1#L1504), [Evidence L1689](history-evidence.md?plain=1#L1689)
- [September 1 indefinite-lattice port investigation](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083) — [History L863](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1208), [Evidence L1685](history-evidence.md?plain=1#L1685)
- [forensic case history](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619671452) — [History L855](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1200), [History L861](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1206), [Evidence L1864](history-evidence.md?plain=1#L1864)
- [Supplement IX](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7620225163) — [History L343](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L343), [Evidence L2113](history-evidence.md?plain=1#L2113)

### dzackgarza/lattice-research — additional evidence

- [lattice-research #6, May 27](https://github.com/dzackgarza/lattice-research/issues/6) — [Evidence L1578](history-evidence.md?plain=1#L1578)

### dzackgarza/lean-cas-dsl — additional evidence

- [4b50dc5a](https://github.com/dzackgarza/lean-cas-dsl/commit/4b50dc5a28b3) — [Evidence L369](history-evidence.md?plain=1#L369), [Evidence L801](history-evidence.md?plain=1#L801)

### dzackgarza/research — additional evidence

- [handoff at 10d3ea22](https://github.com/dzackgarza/research/blob/10d3ea22cea340401b33cc772e82d3089563a508/.agents/memories/current-goal-handoff.md) — [Evidence L1901](history-evidence.md?plain=1#L1901)
- [May 7 phase gate report](https://github.com/dzackgarza/research/blob/23ee44688026907ea49b8bbca236ec72b66df3ac/.agents/memories/phase-01-gate-review-results-2026-05-07.md) — [Evidence L1888](history-evidence.md?plain=1#L1888)
- [May 9 review kernel](https://github.com/dzackgarza/research/blob/23ee44688026907ea49b8bbca236ec72b66df3ac/.agents/skills/research-state-machine/references/review-kernel.md) — [Evidence L1878](history-evidence.md?plain=1#L1878)
- [May 12, 6d3754be](https://github.com/dzackgarza/research/blob/6d3754be080a133eeab482779e43113974b4ef2f/plans/card-progress-report.md) — [Evidence L1917](history-evidence.md?plain=1#L1917)
- [June 5, 7d3c5b32](https://github.com/dzackgarza/research/blob/7d3c5b3255b548c02a14e6e4a3a96868affc0e8f/.agents/plans/card-progress-report.md) — [Evidence L1919](history-evidence.md?plain=1#L1919)
- [general multiplication constructor](https://github.com/dzackgarza/research/blob/84c8f978cf588a4a2f4169678aaba8328f2d1394/src/dzack_research/preamble/categories/algebras/algebras.py#L1668-L1790) — [Evidence L2220](history-evidence.md?plain=1#L2220)
- [AssociativeAlgebras.super_categories](https://github.com/dzackgarza/research/blob/84c8f978cf588a4a2f4169678aaba8328f2d1394/src/dzack_research/preamble/categories/algebras/algebras.py#L87-L135) — [Evidence L2228](history-evidence.md?plain=1#L2228)
- [LieAlgebras.super_categories and Hom](https://github.com/dzackgarza/research/blob/84c8f978cf588a4a2f4169678aaba8328f2d1394/src/dzack_research/preamble/categories/algebras/lie_algebras.py#L116-L146) — [Evidence L2228](history-evidence.md?plain=1#L2228)
- [CommutatorLieAlgebraFunctor](https://github.com/dzackgarza/research/blob/84c8f978cf588a4a2f4169678aaba8328f2d1394/src/dzack_research/preamble/categories/functors/commutator_lie_algebras.py) — [Evidence L2228](history-evidence.md?plain=1#L2228)
- [GObjects._call_](https://github.com/dzackgarza/research/blob/84c8f978cf588a4a2f4169678aaba8328f2d1394/src/dzack_research/preamble/categories/group/g_objects.py#L185-L215) — [Evidence L2238](history-evidence.md?plain=1#L2238)
- [GeneralModules.ParentMethods.__init__ and _build_scalar_action_morphism](https://github.com/dzackgarza/research/blob/84c8f978cf588a4a2f4169678aaba8328f2d1394/src/dzack_research/preamble/categories/modules/general_modules.py) — [Evidence L2212](history-evidence.md?plain=1#L2212)
- [LocalizedModules._build_scalar_action_morphism](https://github.com/dzackgarza/research/blob/84c8f978cf588a4a2f4169678aaba8328f2d1394/src/dzack_research/preamble/categories/modules/localizations.py#L306-L319) — [Evidence L2212](history-evidence.md?plain=1#L2212)
- [ModuleMorphism.cokernel](https://github.com/dzackgarza/research/blob/84c8f978cf588a4a2f4169678aaba8328f2d1394/src/dzack_research/preamble/categories/modules/module_morphisms/module_morphisms.py#L875-L895) — [Evidence L2232](history-evidence.md?plain=1#L2232)
- [framing implementation](https://github.com/dzackgarza/research/blob/84c8f978cf588a4a2f4169678aaba8328f2d1394/src/dzack_research/preamble/categories/modules/pure/modules.py#L1458-L1502) — [History L383](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L403), [Evidence L2256](history-evidence.md?plain=1#L2256)
- [Modules.ParentMethods._ring_morphism_defining_module_action](https://github.com/dzackgarza/research/blob/84c8f978cf588a4a2f4169678aaba8328f2d1394/src/dzack_research/preamble/categories/modules/pure/modules.py#L698-L717) — [Evidence L2212](history-evidence.md?plain=1#L2212)
- [July 16 implementation](https://github.com/dzackgarza/research/blob/bbea1c84b7351baff89ce00464c9c940d27abfab/computations/experiments/sage_lattice_category_spike/objects/functors.py#L1-L109) — [History L367](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L387)
- [consumer tests](https://github.com/dzackgarza/research/blob/bbea1c84b7351baff89ce00464c9c940d27abfab/computations/experiments/sage_lattice_category_spike/tests/core/test_functor_kernel.sage) — [History L371](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L391)
- [executed September framing/coercion complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#chosen-generators-are-encoded-as-a-global-axiom-instead-of-a-resolution) — [History L385](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L405), [Evidence L2258](history-evidence.md?plain=1#L2258)
- [research constructor analysis](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/docs/constructor-architecture.md) — [History L394](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L414), [Evidence L2246](history-evidence.md?plain=1#L2246)
- [September 7 preamble architecture analysis](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/references/preamble-architecture.md) — [Evidence L2200](history-evidence.md?plain=1#L2200)
- [owned_category.py](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/src/dzack_research/preamble/owned_category.py#L650-L710) — [Evidence L2248](history-evidence.md?plain=1#L2248)
- [May 29 object-before-artifact rule](https://github.com/dzackgarza/research/blob/e97780e442e6c6dd4ef3c4b436c3c156929eb555/.agents/memories/category-spec-epistemic-foundation.md) — [Evidence L2004](history-evidence.md?plain=1#L2004)
- [May 29, e97780e](https://github.com/dzackgarza/research/blob/e97780e442e6c6dd4ef3c4b436c3c156929eb555/.agents/plans/card-progress-report.md) — [Evidence L1918](history-evidence.md?plain=1#L1918)
- [per-hunk audit](https://github.com/dzackgarza/research/blob/f4463040cde2a44ff83266a5e0887750f6ae42e6/reports/workstreams/category-specs-purge-audit/latest.md) — [History L354](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L374), [Evidence L1931](history-evidence.md?plain=1#L1931)
- [May 14 QC report](https://github.com/dzackgarza/research/blob/main/archives/provenance/lattice-research/QC_REPORT.md) — [History L346](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L366)
- [0ec8e8f2](https://github.com/dzackgarza/research/commit/0ec8e8f25aa3ae3c556f210a65b2bb6c79af4203) — [Evidence L2020](history-evidence.md?plain=1#L2020)
- [1440c8ff](https://github.com/dzackgarza/research/commit/1440c8ff0fca9bca1d9c5e42ffa432b555bd8ed4) — [Evidence L1942](history-evidence.md?plain=1#L1942)
- [17ccdb66](https://github.com/dzackgarza/research/commit/17ccdb66b151ef60c0369cfcc27290cc9b60f77d) — [Evidence L2091](history-evidence.md?plain=1#L2091)
- [1807aa9c](https://github.com/dzackgarza/research/commit/1807aa9c5ca1a26321a722dbf474d521a34af491) — [Evidence L2021](history-evidence.md?plain=1#L2021)
- [1cd799aa, 15:13](https://github.com/dzackgarza/research/commit/1cd799aac0ba9654a2ce51f0de08833a2ecc891e) — [Evidence L2058](history-evidence.md?plain=1#L2058)
- [223baa6e, September 8](https://github.com/dzackgarza/research/commit/223baa6eb8f7a344f8e4e9d83f5897e4df929643) — [Evidence L2085](history-evidence.md?plain=1#L2085)
- [23d8dd41, 10:15:55](https://github.com/dzackgarza/research/commit/23d8dd4157c856ec8254884e200892e3ac1ebb25) — [Evidence L2046](history-evidence.md?plain=1#L2046)
- [May 25 purge](https://github.com/dzackgarza/research/commit/2488ec93c74134306540d7f36d0a82c84eb0dced) — [History L352](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L372), [Evidence L1929](history-evidence.md?plain=1#L1929)
- [299a04d2](https://github.com/dzackgarza/research/commit/299a04d228fb898225a2cb8845cef405a62d8d30) — [Evidence L2079](history-evidence.md?plain=1#L2079)
- [2a600439, 11:08 local](https://github.com/dzackgarza/research/commit/2a6004395edf1709a903d97f1b8fd8f2cb43b770) — [Evidence L2187](history-evidence.md?plain=1#L2187)
- [June 5 source-order correction](https://github.com/dzackgarza/research/commit/2e2b78e0ac646f257566f4a22cb007e4a8d3d3f4) — [History L862](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1207), [Evidence L2022](history-evidence.md?plain=1#L2022)
- [2e8e039f](https://github.com/dzackgarza/research/commit/2e8e039f63d7c8cfcc85c7453193333ca61d337b) — [Evidence L2023](history-evidence.md?plain=1#L2023)
- [3123ea3a, 11:29](https://github.com/dzackgarza/research/commit/3123ea3accbefebbc9dcee9d71631edf28889258) — [Evidence L2054](history-evidence.md?plain=1#L2054)
- [325d8915, 10:12:13](https://github.com/dzackgarza/research/commit/325d8915c1e0e55edd2166ce2d70ffa4edc125bb) — [Evidence L2046](history-evidence.md?plain=1#L2046)
- [3344953c](https://github.com/dzackgarza/research/commit/3344953c79b4b06e5863bc5d9d5e85a02617098e) — [Evidence L2024](history-evidence.md?plain=1#L2024)
- [44ef95de](https://github.com/dzackgarza/research/commit/44ef95def3e874474c2da9045447127d03c370fb) — [Evidence L2190](history-evidence.md?plain=1#L2190)
- [49b08952](https://github.com/dzackgarza/research/commit/49b08952fc3b44d82b1a55e582eb56fccfda947d) — [Evidence L2188](history-evidence.md?plain=1#L2188)
- [4a98da0c, 10:14:21](https://github.com/dzackgarza/research/commit/4a98da0c6dc67cb54b915425bd60add62524ee96) — [Evidence L2046](history-evidence.md?plain=1#L2046)
- [4ba7b9d1](https://github.com/dzackgarza/research/commit/4ba7b9d10b8828834ad5df0ce776a7490ce0354b) — [Evidence L1837](history-evidence.md?plain=1#L1837)
- [5e0d24e3, 13:28](https://github.com/dzackgarza/research/commit/5e0d24e39f883a25e3f61ddf28d8a25db6207a71) — [Evidence L2056](history-evidence.md?plain=1#L2056)
- [6837518a, July 11](https://github.com/dzackgarza/research/commit/6837518a18ceb1976921f564d84234d3b480da81) — [Evidence L2085](history-evidence.md?plain=1#L2085)
- [69c10306, 12:08](https://github.com/dzackgarza/research/commit/69c1030679ed69dc3ed0a2559e01461808b84421) — [Evidence L2054](history-evidence.md?plain=1#L2054)
- [6c2e6c09](https://github.com/dzackgarza/research/commit/6c2e6c098cdf5432fa41e004958120a40b096d4e) — [Evidence L2063](history-evidence.md?plain=1#L2063)
- [6d3754be](https://github.com/dzackgarza/research/commit/6d3754be080a133eeab482779e43113974b4ef2f) — [Evidence L1892](history-evidence.md?plain=1#L1892)
- [6f72cac8](https://github.com/dzackgarza/research/commit/6f72cac8a9c91842473f6f5ea06d4944427457c9) — [Evidence L2091](history-evidence.md?plain=1#L2091)
- [rename commit](https://github.com/dzackgarza/research/commit/6fdd56738d933881b7f560fffa76bcdfd4da93ba) — [History L862](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1207), [Evidence L2055](history-evidence.md?plain=1#L2055)
- [70104eaf6](https://github.com/dzackgarza/research/commit/70104eaf6) — [Evidence L2250](history-evidence.md?plain=1#L2250)
- [724359ce, 14:47](https://github.com/dzackgarza/research/commit/724359ceb34dccc5b78868ad56ca1b56664d0505) — [Evidence L2057](history-evidence.md?plain=1#L2057)
- [7bbf7e60c](https://github.com/dzackgarza/research/commit/7bbf7e60c) — [Evidence L2250](history-evidence.md?plain=1#L2250)
- [7d3c5b32, 16:22](https://github.com/dzackgarza/research/commit/7d3c5b3255b548c02a14e6e4a3a96868affc0e8f) — [Evidence L2059](history-evidence.md?plain=1#L2059)
- [88a9f596, 09:02:07](https://github.com/dzackgarza/research/commit/88a9f596532cc9f824cfd2779da582f4c33f511d) — [Evidence L2044](history-evidence.md?plain=1#L2044)
- [89981b72](https://github.com/dzackgarza/research/commit/89981b72a6b8c151c5c8136c358558f79690b3f2) — [Evidence L1892](history-evidence.md?plain=1#L1892)
- [8cd8037c, October 23](https://github.com/dzackgarza/research/commit/8cd8037c68d5be64c5d9bd1984b7e956f506b406) — [Evidence L2089](history-evidence.md?plain=1#L2089)
- [8e726a1f](https://github.com/dzackgarza/research/commit/8e726a1f068dc145f0edf278b9b52e3f1c699d12) — [Evidence L2019](history-evidence.md?plain=1#L2019)
- [933b859d, 14:37](https://github.com/dzackgarza/research/commit/933b859d244e8ad879d7125314cb05b990b8970f) — [Evidence L2057](history-evidence.md?plain=1#L2057)
- [9d5dd9ba](https://github.com/dzackgarza/research/commit/9d5dd9bac1b99741ba197fe7a84ac08f4f0ed953) — [Evidence L2079](history-evidence.md?plain=1#L2079)
- [a09e81ef](https://github.com/dzackgarza/research/commit/a09e81efd140ca310d8c2aa0b2e4a8a2c29b6df8) — [Evidence L1892](history-evidence.md?plain=1#L1892)
- [a0d5683e, May 21](https://github.com/dzackgarza/research/commit/a0d5683eaf2048d0c8ee01c5e8f7f5fc72d78767) — [Evidence L1900](history-evidence.md?plain=1#L1900)
- [a24824cd, 08:57:23](https://github.com/dzackgarza/research/commit/a24824cd29a1f1aae3b14e1fecd5ff5c157128c2) — [Evidence L2036](history-evidence.md?plain=1#L2036)
- [Initial frontier](https://github.com/dzackgarza/research/commit/b3ae71a4edb85c3829f449f36e1311199ad1cc5e) — [History L862](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1207), [Evidence L2018](history-evidence.md?plain=1#L2018)
- [bc688c7b, 11:53](https://github.com/dzackgarza/research/commit/bc688c7b6cf6763eaa42317b524caced7e67a6d4) — [Evidence L2054](history-evidence.md?plain=1#L2054)
- [c04ff49e, May 21](https://github.com/dzackgarza/research/commit/c04ff49ed968cee01e86d7c6c8d078d5dd3be446) — [Evidence L1909](history-evidence.md?plain=1#L1909)
- [c3bfa825, 13:11](https://github.com/dzackgarza/research/commit/c3bfa825abba9d7d825edae9768736ddb71ea07a) — [Evidence L2189](history-evidence.md?plain=1#L2189)
- [c92e61ca, 15:52 UTC May 27](https://github.com/dzackgarza/research/commit/c92e61ca9ab5fbaaa2623ccdae06871cd94d6f25) — [Evidence L1950](history-evidence.md?plain=1#L1950)
- [ceeaa9cf, 17:11](https://github.com/dzackgarza/research/commit/ceeaa9cf587c6543eebba18e97d58929c1a5afde) — [Evidence L1952](history-evidence.md?plain=1#L1952)
- [d59eb8ef0](https://github.com/dzackgarza/research/commit/d59eb8ef0) — [Evidence L2250](history-evidence.md?plain=1#L2250)
- [d8b951d8, May 20](https://github.com/dzackgarza/research/commit/d8b951d823173065250a8e6899e7fcc5660e8043) — [Evidence L1898](history-evidence.md?plain=1#L1898)
- [dc2d5132, June 18](https://github.com/dzackgarza/research/commit/dc2d51322ae7a408353db8756ef2d2a1b6f0780b) — [Evidence L2081](history-evidence.md?plain=1#L2081)
- [dccd451b, May 20](https://github.com/dzackgarza/research/commit/dccd451bc745aa91e49cac9f77da0a6955ecc618) — [Evidence L1899](history-evidence.md?plain=1#L1899)
- [e38a169b, 20:28](https://github.com/dzackgarza/research/commit/e38a169bd339f0462521a8ed9f21c26ea3d68faa) — [Evidence L2192](history-evidence.md?plain=1#L2192)
- [e3ab6180, 16:31](https://github.com/dzackgarza/research/commit/e3ab61801e14452a04c29c6b4b17fdbc631d36fb) — [Evidence L1951](history-evidence.md?plain=1#L1951)
- [e41fa346, 09:00:29](https://github.com/dzackgarza/research/commit/e41fa3468d17ae745c175b10d2cc11bc73b2acf9) — [Evidence L2044](history-evidence.md?plain=1#L2044)
- [e7028a13](https://github.com/dzackgarza/research/commit/e7028a13c5b34c9792c9bfb7fc7a7614aec03a3a) — [Evidence L2191](history-evidence.md?plain=1#L2191)
- [e97780e, May 29](https://github.com/dzackgarza/research/commit/e97780e442e6c6dd4ef3c4b436c3c156929eb555) — [Evidence L2002](history-evidence.md?plain=1#L2002)
- [eb0c3653, 13:17](https://github.com/dzackgarza/research/commit/eb0c36539e9d46ec2509db10e564c70b4c871cda) — [Evidence L2056](history-evidence.md?plain=1#L2056)
- [f63ce18c](https://github.com/dzackgarza/research/commit/f63ce18c32e5f8a6729f384daaea952a65f3c2c4) — [Evidence L2079](history-evidence.md?plain=1#L2079)
- [Research #79](https://github.com/dzackgarza/research/issues/79) — [History L863](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1208)
- [research #815](https://github.com/dzackgarza/research/issues/815#issuecomment-7101074951) — [Evidence L1837](history-evidence.md?plain=1#L1837)
- [#935](https://github.com/dzackgarza/research/issues/935) — [Evidence L1745](history-evidence.md?plain=1#L1745)
- [research PR #278](https://github.com/dzackgarza/research/pull/278) — [Evidence L1620](history-evidence.md?plain=1#L1620)
- [84c8f978](https://github.com/dzackgarza/research/tree/84c8f978cf588a4a2f4169678aaba8328f2d1394) — [Evidence L2200](history-evidence.md?plain=1#L2200)

### dzackgarza/sage-categories — additional evidence

- [functor.md at 93c8ff41](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/specs/functor.md#monomorphisms-of-cat-and-placement) — [Evidence L2177](history-evidence.md?plain=1#L2177)
- [structure functors](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/specs/functor.md#structure-functors-and-inherited-classes) — [Evidence L2177](history-evidence.md?plain=1#L2177)
- [pointed-set](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/specs/pointed-sets-minimal-template.py) — [History L395](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L415), [Evidence L2266](history-evidence.md?plain=1#L2266)
- [poset-product](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/specs/poset-products-minimal-template.py) — [History L396](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L416), [Evidence L2266](history-evidence.md?plain=1#L2266)
- [sage-categories design](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/specs/resolution.md) — [Evidence L2264](history-evidence.md?plain=1#L2264)
- [the actual Sage core compiler](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/src/sage_categories/kernel/compiler.py) — [History L403](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L423), [Evidence L2268](history-evidence.md?plain=1#L2268)
- [D00 cleanup commit 20fd474](https://github.com/dzackgarza/sage-categories/commit/20fd474c1778) — [Evidence L1036](history-evidence.md?plain=1#L1036)

### dzackgarza/sage-extensions — additional evidence

- [October 31 isometry defect](https://github.com/dzackgarza/sage-extensions/commit/3362ccec0) — [Evidence L112](history-evidence.md?plain=1#L112), [Evidence L464](history-evidence.md?plain=1#L464)

### dzackgarza/sage-indefinite-port — additional evidence

- [Native port](https://github.com/dzackgarza/sage-indefinite-port) — [History L863](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L1208), [Evidence L1735](history-evidence.md?plain=1#L1735)
- [#64](https://github.com/dzackgarza/sage-indefinite-port/issues/64) — [Evidence L1780](history-evidence.md?plain=1#L1780)
- [#69](https://github.com/dzackgarza/sage-indefinite-port/issues/69) — [Evidence L1780](history-evidence.md?plain=1#L1780)
- [#91](https://github.com/dzackgarza/sage-indefinite-port/issues/91) — [Evidence L1780](history-evidence.md?plain=1#L1780)
- [#92](https://github.com/dzackgarza/sage-indefinite-port/issues/92) — [Evidence L1780](history-evidence.md?plain=1#L1780)
- [#95](https://github.com/dzackgarza/sage-indefinite-port/issues/95) — [Evidence L1780](history-evidence.md?plain=1#L1780)

### dzackgarza/sage-stubs — additional evidence

- [#5](https://github.com/dzackgarza/sage-stubs/issues/5) — [Evidence L1578](history-evidence.md?plain=1#L1578)
- [May 27 owner correction](https://github.com/dzackgarza/sage-stubs/issues/5#issuecomment-4554495471) — [History L349](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L369)

### dzackgarza/sagemath-mypy-plugin — additional evidence

- [mypy-plugin issue #14](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/14) — [History L356](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L376)

## New original-source investigation and supplements X–XI

New GitHub locators recovered in the original-source investigation and subsequently published supplements. The existing register remains authoritative for earlier occurrences; these links index the additional surrounding evidence. Private archive IDs are listed below without republishing their contents.

- [historical supplement 10](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7620481119) — [evidence L2293](history-evidence.md?plain=1#L2293), [evidence L2565](history-evidence.md?plain=1#L2565)
- [actual plugin before the May 18 rewrite, 415360b](https://github.com/dzackgarza/sagemath-mypy-plugin/blob/415360b294f788a2416568ba3b67b5ef35dc9195/sage_mypy_category_plugin/plugin.py) — [evidence L2311](history-evidence.md?plain=1#L2311)
- [6c5f316](https://github.com/dzackgarza/sagemath-mypy-plugin/commit/6c5f316911d54aef2abada84c6c649ea6a3b6e83) — [evidence L2322](history-evidence.md?plain=1#L2322)
- [May rewrite contract, 2effacf](https://github.com/dzackgarza/sagemath-mypy-plugin/blob/2effacfc4caf60c98a70b50b3b2dd43d7fd60aef/CONTRACT.md) — [evidence L2326](history-evidence.md?plain=1#L2326)
- [oracle implementation](https://github.com/dzackgarza/sagemath-mypy-plugin/blob/2effacfc4caf60c98a70b50b3b2dd43d7fd60aef/sage_mypy_category_plugin/oracle.py) — [evidence L2334](history-evidence.md?plain=1#L2334)
- [corresponding plugin](https://github.com/dzackgarza/sagemath-mypy-plugin/blob/2effacfc4caf60c98a70b50b3b2dd43d7fd60aef/sage_mypy_category_plugin/plugin.py) — [evidence L2334](history-evidence.md?plain=1#L2334)
- [0a6c8d0](https://github.com/dzackgarza/sagemath-mypy-plugin/commit/0a6c8d03920f7ea60ff1380d18f1d75d000ff99c) — [evidence L2350](history-evidence.md?plain=1#L2350)
- [448e5f4](https://github.com/dzackgarza/sagemath-mypy-plugin/commit/448e5f438e224fd8b8e23ecbf363d85688472e8c) — [evidence L2350](history-evidence.md?plain=1#L2350)
- [receiver-surface change, 3faaa82](https://github.com/dzackgarza/sagemath-mypy-plugin/commit/3faaa82fd66a7838ca2c6da281e3749a1772ed7d) — [evidence L2358](history-evidence.md?plain=1#L2358)
- [60965d7](https://github.com/dzackgarza/sagemath-mypy-plugin/commit/60965d7b3e11ffa92dee462db37ba819d3b4bc46) — [evidence L2358](history-evidence.md?plain=1#L2358)
- [classcall falsifier, 954207c](https://github.com/dzackgarza/sagemath-mypy-plugin/commit/954207c7e07c4ceb6034ffc7561b3b2d2a95f5f5) — [evidence L2358](history-evidence.md?plain=1#L2358)
- [November 29, 5d18dae](https://github.com/dzackgarza/sagemath-mypy-plugin/commit/5d18dae0b93627b2b4e49af6512af27308c96357) — [evidence L2360](history-evidence.md?plain=1#L2360)
- [d842b20](https://github.com/dzackgarza/sagemath-mypy-plugin/commit/d842b2026c86d7ab63eec40152d54640b1369e30) — [evidence L2362](history-evidence.md?plain=1#L2362)
- [historical TRAPS.md at d5b8b78d](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/TRAPS.md) — [evidence L2368](history-evidence.md?plain=1#L2368)
- [October 16 COMPLAINTS.md](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md) — [evidence L2410](history-evidence.md?plain=1#L2410), [evidence L2493](history-evidence.md?plain=1#L2493)
- [actual change and MRO reproducers, 6af59cfae](https://github.com/dzackgarza/research/commit/6af59cfaed106b63ac4e734469238e311eb014de) — [evidence L2440](history-evidence.md?plain=1#L2440)
- [October 16, 559993b0c](https://github.com/dzackgarza/research/commit/559993b0c7a7ed185a8a9a8e5dc0db9e4c9455a0) — [evidence L2444](history-evidence.md?plain=1#L2444)
- [October 16, 2f0eecd48](https://github.com/dzackgarza/research/commit/2f0eecd489d92f3cd4c380e3b8df82aabe6fb176) — [evidence L2450](history-evidence.md?plain=1#L2450)
- [b900900c028](https://github.com/dzackgarza/research/commit/b900900c0288eeb645a9507642c18ccd7f98e16e) — [evidence L2454](history-evidence.md?plain=1#L2454)
- [03bf75ec3](https://github.com/dzackgarza/research/commit/03bf75ec3a9e9d6562e4a1c4dd3253a10fb331d6) — [evidence L2462](history-evidence.md?plain=1#L2462)
- [9773104ec](https://github.com/dzackgarza/research/commit/9773104ecf95aa01137cc5ae168caa6722834a0f) — [evidence L2462](history-evidence.md?plain=1#L2462)
- [October 14 retirement of VectorConfigurations](https://github.com/dzackgarza/research/commit/7801ba404c588db9c9653c7cf477b70ba1cce19c) — [evidence L2487](history-evidence.md?plain=1#L2487)
- [historical supplement 11](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7620953884) — [evidence L2561](history-evidence.md?plain=1#L2561)
- [f7b10084](https://github.com/dzackgarza/research/commit/f7b100844121d9a4eca4bf07dc075d03fa7947af) — [evidence L2579](history-evidence.md?plain=1#L2579)
- [actual MultiplicativeAlgebraMorphism diff, 144ba1883](https://github.com/dzackgarza/research/commit/144ba18836abac4eb34bd253120dac2c2157a3ae) — [evidence L2585](history-evidence.md?plain=1#L2585)
- [September 26 report, 00e2a445](https://github.com/dzackgarza/research/commit/00e2a44568ba89f99f29921448964ec379fec349) — [evidence L2587](history-evidence.md?plain=1#L2587)
- [b8b72904](https://github.com/dzackgarza/research/commit/b8b729048e828d1610f0fc3bdb95404b6fe2ae88) — [evidence L2591](history-evidence.md?plain=1#L2591)
- [52669a37](https://github.com/dzackgarza/research/commit/52669a37f83f6eb2537979f203411a3d50d53fd0) — [evidence L2591](history-evidence.md?plain=1#L2591)
- [d6585612, September 17](https://github.com/dzackgarza/research/commit/d6585612eef1bf421f13b03af4ec4269f333a65a) — [evidence L2599](history-evidence.md?plain=1#L2599)
- [historical COMPLAINTS.md](https://github.com/dzackgarza/research/blob/d6585612eef1bf421f13b03af4ec4269f333a65a/COMPLAINTS.md) — [evidence L2599](history-evidence.md?plain=1#L2599)
- [93fdb6e4](https://github.com/dzackgarza/research/commit/93fdb6e4a5cfa50c3aedc8c1d2313fb3bbceeb2d) — [evidence L2607](history-evidence.md?plain=1#L2607)
- [acf7f1f4](https://github.com/dzackgarza/research/commit/acf7f1f4679815f712f0a55c41a46d0f5d1c4a5c) — [evidence L2607](history-evidence.md?plain=1#L2607)
- [830c7c2d](https://github.com/dzackgarza/research/commit/830c7c2dd8d1480d38e91860a2c1942649bd1dab) — [evidence L2617](history-evidence.md?plain=1#L2617)
- [1d7197f0](https://github.com/dzackgarza/research/commit/1d7197f088a58f0544f1bbcf54650e5daf7da5d7) — [evidence L2619](history-evidence.md?plain=1#L2619)
- [a78ece3c](https://github.com/dzackgarza/research/commit/a78ece3c94f7d929883949d2adcc45c1990278b7) — [evidence L2621](history-evidence.md?plain=1#L2621)
- [October 2 static-type cleanup](https://github.com/dzackgarza/research/commit/36478fbc7bbe4129b80299c3457c1a48f0427d43) — [evidence L2625](history-evidence.md?plain=1#L2625)
- [32955a26](https://github.com/dzackgarza/research/commit/32955a26fb6c0c52840f503b3a6e02f9079884d3) — [evidence L2629](history-evidence.md?plain=1#L2629)
- [4627a13b](https://github.com/dzackgarza/research/commit/4627a13bcc03bf2136230b6e3ad3e9e11fd771c7) — [evidence L2631](history-evidence.md?plain=1#L2631)
- [later explicit withdrawal, e1c0e661](https://github.com/dzackgarza/research/commit/e1c0e66175beb03b692921f022e3ae1e1b399ee4) — [evidence L2633](history-evidence.md?plain=1#L2633)
- [a2d413fe2](https://github.com/dzackgarza/research/commit/a2d413fe25e24be8e7707f36c751fcfb59773af7) — [evidence L2637](history-evidence.md?plain=1#L2637)
- [citation-apparatus removal, 012a2879](https://github.com/dzackgarza/research/commit/012a28797908a56bd651d673f80ffde0b413dadc) — [evidence L2639](history-evidence.md?plain=1#L2639)
- [8b1e4c215](https://github.com/dzackgarza/research/commit/8b1e4c21594e535df8ef0bdbde82aa4f61aacabb) — [evidence L2641](history-evidence.md?plain=1#L2641)
- [TEST_QUALITY.md](https://github.com/dzackgarza/lattice_interface/blob/89719211c9f0864f969946c098f974d5274e48bf/TEST_QUALITY.md) — [evidence L2673](history-evidence.md?plain=1#L2673)
- [9128fc6](https://github.com/dzackgarza/lattice_interface/commit/9128fc642aed35919af66b2686113e5b0cb35ed1) — [evidence L2679](history-evidence.md?plain=1#L2679)
- [a4a4458](https://github.com/dzackgarza/lattice_interface/commit/a4a4458f0f83f22022abf0018385b10c42667a6c) — [evidence L2679](history-evidence.md?plain=1#L2679)
- [08c2e42](https://github.com/dzackgarza/lattice_interface/commit/08c2e4203a53155eb4fab19ca76ac2a8ca6ccaa6) — [evidence L2680](history-evidence.md?plain=1#L2680)
- [2c700ff](https://github.com/dzackgarza/lattice_interface/commit/2c700ffab60d871d627caabc6bf3d36791d876cf) — [evidence L2680](history-evidence.md?plain=1#L2680)
- [577d307](https://github.com/dzackgarza/lattice_interface/commit/577d3075f608b131b9b8bca55c04250b47a9198a) — [evidence L2681](history-evidence.md?plain=1#L2681)
- [f2ae7c6](https://github.com/dzackgarza/lattice_interface/commit/f2ae7c6a1aa95b6f3171b75690f863d1f0a255f5) — [evidence L2682](history-evidence.md?plain=1#L2682)
- [b5340c8](https://github.com/dzackgarza/lattice_interface/commit/b5340c8d212ed46ab82235f04692230f81b671c4) — [evidence L2682](history-evidence.md?plain=1#L2682)
- [environment](https://github.com/dzackgarza/lattice-research/commit/2ba865eda204fe2361196abc8f24e3c567698054) — [evidence L2689](history-evidence.md?plain=1#L2689)
- [rational sextic](https://github.com/dzackgarza/lattice-research/commit/b82ab73788262c6662320de11a3b8a888f8b9e45) — [evidence L2689](history-evidence.md?plain=1#L2689)
- [March 25 continuation](https://github.com/dzackgarza/lattice-research/commit/ea2d42da2ccdff6f5f0717c37ca50ebf28533636) — [evidence L2689](history-evidence.md?plain=1#L2689)
- [March 25 computational audit](https://github.com/dzackgarza/lattice-research/blob/920c3faacc4cd8cfc8f6ee7f4c9757824f8c2446/audit/computational_audit_report.md) — [evidence L2693](history-evidence.md?plain=1#L2693)
- [March 25 23:31 completion commit](https://github.com/dzackgarza/lattice-research/commit/dde096dc87bb87d832695d8653720306eb3c6071) — [evidence L2693](history-evidence.md?plain=1#L2693)
- [March 27–28 involution audit](https://github.com/dzackgarza/lattice-research/commit/24d4f2a311d191fcaddf4af93cca627c0f491e9b) — [evidence L2695](history-evidence.md?plain=1#L2695)
- [March 28 repair](https://github.com/dzackgarza/lattice-research/commit/7b75bdaf57598536627fe2198460277fe303a798) — [evidence L2695](history-evidence.md?plain=1#L2695)
- [March 30 embedding verification report](https://github.com/dzackgarza/lattice-research/commit/7ad8ef5deff9b35cab0a97527a7ec0ecb7fbbaf8) — [evidence L2699](history-evidence.md?plain=1#L2699)
- [March 28 literature-first change](https://github.com/dzackgarza/lattice-research/commit/94bd041d65222b1d9086b4e17d8b01003a4dca96) — [evidence L2705](history-evidence.md?plain=1#L2705)
- [744d67f](https://github.com/dzackgarza/lattice-research/commit/744d67ffd88045486bed5632a4713cf2c576294c) — [evidence L2707](history-evidence.md?plain=1#L2707)
- [f67644b](https://github.com/dzackgarza/lattice-research/commit/f67644bf0427410c5a14efc7338e5cd8c9a464c1) — [evidence L2707](history-evidence.md?plain=1#L2707)
- [March 30 bug report](https://github.com/dzackgarza/lattice-research/commit/41149de45d6a177c089790dbe60f397b727265c3) — [evidence L2711](history-evidence.md?plain=1#L2711)
- [7fdb47b1](https://github.com/dzackgarza/sage-categories/commit/7fdb47b1040db7c7736f9d37c9a1532a34364329) — [evidence L2729](history-evidence.md?plain=1#L2729)
- [correction to the issue body](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7620844173) — [evidence L2767](history-evidence.md?plain=1#L2767)
- [bd66a20023](https://github.com/dzackgarza/cas-dsl/blob/bd66a200232bf419909b16008a6bf4c44b6f5a6a/docs/history-evidence.md) — [evidence L2767](history-evidence.md?plain=1#L2767)

### Additional occurrences of already indexed sources

- [Supplement IX](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7620225163) — [evidence L2297](history-evidence.md?plain=1#L2297), [evidence L2565](history-evidence.md?plain=1#L2565)
- [Supplement VIII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619671452) — [evidence L2352](history-evidence.md?plain=1#L2352)
- [lean-cas-dsl #85's code and behavior analysis](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6571081161) — [evidence L2550](history-evidence.md?plain=1#L2550)
- [#72's independent review](https://github.com/dzackgarza/lean-cas-dsl/issues/72) — [evidence L2550](history-evidence.md?plain=1#L2550)
- [original owner-intent discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L339) — [evidence L2565](history-evidence.md?plain=1#L2565)
- [February 15 wrapper plan](https://github.com/dzackgarza/lattice_interface/blob/89719211c9f0864f969946c098f974d5274e48bf/docs/plans/2026-02-15-lattice-wrapper-tdd-implementation.md) — [evidence L2673](history-evidence.md?plain=1#L2673)
- [609212c](https://github.com/dzackgarza/lattice_interface/commit/609212c225c084ee3f8db7b97ef560535c79a0a8) — [evidence L2683](history-evidence.md?plain=1#L2683)
- [eab2ff4](https://github.com/dzackgarza/lattice-research/commit/eab2ff4ce6ac69542ac240bceef941c49b9dabdf) — [evidence L2707](history-evidence.md?plain=1#L2707)
- [Gram-matrix fix](https://github.com/dzackgarza/lattice-research/commit/8f729ab072fca922fda56d857831b042355335ae) — [evidence L2711](history-evidence.md?plain=1#L2711)
- [Sage's actual rings category implementation](https://github.com/sagemath/sage/blob/5473e598/src/sage/categories/rings.py#L910) — [evidence L2721](history-evidence.md?plain=1#L2721)
- [f0e4cc66](https://github.com/dzackgarza/sage-categories/commit/f0e4cc66ecb8bd05a8c6e76a5a9dbfd76450ef29) — [evidence L2733](history-evidence.md?plain=1#L2733)
- [39c6617b](https://github.com/dzackgarza/sage-categories/commit/39c6617b659a7ec3929d164d767534fdf7370fb2) — [evidence L2739](history-evidence.md?plain=1#L2739)
- [f325fe12](https://github.com/dzackgarza/sage-categories/commit/f325fe12d59c465a4a197f18b2f48b9a74209ed7) — [evidence L2743](history-evidence.md?plain=1#L2743)
- [lean-cas-dsl #83](https://github.com/dzackgarza/lean-cas-dsl/issues/83) — [evidence L2755](history-evidence.md?plain=1#L2755)
- [measured correction report](https://github.com/dzackgarza/lean-cas-dsl/issues/83#issuecomment-6508178895) — [evidence L2755](history-evidence.md?plain=1#L2755)
- [owner clarification and closure](https://github.com/dzackgarza/lean-cas-dsl/issues/83#issuecomment-6509244748) — [evidence L2755](history-evidence.md?plain=1#L2755)
- [cas-dsl #17](https://github.com/dzackgarza/cas-dsl/issues/17) — [evidence L2763](history-evidence.md?plain=1#L2763)

### Directly recovered conversation locators

| Archive ID prefix | Subject | Evidence |
| --- | --- | --- |
| 698dc27e; 6990ad23; 69960472; 699b0331 | February method coverage, interface, quotient proof | [February](history-evidence.md?plain=1#L2661) |
| 69dba0f0; 69dbbd2a; 69e05cb6; 69e414e0 | April lattice maps, duals, forms, Sage ring behavior | [April](history-evidence.md?plain=1#L2715) |
| 69f644f1; 69f65f53 | May task persistence and setup | [Later control and type issues](history-evidence.md?plain=1#L2749) |
| 6ab28e52; 6ab295ba; 6ab2a133; 6ab37122 | September actual action and morphism repairs | [September](history-evidence.md?plain=1#L2723) |
| 6ac25a26; 6ae264d6; 6b12a0e9 | Stubs, useful Lean feedback, foundation-first type ordering | [October–December](history-evidence.md?plain=1#L2749) |
| 6b1bc53c | Original December 11 historical research instruction | [Scope of the investigation](history-evidence.md?plain=1#L2657) |

## Geometric research objective and its mathematical evolution

The research-volume links are pinned to the December 2026 source snapshot. They locate the actual mathematical programme, statements and proofs; they do not imply the CAS has implemented the research computations. The two published compactification papers supply the earlier literature context.

- [research statement](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/ResearchStatement.md) — [history L39](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L39)
- [overview](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/overview.md) — [history L40](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L40)
- [original computational goals](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md) — [history L41](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L41), [history L82](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L82), [history L120](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L120), [history L493](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L838)
- [*Compact moduli of Enriques surfaces of degree 2*](https://doi.org/10.1017/nmj.2025.10) — [history L47](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L47)
- [preprint](https://arxiv.org/abs/2312.03638) — [history L49](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L49)
- [*Compact moduli of K3 surfaces*](https://doi.org/10.4007/annals.2023.198.2.5) — [history L56](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L56)
- [original research strategy](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/compactifications.md) — [history L57](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L57)
- [Enriques construction](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/past-work.md) — [history L58](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L58)
- [Coble research programme](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/current-work.md) — [history L69](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L69)
- [integral comparison and cusp correspondence](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L5-L22) — [history L88](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L88)
- [BB boundary and integral cusp analysis](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/heegner-report/coble-heegner-research-report/baily-borel-boundary-and-integral-cusp-problems.md#L1-L35) — [history L116](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L116)
- [three restricted stabilizers](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/lattices-and-moduli/lattices/restricted-stabilizers-and-normalization.md#L47-L93) — [history L504](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L849)
- [geometric monodromy theorem](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/lattices-and-moduli/lattices/restricted-stabilizers-and-normalization.md#L178-L206) — [history L512](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L857)
- [unpolarized cusp theorem](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/heegner-report/coble-heegner-research-report/baily-borel-boundary-and-integral-cusp-problems.md#L19-L35) — [history L520](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L865)
- [cusp diagram and its arithmetic derivation](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L540-L553) — [history L525](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L870)
- [plane-model theorem](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md#L293-L323) — [history L527](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L872)
- [finite discriminant-orbit analysis](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/heegner-report/coble-heegner-research-report/baily-borel-boundary-and-integral-cusp-problems.md#L37-L110) — [history L537](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L882)
- [plane stabilizer analysis](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L208-L300) — [history L540](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L885)
- [recorded integral generator attempt](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L555-L565) — [history L542](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L887)
- [finite-orbit theorem and corollary](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md#L155-L205) — [history L558](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L903)
- [the two polarized compactification constructions](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md#L356-L423) — [history L565](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L910)
- [the unpolarized arithmetic comparison](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md#L1203-L1253) — [history L566](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L911)
- [remaining compactification questions](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/open-questions.md#L79-L99) — [history L569](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L914)
- [broader surface programme](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/future-work.md) — [history L578](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L923)
- [open mathematical questions](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/open-questions.md#L44-L99) — [history L588](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L933)

## Temporal source register

The following direct locators are indexed by their position in the longitudinal analysis. They include Git diffs, source files, actual failing-consumer revisions and historical measured regressions. A repeated locator may already appear in the general register above.

| Original source | Use in the temporal reconstruction |
| --- | --- |
| [original universal categorical algorithms goal](https://github.com/dzackgarza/lattice-research/blob/f3c2a1b81df279439ff632d351ce791059c16cce/GOAL.md#L46-L55) | [History L459](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L459) |
| [c9e84331](https://github.com/dzackgarza/lattice-research/commit/c9e84331ddef314d09b44de2419486eb00437d54) | [History L502](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L502) |
| [2b8a3e9e](https://github.com/dzackgarza/research/commit/2b8a3e9ec5daccd543c5c3c56cc8dee4154b0634) | [History L503](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L503) |
| [7f6e8f49](https://github.com/dzackgarza/research/commit/7f6e8f490eb68b86a1ac505f1ededf680512d42f) | [History L504](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L504) |
| [bd6d786b](https://github.com/dzackgarza/research/commit/bd6d786b1d66df3394539e720c8ea66e10bb46c2) | [History L504](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L504) |
| [706e1f1d](https://github.com/dzackgarza/research/commit/706e1f1dc7b7a1888e4e059422ccf62179429641) | [History L505](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L505) |
| [12a46ad0](https://github.com/dzackgarza/lean-cas-dsl/commit/12a46ad00ed2515dd3328762c457f22e8bc0973e) | [History L506](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L506) |
| [6f4e19ba](https://github.com/dzackgarza/lean-cas-dsl/commit/6f4e19ba166e0b7f412d827b861e2680df272f3c) | [History L506](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L506) |
| [9c9b85f7](https://github.com/dzackgarza/research/commit/9c9b85f79be624071f3c5275213c6ea12ffb85b8) | [History L507](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L507) |
| [35421aef](https://github.com/dzackgarza/research/commit/35421aef96b679a5983dfd683595936fab5e8683) | [History L507](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L507) |
| [83b25ed4](https://github.com/dzackgarza/research/commit/83b25ed40398ad85c183865923457595a4148231) | [History L508](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L508) |
| [e38a169b](https://github.com/dzackgarza/research/commit/e38a169bd339f0462521a8ed9f21c26ea3d68faa) | [History L508](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L508) |
| [ad064e21](https://github.com/dzackgarza/research/commit/ad064e21aca46ff39d3ee3a87de265306feb1fc6) | [History L509](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L509) |
| [cbf04d00](https://github.com/dzackgarza/sage-categories/commit/cbf04d00f3d7a9818a46c406ed353c2ccd7a7eeb) | [History L510](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L510) |
| [120cbb61](https://github.com/dzackgarza/sage-categories/commit/120cbb61e27163b0e40d8d28c18a637d097c10a8) | [History L510](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L510) |
| [66c09436](https://github.com/dzackgarza/sage-categories/commit/66c09436e26a6cc667f35e425139e33746e61a84) | [History L510](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L510) |
| [80c00dde](https://github.com/dzackgarza/sage-categories/commit/80c00ddeef865ad7525e7437e2c02843b4ce812c) | [History L510](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L510) |
| [83ac7998](https://github.com/dzackgarza/research/commit/83ac799816295e2d6d65b61a8374a21f14e500a0) | [History L511](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L511) |
| [5bd03974](https://github.com/dzackgarza/research/commit/5bd03974d735792ddde4866b72dcb77f21f930ae) | [History L511](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L511) |
| [b18de423](https://github.com/dzackgarza/research/commit/b18de423fbe29572e5edb79c1ddee06a435a29d2) | [History L512](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L512) |
| [f14efd31](https://github.com/dzackgarza/research/commit/f14efd31a3b60292059c21e65f35ed38288f2d10) | [History L512](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L512) |
| [28ce147e](https://github.com/dzackgarza/research/commit/28ce147edaf990544db6ad8927f050a2e3297dd9) | [History L512](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L512) |
| [b775b513](https://github.com/dzackgarza/research/commit/b775b513306dd529a00b8685391acb8b61643a3c) | [History L513](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L513) |
| [adfdc635](https://github.com/dzackgarza/sage-extensions/commit/adfdc635962fb8aef0d210112c47396308099113) | [History L514](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L514) |
| [b5cfd57f](https://github.com/dzackgarza/sage-extensions/commit/b5cfd57f77dfbf298964784e37050636bf0b080f) | [History L514](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L514) |
| [7b23fc36](https://github.com/dzackgarza/sage-extensions/commit/7b23fc36203757da3c3f7bcf55f1f86dcd1d8489) | [History L514](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L514) |
| [519c5da6](https://github.com/dzackgarza/sage-extensions/commit/519c5da6dcf17eca33625e46d1cb8ff30482a32f) | [History L514](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L514) |
| [resulting source](https://github.com/dzackgarza/sage-extensions/blob/519c5da6dcf17eca33625e46d1cb8ff30482a32f/src/sage_extensions/categories/modules/framed/framed_free_modules.py#L854-L913) | [History L514](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L514) |
| [actual lattice class](https://github.com/dzackgarza/research/blob/706e1f1dc7b7a1888e4e059422ccf62179429641/computations/experiments/sage_lattice_category_spike/algebra/domain_algebra.py#L323-L350) | [History L526](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L526) |
| [49b08952](https://github.com/dzackgarza/research/commit/49b08952fc3b44d82b1a55e582eb56fccfda947d) | [History L541](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L541) |
| [c3bfa825](https://github.com/dzackgarza/research/commit/c3bfa825abba9d7d825edae9768736ddb71ea07a) | [History L546](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L546) |
| [e7028a13](https://github.com/dzackgarza/research/commit/e7028a13c5b34c9792c9bfb7fc7a7614aec03a3a) | [History L553](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L553) |
| [e114fa95](https://github.com/dzackgarza/research/commit/e114fa95b14e5c03dd01d83b855303547014dfe6) | [History L563](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L563) |
| [66f874c9](https://github.com/dzackgarza/research/commit/66f874c9e2444000ddd8c7682080a6d85e7e22e8) | [History L567](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L567) |
| [4c5d4775](https://github.com/dzackgarza/research/commit/4c5d4775789e63cdc114848618d5cd1dbc4ae3d0) | [History L570](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L570) |
| [73e47b16](https://github.com/dzackgarza/research/commit/73e47b16e24d9f18bb4d282d91ba307656f0f3db) | [History L572](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L572) |
| [885ed022](https://github.com/dzackgarza/research/commit/885ed022d795c9ac2f68f7fb13a36844ad23c7f0) | [History L576](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L576) |
| [e20b412f](https://github.com/dzackgarza/sage-categories/commit/e20b412ffa5c397b91354d032dedc2965c2c7905) | [History L587](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L587) |
| [8546cb1b](https://github.com/dzackgarza/sage-categories/commit/8546cb1b8a3d23c957e9bff5cfd37352e154ce1c) | [History L590](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L590) |
| [92181bec](https://github.com/dzackgarza/sage-categories/commit/92181bec2176038713846e566a41ecbd4652d79b) | [History L593](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L593) |
| [65ec77cc](https://github.com/dzackgarza/sage-categories/commit/65ec77cc28dc963400815d7285086a7467c1edce) | [History L596](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L596) |
| [784b87d7](https://github.com/dzackgarza/sage-categories/commit/784b87d7) | [History L600](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L600) |
| [917f8860](https://github.com/dzackgarza/sage-categories/commit/917f886015ec066b472870269a41271548827ad9) | [History L603](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L603) |
| [5a53c92f](https://github.com/dzackgarza/sage-categories/commit/5a53c92fbf7b4413dcff079f2b573a37ee693b5f) | [History L609](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L609) |
| [7e10dd6d](https://github.com/dzackgarza/sage-categories/commit/7e10dd6dee002df2f44dd48d04f419cbcb66eb4d) | [History L611](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L611) |
| [563ed089](https://github.com/dzackgarza/sage-categories/commit/563ed089b9ceb0283da7c08f4e939a9a9b27c73b) | [History L615](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L615) |
| [0c880a9c](https://github.com/dzackgarza/research/commit/0c880a9cf07b3c36ee41e0f1a171ef5c650b674f) | [History L654](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L654) |
| [d56f8ea7](https://github.com/dzackgarza/research/commit/d56f8ea7dd28e3c2eec7151188b6f9be4a2217c9) | [History L654](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L654) |
| [5d75f186](https://github.com/dzackgarza/research/commit/5d75f186b22044600f21bc33f90250ab15a1d539) | [History L655](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L655) |
| [d8c356f9](https://github.com/dzackgarza/research/commit/d8c356f955e5317a907d0f8b6b6b4bad921fd041) | [History L656](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L656) |
| [0210aef4](https://github.com/dzackgarza/research/commit/0210aef4fcd42227221b9ce3bc955d029ef45acf) | [History L656](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L656) |
| [a32f096f](https://github.com/dzackgarza/research/commit/a32f096f7fb74ef5f86cc36d42d4994393a0d37f) | [History L656](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L656) |
| [be8a14c1](https://github.com/dzackgarza/research/commit/be8a14c19a6c2f10eca1b951bdc0d4d5e7484f0d) | [History L657](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L657) |
| [869ae048](https://github.com/dzackgarza/research/commit/869ae048bcfe758a223cd2aa807ee3848af2b959) | [History L657](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L657) |
| [0c80c18f](https://github.com/dzackgarza/research/commit/0c80c18f3e147c702cdd50038d625a6d82fcafb7) | [History L658](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L658) |
| [b0e5e23f](https://github.com/dzackgarza/research/commit/b0e5e23f212f7de302bcb27dbabdb89f73f7a967) | [History L658](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L658) |
| [c6f2c163](https://github.com/dzackgarza/research/commit/c6f2c16350f56f202bd614db88fb405aaba777d2) | [History L658](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L658) |
| [747d6e65](https://github.com/dzackgarza/research/commit/747d6e655741b1c00d57386d30dacf1a7e015281) | [History L658](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L658) |
| [1c11f3a9](https://github.com/dzackgarza/research/commit/1c11f3a9e05797de32735f4f254af193b745257c) | [History L659](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L659) |
| [a0772f95](https://github.com/dzackgarza/research/commit/a0772f954df2b2930b273d5660a20ed362689c65) | [History L659](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L659) |
| [03bb5fc8](https://github.com/dzackgarza/research/commit/03bb5fc8af7f4db26e7eae776a5a18faa4004623) | [History L660](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L660); [History L677](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L677) |
| [b51f077d](https://github.com/dzackgarza/research/commit/b51f077daca34edeaa80429defcce3d5e9881f4c) | [History L660](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L660) |
| [2291235e](https://github.com/dzackgarza/sage-extensions/commit/2291235e3d2c04d7ca5effb4b9c0f8b6cfaa5537) | [History L690](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L690) |
| [353418f7](https://github.com/dzackgarza/sage-extensions/commit/353418f784644cc3ed722796611d2d4bd0e324bd) | [History L699](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L699) |
| [6c9a3087](https://github.com/dzackgarza/sage-extensions/commit/6c9a308791f8279078df9b685974b07082430f7b) | [History L714](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L714) |
| [benchmark and regression record](https://github.com/dzackgarza/sage-extensions/commit/5871adf4e4add8668ab6bf4f253ffb45a80eabda) | [History L716](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L716) |
| [8637dfdd](https://github.com/dzackgarza/lean-cas-dsl/commit/8637dfddb69a2f064d11a2aa568a641fa4fed4a2) | [History L740](https://github.com/dzackgarza/cas-dsl/blob/bde8631a2448173bb5820b82312b0853fec5c639/HISTORY.md?plain=1#L740) |
