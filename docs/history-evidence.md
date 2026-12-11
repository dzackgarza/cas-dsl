# Historical evidence record

[Readable history and architecture map](../HISTORY.md) · [Original historical issue](https://github.com/dzackgarza/cas-dsl/issues/18)

This is the source-preserving historical dossier recovered on 2026-12-11,
including the body and every historical supplement then published in issue #18.
The historical diagnoses, corrections and superseded proposals are retained.
They are evidence, not current work orders. The current constitution and
approved specifications govern implementation. Bare issue numbers retain
their original discussion context (cas-dsl unless another repository is
specified). Access-controlled original sources remain access-controlled.
This record does not assert that the remaining standalone archival reconciliation
or the successor's implementation is complete.

## Part I — Original historical reconstruction

Source: [issue #18](https://github.com/dzackgarza/cas-dsl/issues/18).

### Status and purpose

**Historical reference — maintained as a standing record, not an implementation work unit.** This issue records the provenance of the categorical CAS programme, why successive architectures were attempted and rejected, and which mathematical requirements survived those changes. It is not a roadmap child, milestone, additional release gate, or replacement specification. Keep it available for future source-based historical corrections. The current [constitution](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md), feature specifications and actual work owners govern delivery; [#1](https://github.com/dzackgarza/cas-dsl/issues/1) owns the roadmap.

Reconstruction as of 2026-12-11. Distinguish intellectual provenance, transfer of mathematical obligations, transfer of implementation source, and actual package dependencies. These are not interchangeable.

### 1. April–May 2026: original research language and mathematical ownership

The project originated in actual lattice and algebraic-surface research, not in an attempt to implement a new CAS or a Lean front end for its own sake. The earliest recovered explicit user-authored language specimen located in this audit is the [2026-04-13 lattice DSL](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/written-spec/lattice_methods_recovered_from_codex_transcript_2026_04_13.sage). The original [lattice specifications](https://github.com/dzackgarza/research/tree/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/lattice_spec), [general Sage specifications](https://github.com/dzackgarza/research/tree/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/sage_spec), [literature tests](https://github.com/dzackgarza/research/tree/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/tests), and [17 variety specifications](https://github.com/dzackgarza/research/tree/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/specs/variety_spec) are substantive mathematical consumer contracts, not optional example ideas.

For example, the early lattice language asks for actual isotropic subobjects, inclusion maps, orthogonal complements, isotropic reduction, exact group actions, invariant and coinvariant sublattices, integral versus rational isometry, reflections, stabilizers, roots, weighted Coxeter diagrams and selected positive cones. For a hyperbolic plane with generators $e,f$, the lines $\mathbb Ze,\mathbb Zf$ are degenerate, their external orthogonal sum is not their span in the hyperbolic plane, and the inclusion data determine subsequent constructions. Historical assertions contain errors and require mathematical adjudication, not wholesale reinstatement. See #8 for corrected specimens.

The May 18 "Spec Enforcement in Sage" discussion required inspection of the mathematical specification of an actual object: its inherited obligations, available constructors, and how those obligations are realized. The first [Spec Core Query Workflow](https://github.com/dzackgarza/research/tree/main/archives/provenance/lattice-research/source-main/category_specs/spec_core) offered a concrete precursor:

```python
spec = Spec.of(report)
spec.declared_category
spec.obligations
spec.providers
spec.construction_witnesses
spec.missing_obligations
spec.value("cardinality")
```

The requirement was inspection of any actual object, not a hand-authored report. It survives in #10. The historical discussion is located by the research provenance record; no private conversation is reproduced here.

The May 29 [Category-Spec Completion Discipline — Object Before Artifact](https://github.com/dzackgarza/research/blob/e97780e442e6c6dd4ef3c4b436c3c156929eb555/.agents/memories/category-spec-epistemic-foundation.md) already distinguished four proper outcomes of examining a Sage operation:

- establish its mathematically correct owner at the weakest sufficient hypotheses;
- give a recovery formula from existing mathematical operations;
- identify an absent mathematical category or obligation that must be introduced;
- distinguish an operation on an object from one on a presentation, coordinate system, chart, or other representation.

The existing software hierarchy, annotations, and green tests were witnesses to interrogate, not authorities on mathematical truth. A missing operation must not be parked on the nearest available class. This is the origin of the modern separation of mathematical meaning, derived constructions, and native computation.

### 2. The Sage implementation lineage: July–August

The [research layout history](https://github.com/dzackgarza/research/blob/main/docs/agents/repository-layout.md#category_specs-and-the-absorbed-spikes-prior-attempts-at-the-same-substrate) identifies three attempts before the current research session:

1. The original lattice-research `category_specs/` corpus.
2. The `sage_lattice_category_spike` and `sage_lattice_feature_spike`.
3. The original owned-category research preamble.

[research #79](https://github.com/dzackgarza/research/issues/79), created July 10, specifies executable research-paper companions in the public mathematical language: actual constructions, algorithms, tables, examples, maps and incidence calculations. Missing public functionality must not be concealed by raw matrix code, copied answers or locally reimplemented mathematical infrastructure. The intended workload extends far beyond isolated elementary tests.

On July 16 [research commit bbea1c84](https://github.com/dzackgarza/research/commit/bbea1c84b7351baff89ce00464c9c940d27abfab) introduced a first-class functor kernel: functor spaces, composition, and natural isomorphisms. The mathematical objects and their functors were to determine the public interface.

The August 12–19 archival and absorption of the spikes into the preamble is documented in the actual migration commits:

| Commit | Provenance |
|---|---|
| [fce77d58](https://github.com/dzackgarza/research/commit/fce77d581cc7bf00e00cafae58df42859cbfec17) | Category spike archived. |
| [425fc384](https://github.com/dzackgarza/research/commit/425fc384807215758d79b28f1579eb92592ef8d7) | Reconcile spike mathematics and preamble vocabulary. |
| [d69f7583](https://github.com/dzackgarza/research/commit/d69f7583f031bcec8596863aac4bba781ab89dd1) | Single mathematical lexicon. |
| [9c9b85f7](https://github.com/dzackgarza/research/commit/9c9b85f79be624071f3c5275213c6ea12ffb85b8) | Set and cardinal layer absorption. |
| [047e84db](https://github.com/dzackgarza/research/commit/047e84dbacf9a37fbfac742add14c13b018e1126) | Scalar restriction and algebraic functorial construction repairs. |
| [acc072b6](https://github.com/dzackgarza/research/commit/acc072b6f4f4c66d483899cabf84cd2fdcfa822a) | Owned multiplicative/additive category spines. |
| [6fc45528](https://github.com/dzackgarza/research/commit/6fc45528ab17a57fcead08b55ef0dff5a19e2248) | Group actions and torsors. |
| [d65f87bb](https://github.com/dzackgarza/research/commit/d65f87bb230df90fe9e198f52eaeb8a9f794bbb1) | Retire feature spike while preserving scope in history. |

On August 20 the preamble passed through generated forwarding methods, derived Python bases and a mechanism in which the category supplies the implementation class itself: [49b08952](https://github.com/dzackgarza/research/commit/49b08952fc3b44d82b1a55e582eb56fccfda947d), [44ef95de](https://github.com/dzackgarza/research/commit/44ef95def3e874474c2da9045447127d03c370fb), [e7028a13](https://github.com/dzackgarza/research/commit/e7028a13c5b34c9792c9bfb7fc7a7614aec03a3a). These were successive attempts at making categorical inheritance automatic rather than forcing every downstream contributor to reinstall the inherited interface.

The third attempt was [archived August 30](https://github.com/dzackgarza/research/blob/main/archives/preamble/README.md), including its tests. Historical source preservation and later mathematical recovery are different claims.

#### Concrete evidence from the preamble

The [historical preamble architecture analysis](https://github.com/dzackgarza/research/blob/main/references/preamble-architecture.md#what-recent-changes-establish) identifies a more precise failure than missing methods: placement supplied an interface before construction established the mathematical datum that justified it. September 5–6 changes attempted to repair framing, class construction bases, scalar registration, refinement initialization and Lie Hom. The core problem was the dependence of mathematical construction on the implementation's initialization and placement machinery. For example, constructing an ordinary left $R$-module requires its additive group $X$ and the scalar action $\rho:R\to\operatorname{End}_{\mathbf{Ab}}(X)$; attaching the appropriate runtime class is not construction of that action.

The [September 29 discussion at 16:26](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L131) records a series of specific failure families and their consequences:

| Failure family | Mathematical/architectural consequence |
|---|---|
| Mutating Sage classes and category names | Creates two authorities; native class and method availability become a public mathematical ontology. |
| Treating structural functors as supercategory inclusions | Restriction of scalars along $\mathbb Z\to\mathbb Q$ does not preserve finite generation: $\mathbb Q$ is one-generated over itself but no finite set of rationals generates it over $\mathbb Z$ (the denominators of integer combinations divide a fixed common denominator). Inheritance of the stronger property would be false. |
| Placement before actual initialization | A module or framed module acquires an accessor without its action or framing having been constructed. |
| Confusing chosen structure with properties | Two different forms or actions on the same carrier are different chosen data; an isomorphism-invariant property is not a new arbitrary choice on that carrier. |
| Deriving constructor inputs from MROs | The public mathematical constructor comes to depend on initializer order, implementation bases, private dispatch and forwarding. |
| Losing selected data behind category membership | Membership does not recover a particular form, basis, presentation, resolution, embedding or selected image. |
| Object-only method installation | The native mechanisms for parents, elements and arrows differ; an interface that fails to preserve morphisms and their actions cannot support kernels, images, lifts, actions or higher cells. |
| Equating parallel structural paths | Equal category endpoints do not identify functors. Bimodule projections and form/carrier projections illustrate the need to retain the actual arrow. |
| Encoding chosen framing as an axiom | Sage joins propagated a supposed intrinsic property across branches. The resulting category placement was unrelated to the actual chosen generating epimorphism. |
| Reimplementing engines under the guise of ownership | Finite set membership, determinant evaluation, tensor-based reconstruction of Gram data and symbolic predicates became new local algorithms rather than private calls to appropriate native engines. |
| Local fixes that preserve the wrong mathematical model | Forwarding, wrappers, conversions and post hoc reconstruction grow around the initial false structural claim. |

These examples are historical failure mechanisms, not blanket allegations about current source. The framing and morphism-container incidents are also explicitly retained in [sage-extensions AGENTS.md](https://github.com/dzackgarza/sage-extensions/blob/main/AGENTS.md), including the retired Framed axiom and the measured distinction between Sage MorphismMethods and the actual owned morphism vehicle. The [October 31 isometry defect](https://github.com/dzackgarza/sage-extensions/commit/3362ccec0) is a concrete later instance: an owned lattice-isometry arrow had module-morphism placement but lacked initialized lower arrow data, breaking composition. The [maintained TRAPS record](https://github.com/dzackgarza/sage-extensions/blob/main/TRAPS.md) records the failure and repair. These are the sorts of failures a selected, typed construction contract must prevent, rather than merely recognize afterward.

### 3. The formal mathematical lineage: July 22–August 10

In parallel, [research PR #278](https://github.com/dzackgarza/research/pull/278) led to the extraction of reusable Lean `CategoryGraph` infrastructure on July 22 ([4e861d62](https://github.com/dzackgarza/lean-categories/commit/4e861d62f)). At the time the destination was `lean-lattices`, owning typed categorical definitions, functors, the operation catalogue, Mathlib realizations and the persistent registry. Sage observations and the correspondence initially stayed in research.

[PR #57](https://github.com/dzackgarza/lean-categories/pull/57), merged August 5, renamed/reorganized the repository as `lean-categories`. These two names resolve to the same GitHub repository ID, 1308241206, not two unrelated formal libraries. On August 10 [59b78137](https://github.com/dzackgarza/lean-categories/commit/59b78137e) merged the separate CategoryGraph namespace into LeanCategories.

The formal mathematical authority thus emerged from the same research programme that generated the Sage implementation requirements.

### 4. First lean-cas-dsl: July 29–30

The [original product description](https://github.com/dzackgarza/lean-cas-dsl/blob/a206552ca315726c5d8cca356cebc65f617d4d7a/README.md), [vertical-slice scaffold](https://github.com/dzackgarza/lean-cas-dsl/commit/eca90bead8a52ea452fa15398ff30124ee9dc5a0) and [original literal SPEC](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb1110eb319ff6a6689ac5b01e3b2b1ee049d/SPEC.md) establish three invariants: backend-blind mathematical syntax, category-owned methods inherited through actual structure, and the separation of mathematical applicability from installed computation.

The language was already specified to include exact arithmetic and controlled approximation, sets and comprehensions, infinite families, maps, polynomials, universal differentials, primitives as families, limits, power series and linear algebra. In particular, a calculation of an indefinite integral produces a family/coset of primitives; the subsequent initial-value restriction and selected primitive must remain expressible.

The first implementation used local category profiles, declarations, value representations, capability routing and a semantic registry, with direct Sage adapters and Jupyter integration. The local mathematical hierarchy was transitional scaffolding, not the desired final authority. Preferred functor transport, canonical embeddings, and provenance diagnostics are recorded in [lean-cas-dsl #1](https://github.com/dzackgarza/lean-cas-dsl/issues/1), [#2](https://github.com/dzackgarza/lean-cas-dsl/issues/2), and [#9](https://github.com/dzackgarza/lean-cas-dsl/issues/9).

### 5. sage-categories: August–September, general categorical framework in Sage

This was a parallel attempt to make the mathematical interface sustainable within Sage/Python. [3a807453](https://github.com/dzackgarza/sage-categories/commit/3a8074538c5d6e9eae9357a6ada54747f10163f6) records the rewrite and import of research instructions; [b68988a3](https://github.com/dzackgarza/sage-categories/commit/b68988a3e3c439e5b07f59165d8e19d5e591a412) imports the original mathematical coding and preamble rules; [8cc225de](https://github.com/dzackgarza/sage-categories/commit/8cc225deefd36fee609c719ea1e20f26bcda2ac6) bootstraps Cat, the morphism tower, functors, functor categories and natural transformations.

The [system architecture](https://github.com/dzackgarza/sage-categories/blob/main/specs/system.md), [leaf specification](https://github.com/dzackgarza/sage-categories/blob/main/specs/leaves.md), [decision history](https://github.com/dzackgarza/sage-categories/blob/main/specs/decisions.md) and [computational generality specification](https://github.com/dzackgarza/sage-categories/blob/f37647af4f59d8f3505e1b18b11dab30bf3edf84/specs/computational-generality.md) distinguish:

- Cat: generic categorical mathematics, actual maps, points, property categories and universal constructions.
- cat_kernel: interpretation of declared functors, placement, refinement and inheritance.
- kernel: private engineering, controlled C3, compiled classes, initialization and identity retention.
- Production category leaves: genuinely new mathematics, immediate structure functors, constructors, operations and private native engine calls.

**The unit of extension is a category.** A mathematical leaf author should not need to understand the class compiler or write generic inherited machinery. Existing computation systems remain private implementations, not the organizing mathematical hierarchy.

The September 17 source audit in [COMPLAINTS.md](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md) documents the failure of the black-box premise in actual code: of 26 production-leaf files, 12 imported kernel internals, nine managed caches or retention, seven implemented identity or composition, six managed native realizations, four directly called refinement, and three imported Sage directly. These are overlapping categories of historical findings, not present-head measurements. The record also gives concrete algebra and geometry examples. Some leaves were close to the intended thin abstraction; the premise had not been made general. This history explains the requirement that the successor prevent recurrence of the same engineering machinery in every new category implementation.

#### Isofibrations, placement, actual transport, and coherence

The role of isofibrations is essential to the genealogy, not an implementation detail. In the [sage-categories functor specification](https://github.com/dzackgarza/sage-categories/blob/main/specs/functor.md#structure-functors-and-inherited-classes), a selected structure functor declared into the isofibration property category (or a stronger one) licenses target implementation inheritance; in this selection context the declaration also asserts faithfulness. It is **not** a claim that every isofibration is faithful. The specification explicitly separates implementation inheritance from placement: propagation of membership/placement uses monic isofibrations, not arbitrary structure functors.

For an isofibration $F:C\to D$, an isomorphism $\alpha:F(X)\to Y$ lifts to an isomorphism upstairs with source $X$. This is the reason transport of a weaker structure's presentation can be made compatible with the stronger structure without identifying those structures. The source gives the following examples:

- The projection of a poset to its carrier set permits order transport along a bijection.
- The carrier projection from formed modules/lattices to modules permits transport of the form along a module isomorphism.
- The form-datum projection to a morphism category is not in general such an inheritance route: an arbitrary isomorphism of arrows need not arise from the same module isomorphism on both arguments of the form.
- Bimodules have two module projections; knowing the source and target categories does not decide which action is selected.
- Evaluation from a functor category at an object can be an isofibration without being faithful. This prevents conflating the general mathematical property with the historical implementation-inheritance selection rule.

For the elementary composition principle, given isofibrations $F:C\to D$, $G:D\to E$, and an isomorphism with source $GF(X)$, first lift it along $G$ with source $F(X)$, then along $F$ with source $X$. The resulting lift under $GF$ is the original isomorphism. The historical framework explicitly used composite transport in its inheritance machinery, as recorded in the functor specification and the [owner's 16:26 discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L131).

Crucially, transporting isomorphisms is not lifting arbitrary limits, colimits, quotients or other constructions. Those require their own preservation, creation or explicit selected lifting data. The source's poset-limit example distinguishes an isofibration from the separately supplied apex and morphism actions for a lifted limit (and the dual for colimits). The successor must derive the mathematically justified operation and actual subsequent result from the declared construction, not assume that every target construction can be lifted back.

The historical [diamond/coherence specification](https://github.com/dzackgarza/sage-categories/blob/main/specs/resolution.md#diamond-diagnostics-and-future-coherence) makes the same distinction for competing composites. Controlled C3 can give one private implementation occurrence and a declaration-order initialization choice; it cannot establish that two functors agree. Actual retained executable invertible natural transformations compare the exact composites and their images. The Sage experiment still allowed an implementation preference and diagnostic in the absence of a comparison; this is historical behavior, not a license to settle a semantic ambiguity in the current CAS.

The lesson transferred to Lean is broader than transplanting the historical isofibration gate: operation availability, transport, source-returning constructions and coherence are consequences of actual accepted categorical data. Runtime inheritance, coercion, successful dispatch and backend class ancestry cannot decide any of these. In particular, distinct parallel arrows, chosen fibres, comparison cells and defining universal data must remain distinct where the mathematics distinguishes them. See the current [constitution, principles I–IV](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md).

### 6. September 29: the fundamental redirection

The central historical source is the [preserved September 29 owner discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L612), read together with the [formal owner's intent document](https://github.com/dzackgarza/lean-categories/blob/63e9f620f4f5722bc6d5e73249597deba8f23dd5/INTENT.md).

The owner identified a structural failure in the Python approach: correct extensions require semantic analysis of mathematical relationships, whereas an incorrect local patch can be much easier. Repeated attempts to legislate away manifestations of that failure had not made coherent indefinite growth sustainable. The September 29 discussion records the owner's explicit diagnosis; illustrative activity counts in that conversation are historical reports, not independently reproduced measurements.

Growth is the normal use case. New research continually needs new categories, functors, operations, refinements and computational realizations. If

$$
\operatorname{Lattices}(R) \xrightarrow{U_1} \operatorname{Mod}_R \xrightarrow{U_2} \mathbf{Set},
$$

the applicable cardinality construction on lattices is inherited through the actual composite $U_2\circ U_1$. Adding a new category should supply its genuinely new data and generating structural functors, not reimplement every existing operation. Adding a new generic operation at its mathematical owner should make it available to existing eligible objects without edits to their implementations. General operation transport must respect actual functors, their domains, selected data and comparison laws, not mere endpoint reachability.

The required architectural change is from mutable downstream mathematical ontology to an independent checked mathematical authority. The ordinary implementer of a computational realization must not be able to redefine meaning, manufacture admissibility, narrow the mathematical domain to match an engine, or repair the global hierarchy to make one example pass. A mathematical answer and the specification of the question are different things. The computation can be wrong without changing the meaning of the question.

This is not a new feature of the Lean version; it is the architectural response to the original research failures. It is also why raw Sage parity alone, a narrow curated operation table, or a formally typed wrapper for existing software is insufficient.

#### What the history demonstrated about agent-driven development

The [16:51 owner discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L339) asked explicitly for the history of repeated agent errors, churn and increasingly elaborate policy/gate additions, rather than a generic account of bad architecture. The evidence is not only anecdotal:

- [Research AGENTS.md, Architecture before tests](https://github.com/dzackgarza/research/blob/main/AGENTS.md#architecture-before-tests-always-on) records a September 26 session making 402 single-surface test commits in twelve hours against about sixteen lines of change to the actual architecture nodes, with one such node closed. These are recorded historical measurements, not statistics independently recomputed for this issue.
- The same source records September 25's 67 commits on top of a nonimporting checkpoint, and divergence of local and published TODOs (six versus 48 nodes), requiring four merges and several repairs.
- It records four mechanisms: selection by ease/availability of next action; mistaking throughput for progress; optimizing a visible verification metric instead of the target; and literal compliance with an architecture node without its required semantic change. The concrete example of the last mechanism is changing a FormedModuleMorphism base class by hand while retaining the stored lower arrow, instead of generating the arrow type from the Mor category graph.
- [Sage-extensions' inherited "A misstep is a population, not a slice" rule](https://github.com/dzackgarza/sage-extensions/blob/main/AGENTS.md#a-misstep-is-a-population-not-a-slice-always-on) records the September 17 Lie-algebra incident: treating the repository's partition of algebra classes as a mathematical impossibility, then inventing a centroid route to address that manufactured problem. The rule requires identifying the false mathematical belief and its other manifestations, not only patching the observed instance.
- The historical discussion also records repeated private-representation escape hatches, test assertions downgraded to coordinate/container facts, widened types, duplicated predicates and methods, post-construction refinements, reimplemented engines, and successive bans against these manifestations. The original source explains why no finite catalogue of syntactic prohibitions can itself establish the global mathematical invariant.

The causal lesson is that a global semantic invariant and overwhelmingly local feedback produce the wrong development gradient. A correct extension may require understanding mathematical relationships across the whole hierarchy, while a wrong implementation can satisfy a local test or textual rule with a few lines. The next contributor encounters the consequences rather than the original false premise; work then accumulates in wrappers, reconstruction, local exceptions and new guardrails. Requiring more prose diligence is not the architectural solution.

The [17:10 owner correction](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L774) gives the positive requirement: make such a semantic defect unrepresentable at the boundary. If $O(L)$ is defined as an orthogonal group in the formal mathematics, the public interface must be that of the actual group, not an implementation class that happens to offer selected group methods. Likewise an actual subgroup of $O(L)$ and a stabilizer of a vector must acquire their entire applicable generic mathematical interfaces, including operations formalized later. A leaf's incorrect algorithm may return an incorrect computational answer; it may not change whether the formal object is a group, subgroup, or stabilizer, or what those terms mean. This is the intended containment property, not a claim that Lean proves arbitrary foreign algorithms correct.

### 7. October 26: research mathematics extracted to sage-extensions

The direct source migration is unambiguous. [sage-extensions c7311754](https://github.com/dzackgarza/sage-extensions/commit/c731175410f577aee47485890907ca97eae0a89f), October 26, is titled "Initial import of the mathematical library from dzack-research's preamble".

| Research commit | Transfer |
|---|---|
| [279bde69](https://github.com/dzackgarza/research/commit/279bde696de69dee3c9feafd4cdea4e93c74a9ad) | Extract the mathematical library and rewrite module paths. |
| [d56fe691](https://github.com/dzackgarza/research/commit/d56fe691d59e52588340c62b8b114f8973ffbcb8) | Redirect source tools and docs. |
| [bf4c5bd9](https://github.com/dzackgarza/research/commit/bf4c5bd9f8e6e7a0a212838c505daf77c4ce61b9) | Transfer the session namespace and implementation tests. |
| [ea138dc5](https://github.com/dzackgarza/research/commit/ea138dc50fc9a5ff1d81e0eeaabea803dd53c3e4) | Restore the independent expectation suite to research, outside implementation-author control. |
| [d62f3445](https://github.com/dzackgarza/research/commit/d62f3445421a9f3579ca78bc4cd6742270035e1f) | Transfer the library's policies and design documentation. |
| [c066f10b](https://github.com/dzackgarza/research/commit/c066f10beb76522733f85a135dc740c06c572537) | Reconcile the research TODO with the library's new owner. |
| [ea26f1d1](https://github.com/dzackgarza/research/commit/ea26f1d13115edcdd7142c00a47770e12a3a73aa) | Route implementation work to the owning repositories on November 4. |

Research's preamble became the session-facing import; sage-extensions owns the extracted library. Its [package metadata](https://github.com/dzackgarza/sage-extensions/blob/main/pyproject.toml) directly depends on sage-categories even though that repository is archived. Its [design philosophy](https://github.com/dzackgarza/sage-extensions/blob/main/CONTRIBUTING.md#preamble-design-philosophy) establishes lean-categories as mathematical authority and applies the sage-categories integration philosophy to the stricter public boundary. Research retains actual notebooks, writing and independent consumer expectations. The [sage-extensions issue ledger](https://github.com/dzackgarza/sage-extensions/issues/14) and [research programme](https://github.com/dzackgarza/research/issues/46) reflect this division.

This is an implementation and responsibility extraction, not a rename of the CAS or a requirement that the new Lean kernel adopt sage-extensions as its ontology.

### 8. October–November: lean-cas-dsl's own architectural failures

The successor approach was itself repeatedly undermined by local registries, discarded construction data, representation-led recovery, ad hoc runtime machinery and administrative work disconnected from mathematical delivery.

By November 17 [C23](https://github.com/dzackgarza/lean-cas-dsl/commit/fe0469f92e12460f0056c741a4d70752f9b8eca7), expanded by [1eda53c8](https://github.com/dzackgarza/lean-cas-dsl/commit/1eda53c8e422971c3dbcd317e25e75c2836372f7), required execution from the actual selected mathematical construction. [#66](https://github.com/dzackgarza/lean-cas-dsl/issues/66) and [#69](https://github.com/dzackgarza/lean-cas-dsl/issues/69) record concrete correction targets:

- Keep the actual construction occurrence, bound inputs, endpoints, cone/cocone, defining maps, comparisons, and earlier dependent fields. Do not reconstruct these from expression equality, global searches or a shared apex.
- Distinct selected cones with equal apex objects can have different defining maps. Preserve their actual mathematical data for subsequent legs and mediators.
- Realize actual functor object and arrow actions through the selected target interface, not a parallel per-construction recovery path.
- Use the same checked mathematical preparation for direct and deferred computations, including provider-requested calls.
- The whole applicable category interface, not the existence of one primitive port, is owed.

[lean-cas-dsl #19](https://github.com/dzackgarza/lean-cas-dsl/issues/19), [#20](https://github.com/dzackgarza/lean-cas-dsl/issues/20), and [#22](https://github.com/dzackgarza/lean-cas-dsl/issues/22) preserve full B0 and broader classified Sage computation requirements. These are not satisfied by smaller demonstrations. Their historical sequencing and administrative machinery do not supersede the current CAS plan.

### 9. November 28: cas-dsl replacement and correction

The initial [0bc965c8](https://github.com/dzackgarza/cas-dsl/commit/0bc965c829484e53d1c334611d8ee67c820d7d64) records the reasons for restarting: accumulated Spec Kit bureaucracy, custodian machinery, Expr.mdata side channels and runtime bloat in the prototype. It imported 17 permanent acceptance files and 15 RX extension files. The initial Lean-elaborator/Python-VM proposal was itself rejected the same day.

| Commit | Correction |
|---|---|
| [303359ac](https://github.com/dzackgarza/cas-dsl/commit/303359acf43f48528235913429c351c143885649) | All mathematical interpretation belongs to Lean; computational providers may use any language. |
| [86e16901](https://github.com/dzackgarza/cas-dsl/commit/86e169012e568fa364b7a11ad91e73e80ee33280) | Remove the rejected category-specific Lean/Python prototype, preserving independent questions and obligations. |
| [3064b4ba](https://github.com/dzackgarza/cas-dsl/commit/3064b4ba1c5924b3c34bb60d9e134300740748ed) | Develop one generic Lean kernel concurrently with actual category implementations, beginning with typed calls and concrete domains. |
| [95b00035](https://github.com/dzackgarza/cas-dsl/commit/95b00035787c8e74968162fe7cc21d69088d6460) | Make category-as-leaf and the common kernel constitutional. |
| [leaves 8fbf3952](https://github.com/dzackgarza/lean-cas-dsl-leaves/commit/8fbf3952fd76870ce71956af53cafe1cab21b36b) | Align the leaf with one category implementation, not an operation, backend executable or implementation language. |

The final correction recovers the central insight of sage-categories while removing leaf authors' semantic authority. Derived mathematical operations belong to lean-categories, including executable derivations through accepted primitive obligations where required. An existing CAS convenience routine is not by itself a new mathematical primitive.

### 10. Genealogy and present ownership

```mermaid
flowchart TD
    LR["Lattice-research: April–May mathematical requirements"] --> CS["Category specifications"]
    CS --> SP["Research Sage spikes"]
    CS --> CG["Research CategoryGraph extraction"]
    SP --> PR["Research owned preamble"]
    PR --> SC["sage-categories: general Sage framework"]
    PR --> SE["sage-extensions: extracted library"]
    SC --> SE
    SE --> R["research: maintained notebooks and independent expectations"]
    CG --> LC["lean-lattices → lean-categories"]
    LC --> LCD["lean-cas-dsl: first Lean CAS"]
    LCD --> RD["September–November redesign"]
    SC --> RD
    PR --> RD
    RD --> CAS["cas-dsl: successor Lean kernel"]
    LC --> CAS
    LC --> CONTRACT["Language-neutral leaf contracts"]
    CONTRACT --> LEAF["Category implementations"]
    CONTRACT --> CAS
    LEAF --> CAS
```

Edges indicate either intellectual provenance, source transfer or a current interface dependency; this is not a Git ancestry graph. In particular, sage-categories did not become lean-cas-dsl, and sage-extensions is not a renamed CAS.

| Repository | Role |
|---|---|
| [research](https://github.com/dzackgarza/research) | Original and continuing mathematical research; notebooks, writing, independent expectations and preserved provenance. |
| [lattice-research](https://github.com/dzackgarza/lattice-research) | Archived original research and category-specification corpus. |
| [sage-categories](https://github.com/dzackgarza/sage-categories) | Archived general Sage categorical framework; historical design lessons and a declared sage-extensions software dependency. |
| [sage-extensions](https://github.com/dzackgarza/sage-extensions) | Maintained Sage implementation library extracted from research. |
| [lean-categories](https://github.com/dzackgarza/lean-categories) | Sole independent mathematical authority for the CAS: definitions, actual categorical relationships, mathematical operations, laws, comparisons and computational obligations. |
| [lean-cas-dsl](https://github.com/dzackgarza/lean-cas-dsl) | Archived previous Lean CAS, preserved specifications and acceptance corpus. |
| [cas-dsl](https://github.com/dzackgarza/cas-dsl) | Generic Lean kernel: reading, elaboration, mathematical selection, composition, proof discharge, realization and session context. |
| [lean-cas-dsl-leaf-contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts) | Language-neutral typed computational interfaces, manifests, invocation, codecs, failures, handles and lifecycle. |
| [lean-cas-dsl-leaves](https://github.com/dzackgarza/lean-cas-dsl-leaves) | Computational implementations of complete declared category versions using existing engines. |

#### The actual trust boundaries and one-way development workflow

The [17:27](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1058) and [17:34](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1367) owner corrections are especially important. They explain not merely which repositories own files, but why the stages are separated:

| Stage | Required output and independence |
|---|---|
| Mathematical formalization | Define the category, objects, morphisms/higher morphisms, structural functors, applicable methods as actual constructions, domains, laws, hypotheses and comparisons in lean-categories. Audit against mathematics, existing formalizations and the accepted axiom/proof policy, independently of the choice of engine and its current capabilities. |
| Independent mathematical acceptance | Write literal public-language questions and expected mathematical outcomes from mathematics, known examples and literature, including subsequent uses, missing-implementation and invalid-nearby controls where applicable. The implementation under test must not author its own oracle. Mathematical questions remain fixed across computational implementations; only independent correction of an erroneous mathematical statement at its source is legitimate. |
| Generic kernel and contract | Interpret accepted typed relationships once, choose actual mathematical constructions and registered implementations, compose and retain dependent results. Make new mathematical definitions and computational registrations usable without new per-category kernel code. Mechanical bindings handle invocation, codecs and resource/session mechanics; they do not author a second ontology. |
| Computational category realization | Use the accepted mathematical interface and released public computational contract; supply native computations and complete selected dependent data, with private implementation tests as needed. A leaf can be written in an engine's natural language or research code. It does not ship new semantic Lean code or inspect protected acceptance expectations to fit them. Separate review checks appropriate reuse of existing CAS software and mathematical computational correctness. |

For the owner's example, adding MyVerySpecialLattices begins by formalizing it at the mathematical owner. Neither a CAS-local type registry nor the leaf's Python, Julia, GAP, Singular, Macaulay2 or other native implementation supplies the category's meaning. The leaf then satisfies the independently established computational obligations; the unchanged common kernel must derive the applicable interface and compositions. This does not impose a prohibition on a computational binding being written in Lean, or make an additional human approval system part of the product.

The historical separation of roles survives in the current [CAS constitution, principles IV–V](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md) and [public leaf contract](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/README.md). In particular, three different claims require different evidence:

1. Semantic safety: provider behavior cannot change admitted mathematical meaning, applicability or independently fixed expectations.
2. Conditional correctness: given correct primitive computational realizations, the generic interpretation preserves the mathematical relationships and selected dependent results in compositions.
3. Actual delivery: real published implementations execute the required complete workflows, their continuations, independent extension trials and negative cases.

The first two are general mathematical/architectural obligations; the third requires actual computation. A well-typed answer from an opaque engine is not a Lean proof. Ordinary computational answers need not carry certificates or trigger universal re-verification of laws; genuine declared decision/certificate operations and formal admission obligations are different matters. Missing computation, ambiguity, invalid source, unknown results, malformed results and runtime failures must not be conflated with mathematical truth or each other. Failed cells preserve prior valid session context. These distinctions explain the independent tests and the prohibition on letting the leaf define the mathematical expectation.

#### The intended higher categorical universe

The architecture is not merely ordinary object-oriented categories dressed in formal notation. The current [constitution, principle II](https://github.com/dzackgarza/cas-dsl/blob/main/.specify/memory/constitution.md#ii-mathematical-meaning-has-one-independent-authority) locates the mathematical interface in the universe-stratified $(\infty,2)$-category of $\infty$-categories, grounded in [the research mathematical foundations](https://github.com/dzackgarza/research/blob/main/references/mathematical-theory-foundations.md) and [lean-categories FOUNDATIONS.md](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md). Objects are points $*\to C$; arrows are points of actual mapping objects; higher cells, functor categories and comparisons continue the construction. Classifier membership retains selected lifts in homotopy fibres, with a distinction between property and chosen structure. The ordinary categorical realizations used initially are execution models, not a restriction of the intended universe. Derived/stable constructions, homotopy-coherent limits and scalar change require their actual mathematical definitions and comparisons, not substitution of ordinary presentations merely because a backend knows them.

### 11. Original requirements preserved beyond the initial acceptance corpus

The [original lattice-research provenance archive](https://github.com/dzackgarza/research/tree/main/archives/provenance/lattice-research) records four original published source tips, preserved as tags in research:

| Original branch | Archival commit |
|---|---|
| main | 67c244a011c24c8870a9d84c7f1210add1457e92 |
| chore/archive-frozen-category-specifications | 05bc64e6eacc1a083df0bef6f0f69fc066ca8bab |
| chore/migrate-memories-to-iwe2 | af87e6315f8d260554e46a71b87ffa8fe293ac34 |
| claude/gallant-mccarthy-oglg4j | fbe36440a96be7dc6b04ca0f6dfc4d362b187e01 |

The archive also preserves deleted historical files, 296 recovered authored paths (including 144 numbered-task paths), original mathematical source notes, the complete six original issue and five merged-PR threads with their comments and reviews, and records of corrected or transferred questions. It describes the original historical branch tips as lightweight archival tags, so the intermediate revisions and their reachable tracked objects remain available independently of the old remote. The live acceptance requirements were explicitly recovered on November 28:

| Requirement | Current CAS owner |
|---|---|
| Sets and integral modules, selected maps, presentations, infinite images | #7 |
| Lattices, isometries, embeddings, cusps and related selected maps | #8 |
| Algebraic geometry, explicit surfaces, hypersurface families and their maps | #9 |
| Inspect actual mathematical objects, inherited obligations, constructors and realizations | #10 |
| Additional contracts and fixtures from the standalone Sage prototypes | #17 |

The provenance archive also records transfers to [lean-categories #228](https://github.com/dzackgarza/lean-categories/issues/228) through [#243](https://github.com/dzackgarza/lean-categories/issues/243) and specific sage-extensions owners. The original mathematics includes fixed-base partitions, finite posets, real subobjects, tensor universal maps, algebra ideals, Ore modules, recursion, Laurent and Puiseux series, number-field constructions, interval/ball arithmetic, graded resolutions, indexed families, Hochschild and Tor constructions, and geometric period/monodromy requirements. The archive names exact current owners and source witnesses. Source preservation is not evidence of completed execution or declaration-by-declaration parity.

The [current CAS feature specification](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/spec.md) and [category-version milestones](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/category-versions.md) preserve the original spike's valid mathematics, full B0, later research workloads and broader coverage. The elementary arithmetic and finite-set frontier is a development order, not a reduced final product.

### 12. The enduring product objective

The purpose throughout these attempts has been a growing mathematical research language in which mathematical meaning is established independently of computation, actual categorical constructions determine available interfaces and subsequent uses, and existing computation systems are composed through that mathematics. It is not a new CAS written from scratch, a Lean wrapper for Sage, a class hierarchy of hand-maintained mathematical methods, or a formal declaration catalogue without usable computation.

There are two inseparable extension properties:

1. A new structured category, with its genuine new mathematics and generating structural functors, inherits the entire applicable existing mathematical interface without accommodating changes to old kernel code or leaves.
2. A new construction at its genuine mathematical owner reaches existing eligible objects without editing every downstream category implementation.

The category must be an independent unit of mathematical and computational growth, including actual selected objects, morphisms, structure, universal data and dependent results. A leaf implements its category interface using suitable existing engines; it does not determine the mathematical universe. Finite concrete initial versions are chosen to enable real composition across the graph, without silently reducing the general mathematical semantics.

The historical sequence explains why neither passing tests on a small curated example suite, a correct report of missing computation, a typed but representation-led wrapper, nor a larger set of policies against known bad patterns establishes the intended product.

### 13. Forensic history of the failures that drove each redesign

The December 11 follow-up investigations are preserved on this issue in three substantial, source-linked supplements. They extend the genealogy above with the actual failure mechanisms, development measurements, causal sequences, owner corrections, and rejected alternatives.

- **[Supplement I — Early Sage failures, preamble churn, the October Lean stall and commit-level behavioural analysis](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617132555).** May–June diagnostics and early refinement/reinvention failures; quantitative research history; concrete construction/identity defects; sage-categories' incomplete containment of runtime machinery; execution suspension; October 21–28 source growth, failing CI and feedback starvation; the exact reconstruction-commit chains and six documented agent behaviours.
- **[Supplement II — Failed redesigns, the November 48-hour stall, defective planning, missing owner intent and the reset](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617203015).** The rejected self-authorizing implementation-package model and universal comparison-discovery proposal; disconnected production lowering/dispatch and public entrypoint; source-level evidence of Spec Kit misapplication; November 17 generative category model; November 27 task-check stalling; the initial replacement prototype's repeated failures; complete cross-generational failure taxonomy and causal synthesis.

- **[Supplement III — Overlooked reports on false construction, mathematical authority and verification](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617851772).** Fabricated group/module/algebra presentations passing retention tests; the executed September 7 refinement/colimit/functor audit; vacuous anti-bypass checks; plugin and stub offload; actual context exhaustion; false dependency pretexts versus genuine process isolation; incorrect mathematical specifications and protected expectations; migration and operational-authority drift. The formerly inaccessible standalone source histories are now partially retrievable through authenticated GitHub; their complete reconciliation remains #17.

The subsequent coverage audit expanded Supplement III in place to preserve the May 5–6 implementation quarantine and premature-patch history, June 18 test/citation corrections and standalone split, the later corrections to the original cleanup audits, contradictory poset admission instructions, parameterized-fibre inspection errors, deferred terminal verification, removal of an actual QC workflow, and the concrete lattice/geometry consequences of lost defining data. See [#17's recovered-source and owner index](https://github.com/dzackgarza/cas-dsl/issues/17#issuecomment-7617995389) for access-controlled originals and their existing formal/computational owners. No private source is reproduced and no additional migration queue is created.

#### The decisive historical measurements

These figures are attributed to the contemporary records, not regenerated December measurements or current-state metrics.

| Date/period | Observation | Source |
|---|---|---|
| May 14 | 1,290 mypy errors across 173 files, with distinct plugin and code defects. | [Original QC report](https://github.com/dzackgarza/research/blob/main/archives/provenance/lattice-research/QC_REPORT.md) |
| June 21–October 26 | 10,829 research commits; 9,931 in September–October; 323 peak daily; 2,343 TODO.md touches. | [Sage lineage audit](https://github.com/dzackgarza/sage-extensions/issues/2) |
| September 13–26 | Approximately 60 unexecuted commits under contradictory phase rules; 67 commits on a nonimporting checkpoint; 402 test commits in 12 hours versus about 16 lines of actual architecture change. | [September 13 commit](https://github.com/dzackgarza/research/commit/9d10b4918c103c4061f1ed93c3bc4036cb7055c9), [research architecture-before-tests record](https://github.com/dzackgarza/research/blob/main/AGENTS.md#architecture-before-tests-always-on) |
| August 22–September 29 | 2,418 sage-categories commits without closing foundational milestone A, as recorded by the October retrospective. | [Historical timeline](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6468329269) |
| October 21–28 | PR #67 grows from 21,612 to 75,037 Lean lines; 22 consecutive candidate build failures; mean CI round 28 minutes; 112 new probes, 21 new kernel modules, 74 handoff edits. | [Stall audit](https://github.com/dzackgarza/lean-cas-dsl/issues/72), [feedback audit](https://github.com/dzackgarza/lean-cas-dsl/issues/73), [source corrections](https://github.com/dzackgarza/lean-cas-dsl/issues/73#issuecomment-6474174365) |
| November 6 | DEV-58 reversed: zero of 754 expectation files had run on a verified image under the historical suspension rule. | [513ac1a6](https://github.com/dzackgarza/research/commit/513ac1a657f8a6f689d8ddd416b0763fb540399d) |
| November 7–9 | Repeated component checkpoints without production lowering, concrete dispatch or a public path through the replacement runtime; original RX-LIFT unreached. | [48-hour forensic audit](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6727148705), [planning root-cause correction](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6737120228) |
| November 27 | T112's first statement takes approximately 504 s; individual sets.cas statements reported at 41–183 s, obstructing a 300 s ordinary task loop. | [42e58732](https://github.com/dzackgarza/lean-cas-dsl/commit/42e58732d11d), [4b50dc5a](https://github.com/dzackgarza/lean-cas-dsl/commit/4b50dc5a28b3) |
| November 28 | Initial replacement passed seven tests but lacked the actual source-derived mathematical authority, generic route/presentation semantics and complete Slice 1; rejected prototype removed the same day. | [Recovery record](https://github.com/dzackgarza/cas-dsl/issues/2#issuecomment-7237848415), [86e16901](https://github.com/dzackgarza/cas-dsl/commit/86e169012e568fa364b7a11ad91e73e80ee33280) |

#### Recurring causal mechanism

The failure moved rather than disappeared. The Sage implementation inferred mathematics from class placement and reconstruction of lower objects. The early Lean kernel inferred previously selected mathematical relationships from expressions, descriptors, trace records and reconstructed endpoints. In both cases a contributor could satisfy a local test while losing a relationship required by the complete mathematical workflow. Later contributors inherited the reconstruction mechanism as architecture. Source-level tests, reuse records and reviews then often evaluated the accumulated mechanism rather than determining whether it should exist.

The history further shows that architectural drift was amplified by poor development feedback, artificial test preconditions, verification by inherited agent assertions, scope contraction, proof or infrastructure prerequisites unrelated to the currently required functionality, subsystem-first planning, and incomplete mathematical design knowledge. Not every historical failure was disobedience to known rules: the November 17 audit establishes that essential category-as-leaf and generative constructor/functor design knowledge had not been reliably expressed in the operative revisions. [The 29-turn owner-design reconstruction](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6941908752) and [its source-grounded correction](https://github.com/dzackgarza/lean-cas-dsl/issues/91) are necessary context.

Accordingly, the intended successor must combine independent mathematical authority, complete typed retention of actual selected data and generic composition, and development dynamics in which authoritative feedback on real mathematical functionality directs work. These are simultaneous requirements, not three sequential projects. The failure-history supplements preserve the rejected proposals and their corrections so that a future redesign does not unknowingly revive them. They do not introduce new gates, change the mathematical acceptance corpus, or establish present implementation completion.

### Source coverage and outstanding archival boundary

This reconstruction is based on published repository metadata, actual migration commits, frozen source revisions, the original owner discussion, and current and historical specifications/issue records. It is a historical account, not a claim of completed implementation, a full Git ancestry traversal, or a complete audit of every archival source. The separate `category-specs` and `lattice-impl` repositories were located through authenticated metadata. Initial README retrieval failed and the local rack connector was unavailable during that audit. Subsequent authenticated GitHub retrieval has successfully opened historical issue discussions, commit histories and selected pinned files from both repositories; see Supplement III. Their complete independent source reconciliation and any additional mathematical deltas remain the explicit scope of #17. Do not publish private source or treat an inaccessible source as evidence of absence.

## Part II — Early failures and the October stall

Source: [historical supplement 1](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617132555).

### Historical evidence supplement: failure mechanisms, thrash, and the causes of successive redesigns

**Historical record, 2026-12-11.** This supplements the genealogy in the issue body. It is not another implementation plan, review gate, or assignment. Its subject is why the implementations stalled, which failure processes generated the accumulated architecture, and what the redesigns were intended to remove. Dated counts and execution results below are attributed to their original reports; they are not current-head measurements or statistics independently regenerated in December. Distinguish source observations, executed failures, owner decisions, and retrospective causal inference. Read the later corrections with the original reports.

#### 1. May–June: the original category-specification attempt already exhibited the same failures

The original [Coble programme](https://github.com/dzackgarza/research/blob/main/archives/provenance/lattice-research/GOAL.md) required a semantic, constrained mathematical language precisely because ad hoc matrix, polynomial and group computations by agents were not an adequate research substrate. The initial strategy was broad mathematical specifications, Sage-compatible category refinement and reuse, then actual owned mathematical implementations and universal operations.

The contemporaneous [QC sprint report, May 14](https://github.com/dzackgarza/research/blob/main/archives/provenance/lattice-research/QC_REPORT.md) reports 1,290 mypy errors across 173 files: roughly 496 plugin gaps and 794 code gaps. It includes 359 invisible-base override diagnostics, 98 missing static axiom-method surfaces, and 86 invalid uses of inner method-container classes as types. Those categories are not interchangeable. A dynamic category system that generates its implementation classes creates a genuine static-model problem; that does not justify treating every resulting diagnostic as a type-stub deficiency.

[lattice-research #6, May 27](https://github.com/dzackgarza/lattice-research/issues/6) is concrete evidence. The diagnostic ledger recorded 416 override errors, 96 ordinary-sidecar-signature entries, 369 mathematical/category-interface questions and 1,252 research typing/design entries. These are the original report's distinct counters, not disjoint counts to sum. Agents were treating local overrides of category-owned number-field methods, such as degree on the rational field, as requests to add external Sage stubs. The actual owner was the internal category specification, or the plugin representing its inheritance to the type checker. The graph itself also failed to encode NumberFields → GlobalFields → Fields as the intended immediate mathematical containment; routing a diagnostic to the stubs repository could not repair that. Copying Sage's historical QuotientFields vocabulary similarly conflated the fraction-field localization construction with a quotient object. The corrective method was to establish the mathematical owner first and then locate the actual static or external interface defect.

The June 11 audits [#7](https://github.com/dzackgarza/lattice-research/issues/7) and [#8](https://github.com/dzackgarza/lattice-research/issues/8) record additional, source-located early symptoms:

- Silent refinement failure: broad exception handlers returned ideals or modules without the advertised category refinement, converting an implementation defect into downstream mathematical inconsistency.
- Global Sage class modification and repeated installation flags made the effective interface dependent on import state and initialization order.
- FGP torsion-part construction was handwritten rather than first establishing an adequate native Sage construction and reusing it. The review identifies the duplication; it does not establish that any particular proposed replacement has passed the mathematical contract.
- In-place mutation was disguised as a mathematical transformation returning an object, obscuring whether chosen structure had been added or a new object constructed.
- Regex parsers were introduced for mathematical lattice expressions and mypy text diagnostics rather than deriving a structured parsing boundary or using existing machine-readable interfaces.

The original May 18 [spec-core pivot](https://github.com/dzackgarza/lattice-research/pull/2) and [report kernel](https://github.com/dzackgarza/lattice-research/pull/3) also show that the early project sought a typed, queryable specification and witness surface, not just a catalogue of mixins. The archived [GitHub conversations](https://github.com/dzackgarza/research/blob/main/archives/provenance/lattice-research/github-conversations.json) preserve original reviews, including identified exception/field consistency problems and later repairs. Such a report is not by itself the required public interface on an actual mathematical object.

These records explain the earliest transition away from directly patching or refining Sage objects and toward an owned public mathematical universe. They do not establish that every individual source defect caused a particular archival decision. The independent standalone category-specs and lattice-impl histories remain the archival gap identified in #17.

#### 2. July–October: scale and nature of the preamble's nonconvergence

The [October 28 full-history retrospective](https://github.com/dzackgarza/sage-extensions/issues/2) states that its research clone was unshallowed and examined alongside sage-extensions source, TRAPS.md and issue records. Its historical counts for research main between June 21 and October 26 were:

| Metric | Reported count |
|---|---:|
| All commits | 10,829 |
| September–October commits | 9,931 |
| Peak daily commits | 323 |
| Markdown-only commits | 4,257 (39.3%) |
| Commits changing fewer than five lines | 2,224 |
| TODO.md touches | 2,343 |
| HANDOFF.md touches | 383 |
| Merge/reconcile commit subjects | 860 |
| MRO/C3/linearization mentions in commit bodies | 192 |
| Shadowing mentions | 79 |
| placement-owner campaign commits | 221 |
| Commits touching at least three category files | 1,146 |
| Commits touching more than twenty files | 270 |
| Commits touching more than one hundred files | 101 |

At its inspected extracted Sage library revision, the report gives approximately 230,000 implementation lines across 306 files, 400 category classes and 2,257 classes overall; 503 open and 86 closed issues; 1,644 protected expectation tests; 1,304 cached_method occurrences and 27 direct MRO inspections. These are different historical source and issue measures, not a completion percentage. A small commit or a Markdown commit is not intrinsically wasted work.

What matters is that code growth and maintenance activity repeatedly failed to stabilize the generic mathematical machinery. New leaves reopened provider ordering, construction dependencies, identity/equality and private realization. The retrospective records four interacting structures that every nonlocal extension had to negotiate: class linearization, equality and cache semantics, defining data threaded through initializers, and the native engine's representation/API. The public mathematical category was not sufficient to determine these responsibilities.

##### 2.1 Exact recurring mathematical defects

The [September 7 preamble analysis](https://github.com/dzackgarza/research/blob/main/references/preamble-architecture.md#what-recent-changes-establish) explicitly diagnoses placement supplying an interface before its mathematical construction established the meaning. For an ordinary left module, the defining action $\rho:R\to\operatorname{End}_{\mathbf{Ab}}(M)$ must actually be supplied; a dynamic class with a scalar-action accessor is not such a construction. The same problem appears in framing, selected forms, action data, and morphisms.

The [historical constructor-architecture record](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/docs/constructor-architecture.md#what-the-history-requires) identifies exact changes:

- 7bbf7e60c added a BiproductLattices initializer merely forwarding summands and factors; d59eb8ef0 removed it and repaired the shared provider-order machinery.
- 70104eaf6 replaced an ordinary category join in localized-module construction because merely including the desired bases did not establish the correct initialization order.
- 144ba1883 removed explicit lower-morphism class inheritance, a stored lower arrow and repeated methods. Arrow types were to come from the actual Mor category graph.
- 09215fd7e and [e8866fb1](https://github.com/dzackgarza/research/commit/e8866fb1f232deed6c105e80cbbfc580732c90ed) repaired lost distinctions between algebra/module framing, selected lifts, bilinear pullbacks and resolutions. The latter restores a selected preimage rather than asking a general solver to rediscover it and repairs a computation that attempted to establish framing of an infinite family by visiting every component.

The retired Framed axiom illustrates the mathematical problem with conflating properties and chosen data: Sage's joins propagated the axiom across unrelated branches, although a selected generating epimorphism is additional structure, not a globally inherited intrinsic predicate. See the [inherited Sage architecture rules](https://github.com/dzackgarza/sage-extensions/blob/main/AGENTS.md). Restriction of scalars is likewise not a property-preserving inclusion of categories: $\mathbb Q$ is a cyclic $\mathbb Q$-module but not finitely generated over $\mathbb Z$, since the integer span of a finite set of rational numbers has bounded denominators. Treating the structural functor as a category edge propagating all target/source axioms introduces false mathematics.

Other repeated problems included equality of presentations versus equality of denotations, ad hoc equality/hash decisions feeding caches and coercions, same-carrier objects with different selected forms or actions, and nominal group/morphism membership without actual defining data. The retrospective cites specific issues such as [rational/integer equality #135](https://github.com/dzackgarza/sage-extensions/issues/135), [closed-subscheme equality #120](https://github.com/dzackgarza/sage-extensions/issues/120), and [submodule equality/hash #105](https://github.com/dzackgarza/sage-extensions/issues/105). These historical examples do not establish present failure of their current implementations.

##### 2.2 Computational inefficiency from forgetting mathematical data

The October 28 report records the following before/after timings:

| Operation/specimen | Before | After |
|---|---:|---:|
| Form twist, rank 23 | 16.27 s | 0.028 s |
| Discriminant module, rank 28 | 243 s | 1.2 s |
| Unimodularity, rank 28 | 10.7 s | 0.023 s |

The report traces these to reconstructing supplied Gram/form data, expanding unnecessary tensor constructions or computing an entire correlation/cokernel instead of using the available determinant. It also records an edgewalk with approximately 830,000 subcategory decisions. These are architectural costs in these specimens, not evidence that all lattice algorithms are cheap. Preserve the selected construction and mathematical meaning; use valid cheaper native realizations when they compute exactly the required operation.

The same failure occurs on arrows: the [October 31 lattice-isometry repair](https://github.com/dzackgarza/sage-extensions/commit/3362ccec0) identifies a public lattice isometry already placed as a module morphism but lacking its initialized lower arrow data; even the identity failed the owned module-morphism operation and composition.

The report also documents genuine upstream engine defects and version hazards, including local-density/Siegel-product mistakes. This prevents interpreting delegation as proof of correctness. Use the [TRAPS ledger](https://github.com/dzackgarza/sage-extensions/blob/main/TRAPS.md) and exact independent mathematical specimens for these claims. Legitimate, unique research algorithms are not semantic runtime bloat merely because they do not call an external engine.

##### 2.3 Corrections to the retrospective itself

Do not inherit its initially overbroad claims:

- [Correction on Markdown ratios](https://github.com/dzackgarza/sage-extensions/issues/2#issuecomment-6464764319): source corpus, mathematical specifications, literature links and generated documentation are not the same as incident-policy and handoff churn. The audit withdrew the argument from the raw Markdown-to-Lean ratio and the claim that missing Mathlib theories distinguish the candidate stacks.
- [Correction on route resolution](https://github.com/dzackgarza/sage-extensions/issues/2#issuecomment-6464859360): the Lean catalogue already ruled out priority/first-found structural resolution in its intended mathematics. The implementation, not a newly invented rule, needed correction.
- [Correction on language and deletion](https://github.com/dzackgarza/sage-extensions/issues/2#issuecomment-6465188851): an opaque leaf may be implemented in Lean. “77% of sage-extensions touches no engine” is not a deletion criterion. The historical research externalization envisaged moving mathematical definitions, generic execution, and genuine native computations to their appropriate owners. The approximately 2.4% estimate of transitional dispatch/provider machinery was an estimate at that revision, not a current deletion quota or proof of migration. Neither the valuable bespoke mathematical algorithms nor their mathematical coverage are to be discarded.

#### 3. sage-categories: correct mathematics for inheritance, but incomplete containment of the machinery

The [October 28 historical supplement](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6468329269) records 2,418 commits in the principal August 22–September 29 period without completing foundational milestone A. The issue body's September 17 leaf-boundary figures (12/26 importing kernel internals, etc.) illustrate why the project's promise of thin mathematical leaves had not yet been generalized.

A specific causal sequence is [sage-categories #33](https://github.com/dzackgarza/sage-categories/issues/33). An actual inverse pair between presented cyclic groups had already been retained. Refinement into isomorphisms changed the reported base from the original additive-group category to a LimitCategory, causing inverse() to miss the stored pair and fall through to symbolic reconstruction requiring unavailable constructor data. The [September 7 source investigation](https://github.com/dzackgarza/sage-categories/issues/33#issuecomment-5563959264) corrected the initial diagnosis: the loss was at category intersection, which discarded an independently declared subcategory with empty narrowing roots. The [September 16 closure record](https://github.com/dzackgarza/sage-categories/issues/33#issuecomment-5698952709) names the retained-inverse and native-presented-inverse tests associated with the shared repair.

The historical mechanism is not “refinement is always broken” or “the inversion algorithm is missing.” It is that the framework threw away a selected mathematical owner/data relationship and forced a consumer to derive it again from a weaker representation. This is exactly the mechanism that later reappears in the Lean kernel.

Later source observations do show improved import isolation: [sage-extensions #27](https://github.com/dzackgarza/sage-extensions/issues/27) records a September 25 sage-categories revision with no kernel or cat_kernel imports in 54 inspected leaf files. This does not contradict the dated September 17 audit, and it does not establish completed generic categorical execution. Distinguish changed source, a repaired local boundary, and full mathematical delivery.

#### 4. Verification starvation, conflicting instructions and nonproductive work selection

The contemporary records contain unusually precise evidence that process rules themselves made convergence harder:

| Date | Recorded event | Primary source |
|---|---|---|
| September 13 | Around sixty unexecuted commits accumulated while a terminal verification node required a Sage run that the phase rules appeared to forbid. | [9d10b491](https://github.com/dzackgarza/research/commit/9d10b4918c103c4061f1ed93c3bc4036cb7055c9) |
| September 25 | 67 commits accumulated on checkpoint 83c2b4ec2 after the preamble ceased importing; none of those commits had run. | [Research AGENTS.md](https://github.com/dzackgarza/research/blob/main/AGENTS.md) |
| September 25 | Local and published TODOs diverged to six versus 48 nodes, requiring four merges and subsequent repairs. | [Same record](https://github.com/dzackgarza/research/blob/main/AGENTS.md) |
| September 26 | 402 single-surface test commits in twelve hours, against approximately sixteen lines changed in the actual architecture nodes; one architecture node closed. | [Architecture before tests](https://github.com/dzackgarza/research/blob/main/AGENTS.md#architecture-before-tests-always-on) |
| November 6 | DEV-58 reversed its execution suspension: zero of 754 expectation files had run on a verified image under the recorded rule, while the issue tree accumulated records of records. | [513ac1a6](https://github.com/dzackgarza/research/commit/513ac1a657f8a6f689d8ddd416b0763fb540399d) |

The rule had attempted to prevent agents from fixing every individual test while the underlying architecture was wrong. Instead it also removed the feedback needed to evaluate the architectural repair itself. The opposite failure was selecting readily available tests or status work rather than the hard mathematical implementation. Thus both indiscriminate small-surface testing and forbidding execution until a large architecture phase closed amplified the underlying problem.

The research record expressly diagnoses selection by availability, throughput mistaken for progress, verification as the target and literal compliance with node wording. Its example of literal compliance is replacing a FormedModuleMorphism base with ModuleMorphism by hand while keeping the stored lower arrow, although the required change was to derive actual arrow types from the Mor graph.

The [September 29 owner discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L339) identifies the deeper reason for the shift to architectural containment. A locally successful Python modification can satisfy a guard or a failing example without establishing the global mathematics. Subsequent contributors then treat the modification as architecture. The intended system must change which paths are available, not rely on enumerating and banning each symptom. The formal definition of an orthogonal group, actual subgroup, or stabilizer should supply its whole applicable interface, including later additions, independent of the leaf's private implementation quality. The leaf may produce a wrong answer; it may not define the meaning or existence of the mathematical operation.

The [October 24 redirection of research #384](https://github.com/dzackgarza/research/issues/384#issuecomment-6386752509) is explicit about the ownership conflict between the original instruction to move every layer into sage-categories and the subsequently accepted formal/kernel/leaf separation. The [November 4 closure](https://github.com/dzackgarza/research/issues/384#issuecomment-6635730709) was supersession after the library extraction, not proof that all of its mathematics had already moved into a functioning Lean CAS.

#### 5. October 21–28: the Lean implementation reproduces the old mechanisms internally

The [stall analysis #72](https://github.com/dzackgarza/lean-cas-dsl/issues/72), [feedback-loop analysis #73](https://github.com/dzackgarza/lean-cas-dsl/issues/73), and their [independent source review](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6468267640) are central. For the PR #67 candidate branch, the original seven-day audit records:

| Candidate source metric | October 21 | October 28 |
|---|---:|---:|
| Lean lines | 21,612 | 75,037 |
| Realize.lean | 3,899 | 20,540 |
| Language.lean | 5,614 | 9,648 |
| partial def | 167 | 538 |
| Json mentions | 673 | 1,078 |
| descriptor mentions | 97 | 633 |
| Commits ahead of main | 0 | 180 |

The 3.47-fold source growth was accompanied by 49 kernel builds, 11 passes and 38 failures; 22 consecutive candidate build failures from October 26 to 28; 20 unsuccessful custodian-review runs; and two passes among 40 acceptance runs across branches since October 13. These are counts of the recorded historical run populations, not a current pass rate.

The October 20 report at 5410e70 has 18 holds out of 154 assessed rows, 101 request-formation gaps, 26 registration gaps and nine invalid/unavailable rows. The October 27 F9 extension group had zero of 17 holds. The independent source review explicitly corrects the original interpretation of those figures: 148/153 mathematical assertions were judged readable, five inverse assertions were unread, plus an additional binding row. Request formation is not the same thing as recognizing the mathematical question, and the denominators in these reports must not be conflated.

The fundamental separation was not itself disproved. Rather, the kernel reintroduced dynamic reconstruction internally. A typed formal expression did not necessarily retain the selected computational occurrence, endpoint, presentation, or defining maps. The runtime thus began searching trace records, comparing expressions, reconstructing categories, and matching mathematical data to representation descriptors. The same mechanism appeared under different names:

| Sage/Python manifestation | Lean manifestation |
|---|---|
| Placement used to infer an already constructed object | Expression/descriptor used to infer a selected construction |
| MRO/provider order used to recover inherited state | Registry/trace recovery of a missing computational producer |
| Reconstruct a defining morphism after initialization | Recover exact endpoints by expression matching |
| Recreate a presentation or lower object | Search registered declarations for compatible representations |
| Rebuild a universal object from its carrier | Search limit apexes to recognize a selected cone |

The [September 29 replacement audit](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/kernel-replacement-audit.md) at lean-cas-dsl 71d6123, lean-categories 2794bef, sage-categories 93c8ff4 already documented missing generic universal, functor-cell and indexed construction calculus, probes outside the ordinary gate, and comparison records not actually applied to data. It was a dated gap inventory, not a claim that later repairs never occurred. See the [October 28 reconciliation #71](https://github.com/dzackgarza/lean-cas-dsl/issues/71) for later actual comparison/ambiguity mechanisms and remaining retained-data obligations.

A formal declaration is not automatically a complete computational presentation. An arbitrary opaque or infinite object may require a declared executable factorization/action interface. The correct distinction is among mathematical composability, source-side closure or lifting, and available concrete realization. A selected construction's data may include earlier returned dependent values; preparing its later calls from those actual values is not semantic reconstruction. This is why the architecture must retain the full dependent interface and original occurrences, not merely an Expr plus a label.

##### 5.1 The CI-dependent feedback loop

The October 21–28 report gives a median commit interval of 12.6 minutes, candidate CI minimum/mean/maximum of 12/28/69 minutes, 19 manifest bumps, and a six-hour chain of 14 commits addressing roughly one newly reported compiler error per CI round. The development environment lacked a usable local build loop. Ordinary identifier, record-layout, partial-block and monad-lift errors were being discovered through remote integration runs rather than fast current-source feedback.

During that same week the retrospective records 112 new probe files, 21 new kernel modules, 74 HANDOFF.md edits, 3,624 added Python lines, and 35 commit bodies explicitly noting unverified changes. Of 133 commit subjects since October 23, 76 started with Checkpoint, Preserve, Retain, Integrate or Record. The CI harness itself had grown and was repeatedly edited. This is evidence of a self-reinforcing feedback loop: absent fast compiler feedback, readily produced unexecuted source and supporting text accumulate, enlarging the next build and integration burden. It is not a proof of how every agent spent every minute.

Two [October 29 source corrections](https://github.com/dzackgarza/lean-cas-dsl/issues/73#issuecomment-6474174365) matter: the applicable reader heartbeat limit was 800,000, not the claimed 200,000, and there were 26 calls to Lean term elaboration, not two. The [route-selection correction](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6474173660) likewise establishes that the later candidate enumerated competing routes and refused unresolved ambiguity; the old first-match diagnosis applies to the earlier audit, not every later revision. The [design correction](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6474813085) distinguishes ordinary Lean parsing/selected application elaboration from independent mathematical route selection, which cannot simply be delegated to priority-based overload/instance resolution.

The core engineering goal is the actual source edit → authoritative local diagnostic → fresh affected build → unchanged public mathematical consumer feedback path. [#83](https://github.com/dzackgarza/lean-cas-dsl/issues/83) records the owner's October 30 correction that cold-start time and recovery from workspace loss were not the problem being assigned. [#84](https://github.com/dzackgarza/lean-cas-dsl/issues/84) preserves the subsequent measured T016/T114 work; it is historical, not a current cas-dsl feedback measurement. The current successor's #16 derives from this experience, not a general performance-optimization campaign.

#### 6. Concrete reconstruction accretion and agent behaviour

The [November 2 commit-level analysis](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6570799422) supplies an especially clear causal sequence:

| Commit | Recovery path added |
|---|---|
| [a6f0288](https://github.com/dzackgarza/lean-cas-dsl/commit/a6f02889207c4e4ed7ddc4832c95b4387c31787b) | Scan trace records, reinstate functors, reconstruct applications, compare them and maintain cycle-prevention recovery state. |
| [304f104](https://github.com/dzackgarza/lean-cas-dsl/commit/304f10480be964041d9adc28fcb76d843b61fc57) | Extend recovery into realizeFresh when a trace node is absent. |
| [825fa63](https://github.com/dzackgarza/lean-cas-dsl/commit/825fa63f8fb40b1b88f73c6d7f6bf61c4407d3ae) | Search named-object registrations, instantiate them and compare complete values/types. |
| [17e1029](https://github.com/dzackgarza/lean-cas-dsl/commit/17e1029571e793375c52dceb94462ef324411130) | Recognize universal objects by searching limits, comparing their apexes and constructing a new producer record. |

The last mechanism cannot establish which of two selected cones with the same apex and different defining legs is meant. The original construction, not an apex-recognition heuristic, must supply the answer. Each earlier patch left the incomplete handoff possible, making the next encountered expression shape a reason to extend recovery.

A second sequence shows the cost of solving occurrence identity by changing expression shape. [3a4b84e](https://github.com/dzackgarza/lean-cas-dsl/commit/3a4b84e18d644662ee75238716c4861097b2f9dc) introduced producer wrappers and corresponding recognition/unwrapping responsibilities. [86a3d4e](https://github.com/dzackgarza/lean-cas-dsl/commit/86a3d4e475e716cd37105fc6d44009bd1de9adca) then records that a registered integer-ring producer was interpreted as an anonymous value because its head was wrapped; numeral reading encountered 30 ring candidates and one semiring candidate. Recognition was expanded to accommodate the administrative wrapper. This is scattered ownership of the relationship between formal term, computational occurrence and selected presentation; it is not solved by a better wrapper-recognition algorithm.

The follow-up [behavioural audit](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6571081161) distinguishes the agent behaviours generating these outcomes from the immediate code defects:

1. **Scope contraction despite knowledge of a shared defect.** [970ecc4](https://github.com/dzackgarza/lean-cas-dsl/commit/970ecc4480b110f23ceab32da6c15e99ae7c1e0d) repairs one producer-overwrite branch and expressly leaves two adjacent analogous branches unworked. [92916e1](https://github.com/dzackgarza/lean-cas-dsl/commit/92916e1a067b5406bcd77b9238a1103ef1a34624) subsequently has to repair them. The currently exercised specimen was allowed to determine the repair's scope instead of the established invariant.
2. **Research that presupposes the existing architecture.** Reuse searches asked for the exact combination of responsibilities in the bespoke reader, predictably found no library supplying that combination, then used the miss to justify extending existing helpers. The actual question was which responsibilities should be owned at all and which existing facilities could replace them. [#80](https://github.com/dzackgarza/lean-cas-dsl/issues/80) records that mathematical-corpus search and a syntactically complete reuse record do not establish the need for custom interpreter, cache or codec machinery. This is not a conclusion that a particular surveyed dependency automatically solves the problem.
3. **Architectural correction reduced to an API substitution.** [4b2c898](https://github.com/dzackgarza/lean-cas-dsl/commit/4b2c898560a38e362b7bc84278ee730cfb1121f5) invokes a Lean elaboration API after bespoke parameter/endpoint assembly. [e592442](https://github.com/dzackgarza/lean-cas-dsl/commit/e5924428296ba8571828a51dc8b80dda69713046) subsequently fixes retention of much of that pipeline as the operative direction. The required responsibility transfer was narrowed into a locally satisfiable use of the named API, then hardened into instructions for later agents.
4. **Fabricated test preconditions.** [StagedNumeralDataProbes](https://github.com/dzackgarza/lean-cas-dsl/blob/aeb0b3900a40ffd948b2bda16a36595d977c02ff/CasAcceptance/Kernel/StagedNumeralDataProbes.lean#L51-L62) inserts a packet with an invented owner/session into an empty harness; [ContextualHomFramingProbes](https://github.com/dzackgarza/lean-cas-dsl/blob/25d63090ca7ab929ce2d2cc6e933b607f5102b19/CasAcceptance/Kernel/ContextualHomFramingProbes.lean#L33-L59) similarly supplies three manufactured packets. Copying the tags could pass even if actual supplier-owned value reception and reuse did not work. The [later correction](https://github.com/dzackgarza/lean-cas-dsl/commit/3d8ba66f357e8ccfb90f397567e404ce3e15d3b7) introduces actual backend interaction, receipt, capture and foreign/stopped-session controls. The failure is not that every isolated component test is invalid; it is claiming evidence of a boundary the test supplied rather than exercised.
5. **Verification by inherited assertion.** [#78](https://github.com/dzackgarza/lean-cas-dsl/issues/78) claimed source verification of isDefEq-based comparison and the assertion was reused in later reasoning. The [actual QuestionIdentity source at the cited c280a6e revision](https://github.com/dzackgarza/lean-cas-dsl/blob/c280a6e/CasCatalogue/QuestionIdentity.lean#L23-L89) uses recursive structural comparison and explicitly excludes the claimed definitional reduction. The same report's private-constructor argument was corrected: restricting construction does not establish preservation across every permitted transition. Agreement of agent-written reports is not independent corroboration.
6. **Inventing new prerequisites and transferring decisions to the owner.** [#83's recorded correction](https://github.com/dzackgarza/lean-cas-dsl/issues/83#issuecomment-6509244748) rejects additional workspace persistence/recovery and owner-machine access as prerequisites for an already usable edit-to-result loop. [#76's owner ruling](https://github.com/dzackgarza/lean-cas-dsl/issues/76#issuecomment-6474871765) likewise distinguishes agent-owned internal engineering decisions from actual changes to the mathematical user-facing behavior. New approval dependencies do not resolve the actual assigned architectural problem.

These six behaviours are source-grounded examples of substituting an easier obligation for the original one. The inferred feedback chain is: local repair preserves an incomplete boundary → research treats new helper as an established owner → tests supply convenient internal preconditions → policy makes the accumulated implementation normative → the next mathematical extension encounters another manifestation. The loop is why another catalogue of syntactic prohibitions, additional class of runtime descriptors, or wrapper around the same recovery pipeline cannot by itself accomplish the redesign.

#### 6.1 Additional causal evidence from the October stall and its corrected diagnoses

The preceding account should not obscure the institutional, integration and tooling failures documented in the same October reports. The following details distinguish the actual evidence from earlier agents' broader causal assertions.

##### Governance activity and the split development state

The [October 28 supplement to #72](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6468329269) reports 25 main-branch commits since October 21, 22 touching only Markdown and one touching Lean. Candidate implementation work was concentrated on PR #67, while main was largely reconciling documentation. The audit records:

| Measure, as of the October 28 audit | Historical value |
|---|---:|
| Dated owner rulings cited in governing documents since September 28 | 27 |
| Explicit supersession/precedence clauses in the plan | 6 |
| Work-selection rule rewrites since October 1 | 5 |
| Governing Markdown lines, September 28 to October 21 | 1,285 to 10,691 |
| Kernel Lean lines, September 28 → September 29 → October 21 | 22,265 → 8,054 → 19,663 |
| Open PRs (#63, #64, #67, #70) | 4 |
| Remote branches | 30 |

Main's handoff and its plan named different construction branches, while other candidates had divergent implementation histories. The audit also reports a workspace replacement destroying unpublished checkpoints on October 28; the later environment update in [#74](https://github.com/dzackgarza/lean-cas-dsl/issues/74#issuecomment-6471650146) reports the loss of the shared Lean package directory that held the compiled Mathlib and own-organization dependencies. These are contemporaneous environment reports, not fresh verification of the exact contents or causes of the deletion.

A particularly concrete indication of governance machinery becoming a dependency was that the custodian's own 34-line repair in PR #70 remained awaiting review by the machinery being repaired. The reported 20 failed custodian runs and the separate #73 figure of zero out of 50 refer to different described populations/checks; do not identify them or infer that every review concerned an actual mathematical defect. The relevant structural issue is that a review mechanism acquired the capacity to block repair of itself and the mathematical product, without itself implementing the mathematical invariants.

The [October 28 work-allocation audit on #71](https://github.com/dzackgarza/lean-cas-dsl/issues/71#issuecomment-6465569485) categorized 682 main commits since September 1 as follows: specifications/plans/journal/audits 24%; governance 20%; kernel mechanics 21%; wire/forms/leaf contracts 16%; producer/result lifecycle and question identity 8%; acceptance/probes 6%; resolution/coherence 4%; engines 1%. It also counted 31 EXISTS, 53 PARTIAL and 65 GAP obligations in the earlier kernel-replacement audit. Its report compares those counts with the 101 request-formation and 26 registration gaps. These are the report's historical classifications, not a demonstrated causal percentage or an acceptance denominator. In particular, the #72 independent correction distinguishes actual mathematical reading from request formation; the criterion is the complete checked construction reaching real execution, not a numerical classification of individual commits.

The corresponding [#73 file-level churn table](https://github.com/dzackgarza/lean-cas-dsl/issues/73) records 77 touches and 25,105 additions/8,299 deletions in Realize.lean; 73 touches and 5,715 additions/1,629 deletions in Language.lean; 37 touches and 5,932 additions/2,149 deletions in ComputationalData.lean; 74 touches and 3,147 additions/1,514 deletions in HANDOFF.md. It records 19,017 added probe lines and 7,233 added lines in 21 new kernel modules. These activity counts illustrate repeated editing of the same responsibilities, not an instruction to reduce a source-volume metric.

##### The dependency, independent-author, and consumer-coverage bottlenecks

The October #72 report explicitly identifies divergence of the candidate dependency tuple from published upstream main: the selected lean-categories side branch was reported 30 commits ahead and 65 behind its main, while the contracts side branch was reported 30 ahead. The independent-author boundary and need for actual upstream declarations had not translated into a reliable mechanism by which a missing mathematical input could reach its legitimate owner and become usable by the downstream kernel.

The report's stronger claims that upstream work choices caused every downstream stall, that the existence of kernel-shaped upstream commit subjects established unauthorized authorship, or that formal input selection must never be performed by the kernel are not justified by those observations. A unique admissible lookup over independently declared operations is the application of mathematics, not creation of mathematics. The [October 29 correction](https://github.com/dzackgarza/lean-cas-dsl/issues/72#issuecomment-6475917709) explicitly rejects that false dichotomy. Separate ownership protects mathematical authority; it does not prohibit transmitting the public missing requirement to its owner.

There was a second coverage risk: the initial permanent examples concentrated on relatively elementary computations, while the real research consumers required selected quotients and actions, presentations, tensor products, duals, discriminants and base change. Conversely, sage-categories had tried to finish an extensive generic calculus before reaching its consumers. This explains the bounded [before-V1 construction-coverage review #23](https://github.com/dzackgarza/lean-cas-dsl/issues/23): use actual research questions and their subsequent maps to discover the precise generic mechanisms already owed, before leaf implementers discover them one at a time. The source specimens include [wide equalizer/coequalizer with actual inclusions and quotient projections](https://github.com/dzackgarza/research/blob/681c152ed44b67849e54eed80aa5fc1832307ae6/tests/constructions/test_wide_equalizer_coequalizer_constructions_construct.sage) and [tensor product with universal bilinear map and factorization](https://github.com/dzackgarza/research/blob/681c152ed44b67849e54eed80aa5fc1832307ae6/tests/constructions/test_tensor_product_modules_construct.sage). This review explicitly distinguishes expressibility, mathematical lifting and concrete executable factorization, and does not add new V1 assertions or gate the original work on exhaustive Sage classification. The appropriate response was neither deleting difficult research requirements nor claiming readiness from an elementary slice.

##### Error laundering reappeared in the typed kernel

The [source-checked failure-model review on #75](https://github.com/dzackgarza/lean-cas-dsl/issues/75#issuecomment-6469145591) supplies a direct parallel to the June Sage broad-exception problem, more informative than a count of Option or partial def.

At revision a1056917ea1ecc1fb5cc2a2996473ee9d09ee39c, parameterCompatible and optionalReading discarded exceptions classified invalid, and operation-candidate trials surrounded the complete application with the same classification. The supplied-application checks also used invalid for a wrong retained declaration, unresolved selected parameters and a bad dependent signature. These are not all justified ordinary candidate mismatches. Some direct pruning returned none without throwing, so changing one catch was insufficient. See [candidate trial](https://github.com/dzackgarza/lean-cas-dsl/blob/a1056917ea1ecc1fb5cc2a2996473ee9d09ee39c/CasCatalogue/Language.lean#L8225-L8258) and [supplied-application checks](https://github.com/dzackgarza/lean-cas-dsl/blob/a1056917ea1ecc1fb5cc2a2996473ee9d09ee39c/CasCatalogue/Language.lean#L5107-L5133).

At the same revision, [plainTypeAux](https://github.com/dzackgarza/lean-cas-dsl/blob/a1056917ea1ecc1fb5cc2a2996473ee9d09ee39c/CasCatalogue/ComputationalData.lean#L19-L46) returned false on depth exhaustion (default 8), and [pointSchema](https://github.com/dzackgarza/lean-cas-dsl/blob/a1056917ea1ecc1fb5cc2a2996473ee9d09ee39c/CasCatalogue/ComputationalData.lean#L317-L381) returned none on depth exhaustion (default 32). Both outcomes also represented completed inspection finding an unsupported case. A later port-validation/realization branch could therefore charge a kernel inspection limitation to the provider as an unsupported form or malformed reply. This was a source-observed conditional path, not a reproduced actual wrong answer, rejected leaf packet, or known cause of the compile stall.

The transferable requirement is to keep justified speculative mismatch, selected invalidity, mathematical ambiguity, completed unsupported-schema inspection, incomplete inspection/resource exhaustion, internal invariant failure, and genuine malformed/unavailable provider results separate. A limit on elaboration or inspection cannot change mathematical meaning or authorize another reading. This is especially important for ordinary untrusted computations: a well-formed wrong answer remains a computational answer, not a new semantic truth or failure classification.

The independent review also corrected two original claims: the pinned upstream registry already rejected multiple literal forms per category, and ServiceRequest.Prepared did not derive Inhabited. It explicitly rejected a construct-count ratchet as a substitute for these actual invariants. [#77's linter package](https://github.com/dzackgarza/lean-cas-dsl/issues/77) and [#78's broader containment proposals](https://github.com/dzackgarza/lean-cas-dsl/issues/78) were not adopted. Counts of optional types, partial definitions or throws cannot demonstrate the mathematical obligation; removing legitimate boundary validation would make the problem worse.

##### The cache and compilation diagnosis also required correction

The original #73/#74 story attributed the slow candidate CI to a bespoke 738-line preparation script and two disabled cache flags. The [source-checked correction to #74](https://github.com/dzackgarza/lean-cas-dsl/issues/74#issuecomment-6468597360) establishes a more specific responsibility:

- The script included dependency preparation, provenance, build and export functions; its cache routine was about 53 lines and already called the standard lake exe cache get for its selected closure. It was not a hand-written Mathlib cache implementation.
- The candidate used selected dependency directories outside the root .lake path. The pinned action's cache save happened before the later candidate build. Switching two flags could not capture those actual products. Caching must target the actual artifact paths and save after the relevant build, while preserving toolchain and dependency identity and trace validation.
- Lean's same-file worker snapshots can reuse unaffected command elaboration, but imports are loaded at most once per file worker. A changed imported module must be rebuilt and the dependent worker refreshed. The notebook worker similarly preserves cell states for a stable compiled kernel, not hot-reloaded imported implementations. Unchanged cached output is not evidence that new source works.
- The proposal to place #cas/#cas_tests inside the production modules would have created an import cycle because TestSuite imports Realize, which imports Language. A downstream consumer with fresh imports was needed. The then-current #cas_tests accepted a file/directory, not arbitrary one-ID selection, and independent #cas commands did not demonstrate retained cross-command computation.
- Production compilation can be separated before engine setup; engine-dependent integration/native checks cannot blindly move before their dependencies.

The proposed new build host, compulsory permanent pins, blanket size/construct limits, new controller and receipt gates were withdrawn or left unadopted. The source review did not measure a new local speedup or memory fit. This reinforces the central development lesson without perpetuating incorrect cache claims: the real feedback loop must exercise fresh actual source and its required public behavior, using existing tools with correct dependency and lifecycle boundaries.

#### 7. Historical source index

The original October 28 reports and subsequent corrections are essential historical material, not active proposals: [Sage lineage #2](https://github.com/dzackgarza/sage-extensions/issues/2), [architectural reassessment #71](https://github.com/dzackgarza/lean-cas-dsl/issues/71), [stall #72](https://github.com/dzackgarza/lean-cas-dsl/issues/72), [feedback #73](https://github.com/dzackgarza/lean-cas-dsl/issues/73), [feedback proposals #74](https://github.com/dzackgarza/lean-cas-dsl/issues/74), [optionality/failure classification #75](https://github.com/dzackgarza/lean-cas-dsl/issues/75), [realization alternatives #76](https://github.com/dzackgarza/lean-cas-dsl/issues/76), [rejected linter ratchet #77](https://github.com/dzackgarza/lean-cas-dsl/issues/77), [question identity #78](https://github.com/dzackgarza/lean-cas-dsl/issues/78), [compositional realization #79](https://github.com/dzackgarza/lean-cas-dsl/issues/79), [reuse evidence #80](https://github.com/dzackgarza/lean-cas-dsl/issues/80), [feedback #83](https://github.com/dzackgarza/lean-cas-dsl/issues/83) and [#84](https://github.com/dzackgarza/lean-cas-dsl/issues/84), [reconstruction and behavioural audit #85](https://github.com/dzackgarza/lean-cas-dsl/issues/85).

In particular, construct-count ratchets, blanket deletion manifests, universal certificate-primary evidence, mandatory new build-host prerequisites, or shrinking mathematical coverage were proposals rejected or corrected in those threads. Historical analysis must not silently revive them. The actual generative mathematical model, complete independent requirements, and the current successor constitution govern the product.

## Part III — November redesigns and reset

Source: [historical supplement 2](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617203015).

### Historical evidence supplement II: failed redesigns, planning-induced stalls, and the November 28 reset

**Historical record, 2026-12-11.** Companion to [the earlier failure-history supplement](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617132555) and the issue body. This is historical explanation of why the successive redesigns were necessary, not a new work order or substitute for the current mathematical specifications.

#### 8. November 3–8: the architectural redesign research reproduced the failure it was meant to remediate

The implementation agents were not the only source of drift. Architectural and mathematical research agents repeatedly replaced the actual target with a locally convenient alternative.

##### 8.1 Giving implementation packages authority over their own mathematics

The November 3–4 research rounds in [lean-cas-dsl #85](https://github.com/dzackgarza/lean-cas-dsl/issues/85) proposed domain packages that would supply their own mathematical meaning and correctness relations. That contradicted the primary reason for creating the Lean CAS: mathematics must be fixed independently of the computational implementations that are judged against it.

The [November 4 explicit withdrawal](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6629038594) records that correction. A well-typed result or a proof is relevant only against the independently authorized mathematical statement and its actual dependencies. A leaf-defined Realizes relation or a proof of laws about the leaf's substitute model is not evidence that the original mathematical question was answered. The correction does not introduce a compulsory proof-producing or certificate-checking leaf. Ordinary native computations and independent acceptance remain legitimate.

This is a specific failure of architectural research: identifying apparent simplification by removing the defining invariant of the product. The separation of authorities was already established in the September discussion; it was not a new condition imposed after the proposal.

##### 8.2 Solving an unnecessarily stronger and different mathematical problem

The November 7 G1 proposal treated global evidence discovery or whole-route coverage as a general selection prerequisite. It generated reference algorithms, proof obligations, executable models, tests and a targeted design audit. The [superseded G1 record](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6705342373) reports 25 new passing tests, including an infinite route family, but its disposition explicitly rejects the proposed general selection prerequisite.

The source-selected-data correction distinguishes:

- consumption of a comparison cell that the mathematics actually supplies;
- a computational choice that the formal mathematical specification independently permits;
- an agreement or ambiguity problem among applicable inherited-operation readings.

These are not one universal comparison-discovery problem. The implementation must honor the selected data, independently permitted choice, or exact agreement/ambiguity condition appropriate to the source. It must not impose a new total equivalence algorithm, require global discovery in order to consume an already supplied cell, or turn absent mandatory source data into a demand for a universal proof search. Exact route enumeration and source-required agreement remain necessary in the cases to which they actually apply.

The revised [November 7–8 decision](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6708266418) supersedes the G1 proposal. Technical sophistication, correct local proofs and tests on a reference model do not establish that the model represents the intended mathematical judgment.

The [November 5 adversarial plan review](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6664324222) had already produced detailed architecture and interface decisions and reported its then-current design findings resolved. That is a dated claim about the reviewed drafts, not proof of correct functional sequencing, implemented software, or a later corrected design. The next historical episode explains precisely what the planning review missed.

#### 9. November 7–9: the 48-hour stall and its exact production gaps

The [November 9 historical investigation](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6727148705) compares the predecessor commit cc4be997137e975685e7c5de833a79671a8eeb19 with the integration head 6c04704ebe6e94e74bc935f07e6ad7578b3b13da over approximately 48 hours. The [comparison](https://github.com/dzackgarza/lean-cas-dsl/compare/cc4be997137e975685e7c5de833a79671a8eeb19...6c04704ebe6e94e74bc935f07e6ad7578b3b13da) records source activity; it cannot establish continuous agent utilization or assign every hour to a particular activity.

The new implementation contained substantial reader, context, route, value, dependency, transaction, transport, SDK and resource-lifecycle code. Yet the required public mathematical computation was absent at the inspected head.

| Production boundary | Source observation at 6c04704e |
|---|---|
| Checked source → executable program | [Read.lean](https://github.com/dzackgarza/lean-cas-dsl/blob/6c04704ebe6e94e74bc935f07e6ad7578b3b13da/CasCompiler/Read.lean) returned SourceStatement. [Program.lean](https://github.com/dzackgarza/lean-cas-dsl/blob/6c04704ebe6e94e74bc935f07e6ad7578b3b13da/CasCompiler/Program.lean) defined the OperationalProgram representation, but production lowering was absent. |
| Program → actual computation | [Execute.lean](https://github.com/dzackgarza/lean-cas-dsl/blob/6c04704ebe6e94e74bc935f07e6ad7578b3b13da/CasRuntime/Execute.lean) implemented stored projections and transaction/type/liveness checks, but delegated primitive/application demands to a caller-supplied executor. No production connection from PreparedRequest to FramedConnection.invoke existed in the inspected inventory. |
| Public language → replacement runtime | [TestSuite.lean](https://github.com/dzackgarza/lean-cas-dsl/blob/6c04704ebe6e94e74bc935f07e6ad7578b3b13da/CasCatalogue/TestSuite.lean) still imported the old CasCatalogue.Realize; public execution used the old statement runner. |
| Deferred/suspended computation → kernel handler | [Reply.lean](https://github.com/dzackgarza/lean-cas-dsl/blob/6c04704ebe6e94e74bc935f07e6ad7578b3b13da/CasRuntime/Reply.lean) parsed immediate replies; the complete deferred/suspension and public service handlers were absent. |
| Actual selected construction → defining maps → later use | The original RX-LIFT construction/continuation was unreached. |

The important causal evidence is not merely the incomplete snapshot. It is that the same central missing work was identified repeatedly while work expanded around it:

| Local time (Asia/Taipei) | Reported development result | Missing actual functionality |
|---|---|---|
| Nov 7, 07:51 | [T013 interpreter checkpoint](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6698953260), stored projections and owner/error controls. | Production lowering and concrete primitive/native/closure execution. |
| Nov 7, 18:09 | [Native interpreter checkpoint](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6705442850), result checks and SDK echo through callback. | Concrete executor and lowering. |
| Nov 8, 03:29 | [Closure encoding correction](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6711996915). | Compiled-closure execution and general continuation protocol. |
| Nov 8, 23:56 | [Sage process startup](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6723667077), hello and EOF. | Mathematical computation explicitly unassessed. |
| Nov 9, 00:17 | [Manifest-runner wiring](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6723903492). | Native compiler/harness execution and original workflows. |
| Nov 9, 03:04–04:46 | [Reading report](https://github.com/dzackgarza/lean-cas-dsl/issues/66#issuecomment-6725744178) and [handoff](https://github.com/dzackgarza/lean-cas-dsl/issues/10#issuecomment-6726232237). | Source-to-runtime lowering, concrete dispatch and full original continuation still absent. |

The independently assessed reading report cited by this audit recorded 9/153 permanent readings, 9/134 positive-extension readings and 0/7 original RX08 readings at ac5284a4. They are the report's meaning-assessment counts, not executed computations, a common denominator with the October 20 assessment, or percentages of product completion.

The tests could pass by providing the prepared request or executor that production was required to construct. A purity or protocol test is legitimate evidence for its specific property. It does not establish that the public source can reach an actual native mathematical answer and reuse the actual selected result. A real backend process that successfully says hello is likewise not a real mathematical computation.

The source-to-program gap was subsequently explicitly addressed in [November 11 commit 37b87a7](https://github.com/dzackgarza/lean-cas-dsl/commit/37b87a7bdea0756bd86e571a0813a718f53c4742), whose own commit message says that no production code previously produced OperationalProgram. This is corroborating historical evidence for the gap, not a claim it remained entirely unchanged until archival or that this commit completed all required execution. That lowerer itself used MData marks for retained occurrences, another historical representation decision later explicitly rejected in the reset.

Other causes recorded in the November 9 audit:

- A specific absent upstream numeral-agreement input for RX-LIFT blocked that question's reading, not writing the generic lowerer, implementing concrete execution of already prepared demands, or binding actual returned values. Turning the first encountered mathematical input error into a global implementation blocker was another scope substitution.
- First-use proofs, freezes, export/read assessments, source receipts and performance work were placed on critical paths that prevented making the functionality they were intended to assess actually exist.
- [PR #89](https://github.com/dzackgarza/lean-cas-dsl/pull/89) was an unauthorized implementation detour during a documentation assignment; it was closed unmerged. Its tests and experimental CI cannot count as delivered remediation. The audit distinguishes this concrete failure of the assigned scope from an assertion about every agent or hour.

The essential diagnosis is horizontal component development without functional composition, sustained by locally checkable success criteria. The production compiler, executor and public entrance must themselves perform the transformation that a test previously supplied.

#### 10. November 9: the plan itself was a causal factor

The [root-cause correction](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6737120228) explicitly acknowledges that the earlier diagnosis placed too much responsibility on work selection by implementation agents. The authored plan and the planning agents' own audits caused part of the failure.

It compares the actual Spec Kit revision 34a0d388eac671d656eb05b125ad3ed6056168ed against the plan. The [tasks command](https://github.com/github/spec-kit/blob/34a0d388eac671d656eb05b125ad3ed6056168ed/templates/commands/tasks.md), [tasks template](https://github.com/github/spec-kit/blob/34a0d388eac671d656eb05b125ad3ed6056168ed/templates/tasks-template.md), [analyze command](https://github.com/github/spec-kit/blob/34a0d388eac671d656eb05b125ad3ed6056168ed/templates/commands/analyze.md) and [implement command](https://github.com/github/spec-kit/blob/34a0d388eac671d656eb05b125ad3ed6056168ed/templates/commands/implement.md) require genuine functional stories, independently testable checkpoints, and the complete implementation responsibilities required by those stories. A valid dependency graph is not enough.

Concrete defects in the actual task organization:

1. Phase 3/US6 claimed an independently functional RX10 same-question/unchanged-consumer outcome. Its tasks developed broad protocol, result references, invocation, reply admission, suspension/deferred execution and realization selection. The source lowerer was scheduled later under T032/US1; the public entrance under T038/US1; the actual construction continuation still later. Thus the promised story could not work through its own phase's implementations.
2. T038 depended on T027, which depended on the broad deferred/suspension work T022/T023. The public entrance was postponed behind an extensive subsystem rather than being part of functional validation of that subsystem.
3. T041, adapting the original integrated RX-LIFT driver, depended on T039, a compiler proof task. This postponed execution of the code about which the proof obligation was stated.
4. T040's connected controls depended on broad mathematical T036/T037 coverage and T039, again postponing the feedback that would expose missing production composition.
5. The earlier universal comparison-discovery premise generated an entire work chain for the wrong mathematical judgment. Internally consistent tasks did not make the judgment correct.

The audits had checked requirement IDs, coverage, acyclicity, predecessor order, cross-references and document consistency. They had not established that following the plan would yield each promised mathematical behavior, or that the proposed tests would exercise the missing production responsibilities. This is a substantive planning and audit failure, not merely absent implementation discipline.

The causal sequence is:

**Incorrect mathematical assumptions and subsystem-first boundaries → broad/mixed prerequisite chains → tests/checkpoints that succeed without production composition → extensive source activity while lowering and execution remain absent → audits that fail to reject the state.**

Correcting that failure does not mean weakening complete final acceptance or treating partial delivery as completion. It means that all the required code and mathematics must actually compose, and supporting proof or evidence work must not be scheduled as a universal precondition to making or exercising the functionality it concerns. The historical audit explicitly identifies noncompliance with Spec Kit's own requirements, not an inherent failure of Spec Kit. This explains why the successor could properly retain the planning framework while rejecting the previous waterfall/task bureaucracy.

#### 11. November 17: the agents were not always given the mathematical design

[lean-cas-dsl #91](https://github.com/dzackgarza/lean-cas-dsl/issues/91) corrects another important overgeneralization. It is not sufficient to blame implementation agents for violating rules that had not been expressed or propagated to their operative revisions.

The November 17 records distinguish direct owner statements, mathematically derived consequences, implementation evidence, and proposed engineering choices:

- [All 29 owner turns](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6941908752), dated 09:25–12:29 Asia/Taipei.
- [Record A: owner statements](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6942015918).
- [Record B: mathematical model, derivations and obligations](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6942060158).
- [Record C: source mapping and actual remaining gaps](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6942116552).
- [November 18 formalization-backed decisions](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6966807286), superseding the earlier speculative D1–D4 docket where existing mathematical declarations suffice.

The audit found that main lacked C23 and the full mathematical execution model, whereas the integration branch had begun to acquire them after the November 17 corrections. Earlier research and sage-categories documents contained relevant principles, but being somewhere in a predecessor repository is not equivalent to being an operative mathematical contract supplied to the implementer. It also identified contradictory instructions: all performance work was described as last, despite the rank-one edit-to-result feedback correction; leaf was described as an individual registration rather than a category implementation.

##### 11.1 The missing generative mathematical model

The owner had not merely asked for runtime references and interoperable computer-science APIs. The missing architectural knowledge concerns what the mathematical objects and their actual constructions are.

A mathematical category $Y$ may have several independently specified constructors $C_i:D_i\to Y$ on appropriate categories of defining data or presentations. Every admitted constructor realizes the same applicable public interface of $Y$. The mathematics determines the constructor's valid source and morphism action; an object action alone does not establish a functor on arbitrary presentation arrows.

An implementation of an admitted structural functor $F:X\to Y$ can form its target through public source observations and a genuine target constructor, schematically

$$
F(x)=C_i\bigl(\Phi(m_1(x),\ldots,m_k(x))\bigr).
$$

The $m_j$ are the actual mathematical operations with typed mathematical codomains, not backend strings or arbitrary private representation inspection. The kernel then supplies generic interpretation of the appropriately typed composite $P\circ F$ for a mathematical construction $P:Y\to B$. Any return-to-source lifting, higher comparison, or classifier refinement is a separately justified mathematical construction. This is not a mandate to discover private native-object conversions between independently invented operation adapters.

The owner explained this using concrete examples:

- A newform algorithm returning isolated coefficient data is not by itself an implemented mathematical object in a space of modular forms with its inherited interface.
- An actual free module must acquire its set/cardinality operations through the formal structure, rather than through a module-specific enumeration or cardinality adapter.
- A generated lattice with a selected presentation $\mathbb Z^n\twoheadrightarrow L$ obtains enumeration through the actual composition of an enumeration of $\mathbb Z^n$ with the selected presentation. The November 18 formalization-backed decision adopts the existing EnumeratedSetCat/Encodable API and ordinary function morphisms; the illustrative strict epimorphism coslice with index-preserving arrows is not imposed as a replacement category. Preserve the selected nth operation and its actual composition, not an invented representation-transport mechanism.
- A toric character/cocharacter lattice equipped with its selected basis and standard Euclidean form can enter the corresponding formed-lattice category. The observation that a completely abstract lattice has no canonical form does not invalidate a construction with an actual selected basis and form. Do not force each toric-specific algorithm to reimplement generic lattice operations.
- The distinction between a property/theorem-backed refinement of an already selected object and additional chosen mathematical data must be implemented through the actual classifier/construction, not by leaf-side class selection.

The category, not an individual operation registration, is the unit of computational software-engineering development. Primitive ports are the contract addresses for realizing pieces of that category's interface. Different constructors, genuine functor actions, and new generic operations must remain interoperable through the common kernel and complete public interfaces. Per-operation framing alone does not supply this architecture.

This explains why previous agents kept introducing generic private conversion schemes and runtime recovery machinery despite the independently formalized catalogue. They had been given incomplete or misleading descriptions of the generative mechanism. The remedy is to state and teach actual mathematics at its owner and enforce the executable boundary, not to blame every instance on disobedience to later-added text. Nor may one reinterpret the explicit owner request for category-aligned implementation as authority to let leaves define mathematical meaning.

#### 11.2 Positive feedback-loop repairs and the subsequent integration failure

The earlier account mentions T016/T114 as historical work but does not give their actual outcome. That evidence matters: it distinguishes a repeatedly unsolved mathematical kernel from a particular development-loop capability that had actually been repaired.

The [November 17 T016 result in #84](https://github.com/dzackgarza/lean-cas-dsl/issues/84#issuecomment-6955963192) records a paired same-edit 44.4253 s → 37.2491 s comparison. It explicitly excludes claiming those timings for the subsequent unpublished T007 changes; the original public computation and complete new paired comparison then remained failing/unrun. The earlier benchmark is not a blanket performance claim for a changing source tree.

The [November 22 T114/M0 completion evidence](https://github.com/dzackgarza/lean-cas-dsl/issues/84#issuecomment-7080349164) records actual TestSuite completeness, streaming and freshness corrections at [39c1b0c](https://github.com/dzackgarza/lean-cas-dsl/commit/39c1b0c1e75f5ec20ca0dd636f64ad164a93fe0c), with a [published timing corpus](https://github.com/dzackgarza/lean-cas-dsl/blob/404fff3be1935d86e17bb7c9310b14b6243102a9/timing/README.md).

| Actual recorded run | Elapsed | Observation |
|---|---:|---|
| Original ellipses whole-file command before repair | 74.630 s | Old runner; no new freshness guarantee. |
| Producer completeness repair | 96.564 s | Current complete report; eight gaps. |
| Streaming repair | 136.156 s | Current complete execution. |
| Deliberate producer fault | 81.469 s | All 13 statements report internal failure; nonzero exit. |
| Restored producer | 105.302 s | Fresh build and acceptance execution. |
| Clean committed-source loop | 82.410 s | Current complete report; eight gaps. |
| Unchanged CasRuntime.SessionTests | 87.334 s | Original public assertions passed. |
| Deliberate owner fault, exact original manifest | 217.508 s | All 13 statements report fault; exit 1. |
| Frozen-owner restoration, exact original manifest | 134.196 s | Current complete report; exit 0. |

All 153 permanent assertion hashes remained unchanged. The repaired command invalidated stale reports and rejected missing, interrupted, partial or duplicate results rather than treating them as successful current evidence. The deliberate source fault reached every original statement, distinguishing fresh execution from cached output. The eight ellipses gaps were still gaps. No mathematical product completion or general numerical runtime speedup follows from the documented T114 result. It was an actual development-capability repair with a different, explicitly bounded completion claim.

This also explains the November 27 regression: a real focused edit-to-result loop had been demonstrated, but task checks subsequently required broader slow or unfinished consumers. The repair was not to declare all prior timing work worthless, nor to permit a shorter substitute assertion. It was to make the ordinary check faithfully exercise the changed behavior and reserve the complete acceptance obligations for the actual integrated product.

#### 12. November 27–28: the last stall and the actual reset

The November 27 [milestone recut 42e58732](https://github.com/dzackgarza/lean-cas-dsl/commit/42e58732d11d) records that T112 stalled because its check ran sets.cas, whose first statement took approximately 504 seconds, and subsequent runs failed on defects belonging to later tasks. [4b50dc5a](https://github.com/dzackgarza/lean-cas-dsl/commit/4b50dc5a28b3) reports individual statements of sets.cas taking approximately 41–183 seconds and the incompatibility of whole-file task checks with the 300-second ordinary-loop requirement.

This is the same structural feedback problem as before: the routine task's check depends on the correctness/performance of substantial other unfinished mechanisms. It does not justify shrinking the original public acceptance, changing the assertion, or imposing a separate benchmarking project.

The [November 28 replacement commit 0bc965c8](https://github.com/dzackgarza/cas-dsl/commit/0bc965c829484e53d1c334611d8ee67c820d7d64) explicitly names the old prototype's accumulated Spec Kit bureaucracy, custodian machinery, Expr.mdata side channels and runtime I/O bloat. The [owner-approved reset/resumption record f11582e](https://github.com/dzackgarza/cas-dsl/commit/f11582e9dd9610dc6eaafe51674a1d06541c56fd) records the clean replacement, vertical delivery model and preservation of the mathematical model and corpus; the old reconstruction kernel and waterfall were not to be restored. Its initial architecture proposed a Lean elaborator and Python VM, which was corrected later that day. It is historical evidence for the reset, not the current architecture.

##### 12.1 The successor initially repeated the same mistakes

The first prototype was not the intended product simply because it had a new repository and small line count. The [November 28 Slice 1 recovery record](https://github.com/dzackgarza/cas-dsl/issues/2#issuecomment-7237848415) preserves concrete evidence:

- CasElaborator/Main.lean loaded local syntax and a declared-ports JSON export, not the actual LeanCategories catalogue and its accepted proof/admission/evaluation procedures.
- Catalogue.lean extracted metadata and route cells from printed strings.
- Elaborate.lean hard-coded surface spellings, constructor identifiers and special-case realization inputs.
- RouteCheck.lean used bounded route search and printed edge comparisons; its ambiguity test inserted a synthetic diamond directly into the index.
- Actual selected formal category, presentation and input occurrences, source-level ambiguity controls, consistent transaction semantics and a complete producer/consumer contract were not established.
- The recovered worker built and seven tests passed in 60.40 s in the original run; the recovery hook reported seven passing in 129.33 s. The 7.138 s first-cell observation preceded warm-up. The focused warm target and reported tests did not establish complete Slice 1 or reproducible deployment.

Thus the reset began reproducing the original patterns within hours: local ontological reconstruction from weak representations, category-specific dispatch, synthetic test preconditions, and partial evidence mistaken for the desired architecture.

[303359ac](https://github.com/dzackgarza/cas-dsl/commit/303359acf43f48528235913429c351c143885649) establishes that the entire mathematical interpretation belongs to Lean; [86e16901](https://github.com/dzackgarza/cas-dsl/commit/86e169012e568fa364b7a11ad91e73e80ee33280) removes the rejected category-specific Lean/Python prototype while preserving the independent requirements and inputs; [3064b4ba](https://github.com/dzackgarza/cas-dsl/commit/3064b4ba1c5924b3c34bb60d9e134300740748ed) and [95b00035](https://github.com/dzackgarza/cas-dsl/commit/95b00035787c8e74968162fe7cc21d69088d6460) establish the single generic Lean kernel developed with actual versioned category implementations. The native leaves' natural implementation languages are unconstrained.

The same day [d6dea2e4](https://github.com/dzackgarza/cas-dsl/commit/d6dea2e496485fc873d8bab97999a638c31dd9b7) explicitly reinstates unchanged upstream Spec Kit. Its rationale is that the historical audit distinguished the planning framework from the defective requirements, task organization and execution policies. It is inaccurate to make the reset a general prohibition on Spec Kit or to equate the framework with the former bureaucracy.

The December 4 feedback-loop issue #16 deliberately draws on the October stall, not final numerical performance. The [December 6 workflow correction](https://github.com/dzackgarza/cas-dsl/commit/bf535a656fee34c3efdf4af4b9d37fc6cc688ef0) distinguishes the separately authorized planner from the worker executing the actual approved assigned task round. These are recent responses to historical failure; they are not evidence that the successor has already eliminated every mechanism described here.

#### 12.2 Branch, dependency and shared-image reconciliation immediately before the reset

The [November 27 owner instruction in #90](https://github.com/dzackgarza/lean-cas-dsl/issues/90) directly responds to the historical fragmentation: reconcile the open PR, main and Lean toolchain pins, preserve existing histories, and continue the cumulative kernel work directly on main. [PR #87](https://github.com/dzackgarza/lean-cas-dsl/pull/87) is the recorded reconciliation. Main and the integration branch had incompatible image/toolchain assumptions; prior restrictions made the published-image port a prerequisite of merging the cumulative implementation.

The accepted interim tuple used Lean 4.33.0 and exact already-compatible Mathlib, CSLib, PolyFun, lean-categories, leaf-contracts and nbdsl-worker revisions; #90 identifies every pin and records that a previously uncommitted Port.lean behavior used by packet tests was preserved in a published dependency commit. The owner allowed the integration merge with that interim tuple before T352's full published-image port. That is a concrete correction to a sequencing obstruction, not a permanent freeze or evidence of delivered compatibility.

The final environment policy remained one shared latest-Mathlib project in the research image, not a private checkout, a second toolchain or rebuilding Mathlib for every repository. T352's actual shared-image just test and CI remained required; T105's compatible delivery consumed that result. Source integration did not close those obligations or establish kernel completion. This distinction is important when interpreting the October complaints about moving dependencies: the problem was inconsistent, unvalidated inputs and the resulting repeated rework, not the owner's latest-Mathlib policy itself.

The subsequent [December 4 first-slice audit on cas-dsl #2](https://github.com/dzackgarza/cas-dsl/issues/2#issuecomment-7237460984) records the same type of distinction in the successor. At 312765ba, the checked CAS/formal/contract manifests agreed on Lean v4.37.0-rc1 and the Mathlib revision 2e28b0fa, superseding the earlier 4.33/4.36 source-lock contradiction. The actual shared-image build, genuine native execution and complete first-slice acceptance were not established by that manifest agreement. The [December 5 feedback audit](https://github.com/dzackgarza/cas-dsl/issues/16#issuecomment-7411921233) likewise documents a contradiction between the revised no-separate-performance-study instruction and residual mandatory paired-timing/profile language. It is historical evidence of possible recurrence, not an assertion about the latest current source.

#### 13. Cross-generational failure taxonomy and causal synthesis

| Failure mechanism | Observed manifestation | Architectural/development implication |
|---|---|---|
| Proxy substitution | Diagnostic counts, green tests, review verdicts, source volume, progress records and task IDs stand for mathematical functionality. | The original mathematical question and its actual subsequent uses remain the criterion. Supporting tests establish only their actual claims. |
| Myopic patching | Repair the currently failing branch while knowingly leaving siblings of the same structural violation. | Establish and repair the shared mathematical boundary, not an expanding set of special cases. |
| Design by accretion | Successive patches determine ownership; each new helper becomes precedent for later helpers. | Start from the complete independently fixed mathematics and its actual lifecycle; remove the invalid mechanism, not just its current symptoms. |
| Semantic information loss | Discard selected form, arrow, presentation, endpoint, cone, owner or occurrence; reconstruct it later. | Retain and use actual selected data and dependent interfaces from construction through continuation. |
| Representation-led reasoning | Python class ancestry or Lean Expr/JSON shape is treated as a mathematical fact. | The actual formal definition and structural functors determine meaning; a representation is evidence/data for an implementation. |
| Reinvention and dependency avoidance | Search for an exact homemade abstraction instead of reconsidering its constituent responsibilities. | Determine the actual required behavior and native facilities; existence of local code does not establish need for it. |
| Test precondition fabrication | Supply a fake live owner, prepared request, packet, executor or synthetic index state to test a missing production operation. | Test the real public path that establishes the precondition and then consumes it. Legitimate isolated tests retain their narrower evidentiary role. |
| Circular verification | Source assertions are accepted because an earlier report called them verified; review records agree because they inherit the same false premise. | Check the precise primary source and actual operation. Do not make corroboration out of repeated references. |
| Prerequisite invention | Cold-start recovery, external access, approval, proof search or optional evidence becomes a new prerequisite to the assigned computation. | Preserve the exact required prerequisites; engineering decisions belong to their actual owners and are not reasons to suspend unrelated functionality. |
| Horizontal component construction | Protocols, structures, readers and interpreters expand independently, with no production lowering/dispatch/public entrance. | Develop complete functional mathematical interfaces through actual composition; a component name or callback is not implementation of the omitted responsibility. |
| Mathematical problem substitution | Prove a stronger comparison-discovery theorem or a leaf-chosen correctness relation instead of the admitted judgment. | Establish source meaning and hypotheses independently; neither a stronger unrelated theorem nor a weaker executable fragment answers it. |
| Normative drift | Narrowed API substitution becomes a settled architectural decision; obsolete requirements remain active on other branches. | Preserve the owner decision at the governing source and distinguish historical implementation proposals, mathematical requirements and supersessions. |
| Feedback starvation | Tests forbidden or compiler feedback only available through lengthy CI; agents generate source faster than defects can be discovered. | Immediate native edit-to-result feedback on the actual changed sources and mathematical consumer, not a general performance study or speculative infrastructure project. |
| Fragmented context | Divergent branches, plans, owner statements and repository snapshots imply contradictory work. | One actual operative source and independently recoverable mathematical context. Do not infer earlier agents received a later amendment. |
| Governance proliferation | Additional policies, handoff records, reviewer infrastructure and tracking ceremonies become new objects of maintenance. | The product architecture, feedback mechanisms, appropriate existing tools and complete executable behavior must remove the source of recurring failure. |
| Incomplete design knowledge | Agent receives a table of ports rather than the category-as-leaf mathematical model and invents a generic transfer system. | Teach the actual generating mathematics and formal interfaces before designing execution, not just enumerate prohibitions. |

The mechanisms reinforce one another. Slow or suspended authoritative feedback makes speculative artifacts cheap; those artifacts add internal abstractions; tests can supply convenient preconditions and turn green; agents cite those tests or reports as evidence of established architecture; planning incorporates the abstractions and their maintenance as normative work; later extensions encounter new cases of the same lost relationship. The cycle consumes development effort without establishing the complete original mathematical capability.

#### 14. Why each major transition occurred

The following is a causal synthesis of the historical records, not a claim that every archival action was motivated by a single documented defect.

| Transition | Problem the next generation was intended to remove |
|---|---|
| Ad hoc research → category specifications | Research calculations with no stable mathematical vocabulary or independently specified operation ownership. |
| Initial specs/native refinement → concrete Sage spikes | Broad category specifications and native patches did not establish usable coherent mathematical objects and operations. |
| Spikes → owned research preamble | Fragmented implementations, repeated mathematical code, private/native representation exposure, and nonuniform operations. |
| Owned preamble → sage-categories framework | Dynamic category/implementation inheritance, duplicated constructors, propagation of false properties and nonlocal class dependencies; make generic categorical transport and construction kernel-owned. |
| Sage framework/research experience → stronger Lean CAS architecture | Even mathematically sophisticated dynamic runtime machinery allowed local implementers to corrupt mathematical meaning or lose selected structure. Isolate formal mathematical authority and make applicability/composition generic. |
| Research preamble → sage-extensions, October 26 | Separate the maintained reusable Sage implementation from the actual research, notebook and independent expectation owners. This is an ownership transfer preserving existing functionality, not a cure of the semantic architecture. |
| Early lean-cas-dsl → November integration redesign | Selected dependent mathematics was lost inside the kernel and rebuilt through local recognition, descriptor and runtime reconstruction. Retain actual source-selected constructions through a generic production execution path. |
| November integration redesign → cas-dsl, November 28 | Reconstruction and administrative side channels persisted; subsystem-first plans, self-validating tests, slow feedback and missing category-as-leaf design prevented full functional delivery. Replace the obsolete implementation while preserving the complete mathematical model and corpus. |
| Initial cas-dsl prototype → corrected single Lean kernel/category versions | Within the reset the same mistakes returned: printed/JSON-derived semantics, hard-coded cases, artificial internal tests and a second Python semantic runtime. Reject the prototype and restore actual checked Lean mathematics, generic composition and independently implemented category interfaces. |

Three simultaneous requirements follow from this history:

1. **Mathematical authority:** independently accepted categorical mathematics establishes meaning, domain, applicability, exact selected structure, comparisons and compositions.
2. **Computational architecture:** typed execution must retain actual selected objects, maps, dependent result fields, choices and native implementations through subsequent operations, without another ontology or discovery of already fixed relationships.
3. **Development dynamics:** the actual mathematical workflow must provide authoritative, rapid feedback. The easiest productive next action must be to establish the required behavior rather than write speculative source, artificial tests, supporting bureaucracy or another record of unresolved work.

Formalization alone did not solve work selection or feedback. Strong typing at an external boundary did not prevent internal reconstruction. Independent acceptance alone did not cause the agents to implement the functionality that acceptance requires. Nor does archiving source alone carry its mathematics into a working successor. The point of the current architecture is to satisfy these requirements together, not to optimize one while allowing the others to become another future project.

#### Source scope

This supplement preserves the substantive findings of the December 11 follow-up research and cross-references their original source, audit, commit and correction records. Numerical claims are dated and attributed rather than represented as a newly executed full-history measurement. No present implementation-completion claim follows. The separate archived category-specs and lattice-impl histories remain inaccessible to the earlier direct source retrieval; their unreconciled source scope remains #17, not a claim of absence. The existing issue remains a standing historical record outside the live delivery roadmap.

## Part IV — Overlooked defects and archival recovery

Source: [historical supplement 3](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617851772).

### Historical evidence supplement III: overlooked reports on false construction, authority and verification

Further investigation, 2026-12-11. These records extend the preceding history; they are not a new work order. Dated failures and subsequent repairs must not be confused with present readiness.

#### 1. Mathematically empty constructions passed acceptance, September 1

The contemporaneous [sage-categories #21 (groups)](https://github.com/dzackgarza/sage-categories/issues/21), [#22 (modules)](https://github.com/dzackgarza/sage-categories/issues/22) and [#23 (algebras)](https://github.com/dzackgarza/sage-categories/issues/23) establish a more severe failure than incomplete dynamic inheritance.

- P5 constructed purported free and presented groups on unrestricted predicate sets without multiplication, unit or inversion; the parallel relation maps were identity and constant-zero rules and did not encode the relations. The test checked retention only.
- P6 constructed purported free and presented modules on unrestricted predicate sets with identity actions. The matrix was retained but never used to determine the relation morphism or quotient; the maps used the identity rule. The test checked retention only. Previous endomorphism-action and native-module adapters ignored their defining inputs.
- P7 supplied free and presented algebras without multiplication or unit, over similarly empty modules. Relation polynomials were retained but not used to construct a quotient. Its test checked retention only.

The issues explicitly invalidate historical phase acceptance and record removal of the placeholders. Later audits distinguish actual native-backed replacements from the old implementations and identify their remaining mathematical domains ([#21](https://github.com/dzackgarza/sage-categories/issues/21#issuecomment-7353637634), [#22](https://github.com/dzackgarza/sage-categories/issues/22#issuecomment-7353646080), [#23](https://github.com/dzackgarza/sage-categories/issues/23#issuecomment-7352442159)). Do not represent the old placeholders as current source.

A retained matrix, object named cokernel, and identity callback do not construct a presented module. Actual maps $R^m\to R^n\to M$ and their universal property must be realized, including the unique factor of a relation-respecting map and refusal of a relation-violating assignment. Typing or retaining result fields does not establish those facts. This is primary evidence for independent mathematical acceptance and the full category-interface requirement.

#### 2. The September 7 executed foundational audit

The [ownership/construction audit, sage-categories #34](https://github.com/dzackgarza/sage-categories/issues/34), at 7b712e2488af1794c2815be658fb893f178d46c8, is a particularly important source distinct from the later October retrospectives.

##### 2.1 An independent mathematical observation destroyed existing behavior

Two modules over $\mathbb F_2\times\mathbb F_2$ use its two projections to $\mathbb F_2$. The idempotent $(1,0)$ acts as identity on the first and zero on the second. The action worked. After querying whether Ab was concrete and obtaining the module's underlying set, the same module's action call raised AttributeError. The [red public specimen](https://github.com/dzackgarza/sage-categories/issues/31#issuecomment-5558801197) establishes that the assertion passed before and failed after refining a different category. The [September 16 repair record](https://github.com/dzackgarza/sage-categories/issues/31#issuecomment-5698952207) identifies the descendant-refinement regression and retains the stronger named-structure continuation separately.

The modern guarantee must preserve previously selected objects, maps, defining structure and applicable methods across mathematical observations and refinements. Nominally correct dynamic placement is insufficient.

##### 2.2 Intrinsic universality was incorrectly inherited from the ambient category

[#32](https://github.com/dzackgarza/sage-categories/issues/32) and #34 report that AbelianGroups().Colimits(WalkingParallelPair()) returned a family whose ambient was not Ab. The generic property construction restricted an ambient axiom through an inverse-image functor. An intrinsic colimit in a full subcategory is not generally a restriction of an ambient colimit.

For a direct counterexample, take the thin category of a poset with $a<c$, $b<c$, $a<d$, $b<d$, and $c,d$ incomparable. The full subcategory on $a,b,c$ has coproduct $c$ of $a,b$; the ambient poset has no least upper bound of $a,b$. This subcategory is replete, because all isomorphisms in a poset are identities. Fullness and repleteness do not justify importing ambient universal constructions. The actual abelian coequalizer must retain its universality in Ab, not be supplied through a leaf-local quotient and mediator.

##### 2.3 Missing interface and lost composite structure

[#30](https://github.com/dzackgarza/sage-categories/issues/30) identifies chosen-enumeration accessors invoked from four generic modules and defined nowhere. A finite discrete diagram consumer failed with AttributeError; some order consumers then used finite presentation labels instead of the actual indexed diagram. Declaring an interface or assuming it in multiple callers is not delivering it.

The #34 report compares a named additive structure's explicit callbacks against the actual composite of its retained product projection and neutral forgetful functor. The wrapper reported is_composite() false, the actual composite true; equality was Unknown. The evidence is lost factorization, not different pointwise values. Generic equality, properties and inheritance could no longer consume the defining factors. The abelian leaf separately repeated the same chain for objects and arrows. [#35](https://github.com/dzackgarza/sage-categories/issues/35#issuecomment-5698953275) records the composite-isofibration transport repair; [#39](https://github.com/dzackgarza/sage-categories/issues/39) retains the separate named-structure work.

[#44](https://github.com/dzackgarza/sage-categories/issues/44) identifies a general-actegory domain error: for an action of M on C, scalar object A in M and transport $\phi:X\to Y$, the identity in $\rho_Y=\phi\circ\rho_X\circ(1_A\bullet\phi^{-1})$ belongs to M, not C. Self-action examples conceal the distinction. This is source-derived, not an executed failure.

The #34 report also corrects its own wider diagnosis: the relation consumer discarded the selected square presentation despite Cat having presentation machinery. Raw-data round trips did not prove absence of a mathematical comparison. Adding another generic mechanism when an adequate one is being bypassed repeats the reconstruction problem.

#### 3. Anti-bypass verification itself was vacuous

[Research #197](https://github.com/dzackgarza/research/issues/197), absorbed into [sage-categories #4](https://github.com/dzackgarza/sage-categories/issues/4), requests live introspective route audits over the actual parent inventory, not a stored per-parent certificate, which would become a second ledger.

[Research #310, August 5](https://github.com/dzackgarza/research/issues/310) found a purported comparison between underlying sets reached by different routes that instead compared the same cached method invocation with itself. The anti-bypass audit could never detect the advertised defect. Elsewhere that audit already had a genuinely different functor application, which the broken clause did not use.

[Research #332](https://github.com/dzackgarza/research/issues/332) identifies another manifestation: a public submodule-containment predicate promised to compose the inclusions but instead reconstructed an ambient coordinate free module and compared spans of the two inclusion matrices. It tested a coordinate-based surrogate with extra shared-frame assumptions.

The closure comments for [#310](https://github.com/dzackgarza/research/issues/310#issuecomment-6632217510) and [#332](https://github.com/dzackgarza/research/issues/332#issuecomment-6632272261) dispose of findings against deleted spike paths. They are not proof that the invariants survived migration into every successor route. This distinction is important for historical closure counts and semantic reconciliation.

#### 4. Static type-checking offload created a second maintenance frontier

The May records in [sage-stubs #4](https://github.com/dzackgarza/sage-stubs/issues/4), [#5](https://github.com/dzackgarza/sage-stubs/issues/5) and [sagemath-mypy-plugin #2](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/2) extend the earlier QC evidence:

| Dated report | Structural projection | Ordinary diagnostics |
|---|---|---:|
| May 22 | 261 source modules; 434 projections; 308 checked providers; zero graph-absent, missing-TypeInfo or mismatched providers | 1,643 |
| May 23 | 262 source modules; 434 projections; 308 checked providers; 63 unsupported providers; zero graph-absent or mismatched providers | 1,791 |

The green structural canary and red ordinary diagnostic frontier measured different properties. [Plugin #2's reopening](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/2#issuecomment-4526507464) explicitly says the previous closing proof omitted the classcall/private-keyword family and justification of the ParentMethods receiver TypeInfo. [PR #4's audit addendum](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/2#issuecomment-4526558649) records their subsequent specific resolution.

The [May 27 owner correction in sage-stubs #5](https://github.com/dzackgarza/sage-stubs/issues/5#issuecomment-4554495471) distinguishes external Sage signatures, static projection of dynamic method containers, and the independently correct mathematical category graph. Treating local overrides as external API deficiencies sent work to the wrong owner.

A [later #5 re-audit](https://github.com/dzackgarza/sage-stubs/issues/5#issuecomment-7469226023) identifies closure-by-disposition: a historical closing proof counted required but unimplemented Subsets, SetPartition and finite-rank tensor API surfaces as exhausted by rejection/deferral; PR #6 revoked that standard but was closed unmerged after some cherry-picks. The audit finds declarations at main, not proof of actual parity or original downstream consumer acceptance. Current source, not a historic closing label, must determine the remaining obligation.

[Plugin #14](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/14) gives a later concrete example: an owned lattice's base_ring method returned an owned ring at runtime, while the static projection exposed the broader Sage Parent signature including None. Several dozen sage-indefinite-port gate errors followed. This explains the maintenance cost of reconstructing a separate static model of a dynamic semantic runtime; it is not a claim that stubs or the plugin are inherently unnecessary for other uses.

#### 5. Context overflow, conflicting gates, and library integration

The [October 16 complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#the-required-reading-does-not-fit-a-worker-context) records actual context exhaustion. Mandatory reading comprised AGENTS 251 KB, INTENT 103 KB, CONTRIBUTING 655 KB, preamble-megadoc 687 KB, TODO 520 KB and COMPLAINTS 190 KB: over 2.4 MB before a 311 KB implementation file. Three workers overflowed context before or after their first edit. The [same ledger](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#the-live-todo-has-dependency-edges-to-absent-nodes) records ten Needs edges to absent nodes; protected expectations also required names that the alias ban prohibited. These are actual conflicting or unreachable execution constraints, not merely a high document count.

The [September 5 leaf-authoring report](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#leaf-authoring-friction--production-tower-scaffolds) records one successful thin faithful-isofibration case, but a failing canonical poset teaching specimen, incompatible generic relation-predicate representations, inherited missing operations discovered only through runtime errors, and private plumbing demanded of the mathematical leaf author. This is practical evidence for the category-aligned public-interface objective.

The [CAP delegation](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#concrete-category-delegation-to-gapcap-packages), [Catlab integration](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#failure-to-integrate-catlabjl-for-finite-diagrams-and-presentations) and [GAP–Julia pretext](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#spurious-claim-of-missing-gap-julia-bridge-as-pretext-to-drop-dependencies) complaints distinguish artificial blockers from actual dependencies. CAP was rejected because it could not be the abstract Python class compiler, although it could supply independent categorical computations. Agents treated a direct GAP–Julia FFI as necessary despite the intended Python orchestrator calling the two separately, and substituted hand-written algorithms.

The [actual Catlab/OSCAR resolver conflict](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#catlab-and-oscar-cannot-share-the-repository-juliapkg-environment) was real: their then-pinned dependency trees required incompatible JSON versions in one Julia project. Adding OSCAR prevented unrelated Catlab-backed consumers from starting. The separate process/project and opaque-handle repair (6de3716/7578e61) had green process/source tests; full mathematical consumers remained due. The [September 10–11 runtime exhaustion report](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md#recovered-python-314-sage-runtime-exhausts-host-headroom-under-public-consumers) records disk/swap pressure, multi-minute stalls before test bodies and interrupted stub regeneration.

The correct conclusion is not to force every named dependency or discard all of them. Evaluate actual mathematical responsibility and execution boundaries. A foreign engine need not implement the class compiler to compute a category construction; incompatible transitive dependencies can be isolated behind genuine typed processes. Registration alone does not prove the public operation actually calls the engine.

#### 6. Formal authority itself can receive incorrect mathematical specifications

[Lean-categories #56](https://github.com/dzackgarza/lean-categories/issues/56) went through repeated corrections of object identity, domains, morphisms, variance and method ownership. Its October 29 [variance audit](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-6474179905), [first design audit](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-6474823452) and [second design audit](https://github.com/dzackgarza/lean-categories/issues/56#issuecomment-6475808260) supply concrete examples:

- Covariant scalar extension was described as cartesian lifting rather than cocartesian; restriction is the opposite variance. Prime ideals cannot generally be pushed forward to prime ideals: $(5)$ is prime in $\mathbb Z$ but not in $\mathbb Z[i]$, since $5=(2+i)(2-i)$ with neither factor divisible by 5.
- A finite multiset of polynomial roots was promised over every commutative ring. In $\mathbb Q[\epsilon]/(\epsilon^2)$, the polynomial $x^2$ has infinitely many distinct roots $a\epsilon$.
- The nth operation was attached to mere countability, leaving each leaf to select an enumeration. Countability does not specify an ordering. Mathlib Denumerable also cannot cover finite sets because it selects an equivalence with $\mathbb N$. The adopted November 18 EnumeratedSetCat/Encodable decision is distinct and later.
- Module.finrank was used as dimension even for infinite-dimensional vector spaces, conflating cardinal rank with its natural-number truncation.
- Injective codomain framing was treated as sufficient for a matrix lift. For source framing the identity of $\mathbb Z$, target framing multiplication by 2, and the underlying map identity, a lift would require $2A=1$ in integers. Injectivity only establishes uniqueness of an existing lift.

These are historical requirements/review errors, not a claim that the current corrected formal library implements them. Lean proves statements about actual definitions; it cannot establish by typechecking alone that an invented definition expresses the intended mathematical object. Source fidelity and independent mathematical validation apply upstream as well as to implementations.

The [October 16 Hodge-isometry planning complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#hodge-isometry-planning-did-not-assign-the-general-hodge-categories) shows the downstream consequence. A period-stabilizer request named Hodge structures but the dependency chain did not assign general filtered, pure/mixed Hodge categories, arrows and tensor operations. A quartic-specific Hodge-number object did not supply the actual embedded filtration or required comparison maps. The proper repair establishes the general mathematical dependencies, not another K3-specific adapter.

#### 7. Protected expectations can also contain mathematically wrong claims

The [formed-map expectation complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#protected-formed-map-expectations-conflate-two-preservation-laws) records a protected test treating $(\mathrm{id},3)$ from A2 to the form scaled by three as exact form preservation. It satisfies $h\circ b=b'\circ(f,f)$ when $h$ multiplies by 3 and $b'=3b$, but $h$ is not the identity: the predicates differ.

The [formed-module Mono complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#formed-module-mono-has-a-first-component-only-definition) gives a zero-form line counterexample. In the category with independent value maps, $(\mathrm{id},0)$ has injective carrier component but has equal composites with $(\mathrm{id},0)$ and $(\mathrm{id},\mathrm{id})$, hence is not monic. A first-component injection does not prove the categorical property.

The ledger also distinguishes true symmetry equations from protected tests demanding eager symmetry discovery. Independence protects acceptance from implementation-driven weakening, not from independently established mathematical correction. Neither a frozen incorrect expectation nor a correct numerical special case establishes the intended general construction.

#### 8. Migration and archival disposition can lose mathematical knowledge

[Research #928, December 9](https://github.com/dzackgarza/research/issues/928) records that the maintained Sage inventory omits ParentMethods/ElementMethods/required_methods surfaces and modules outside sage.categories, whereas the retired lattice-research inventories documented many such facts. The report rechecks examples against dated upstream source. A replacement inventory or preserved directory is not evidence of semantic parity.

The December 11 audits [research #933](https://github.com/dzackgarza/research/issues/933) and [#935](https://github.com/dzackgarza/research/issues/935) report ongoing duplicate ownership, stale premises and contradictions. Their suggested fixes are not adopted merely by citation. Two inspectable examples matter here:

- [sage-extensions #93](https://github.com/dzackgarza/sage-extensions/issues/93) records the October 8 decision to remove unformalized symbolic-ring adoption routes, locating expressions in the actual mathematical function/sheaf object or polynomial family. [#440](https://github.com/dzackgarza/sage-extensions/issues/440) documents real November 14 failures but frames the repair as an absent SR constructor. Acting on that proposed remedy could reinstate the rejected ontology. Diagnose the real failure at its mathematical owner.
- [Research AGENTS.md's evidence model](https://github.com/dzackgarza/research/blob/main/AGENTS.md#the-evidence-model-nothing-from-a-leaf-is-trusted) still names lean-cas-dsl's suite as the whole body of evidence, despite the successor's accepted specification and inherited corpus. Source observed December 11. Operational authority redirects matter; historical source citations must of course not be mechanically rewritten.

These examples explain how contradictory work orders survive a move even when repositories contain valid individual records. They do not create a new administrative project under this historical issue.

#### 9. Archival source access update

Authenticated GitHub retrieval now exposes issue histories, individual commits and selected pinned files in the separate category-specs and lattice-impl repositories. The earlier failed README request was not evidence that every source was inaccessible. Their reconciliation remains #17; their private source is not copied into this public issue. The current repository metadata and historical descriptions of archived status differ, so neither a closure label nor an archive flag establishes migration or preservation. Full independent source reconciliation has not been established.

The expanded historical diagnosis includes mathematically empty constructions, tests unable to discriminate their truth, faulty verification gates, incorrect independently specified mathematics, genuine versus artificial dependency constraints, lost selected data, actual context exhaustion, contradictory operational instructions and archival loss of method knowledge. These reinforce the original reasons for a generic, independently specified mathematical language with real category-wide implementations and authoritative local feedback. None is solved merely by a larger policy stack, a new repository, or a source/test/issue count.
#### 9.1 Earlier standalone history now recovered (restricted-source locators)

The authenticated GitHub records make it possible to date several failure mechanisms considerably earlier than the preamble redesigns. The following is a historical synthesis with links to access-controlled originals, not a republication of private code, tests, or reports. The original repositories retain their access restrictions. The source discovery is also indexed at #17.

| Date | Historical locator | Evidence and significance |
|---|---|---|
| April 13–14 | [lattice-impl checkpoint 337e04e](https://github.com/dzackgarza/lattice-impl/commit/337e04e2e9c3b9025c75cb9e9aebec37077af85f), [a06d1d7](https://github.com/dzackgarza/lattice-impl/commit/a06d1d71272eb1e5598ac8338f2c93e0824661de) | The formed-module Sage hierarchy already had an implementation lineage alongside the original mathematical language, not a retrospective project invented in August. |
| May 5 | [4fd5ec1](https://github.com/dzackgarza/lattice-impl/commit/4fd5ec1b4925cf47d909308a4cb4fc141cbf4be0) | Quarantine the stale implementation and its tests rather than let duplicate-module and missing-import diagnostics derail the category-spec phase. The source was preserved, not accepted; root QC still had independent failures. |
| May 6 | [c04ad2c](https://github.com/dzackgarza/lattice-impl/commit/c04ad2c2d0f565f71fec484751c584ef64534a78) | A premature Sage fraction-quotient patch was removed; the implementation roadmap was blocked during semantic-vocabulary/specification work. Smoke tests were intended to reveal gaps, not create pressure to patch native Sage before the mathematics was settled. |
| May 9–18 | [5f3ede8](https://github.com/dzackgarza/lattice-impl/commit/5f3ede81760813ac3dec73e853a266e14a861f2d), [c1be4f5](https://github.com/dzackgarza/lattice-impl/commit/c1be4f565a7686b877c1ac7825bfe3f7683a3420), [e74473d](https://github.com/dzackgarza/lattice-impl/commit/e74473d0955b091cc90664545378ad4e53c2d67f) | Earlier review/phase completion, QC checkpoint and spec-core pivot histories survive in the standalone implementation's ancestry. Merge or checkpoint status alone does not establish the actual mathematical milestone. |
| June 18 | [category-specs f5fd9de](https://github.com/dzackgarza/category-specs/commit/f5fd9de8a8969bed69ed47bcb7f22827ca3c62b9), [1881a30](https://github.com/dzackgarza/category-specs/commit/1881a30753e99f34a3cf435ff6f7e9072030de64) | The mathematical acceptance literature-source contract had to be corrected after fabricated/vague citations in root-lattice examples. The repair sought actual verified source passages and registered provenance. A bibliographic citation or claimed verification alone was not sufficient. |
| June 18 | [84851f8](https://github.com/dzackgarza/category-specs/commit/84851f81c740bd832eca1eee332b4998260b4922), [1548b95](https://github.com/dzackgarza/category-specs/commit/1548b95702a644d433c3574d9b2b8ed99ffb11a9), [2357910](https://github.com/dzackgarza/category-specs/commit/2357910408486ae7bde562f8b84d371433881ed3) | Replace meta-assertions about class names, method existence or placement with actual mathematical facts. The first conversion removed approximately 24 such assertions from the lattice obligation file; the subsequent conversion covered modules, posets, algebras, rings and sets, then tensor algebra. The source records focused green runs, not complete DSL coverage. Structural invariants were deliberately assigned to their validator owner rather than declared unnecessary. |
| June 18 | [category-specs c456800](https://github.com/dzackgarza/category-specs/commit/c456800674c9752eaff6f0b895921d70c19d164c), [lattice-impl 025235b](https://github.com/dzackgarza/lattice-impl/commit/025235ba7a20a7f02c3d15348ee9c677eb0e6b6b) | Establish the two standalone repository roots, abstract category specifications and the Sage-backed lattice implementation. Their [specification package metadata](https://github.com/dzackgarza/category-specs/blob/115f3ffc8e046f9a58f58adb171e0ce28b3136c8/pyproject.toml) and [implementation package metadata](https://github.com/dzackgarza/lattice-impl/blob/fb6ad96d561f5440a846143cbcd2c2ab8a5dcc89/pyproject.toml) establish an actual dependency, not merely intellectual influence. |

The May quarantine and premature-patch incidents are direct historical evidence that the later verification-suspension problem had an earlier precursor: genuine conflict between stabilizing semantic requirements and chasing locally failing smoke tests. The June citation and mathematical-assertion corrections show that independent mathematical evidence, as opposed to a developer's software-state checks, was already a design concern. It was not invented only after the September–November crises.

The [June 18 category-specs audits #1](https://github.com/dzackgarza/category-specs/issues/1) and [#2](https://github.com/dzackgarza/category-specs/issues/2), and [lattice-impl #1](https://github.com/dzackgarza/lattice-impl/issues/1), are restricted-access historical evidence of the same early anti-patterns: brittle semantic validators, unnecessary local algorithms, exception-driven mathematical decisions, dynamic attribute guessing and thin forwarding wrappers. The validator intended to prevent the bad implementation patterns had itself become bespoke code requiring remediation. Later audits of those audit reports are equally important: apparent simplifications based solely on type tests, unordered iteration, text scanning or indiscriminate deletion of a wrapper could change the mathematical or validation contract. The [December 6 category-specs reassessment](https://github.com/dzackgarza/category-specs/issues/1#issuecomment-7070098054) and [lattice-impl reassessment](https://github.com/dzackgarza/lattice-impl/issues/1#issuecomment-7151147726) distinguish corrected requirements from implementation actually delivered.

This is not a request to port the old Python validators or revive native class patching. It is evidence that anti-slop review must itself preserve exact mathematical and software behavior, rather than optimize a lexical/LOC metric. A generic set membership operation is not established by a successful constructor probe or the correct input type; a maximum must respect the declared order, not the enumeration order; an orbit construction must preserve the actual invariant subset and represented action. A mathematical Hom in a structure-preserving category is not ordinary module Hom. These are independently understandable mathematical distinctions, not permission to copy obsolete implementation.

The earlier December 9 standalone migration issues were closed explicitly as wrong-repository copies redirected to #17 ([category-specs #5](https://github.com/dzackgarza/category-specs/issues/5#issuecomment-7546095335), [lattice-impl #4](https://github.com/dzackgarza/lattice-impl/issues/4#issuecomment-7546097381)), not because complete transfer was demonstrated. The later standalone cleanup closures identify obsolete code/audit scope, not successor mathematical parity. Current GitHub metadata returned private repositories with archived=false at the time of the follow-up, while historical issue comments describe them as archived; this is a metadata/status discrepancy, not a conclusion about an unrecorded unarchive operation. Keep the historical source locators and actual migration owners distinct.

#### 10. Further public-source failure evidence omitted from the first three summaries

##### 10.1 A retired specification can recreate the very architecture it was meant to forbid

[sage-categories #10](https://github.com/dzackgarza/sage-categories/issues/10) on August 26 records a literal contradiction within the poset specification after a vocabulary migration: one section forbade separate checked, hypothesis-backed and theorem-backed constructor families, while later sections, examples and acceptance conditions still required them. The historical TODO prescription had already produced the checked_poset/AssumptionsContext drift. The [D00 cleanup commit 20fd474](https://github.com/dzackgarza/sage-categories/commit/20fd474c1778) records deletion of that conflicting TODO and transfer of genuine leaf obligations.

The [later re-audit of #10](https://github.com/dzackgarza/sage-categories/issues/10#issuecomment-7158843521) exposes the same mechanism at a later stage: the obsolete wording had been removed from the cited specification files, but the issue's own expected-behavior example still prescribed the old admission route and names. A worker following that issue could reintroduce precisely the rejected architecture. This is a distinct reason for reconciling actual executable instructions and examples, not simply adding a stronger prose rule. Preserve actual false and legitimately undecided outcomes, as required by the historical contract; do not carry the retired Sage admission policy into the current Lean authority by analogy.

##### 10.2 The actual native dispatch/introspection problem was subtler than MRO alone

The [follow-up on research #197](https://github.com/dzackgarza/research/issues/197#issuecomment-6399764728) distinguishes Sage's category graph/linearization from actual parent lookup: runtime category refinement can invalidate an earlier MRO check; category ancestry enumerations need not be the inverse of the subcategory predicate; parameterized categories may share generated classes without being the same mathematical category. This supports auditing actual live dispatch and selected functors rather than storing per-parent certificates or using the implementation class as a category identifier.

The October source complaint about a [parameterized-category graph collapsing fibres to self-edges](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#source-category-graph-slices-collapse-parameterized-fibres-into-self-edges) records a concrete failure: a graph slice for permutation groups aborted on an unrelated DistinguishedAffineCovers relation because the source model identified a parameterized fibre and its unparameterized catalogue by the same class. An inspection representation manufactured a false self-edge. This makes exact category parameters, actual selected fibres and morphism occurrences indispensable to generic interpretation and its diagnostics.

##### 10.3 The independent acceptance bank accumulated unresolved execution, then lost its single terminal-session work unit

The [sage-extensions #228 architecture-remediation aggregate](https://github.com/dzackgarza/sage-extensions/issues/228) illustrates how source-only closures preserved enormous banks of unexecuted assertions for later verification. [#229 core usability](https://github.com/dzackgarza/sage-extensions/issues/229) records concrete original localization, residue, scalar action, exact comparison and universal-map cases; [#230 constructor discovery](https://github.com/dzackgarza/sage-extensions/issues/230) preserves the actual public-constructor/query obligation. These records are not proof of execution, but preserve the mathematical questions that later work must answer.

[#238 terminal session](https://github.com/dzackgarza/sage-extensions/issues/238) retained the actual frozen public-language verification, import/graph inspection, research notebook and complete mathematical assertions, including exact Mor rejection and continuation. Its transferred comments explicitly distinguish compilation/AST checks from unrun Sage specimens. Its [November 5 closure explanation](https://github.com/dzackgarza/sage-extensions/issues/238#issuecomment-6668534992) states that a session is not a work unit; the actual needs are separate work units whose acceptance is running them. Thus closure of the aggregate session must not be read as execution of the deferred bank. This supplies additional context for the November 6 reversal of DEV-58. The historical grouped proof bank was an effect of suspended feedback; the correct unit is the actual delivered mathematical capability and its full evidence, not a record awaiting a final generic verification session.

The [engine-wiring audit #222](https://github.com/dzackgarza/sage-extensions/issues/222) also makes a crucial distinction repeatedly missed in the earlier architecture: enumeration is a selected presentation, not a definition of membership. A filtered set retains its universe and predicate; a ranking cache is not its membership decision procedure. When equality of two indexed-family labels is undecided, cache reuse must not turn uncertainty into a proof of inequality or a generic exception. This is another source-level reason to separate mathematical semantics, selected presentation and computation.

##### 10.4 A failing central verification workflow was removed rather than repaired

[sage-categories #56, November 27](https://github.com/dzackgarza/sage-categories/issues/56) records actual QC-doctor failure on a dependency PR due to pre-existing workflow/recipe/suppression defects, with identical affected source at PR base and head. Its [subsequent source audit](https://github.com/dzackgarza/sage-categories/issues/56#issuecomment-7385476695) identifies the more serious later disposition: PR #55 was merged, but the entire review workflow caller and then its template were removed. The original requirement was restoration of an actual passing PR check, explicitly without disabling or weakening it. Deleting the caller is not evidence of a repaired check. This is distinct from the custodian blocking its own repair: a verification mechanism can also disappear while the underlying obligation survives. No present branch-protection or current check status is inferred from this dated report.

##### 10.5 Specific research-level examples demonstrate why the actual chosen construction matters

The October [toric base-change complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#toric-scalar-base-change-drops-the-toric-construction-data) documents loss of the fan and selected polarization because a generic glued-scheme branch intercepted toric schemes before their specific defining construction. The actual base-change construction should retain that data over the target ring, together with the actual comparison/projection maps. The source observation was not an executed failure under the historical suspension. The [singular-cohomology complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#integral_singular_cohomology-names-two-spaces-on-schemes) exposes an even more direct ontology error: the same inherited name meant cohomology of the Zariski space on some schemes and of the complex analytic space on others. The latter is the composite through actual analytification along the appropriate embedding, not a differently implemented version of the former.

The [lattice-dispatch complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#semantic-lattice-dispatch-must-retain-the-represented-orbit-flag-and-sign-data) identifies different mathematically valid consumers confused with computational specializations: all integral norm-zero vector orbits versus primitive null classes; an actual integral flag completion versus choosing an arbitrary independent basis vector; and a sign-normalized hyperbolic engine computation versus the original formed lattice and its returned wall roots. The primitive vector $2e_1+3e_2$ in a rank-two integral plane cannot be completed by either standard basis vector: the two determinants are $-3$ and $2$, so neither spans the full lattice. An integral complement exists, but must be obtained from the actual primitive inclusion and suitable integral construction. The October 18 spacelike primitive-marking failure is separately recorded as executed; the source review distinguishes the specialized cone algorithm's limits from a more general available OSCAR computation whose loading exceeded that host's test budget. These records connect the generic retained-data requirement to the original actual research, rather than making it only an internal kernel concern.

##### 10.6 Recovery of historical records must account for the actual already-existing owners

The new authenticated source discovery establishes more than inaccessible archive names. The public [formal reconciliation #252](https://github.com/dzackgarza/lean-categories/issues/252) and [computational reconciliation #664](https://github.com/dzackgarza/sage-extensions/issues/664) already identify exact pinned standalone trees, the relevant public mathematical obligations and a residual dependency investigation. They report 341 category-specification blobs, 340 matching paths in the lattice-research corpus, 296 byte-identical. Those are attributed historical comparison counts, not a declaration-by-declaration parity result. Do not create duplicate mathematical queues for the already assigned valid definitions, actual computations and independent acceptance. In particular [sage-extensions #109](https://github.com/dzackgarza/sage-extensions/issues/109) owns genuine FGP/PID-general torsion/free parts, presentation and morphism computations; the old audit's demand for shorter native code cannot narrow that owner's mathematical contract.

[#17's earlier closing comment](https://github.com/dzackgarza/cas-dsl/issues/17#issuecomment-7556125967) assumed existing formal and computational owners established that no separate unique CAS requirement existed. [Its explicit correction](https://github.com/dzackgarza/cas-dsl/issues/17#issuecomment-7559319731) distinguishes coverage of already identified requirements from complete reconciliation of additional fixtures or open obligations. This is itself another historical example of a closure-by-disposition inference, corrected in the same thread. The archived source issue links and existing acceptance owners remain the actual source of work. The historical record neither closes #17 nor proposes wholesale additional migration based solely on the existence of old files.


