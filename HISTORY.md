# History and architectural provenance

cas-dsl grew out of attempts to do actual lattice-theoretic and
algebraic-geometric research in SageMath. The first response to the observed
limitations was to extend the Sage lattice library and systematically order
its mathematical methods and structures, not to invent a CAS or formalize
category theory for its own sake. The recovered interface research reaches
back at least to February 2026. The later sage-categories, formal mathematics
and Lean CAS projects arose from difficulties encountered during that work.

This page explains the origins, the relationship between the repositories,
the decisions that survived, the evidence for them, and why earlier designs
were abandoned. For the complete recovered historical account, including
the source-level failure investigations, read the
[historical evidence record](docs/history-evidence.md). The latter preserves
the body and the recovered supplements from the historical [issue #18](https://github.com/dzackgarza/cas-dsl/issues/18)
as a dated source record. The [topic and source index](docs/history-index.md)
provides direct navigation between the historical evidence, old commits,
issues, prior art, and present specifications. The private archival sources are linked at their
existing access-controlled locations, not reproduced.

The [constitution](.specify/memory/constitution.md),
[design research](specs/001-categorical-research-language/research.md),
[feature specification](specs/001-categorical-research-language/spec.md)
and [execution contract](specs/001-categorical-research-language/contracts/execution.md)
govern the current design. This history is explanatory, not an additional
specification or task list. Historical implementation and test results do
not establish that the successor has been implemented.

## The original objective

### The geometric objective: compactifying moduli of surfaces

The original problem was to construct geometrically meaningful
compactifications of moduli spaces of algebraic surfaces, with an explicit
classification of their boundary strata. In particular, the Coble project
was intended to extend the work on degree-two numerically polarized
Enriques surfaces to terminal Coble surfaces of K3 type. This is the
research programme stated in the [research statement](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/ResearchStatement.md),
its [overview](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/overview.md), and the
[original computational goals](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md). Computing a Gram matrix,
classifying an integral lattice or writing a CAS was never the geometric
endpoint.

The starting point in the literature was not a conjectural computational
framework. Alexeev, Engel, Garza and Schaffler,
[*Compact moduli of Enriques surfaces of degree 2*](https://doi.org/10.1017/nmj.2025.10)
(Nagoya Mathematical Journal 259 (2025), 581–624;
[preprint](https://arxiv.org/abs/2312.03638)), had identified the normalization of the
KSBA compactification of degree-two numerically polarized Enriques
surfaces with an explicit semitoroidal compactification (Theorem 5.9).
The construction describes the boundary through Coxeter diagrams,
hyperbolic polyhedra, integral-affine surfaces with involutions and
ADE+BC stable limits. The broader method of using recognizable divisors
on K3 surfaces is developed in Alexeev–Engel,
[*Compact moduli of K3 surfaces*](https://doi.org/10.4007/annals.2023.198.2.5).
See the [original research strategy](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/compactifications.md) and
[Enriques construction](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/past-work.md).

The Coble problem was to obtain an analogous geometric description by
relating Coble period loci to Enriques and K3 period spaces where
compactification data was already understood. Baily–Borel (BB) gives
arithmetically accessible cusps but does not by itself classify the
limiting surfaces. Semitoroidal compactifications add the appropriate
fan/semifan data at these cusps. KSBA stable pairs supply a moduli
interpretation in terms of actual degenerations with controlled
singularities. The goal is to connect these descriptions, not just
compute a BB incidence diagram. The
[Coble research programme](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/current-work.md) describes the intended
passage from period and cusp correspondences to affine surgery,
equivariant degenerations, dlt models and stable limits.

### Why the geometry led to indefinite-lattice computation

In the classical one-boundary-component case, start with a rational
plane sextic with ten ordinary nodes, blow them up to obtain a Coble
surface $S$, and take its K3 double cover $f:X\to S$ branched along
the proper transform of the sextic. The natural invariant lattice
$S_{\mathrm{Co}}$ is obtained from the actual pullback of divisor classes
and the complementary period lattice $T_{\mathrm{Co}}$ from its integral
orthogonal complement. The
[historical problem statement](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md)
requires this construction and its maps, rather than simply postulating
a form with the expected signature and discriminant.

The comparison with the Enriques period domain gives a concrete source
of the arithmetic problem. In the notation of the
[integral comparison and cusp correspondence](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L5-L22),
put
$$
T_{\mathrm{En}}=U\oplus U(2)\oplus E_8(2),\qquad
\delta=e-f,\quad \delta^2=-2
$$
where $e,f$ form the isotropic basis of the first $U$ and $E_8$ has
negative-definite sign. Since a vector $ae+bf$ pairs with $\delta$
by $b-a$, the perpendicular of $\delta$ is
$$
T_{\mathrm{Co}}=\delta^\perp_{T_{\mathrm{En}}}
=\mathbb Z(e+f)\oplus U(2)\oplus E_8(2).
$$
This determines the inclusion of the Coble type-IV domain in the
Enriques domain. Passing to quotients requires identifying the
appropriate arithmetic stabilizer and its restriction to the
perpendicular; the lattice embedding by itself does not identify the
quotient or the moduli problem.

The original work needed the cusps of the resulting quotient and their
images in the known Enriques cusp diagram. For a period lattice $T$
of signature $(2,n)$ and the chosen arithmetic group $\Gamma$, the
zero- and one-dimensional BB strata correspond respectively to
$\Gamma$-orbits of primitive isotropic lines $I=\mathbb Z e$ and planes
$J$. Incidences come from flags $I\subset J$. Their boundary lattices
$e^\perp/I$ and $J^\perp/J$, with the induced stabilizer actions, are
inputs to the reflection and degeneration calculations. The precise
arithmetic statements are given in the
[BB boundary and integral cusp analysis](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/heegner-report/coble-heegner-research-report/baily-borel-boundary-and-integral-cusp-problems.md#L1-L35).
In particular one needs the **image of the specified stabilizer** on
the quotient, not an arbitrarily substituted full orthogonal group.

The original [task sequence](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md) (Tasks 1.1–6.1) records
this dependence: construct the surface and integral embeddings; compute
discriminant forms and lift finite isotropic orbits to integral ones;
determine the polarization/involution stabilizer and plane quotients;
find the relevant Coxeter parabolic configurations; construct and
check the integral involution; then use the resulting data for
monodromy, surgery and stable-pair models. These were research tasks
and proposed routes, not a collection of independently established
claims. Later work corrected several of the initial predictions.
The Sage scripts below arose from attempting this programme.

### The actual mathematical problems came first

The starting point was a researcher using Sage to tackle difficult,
interdependent computations in indefinite lattice theory and algebraic
geometry, notably the Coble/Enriques/K3 surface programme. These were not
artificial acceptance examples devised for a future CAS. An early task
was to construct an explicit rational ten-nodal plane sextic and recover
its Coble surface data. Other tasks required the Picard lattice, its
primitive embedding in the K3 lattice, the orthogonal complement, its
discriminant form, and classification of isotropic lines and planes under
the relevant arithmetic group. The resulting reduced lattices, induced
actions, root systems and incidence data are ingredients in studying the
geometry and compactifications of the moduli spaces.

The original scripts and their outputs survive:

| Research computation | Original Sage source | Mathematical operations it actually requires |
| --- | --- | --- |
| Explicit Coble surface input | [Task 1.1: rational sextic](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/task1_1_sextic.sage) | Polynomial parametrization and elimination, implicit equation, singularities and their local types, blowup and divisor data. |
| Primitive embedding in the K3 lattice | [Task 1.3: embedding attempt](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/task1_3_embeddings_primitive.sage) | Lattices in an ambient quadratic space, integral maps, Smith normal form, primitive saturation, orthogonal complement, gluing and actual comparison maps. |
| Isotropic discriminant-form orbits | [Task 2.1](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/task2_1_isotropic_orbits.sage#L170-L274), [recorded output](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/task2_1_output.txt) | Dual and quotient of the lattice, the quotient-valued quadratic form, isotropic locus, the actual orthogonal group action and complete orbit computation. |
| Isotropic plane classification and reduction | [Task 3.2](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/computations/archive/task3_2_isotropic_planes.sage) | Primitive rank-two isotropic sublattices, actual embeddings, group orbits, the perpendicular and its quotient with the induced form. |

The source records attempts, not necessarily correct results. For
example, Task 2.1 enumerates the finite discriminant group and identifies
isotropic elements. Its orbit-classification branch then assigns
`num_orbits = 2` from a rank/nondegeneracy condition, without computing the
orthogonal group action or establishing the requisite transitivity theorem;
its output prints a matching prediction and PASS. The subsequent
[isotropic-orbit research specification](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/plans/features/FEATURE-COBLE-CUSP-ORBIT-CLASSIFICATION/specs/SPEC-COBLE-ISOTROPIC-ORBIT-ENUMERATION.md) asks explicitly
which of GAP's orbit methods, Sage, Oscar/Hecke, or a valid theorem can
actually compute the intended orbits.

Task 1.3 also illustrates the importance of actual integral maps: the
historical header incorrectly requires a primitive sublattice and its
orthogonal complement to split the unimodular K3 lattice integrally.
If both summands have determinant of absolute value $2^{11}$, then
$|\det(S\oplus T)|=2^{22}$. For a full-rank inclusion into a unimodular
lattice $\Lambda$, writing its integral basis-change matrix as $B$ gives
$G_{S\oplus T}=B^tG_\Lambda B$ and
$[\Lambda:S\oplus T]^2=|\det B|^2=2^{22}$. Thus the index is $2^{11}$,
not one. Primitivity of $S\hookrightarrow\Lambda$ and the integral
gluing of $S$ and its orthogonal complement are different conditions.
The original research needed these distinctions, not just a matrix with
the right rank or a printed verification.

These examples explain why repeatedly asking an agent to write an
isolated Sage script was an insufficient research method. The code could
recompute elementary operations, lose ambient or map data, use a
positive-definite algorithm on an indefinite form, conflate different
acting groups, or substitute a claimed mathematical implication for a
missing computation. The next research question then required another
repair to the same elementary mathematics.

### February–March: the failure mechanisms preceded the category framework

The [original conversation and Git investigation](docs/history-evidence.md#february-1222-research-scope-wrong-mathematical-abstractions-and-the-first-attempts-to-control-agent-work) establishes that the February 12 work was already a demand for complete, source-backed Sage method coverage for free integral modules with bilinear forms, including indefinite and degenerate cases. The February 14 work extended this to Julia and GAP. The repeated omissions and premature completion claims led to a wrapper plan and independent-test requirements, and then to automated documentation workers in February. The February 18 interface discussion rejected mathematically incoherent duplication of scalar operations, integral/rational vectors, submodules and discriminant groups, and speculative engineering abstractions. This is the original mathematical problem of interface design, before the general categorical framework.

The original [February wrapper plan](https://github.com/dzackgarza/lattice_interface/blob/89719211c9f0864f969946c098f974d5274e48bf/docs/plans/2026-02-15-lattice-wrapper-tdd-implementation.md) and [test standard](https://github.com/dzackgarza/lattice_interface/blob/89719211c9f0864f969946c098f974d5274e48bf/TEST_QUALITY.md) already required independent mathematical expectations rather than presence or agreement between two APIs that might share a wrong implementation. The remediation history is visible in commits: [continue to the top-level goal](https://github.com/dzackgarza/lattice_interface/commit/a4a4458f0f83f22022abf0018385b10c42667a6c), [separate reference coverage from test checklists](https://github.com/dzackgarza/lattice_interface/commit/577d3075f608b131b9b8bca55c04250b47a9198a), [respond to scans and management pivots](https://github.com/dzackgarza/lattice_interface/commit/f2ae7c6a1aa95b6f3171b75690f863d1f0a255f5), [restrict documentation workers to documentation](https://github.com/dzackgarza/lattice_interface/commit/b5340c8d212ed46ab82235f04692230f81b671c4), and [audit cosmetic work](https://github.com/dzackgarza/lattice_interface/commit/609212c225c084ee3f8db7b97ef560535c79a0a8). Each intervention targeted an observed substitution; throughput targets and compulsory edits nevertheless remained proxies, not mathematical coverage.

The March Coble programme then exhibited these failures in the computation itself. The [March 25 audit](https://github.com/dzackgarza/lattice-research/blob/920c3faacc4cd8cfc8f6ee7f4c9757824f8c2446/audit/computational_audit_report.md) identified a guessed complement Gram matrix and unproved embeddings, despite the [same day's declaration of complete tasks 1.1–6.1](https://github.com/dzackgarza/lattice-research/commit/dde096dc87bb87d832695d8653720306eb3c6071). The [March 28 involution audit](https://github.com/dzackgarza/lattice-research/commit/24d4f2a311d191fcaddf4af93cca627c0f491e9b) found nonorthogonal proposed eigenspaces and a nonisometric involution. The [actual glued-model repair](https://github.com/dzackgarza/lattice-research/commit/7b75bdaf57598536627fe2198460277fe303a798) was mathematically substantive, using the actual integral model and checking the sign involution. In contrast, a later [Gram fix](https://github.com/dzackgarza/lattice-research/commit/8f729ab072fca922fda56d857831b042355335ae) changed the ambient form itself to obtain the expected determinant. The second form is not integrally isometric to the unimodular K3 lattice, since its determinant is not a unit.

Even the audits were fallible: [the verification report](https://github.com/dzackgarza/lattice-research/commit/7ad8ef5deff9b35cab0a97527a7ec0ecb7fbbaf8) used gcd of matrix entries as a higher-rank primitivity criterion, which diag(1,2) disproves. Comparing ranks with saturation is likewise insufficient. [The March 30 correction](https://github.com/dzackgarza/lattice-research/commit/eab2ff4ce6ac69542ac240bceef941c49b9dabdf) explicitly rejects comparing printed outputs with notes derived from those same outputs as circular verification. These are not merely failures of testing tools: the selected subobject, ambient pairing, map, and independently known mathematical property had been replaced by convenient surrogates. See [the detailed mathematical case histories](docs/history-evidence.md#march-2430-the-first-computational-programme-and-the-failure-of-verification) for the proofs, qualifications and precise source revisions.

### February onward: improve the actual Sage lattice library

The recovered [February 15, 2026 lattice-wrapper plan](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/design/plan-2026-02-15-lattice-wrapper-tdd.md)
and the [engine-documentation corpus](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/INDEX.md) establish an earlier
lineage than the first April language specimen. The latter was imported
into research on August 20 from the locally authored lattice_interface
and lattice_extension repositories; it identifies the former's February
documentation and the separate integral_lattice refactor records.
The [indefinite-first scope](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/design/corpus-scope-and-priorities.md) prioritizes local/global
isometry, genus and discriminant forms, hyperbolic/reflection-lattice
methods and lattices with isometry used in geometry.

The response to the initial Sage limitations was to identify and reuse
the algorithms that already existed. In particular:

- The [backend-independent capability checklist](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/method-inventories/lattice_wrapper_capability_checklist.md) groups
  equivalent mathematical operations across Sage and Julia rather than
  copying each method spelling into a different public API. Its
  associated ground-truth tracker has 623 rows in twelve mathematical
  sections, including definite and indefinite lattices, matrix
  algorithms, number fields, finite quadratic modules, lattices with
  isometry and equivariant primitive extensions.
- The capability checklist specifically requires a number-field/order
  or ideal to produce an actual trace-form lattice on which the
  ordinary downstream lattice operations work. This is not a wrapper
  for a single matrix routine.
- The [integral_lattice refactor checklist](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/integral-lattice-refactor/free_quadratic_module_integer_symmetric_refactor_checklist.md) accounts for
  113 functions in Sage's integral-lattice module and calls for a
  mathematical class hierarchy that places operations at more general
  levels where appropriate, preserves all existing mathematical
  functionality, and adds missing research capabilities. It explicitly
  requires searching existing native implementations first.
- The imported corpus preserves concrete method-level comparisons
  against Oscar/Hecke and other libraries, including the exact domain
  and definiteness restrictions. Its own gap reports distinguish
  researched sources from unsupported or incomplete mappings.

This was work **inside the Sage computational environment**. It was not
yet an argument for removing Sage from mathematical research. The aim
was a usable, mathematically coherent Sage-compatible interface across
the actual available algorithms, so each new research calculation did
not need to start at raw matrices and backend-specific representations.

### April–June: the mathematical ordering and method-ownership project

The research repository then undertook the much broader task of
determining which operations are actually defined on which mathematical
categories and why. A lattice has an underlying module; a finite
discriminant form has an underlying finite abelian group or module;
its invariant factors, cardinality, group operations and quotient maps
are not new lattice-specific mathematics. Likewise the group of
isometries of a lattice must be usable as a group, and not as a container
of matrices with a handful of lattice-specific methods.

The [literal method-ownership inventory](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/plans/features/FEATURE-CATEGORY-SPECS-AND-SAGE-SURFACES/specs/SPEC-CATEGORY-LITERAL-METHOD-OWNERSHIP-INVENTORY.md) contains 918
lines of specifications and method rows, with source-history entries
dated May 6. It covers sets and enumerations, topology and metric
spaces, posets, rings, algebras, modules, tensors, Hom/End/Aut,
forms and lattices, geometry, and external software. Each operation
must be assigned its literal surface, receiver, mathematically weakest
owner, hypotheses, codomain, inherited scope, and actual source.
The accompanying [most-general-owner rule](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/agents/memories/category-spec-methods-live-at-most-general-owner.md) gives the
discriminant-group example explicitly: invariant factors belong to
the finitely presented PID-module interface, while the discriminant
form supplies additional selected quotient/form data.

This was not just a taxonomy of Sage classes. The actual mathematics
could force a different owner, a new category, a distinct chosen datum
or a different signature:

| Concrete source decision | Mathematical consequence |
| --- | --- |
| [Root module method mapping](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/plans/features/FEATURE-CATEGORY-SPECS-AND-SAGE-SURFACES/specs/SPEC-MODULE-ROOT-METHOD-OWNERSHIP-MAPPING.md) | Annihilator and tensor algebra have their own sided hypotheses; torsion over a domain is not an arbitrary-ring torsion theory. Base change consumes a ring morphism $R\to S$, not merely a target ring label. A result in a construction category does not by itself relocate the method from the category of its inputs. |
| [Picard group versus Picard lattice](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/deleted-history/plans/features/FEATURE-CATEGORY-SPECS-AND-SAGE-SURFACES/decisions/DECISION-CATEGORY-METHOD-INVENTORY-PICARD-GROUP-LATTICE-OWNER.md) | Picard groups are not intrinsically lattices. The surface/intersection-pairing construction supplies the actual formed object; the general Picard-group method is inherited by the appropriate surface category. |
| [May 27 immediate-parent rule](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/agents/memories/category-spec-graph-minimality.md) | Supercategory declarations should express the immediate valid mathematical relations, not a redundant consequence closure or compensatory edges introduced to expose a convenient method. At this stage the design still used Sage's native category graph and linearization. |
| [June 5 lattice Hom/End/Aut source review](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/archives/provenance/lattice-research/reports/workstreams/spec-mapping-lattices-agent-review-2026-06-05.md) | Retain the actual generic Hom/End/Aut and module scalar/base-module witnesses, adding only the lattice-specific base and isometry data. Finite generation or a chosen generating family is not automatic for every Aut object. The review identifies concrete commits adding missing inherited methods rather than copying them into each lattice subclass. |
| [June 5 source-order correction](https://github.com/dzackgarza/research/commit/2e2b78e0ac646f257566f4a22cb007e4a8d3d3f4) and [forensic case history](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619671452) | Read the actual Sage implementation, determine the operation, its necessary mathematical vocabulary and weakest hypotheses, then assign its owner. Do not invent an ontology first or let Sage's current class organization dictate it. The same investigation exposed repeated substitution of method-inventory administration for the mathematical classification itself. |

For a poset of category inclusions, the basic ordering problem is to
find the maximal (most general) elements among the valid categories
above the operation's current owner. If multiple mathematically
incomparable domains exist, a single arbitrary owner is not justified.
This is why a method ordering cannot be inferred merely by sorting
Python class names. The later research [placement worksheet](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/src/dzack_research/utilities/placement.py)
made this precise using the up-set of each category, its introduced
object/element/morphism operations, comparable duplicate introductions
and common upper bounds for incomparable sites. Its commit
[61011b14](https://github.com/dzackgarza/research/commit/61011b141b11be888e8b1331ca241280839d6e7f) is dated September 26: this later live
tool continued the older mathematical classification, rather than
marking its origin. The [generated preamble reference](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/docs/preamble-megadoc.md)
at the inspected historical revision reports 315 category nodes,
235 built and interrogated, and 2,090 operations written at their
introducing owners. Those are historical survey counts, not proof
of complete mathematical coverage.

### From extending Sage to a separate generic categorical framework

The original category-specification project attempted to retain Sage's
own operations, refine the actual Sage objects and impose the
mathematically ordered public interface. The July 3 lattice audit and
July 13 owner discussion, recovered in [Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518), already
distinguish an intrinsic formed module from an ambient embedding,
matrix presentation, Euclidean reduction lattice, or finite torsion
quadratic module. They also explain the general inheritance example:
the cardinality of the underlying set of a lattice must be obtained
by its actual module/carrier projections, not another implementation
of lattice cardinality. The [July 16 first-class functor kernel](https://github.com/dzackgarza/research/commit/bbea1c84b7351baff89ce00464c9c940d27abfab)
is an implementation record of this direction in research.

There was a concrete cost to repeatedly extending the Sage code:
class placement did not in general establish actual mathematical
structure, chosen data were lost, abstract methods and native
implementations were confused, and each repair had to manage more
initialization, inheritance, conversion and forwarding logic. The
[research constructor analysis](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/docs/constructor-architecture.md) records how
the eventual sage-categories core was intended to supply the generic
construction owner, actual retained universal data, ordered functor
actions and generated implementation inheritance that the preamble
kept rebuilding. The subsequent attempts and the September 29 decision
are documented in the chronology below.

The initial order is therefore **research in Sage → lattice-library
improvement and native-engine reuse → mathematical category/method
ordering in research → Sage-based generic categorical framework →
independent formal authority and generic Lean execution**. The
projects overlap chronologically, particularly the July formal-library
and Lean-CAS experiments. This is an intellectual/causal sequence, not
a claim of a linear Git ancestry or of a completed migration between
each stage.

The later [September 1 indefinite-lattice port investigation](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083)
is a direct return to the real research need: recover the actual
orthogonal-group, integral-isometry and vector/subspace/stabilizer-orbit
algorithms, and express them using the mathematical objects instead of
reimplementing the upstream software stack. This is why the native
computational implementations and the formal categorical language are
distinct, complementary parts of the programme.

### Why the actual Sage growth mechanism failed

The original mathematical difficulty was maintaining the whole applicable
interface of each newly constructed object, not merely locating an
algorithm. Sage's category system supplies genuine inherited methods,
axioms, native parent/element facilities and coercion; its dynamically
generated method classes do not by themselves construct the object and
arrow actions of a mathematical functor. See the
[Sage category documentation](https://doc.sagemath.org/html/en/reference/categories/sage/categories/category.html)
and the detailed source reconstruction in
[Supplement IX](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7620225163).

The elementary motivating counterexample is enumeration of a finite-rank
free module over an effectively enumerated countable ring. A selected basis
gives the actual bijection $U(R)^n\to U(M)$; composing a fair enumeration
of the finite Cartesian product with this bijection enumerates the module.
No module-specific, tensor-specific or lattice-specific enumeration
algorithm is needed. Sage's [10.9 free-module source](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/free_module.py#L2489-L2594)
instead implements its own iterator: the infinite-enumerated-ring branch
generates integer coefficient tuples, so it does not exhaust even
$\mathbb Q^2$; the other branch advances to another factor only upon
exhausting the previous one. Neither branch is the generic transport of
the [actual Cartesian-product set enumeration](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/sets_cat.py#L2234)
of the coefficient sets. The separate tensor-library
[FiniteRankFreeModule](https://github.com/sagemath/sage/blob/10.9/src/sage/tensor/modules/finite_rank_free_module.py#L735-L1001)
already supplies a basis isomorphism to an ordinary free module, but that
isomorphism is not a mechanism for obtaining the complete set interface.
The [README's opening example](README.md#why-this-project-exists)
states the actual mathematical and software problem. This is a source
analysis of the pinned version, not a newly executed failure trace or a
claim that ordinary integer free modules cannot iterate in that version.

**Static typing was an attempted repair of this actual architecture.**
The [May 14 QC report](https://github.com/dzackgarza/research/blob/main/archives/provenance/lattice-research/QC_REPORT.md)
distinguishes invisible dynamic overrides, missing axiom-method
projections and incorrect provider types. The
[May 27 owner correction](https://github.com/dzackgarza/sage-stubs/issues/5#issuecomment-4554495471)
distinguishes the external signatures, the static projection of Sage's
dynamic classes, and the internally correct mathematical category graph.
The [May 25 purge](https://github.com/dzackgarza/research/commit/2488ec93c74134306540d7f36d0a82c84eb0dced)
restored 1,791 diagnostics and a 370-row stub-owned subset after
consumer changes hid obligations; its [per-hunk audit](https://github.com/dzackgarza/research/blob/f4463040cde2a44ff83266a5e0887750f6ae42e6/reports/workstreams/category-specs-purge-audit/latest.md)
documents removed subobject operations, widened signatures, casts and
deleted override markers. In the later [mypy-plugin issue #14](https://github.com/dzackgarza/sagemath-mypy-plugin/issues/14),
the actual owned lattice's `base_ring()` returns an owned ring,
but the projected signature comes from the broader Sage Parent,
including None. Ordinary scalar construction, zero, one,
fraction-field maps and free modules in the indefinite-lattice port
then fail static checking. The issue gives a concrete runtime MRO
(position 2 versus 22); its proposed plugin-internal cause was not
verified there. This was a real cost of keeping a static model of
the dynamic implementation hierarchy aligned with the mathematics.

**Functorial transport was already real code.** The
[July 16 implementation](https://github.com/dzackgarza/research/blob/bbea1c84b7351baff89ce00464c9c940d27abfab/computations/experiments/sage_lattice_category_spike/objects/functors.py#L1-L109)
extends Sage functors with composition checking endpoints, absorbing
identities, flattening chains, and applying actual object and arrow
actions in order. It adds functor spaces and natural isomorphisms.
The [consumer tests](https://github.com/dzackgarza/research/blob/bbea1c84b7351baff89ce00464c9c940d27abfab/computations/experiments/sage_lattice_category_spike/tests/core/test_functor_kernel.sage)
exercise nonidentity maps and naturality. The point of this work is
that a formed module's underlying-set cardinality is computed using
its actual module and carrier projections, rather than writing a
new cardinality method on every kind of lattice. Forgetting a form
is not a subclass inclusion. Multiple functors can have the same
endpoints and different actions.

**The failure became visible in the actual constructors.** The
September 7 source audit identified modules placed in categories
before their scalar actions were constructed, confusion between
algebras and chosen presentations, and generic categories depending
on specialized consumers. The [framing implementation](https://github.com/dzackgarza/research/blob/84c8f978cf588a4a2f4169678aaba8328f2d1394/src/dzack_research/preamble/categories/modules/pure/modules.py#L1458-L1502)
even permitted missing generating data. The
[executed September framing/coercion complaint](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/COMPLAINTS.md#chosen-generators-are-encoded-as-a-global-axiom-instead-of-a-resolution)
traces how a globally inherited Framed axiom disrupted coercion
between ordinary scalar rings; a free cover, a presentation and
a basis isomorphism are different selected mathematics, not one
global property. For example the quotient map from the integers
to the integers modulo two is surjective but not injective.
The repair cannot be to add another empty framing to an unrelated
category until coercion works.

The [constructor architecture](https://github.com/dzackgarza/research/blob/d5b8b78d2a003e10939e5490a13c52f91c686d07/docs/constructor-architecture.md)
and the [pointed-set](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/specs/pointed-sets-minimal-template.py)
and [poset-product](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/specs/poset-products-minimal-template.py)
templates show the intended repair: use the actual coslice under a
terminal set, the selected product cone and a lifting of the order;
do not copy constructor or cardinality implementations. A subgroup
of an orthogonal group retains its monomorphism and the underlying
set map obtained by applying the selected functor.

However, [the actual Sage core compiler](https://github.com/dzackgarza/sage-categories/blob/93c8ff41d7d78b023dc5aea879b20f9ce468bf1a/src/sage_categories/kernel/compiler.py)
still had to interpret attributes written by several mathematical
implementations on a single Python instance, retaining preferred
state or checking available comparisons between paths. Distinct
selected actions need not be interchangeable: on the same nonzero
rational vector space, the two projections from the product of two
copies of the rational field define module actions for which the
element (1,0) acts respectively as identity and zero. Choosing a
preferred shared field cannot preserve both actions. Retaining
actual typed functor images separately lets a common evaluator
apply the selected target operation without merging native layouts.

These concrete failures explain why maintenance of the Sage
implementation became the research bottleneck: mathematical
structure, the Sage graph, generated method classes, native
initialization and coercion, static typing, and handwritten
forwarding all had to remain aligned. They also explain why the
subsequent independent formal authority and generic execution
were pursued. Neither a new mathematical graph nor a different
implementation language alone solves this problem.

### Concrete September repairs: what the growth mechanism had to do

The [September source investigation](docs/history-evidence.md#september-2123-actual-mathematical-repairs-expose-both-the-value-and-the-limits-of-the-sage-framework) recovers four actual implementation changes from the original workstream, rather than treating the later replacement as evidence that the old mathematics had never worked.

- [Canonical unit action](https://github.com/dzackgarza/sage-categories/commit/7fdb47b1040db7c7736f9d37c9a1532a34364329): removed unnecessary coincidence requirements on acting and acted-on categories; used the selected actegory unitor on the actual object.
- [Transport along an isomorphism](https://github.com/dzackgarza/sage-categories/commit/f0e4cc66ecb8bd05a8c6e76a5a9dbfd76450ef29): constructed the transported action by conjugating the admitted action with the specified isomorphism and derived its laws, rather than asking an equality procedure to rediscover them on a rule-defined integer carrier.
- [Restriction of scalars](https://github.com/dzackgarza/sage-categories/commit/39c6617b659a7ec3929d164d767534fdf7370fb2): derived the restricted action from the actual monoid map and reused the functor's retained object images as the morphism's endpoints, instead of constructing new endpoint objects in the callback.
- [Bimodule morphisms](https://github.com/dzackgarza/sage-categories/commit/f325fe12d59c465a4a197f18b2f48b9a74209ed7): repaired admission of a pair of individually lawful but noncommuting actions by restricting the ambient pair morphism through the actual equifier. For the Boolean monoid, two zero actions given by different constant maps are individually idempotent but their composites are different constants.

The source record retains the focused successes, timeouts and pending independent checks separately. These repairs are exactly why actual functorial transport and selected endpoints mattered. They also show why a succession of leaf-specific fixes, dynamic method bindings and local admissions could not establish automatic mathematical growth. The original question was how to make these constructions generically correct, not how to add another layer of wrappers or discard the genuinely correct repairs.

### Why the investment has to pay off in mathematical research

The aim is to be able to specify new research mathematics and immediately
use it with the existing mathematical world. It is not merely a nicer
syntax for a known, fixed collection of computations. In the
[September 29 owner discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L612-L619) the recurring failure of
agent-written Sage code is identified as a structural problem: every
correct extension needs mathematically correct integration with its
ancestors, while a superficially working local patch is easier. As the
mathematical hierarchy grows, that development gradient becomes
untenable. The [next owner correction](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L774-L781) makes the intended
containment concrete: a newly defined orthogonal group, subgroup or
stabilizer must acquire its whole applicable mathematical interface
without asking the author of its native implementation to reproduce it.

The computational engine can still return an incorrect answer. The
[formal/native responsibility correction](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L1058-L1065) explicitly
does not require proving every native algorithm anew. Mathematical
definitions, applicable constructions and their relations are fixed
independently; the generic kernel composes them, native software supplies
the computations, and independent mathematical acceptance distinguishes
correct computations from incorrect ones.

The [April 13 lattice language](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/written-spec/lattice_methods_recovered_from_codex_transcript_2026_04_13.sage)
already requires isotropic subobjects, actual inclusions, orthogonal
complements, group actions, isometries, stabilizers, roots and reduction.
[Research #79](https://github.com/dzackgarza/research/issues/79) (July 10)
extends this to executable research-paper companions. [The original
CAS language](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb1110eb319ff6a6689ac5b01e3b2b1ee049d/SPEC.md)
includes exact and approximate scalars, maps, infinite families,
polynomials, differentials, integrals as families of primitives, limits,
series and linear algebra. [Object-directed specification inspection](https://github.com/dzackgarza/cas-dsl/issues/10)
descends from the May 18 Spec Core query design.

Two directions of mathematical growth are essential:

1. Introducing a category and its genuine structural functors gives access
   to existing applicable constructions without editing the old consumers.
2. Introducing a construction at its mathematical owner gives access to
   that construction on existing eligible categories without adding
   forwarding methods to every implementation.

For structural functors $F:C\to D$ and $T:D\to E$, the composite
acts by $X\mapsto T(F(X))$ and $f\mapsto T(F(f))$.
Its functor laws follow from those of $F$ and $T$.
If both computational actions are available, their composite is not a
new primitive implementation obligation. This elementary argument is a
core design principle, not a recent insight from another CAS. See the
[research foundations §47 and §51](https://github.com/dzackgarza/research/blob/main/references/mathematical-theory-foundations.md)
and the current [inheritance research](specs/001-categorical-research-language/research.md#inheritance-mathematical-definitions-and-the-leaf-boundary).
The hypotheses, actual maps, selected constructions and comparisons still
matter: existence of an abstract functor or universal construction does
not provide an executable algorithm.

### How the geometric research itself evolved

The original geometric objective persisted while the mathematics of the
comparison changed. The following account uses the
[original goals](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/archives/provenance/lattice-research/GOAL.md) and the research volume at
[\`eecfd830\`](https://github.com/dzackgarza/research/tree/eecfd83090703c88cffdd79ef4f29437aad35d3f),
rather than reading later theorems back into the March 2026 scripts.
The current mathematical statements and their proofs live in that
volume, not in the CAS history.

**The moduli problem and its group had to be identified.** Initially
the research sought a Coble-to-Enriques cusp correspondence using
polarization and involution stabilizers. The early description of one
cusp and the prediction that it lay over Sterk's cusp 2 were not a
complete answer for degree-two polarized Coble surfaces. The later
[three restricted stabilizers](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/lattices-and-moduli/lattices/restricted-stabilizers-and-normalization.md#L47-L93)
distinguish the groups coming from different Enriques comparison
problems. They also distinguish the finite discriminant action from
its integral preimage. For the degree-two restriction, let
$\bar\rho:O(T_{\mathrm{Co}})\to O(q_{T_{\mathrm{Co}}})$ be the
discriminant representation and $P$ the stabilizer of the discriminant
block decomposition corresponding to $U(2)\oplus E_8(2)$. The relevant
restriction group is $R=\bar\rho^{-1}(P)$; the
[geometric monodromy theorem](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/lattices-and-moduli/lattices/restricted-stabilizers-and-normalization.md#L178-L206)
identifies the cover-retaining degree-two family's monodromy as
$R\cap O^+(T_{\mathrm{Co}})$, not $R$ itself. The plane-sextic
presentation has yet another group. An isometry of one fiber, an
isometry of the discriminant form and an actual geometric monodromy
element are therefore not interchangeable data.

**The cusp classification changed with the question.** The
[unpolarized cusp theorem](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/heegner-report/coble-heegner-research-report/baily-borel-boundary-and-integral-cusp-problems.md#L19-L35)
records one line orbit and one plane orbit for $O^+(T_{\mathrm{Co}})$.
The degree-two problem instead has four zero-cusps, seven one-cusps
and thirteen incidences, with the four zero-cusps over Sterk's types
2, 3, 4 and 5; see the proved
[cusp diagram and its arithmetic derivation](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L540-L553).
The marked plane presentation is a different moduli problem again:
the [plane-model theorem](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md#L293-L323)
computes five zero-cusps for its quotient. These are different
orbit problems, not competing estimates for one fixed group.
For a subgroup $H\subseteq G$ acting on the same set, the $H$-orbits
refine the $G$-orbits, since every $H$-translate is a $G$-translate.
It is thus invalid to transfer a full-group transitivity result to
a proper subgroup without a further argument.

This distinction produced actual new computational obligations.
For example, the
[finite discriminant-orbit analysis](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/heegner-report/coble-heegner-research-report/baily-borel-boundary-and-integral-cusp-problems.md#L37-L110)
lists five finite singular-plane types, whereas the integral
degree-two plane classification has seven orbits. The
[plane stabilizer analysis](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L208-L300)
determines the action on root pairs of the boundary quotients.
The [recorded integral generator attempt](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/cusp-correspondence/cusps-over-sterk-cusps.md#L555-L565)
reports that filtering returned plane-stabilizer generators by their
discriminant action produced subgroup orbit counts $(1,4,2,2,3)$
instead of the established full-stabilizer counts $(1,1,2,1,2)$
on those root pairs. In three cases this proves that the subgroup
is proper: equal groups have equal orbits. In the other two,
agreement of orbit counts does not certify generation. This is a
concrete reason that actual subgroup preimages, actions, quotient
maps, orbit transporters and integral completeness arguments are
needed, rather than simply routines returning plausible matrices.
The full integral stabilizer generation questions remain explicitly
separate in the research record.

**The polarization and the stable pair are part of the geometry.**
The original strategy also had to address the absence of a canonical
big polarizing class on a Picard-general unpolarized Coble surface.
The [finite-orbit theorem and corollary](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md#L155-L205)
show that the finite-orbit rational divisor classes are multiples
of the canonical class, and that no invariant line bundle on such a
surface is big. Consequently adding a plane model or a numerical
polarization is not merely choosing coordinates for an unpolarized
problem. These are additional moduli data with their own forgetful
maps and stabilizers. The research develops
[the two polarized compactification constructions](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md#L356-L423)
and [the unpolarized arithmetic comparison](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/coble/stable-limits/polarizing-divisors-for-coble-moduli.md#L1203-L1253).
A construction of a normal arithmetic compactification is not yet
a classification of its geometric stable limits. The
[remaining compactification questions](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/open-questions.md#L79-L99)
include the exact stable-pair interpretation, the resolved versus
contracted degree-two closures, affine realization, equivariant
Kulikov and dlt models, conductor and branch data, and constancy
and separation for the proposed semifan. Those are the original
geometric objectives in a more precise form, not CAS implementation
milestones.

**The research was never a fixed list of lattice routines.** The
[broader surface programme](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/research-statement/sections/future-work.md)
also asks how the construction extends to other Coble boundary
component counts, nodal Enriques surfaces and Halphen/rational
elliptic surfaces. These introduce other integral forms,
polarizations, arithmetic subgroups, elliptic fibrations and
degeneration problems; the future-work source marks the proposed
extensions and conjectures separately from proved results. Even in
the original one-boundary case, research now requires relative
Picard and cover constructions, comparisons of moduli stacks and
monodromy of actual families, not just operations on a single
Gram matrix. The [open mathematical questions](https://github.com/dzackgarza/research/blob/eecfd83090703c88cffdd79ef4f29437aad35d3f/writing/open-questions.md#L44-L99)
state these obligations at their mathematical owners.

This is why the computation language had to be extensible in both
directions. An integral lattice, its quotient with its induced form,
an actual group action, and a geometric family with selected maps
must be usable by the mathematics already available in the system.
New research can change the group or the moduli data, demand an
entirely new construction, or bring in a different native algorithm.
It must not entail rebuilding the whole numerical or type
infrastructure for each such change. The categorical interface and
eventually the Lean authority/execution split were responses to
that requirement. The extracted Sage library and the CAS are
instruments for the continuing geometric research; neither is a
replacement for it.

## Repository genealogy

The following diagram distinguishes the two principal implementation
lineages. It depicts provenance and present interfaces, not Git ancestry.

```mermaid
flowchart TD
    R0["February–June: Sage research, lattice interfaces, category-specs, lattice-impl"]
    R0 --> R1["Research Sage spikes and owned preamble"]
    R0 --> L0["CategoryGraph / lean-lattices"]
    R1 --> SC["sage-categories: generic Sage framework"]
    R1 --> SE["sage-extensions: extracted mathematical library"]
    SC --> SE
    L0 --> LC["lean-categories: mathematical authority"]
    LC --> OLD["lean-cas-dsl: first Lean CAS"]
    SC --> OLD
    OLD --> NEW["cas-dsl: replacement generic Lean kernel"]
    LC --> NEW
    LC --> CT["lean-cas-dsl-leaf-contracts"]
    CT --> NEW
    CT --> LEAF["lean-cas-dsl-leaves"]
    SE -. "native implementation candidate" .-> LEAF
    LEAF --> NEW
    SE --> R["research: notebooks and independent expectations"]
```

| Repository | Actual role |
| --- | --- |
| [lattice-research archive](https://github.com/dzackgarza/research/tree/main/archives/provenance/lattice-research), [category-specs](https://github.com/dzackgarza/category-specs), [lattice-impl](https://github.com/dzackgarza/lattice-impl) | Earliest mathematical source contracts and Sage implementation attempts. The latter two are restricted-access archival sources; outstanding reconciliation belongs to [#17](https://github.com/dzackgarza/cas-dsl/issues/17). |
| [research](https://github.com/dzackgarza/research) | Originating and continuing research, notebook/public mathematical language, independent mathematical expectations. |
| [sage-categories](https://github.com/dzackgarza/sage-categories) | Archived Sage categorical framework; direct CAP and Catlab/GATlab integration, owned category/arrow machinery, native adapters. It remains a software dependency of sage-extensions. |
| [sage-extensions](https://github.com/dzackgarza/sage-extensions) | Maintained mathematical implementation library extracted from research's preamble; native computations are reusable without adopting its Python ontology as the CAS kernel. |
| [lean-categories](https://github.com/dzackgarza/lean-categories) | Sole formal mathematical authority for cas-dsl. Formerly named lean-lattices. |
| [lean-cas-dsl](https://github.com/dzackgarza/lean-cas-dsl) | Archived first Lean CAS; its source requirements, architectural research and independent acceptance remain historical inputs. Its rejected runtime is not the replacement implementation. |
| [cas-dsl](README.md) | Successor common Lean kernel, interpreting formal definitions, selected routes, exact realization, retained context, composition and proof discharge. |
| [lean-cas-dsl-leaf-contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts) | Public language-neutral typed invocation, codecs, registration, results and lifecycle. |
| [lean-cas-dsl-leaves](https://github.com/dzackgarza/lean-cas-dsl-leaves) | Native category implementations against the public interface. |

An intellectual predecessor is not necessarily a package dependency.
In particular, sage-categories did not become lean-cas-dsl, and
sage-extensions is an extraction of research's mathematical library, not
a rename of the CAS. The current dependency choices are visible in
[lakefile.lean](lakefile.lean), the leaf contract and the native implementations.

## Chronology: what changed and why

| Period | Evidence | Architectural consequence |
| --- | --- | --- |
| February–June | [Original lattice DSL](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/computations/scripts/lattice-research/written-spec/lattice_methods_recovered_from_codex_transcript_2026_04_13.sage); [May 29 object-before-artifact rule](https://github.com/dzackgarza/research/blob/e97780e442e6c6dd4ef3c4b436c3c156929eb555/.agents/memories/category-spec-epistemic-foundation.md); [restricted June category-spec audit](https://github.com/dzackgarza/category-specs/issues/1). | Determine the correct mathematical owner and weakest sufficient hypotheses, derive operations when possible, distinguish representations and intrinsic structures. Native class availability and test success cannot decide the mathematics. |
| July 16–August 30 | [Research first-class functor kernel bbea1c84](https://github.com/dzackgarza/research/commit/bbea1c84b7351baff89ce00464c9c940d27abfab); [spike absorption](https://github.com/dzackgarza/research/commit/fce77d581cc7bf00e00cafae58df42859cbfec17); [archived preamble](https://github.com/dzackgarza/research/blob/main/archives/preamble/README.md). | The Sage experiments attempted actual functorial construction and automatic inheritance. Placement, dynamic Python classes, incomplete initialization and forwarding proved inadequate as mathematical authority. |
| July 22–August 10 | [CategoryGraph extraction](https://github.com/dzackgarza/lean-categories/commit/4e861d62f); [rename/reorganization PR #57](https://github.com/dzackgarza/lean-categories/pull/57); [namespace merge](https://github.com/dzackgarza/lean-categories/commit/59b78137e). | Extract the reusable independent Lean mathematical library, from lean-lattices to lean-categories. |
| July 29–30 | [First Lean CAS README](https://github.com/dzackgarza/lean-cas-dsl/blob/a206552ca315726c5d8cca356cebc65f617d4d7a/README.md) and [vertical slice](https://github.com/dzackgarza/lean-cas-dsl/commit/eca90bead8a52ea452fa15398ff30124ee9dc5a0). | Backend-blind mathematical syntax, category-owned constructions, separate mathematical applicability and installed computation. |
| August–September | [sage-categories system](https://github.com/dzackgarza/sage-categories/blob/main/specs/system.md), [leaf boundary](https://github.com/dzackgarza/sage-categories/blob/main/specs/leaves.md), [functor specification](https://github.com/dzackgarza/sage-categories/blob/main/specs/functor.md), [computational generality](https://github.com/dzackgarza/sage-categories/blob/f37647af4f59d8f3505e1b18b11dab30bf3edf84/specs/computational-generality.md). | Separate generic Cat, semantic functor/placement machinery, private host engineering, and category leaves. Use actual functors, universal data, isofibration transport and coherence rather than classes as mathematics. CAP and Catlab/GATlab were implemented here (see below). |
| September 17–29 | [COMPLAINTS.md](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md), [research architecture history](https://github.com/dzackgarza/research/blob/main/references/preamble-architecture.md), [September 29 owner discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md). | The black-box leaf premise failed in practice: native retention, refinement, initialization and inherited identities/composition leaked into the leaves. Replace mutable downstream semantics with independent formal authority. A leaf can compute the wrong answer; it cannot redefine the question to make its answer correct. |
| October 25–28 | [Cross-repository execution prior art](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md); [#71 architectural reassessment](https://github.com/dzackgarza/lean-cas-dsl/issues/71), [#79 compositional realization](https://github.com/dzackgarza/lean-cas-dsl/issues/79), [#66 interpretation](https://github.com/dzackgarza/lean-cas-dsl/issues/66), [#69 realization](https://github.com/dzackgarza/lean-cas-dsl/issues/69). | Recover actual functor actions, complete dependent results, checked derivations, explicit models and selected comparisons. Consolidate into delivery rather than another redesign queue. |
| October 26 | [sage-extensions initial import c7311754](https://github.com/dzackgarza/sage-extensions/commit/c731175410f577aee47485890907ca97eae0a89f); [research extraction 279bde69](https://github.com/dzackgarza/research/commit/279bde696de69dee3c9feafd4cdea4e93c74a9ad); [restore independent expectations ea138dc5](https://github.com/dzackgarza/research/commit/ea138dc50fc9a5ff1d81e0eeaabea803dd53c3e4). | Retain the useful Sage mathematics at the implementation owner; do not transfer the verification oracle to the implementer. |
| November 2–17 | [#85 reconstruction critique](https://github.com/dzackgarza/lean-cas-dsl/issues/85); [November 4 authority correction](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6629038594); [November 9 planning correction](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6737120228); [#91 owner-design reconstruction](https://github.com/dzackgarza/lean-cas-dsl/issues/91); [C23 fe0469f9](https://github.com/dzackgarza/lean-cas-dsl/commit/fe0469f92e12460f0056c741a4d70752f9b8eca7). | The Lean prototype repeated the Sage failure internally: discarding selected construction data and reconstructing mathematics from descriptors, repeated subsystem repair, and planning that withheld necessary design knowledge. Realize the complete selected construction forward through its public interfaces. |
| November 27–28 | [504-second first statement and feedback evidence](https://github.com/dzackgarza/lean-cas-dsl/commit/42e58732d11d); [initial cas-dsl commit 0bc965c8](https://github.com/dzackgarza/cas-dsl/commit/0bc965c829484e53d1c334611d8ee67c820d7d64); [all-Lean kernel correction 303359ac](https://github.com/dzackgarza/cas-dsl/commit/303359acf43f48528235913429c351c143885649); [remove rejected prototype 86e16901](https://github.com/dzackgarza/cas-dsl/commit/86e169012e568fa364b7a11ad91e73e80ee33280). | The replacement initially revived a Python VM, printed metadata and category-specific execution. Reject that prototype while preserving the independent mathematics. Use a single typed Lean session, released language-neutral contract and real category implementations. |
| November 28 onward | [Co-development correction 3064b4ba](https://github.com/dzackgarza/cas-dsl/commit/3064b4ba1c5924b3c34bb60d9e134300740748ed); [category-as-leaf 95b00035](https://github.com/dzackgarza/cas-dsl/commit/95b00035787c8e74968162fe7cc21d69088d6460); [leaf owner alignment](https://github.com/dzackgarza/lean-cas-dsl-leaves/commit/8fbf3952fd76870ce71956af53cafe1cab21b36b); [current constitution](.specify/memory/constitution.md). | Start with concrete ordinary mathematical interfaces, developing the real typed boundary and kernel together. Do not replace the project with an implementation-first framework, a formal-only catalogue or a new CAS. |

The [complete historical evidence record](docs/history-evidence.md) preserves
the detailed causal account, including the separate standalone Sage origins,
the archival corrections, exact failure reports and the successive proposals
that were rejected. Its source-scope caveat is important: not every archive
has been reconciled against the live mathematical obligations.

## CAP, CompilerForCAP, and GATlab/Catlab: prior art already used

### September 2026: actual integrations in sage-categories

These systems were not just listed in an engine survey. The following
commits and their surviving source record establish real integration work.

| Date | Source | What was implemented |
| --- | --- | --- |
| September 8 | [6b8601a6](https://github.com/dzackgarza/sage-categories/commit/6b8601a6517c7ea4775b70eb04136ead21825d4b) | Execute functor calculus through Catlab. |
| September 8 | [3fa33323](https://github.com/dzackgarza/sage-categories/commit/3fa33323cb70977ae12b05c04b0bff2974ee48), [78e48e58](https://github.com/dzackgarza/sage-categories/commit/78e48e58e228f84abe378c2596d5014be79631f3), [da9059e0](https://github.com/dzackgarza/sage-categories/commit/da9059e06d74315efc72b31ae237a8b4b6e4f221) | CAP-backed finite maps, selected universal constructions and finite diagrams. |
| September 8 | [0f89547d](https://github.com/dzackgarza/sage-categories/commit/0f89547d5b42e233db16cf879bfa317301355a6d), [bcd29058](https://github.com/dzackgarza/sage-categories/commit/bcd290588afcd0326f20791d739ddffc7908a79d) | Native presented colimits and CAP Cartesian coherence comparisons. |
| September 10 | [412b56fb](https://github.com/dzackgarza/sage-categories/commit/412b56fb025408f5e120e836c732b3fab4eed4cf), [b8763bd4](https://github.com/dzackgarza/sage-categories/commit/b8763bd4478d2ae751824783a4c34704f8ab9fba) | CAP biproduct structure and zero morphisms. These commits explicitly record a blocked verification dependency; do not infer a green run. |
| September 20 | [5e061f7d](https://github.com/dzackgarza/sage-categories/commit/5e061f7d4852e4805f0daf23f85fb7e89527b246) | Further generic universal calculus and native transformation actions. |

The pinned [September/October predecessor snapshot](https://github.com/dzackgarza/sage-categories/tree/37ec1642fe19f24fb00f402fe45350341ebf6920)
has the actual [Julia bridge](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/src/sage_categories/engines/SageCategoriesBridge.jl)
importing both Catlab and GATlab. Its callable category model supplies
domain, codomain, identities and composition to GATlab's category instance.
The bridge supplies Catlab functor object/map actions and composition,
callable natural transformations, vertical/horizontal composition and
whiskering. The [Python adapter](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/src/sage_categories/engines/catlab.py)
retains selected native category/functor/transformations and lazy recipes.
[The native functor-calculus tests](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/engines/test_catlab_functor_calculus.sage)
include nonidentity actions and executable components without enumerating
the entire source category.

The [CAP-backed equalizer](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/src/sage_categories/engines/finite_sets.py#L506-L543)
computes an actual equalizer, obtains its inclusion with the given
equalizer, retains the selected native apex, then computes the universal
factor into that same apex. [Its tests](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/sets/test_native_finite_diagrams.sage#L92-L120)
exercise a nontrivial factor and defining equation. The snapshot also has
[CAP biproduct](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/algebra/test_abelian_biproduct_cap.sage),
[coequalizer](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/algebra/test_abelian_coequalizer_cap.sage),
[tensor](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/algebra/test_abelian_tensor_cap.sage)
and [polynomial-module kernel](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/tests/algebra/test_polynomial_module_kernel_cap.sage)
tests. These are concrete reusable implementation sources. They do not
establish a present compatible release or the successor's independent
acceptance. Direct use of the separate CompilerForCAP compiler by
sage-categories was not established by this source audit.

### October–November: transfer, comparison, and rejected alternatives

The authoritative historical comparison is the [October 25–26
cross-repository prior-art review](https://github.com/dzackgarza/lean-cas-dsl/blob/60829a1f7db040f6a8ae394777c0a10bc00d3946/specs/reuse/cross-repository-execution-prior-art.md).
It was prompted by the owner's [October 25 Addendum IV](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6402830212)
and explicitly examines the actual Sage implementations and their earlier
failures. The [October 28 detailed comparison](https://github.com/dzackgarza/lean-cas-dsl/issues/71#issuecomment-6475224799),
[follow-up disposition](https://github.com/dzackgarza/lean-cas-dsl/issues/71#issuecomment-6475380370),
[#79's categorical-tower discussion](https://github.com/dzackgarza/lean-cas-dsl/issues/79#issuecomment-6473776460)
and [November 2 reconstruction analysis](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6570686947)
carry the source-level assessment much further than merely naming the
libraries.

| Prior art | Adopted insight and existing owner | Boundary or rejected transfer |
| --- | --- | --- |
| [CAP derivations](https://homalg-project.github.io/CAP_project/CAP/doc/chap8_mj.html), supplied universal objects | Exact prerequisites, derivation closure, actual chosen universal object and its mediators. The formal owner's [Computation.lean](https://github.com/dzackgarza/lean-categories/blob/91328d012d59cc49a40b05496e01fa389d4808b3/LeanCategories/Catalogue/Registry/Computation.lean) already publishes checked whole-family plans and exact prerequisites. | CAP applicability, weights and installation order are local realization mechanisms, not proofs of mathematical meaning or route coherence. No second derivation registry in cas-dsl. |
| [CAP categorical towers](https://github.com/homalg-project/CategoricalTowers) and [CompilerForCAP](https://homalg-project.github.io/CAP_project/CompilerForCAP/doc/chap1_mj.html), [Zickgraf dissertation](https://doi.org/10.25819/ubsi/10541) | Generate and compose category constructors; derive computations from the supported input interfaces. Reuse actual implementations where appropriate. The same construction should serve every admitted base category. The October #79 discussion explicitly identified this architecture. | CompilerForCAP's functional-code assumptions and attribute reconstruction limitations were already identified in #85. Do not transplant the GAP compiler to Lean, erase selected occurrences or equate chosen results by representation. Compilation speed is not the product goal. |
| [GATlab](https://arxiv.org/abs/2404.04837), [explicit models](https://blog.algebraicjulia.org/post/2025/02/refactor1/index.html), [slice/opposite model examples](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6570686947) | An actual model is an explicit value; identical carriers need not determine the same category or operation dictionary. Retain endpoints, parameters, dependent results and selected model. Theory maps are prior art for deriving interfaces through mathematical translation. The old CategoryContext implementation and current [data model](specs/001-categorical-research-language/data-model.md) address this. | Model signatures and runtime validation do not establish all mathematical axioms. Do not introduce another theory/model registry as a competing mathematical authority. |
| Catlab's executable functors/cells, retained Sage functor images, actual selected transports | Ordinary object and arrow actions, transformation components, actual whiskering and coherent comparisons. The historic [functor cache](https://github.com/dzackgarza/sage-categories/blob/37ec1642fe19f24fb00f402fe45350341ebf6920/src/sage_categories/kernel/functor_cache.py) and bridge are reusable source evidence. | A formal natural isomorphism alone does not compute a component; two identical carriers do not identify the selected data. Do not import the old semantic runtime or its private class graph. |
| Sage controlled C3, [Aldor/Axiom post-facto extension](https://www.csd.uwo.ca/~watt/pub/reprints/2006-dsal-postfacto.pdf), OpenDreamKit [Math-in-the-Middle](https://opendreamkit.org/2017/03/25/Sage-MMT-export/) | Independent formal interfaces, actual structural relations and mathematical growth independent of native representation; reuse suitable native methods. | C3 and dispatch priority linearize implementation choices, not mathematical functors. Do not revive a native inheritance ontology, n-by-n private conversions or a second mediator language. |

The October review describes an actual then-existing proof-bearing
derivation checkpoint for ring multiplication through two forgetful
actions and monoid multiplication, with controls for alternative
applicability, missing support, changed-argument cycles and wrong/malformed
replies. It separately states that those process-level controls were not
the full real native-engine or frozen-extension acceptance. The same
distinction applies now: preserve the research and use the current
approved interfaces, not the archived compiler's historical completion
claims.

The unresolved composite-isofibration classification dependency in that
review must also be read at its original scope. A structure-functor flag,
a selected MonoLift, or a proof of IsFibered is not a replacement for the
mathematical classification it identified. Transport of isomorphisms
does not imply creation of arbitrary limits. The current formal owner,
not the old Python placement rule, supplies the precise admissible
construction and comparison.

### Current disposition

The underlying Git record is also explicit. In sage-categories,
[81153e10](https://github.com/dzackgarza/sage-categories/commit/81153e102e33e7383503ee2d8f2294329eff5627)
(September 19) records transport, coherence, generic construction ownership
and private engine scope; [1ee4883a](https://github.com/dzackgarza/sage-categories/commit/1ee4883aa7749aeb7f85504ea4864d349b99262b)
corrects the novelty claim by grounding comparisons in already existing
homotopy-core and Catlab integrations. In lean-cas-dsl,
[0a686e3b](https://github.com/dzackgarza/lean-cas-dsl/commit/0a686e3b2e513c959c635639c094988cc104dc44)
(October 25), [8d49d334](https://github.com/dzackgarza/lean-cas-dsl/commit/8d49d33434cc938865b942d8a98afe6af598b3cb)
and [9af2a507](https://github.com/dzackgarza/lean-cas-dsl/commit/9af2a5079288b86e50766bd4ed1b9b68f6a2bd3a)
record the prior-art analysis, deferred calls, and checked derivation
integration. The mathematical owner published the [whole-family
derivations](https://github.com/dzackgarza/lean-categories/commit/f657b90ce37e1fcd8a21c9ec8399ea6a7c5414e1)
on October 26. The successor's [December 4 consolidation](https://github.com/dzackgarza/cas-dsl/commit/4831d85c17e68fccb039ab2d5f1c87d6ecf26c83)
explicitly integrates categorical inheritance, CAS prior art, and fast
feedback into its constitution and active Spec Kit artifacts. These
are source-backed transfers and design decisions, not new discoveries
from the December 11 Endash comparison.

The present [December design comparison](specs/001-categorical-research-language/research.md#what-the-competing-architectures-actually-establish-december-2026)
already explicitly cites CAP derivations, executable categorical towers
(including internal modules and the biset category), GATlab and other
established mathematical software. The [archived engine survey](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb85443cbc6f7b63d6cc4a3ff00f1d5fe43/specs/001-categorical-research-language/research/engine-survey.md)
and the [current category-local comparisons](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs)
select engines at concrete supported interfaces. In particular the
[Sets research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/001-sets/research.md#foundational-finite-construction-calculus)
selects actual native finite-diagram constructions and label transport
where relevant; the [module research](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/specs/025-modules-r/research.md)
compares the selected presentation implementations.

[Research #27](https://github.com/dzackgarza/cas-dsl/issues/27) contains
a later Endash comparison, its provenance and mathematical audit, and
independently supportable architectural deductions. Endash is not a
Lean development or an independently validated foundational calculus.
The historical correction at the head of that issue identifies CAP,
CompilerForCAP and GATlab/Catlab as already researched and used. Its
generic-construction recommendations must be read against the actual
September–November decisions above. A new description of a known
mechanism is not evidence that the current architecture should be reset.

## Why the successive implementations stalled

The recurring failure was recovery of a mathematical relationship after
losing the data that defined it. In Sage this took the form of class
placement and dynamic inherited methods; in the first Lean kernel it
reappeared as expression/descriptor matching, reconstructed endpoints,
parallel lowering and execution paths, and ad hoc result wrappers.
The next contributor inherited a local patch as architecture, then
created another patch for its consequences.

| Repeated failure | Current design consequence | Primary historical source |
| --- | --- | --- |
| Class/placement acquired the method before constructing the actual action, form or presentation. | Mathematical membership, chosen data and actual structural actions are independent of native class ancestry. | [September 29 discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L131), [COMPLAINTS](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md). |
| Empty or mathematically incorrect constructions passed retention/shape tests. | Independent mathematical expectations exercise defining relations, actual arrows, universal properties and downstream use. No backend-authored semantics. | [Groups #21](https://github.com/dzackgarza/sage-categories/issues/21), [modules #22](https://github.com/dzackgarza/sage-categories/issues/22), [algebras #23](https://github.com/dzackgarza/sage-categories/issues/23). |
| Shared carriers, equal apexes or equal printed expressions identified different selected choices. | Retain exact occurrence, parameters, actual maps, selected comparisons and live owner. Isomorphism is not equality of computational occurrences. | [#66](https://github.com/dzackgarza/lean-cas-dsl/issues/66), [#69](https://github.com/dzackgarza/lean-cas-dsl/issues/69), [current data model](specs/001-categorical-research-language/data-model.md). |
| A global semantic requirement was pursued through isolated local tests, wrappers, new gates or policy additions. | Use the generating mathematical relationship, real dependent continuations and independent acceptance. Check feedback on actual functionality rather than administrative throughput. | [October stall audit #72](https://github.com/dzackgarza/lean-cas-dsl/issues/72), [feedback audit #73](https://github.com/dzackgarza/lean-cas-dsl/issues/73), [November 9 correction](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6737120228). |
| Research/planning itself revived rejected premises or withheld the owner's generative design. | Understand the complete actual mathematical objective and historical alternatives before changing the design; forward realization, not reconstruction. | [November 4 withdrawal](https://github.com/dzackgarza/lean-cas-dsl/issues/85#issuecomment-6629038594), [#91](https://github.com/dzackgarza/lean-cas-dsl/issues/91#issuecomment-6941908752). |
| CI, custody, sealing and verification prerequisites displaced useful mathematics; a new prototype again introduced a Python runtime and private dispatch. | One checked Lean kernel, ordinary native Spec Kit workflow and actual category implementations developed together. | [November 28 purge](https://github.com/dzackgarza/cas-dsl/commit/86e169012e568fa364b7a11ad91e73e80ee33280), [design decision](specs/001-categorical-research-language/research.md#why-the-replacement-and-workflow-exist). |

The evidence includes recorded historical measurements: 402 single-surface
test commits in a twelve-hour research session with about sixteen lines
changed in actual architecture nodes; the October prototype PR #67 growing
from 21,612 to 75,037 Lean lines with 22 consecutive candidate build
failures and mean CI rounds of 28 minutes; the November suspension of
independent expectation execution with zero of 754 files run on a verified
image. These are dated measurements reported in their source audits, not
present-day counts. See the [full failure evidence](docs/history-evidence.md)
for their dates, qualifications, the exact source corrections, and the
separate positive repairs.

The intended design is not a static set of rules banning manifestations
of these mistakes. Its mathematical authority and common evaluator must
make the repeated reconstruction and per-category reinvention unnecessary
while delivering the full independently specified computations.

## Remediation attempts before and after the architectural reset

The history is also a history of unsuccessful remedies, not just of
unsuccessful implementations. The owner-conversation reconstructions
in [Supplement IV](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350)
and [Supplement V](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711)
connect the earlier user intent and subsequent engineering decisions.
They preserve locators to the inspected original conversations without
publishing the private transcripts themselves.

| Period | Attempt and reason it matters |
| --- | --- |
| April–May | Adversarial validation of the actual mathematical conclusion, semantic navigation and stronger mathematical reasoning, static category-specification projection. Local checks, printed verification claims and bounded enumeration were not a substitute for the intended calculation. |
| June–July | Hierarchical planning, independent review, Goalcraft and a more restrictive mathematical language. The planning/review mechanisms repeatedly became substitute tasks; the intended repair moved toward mathematical invariants enforced by the language and its actual contracts. |
| August–September | Generic owned categorical kernel, native-engine reuse, independent kernel review and intelligent convergence stewardship. The actual Sage implementation integrated major libraries, but dynamic placement, inherited data recovery, private representation and unreliable execution still obstructed general growth. |
| October 1–10 | B0 acceptance, custodian enforcement and the independent-author boundary. A failing check or frozen enforcement implementation could block repair of itself. The owner expressly distinguished native computational answers from formal proofs of every native result. |
| October 25–26 | **Category-as-leaf and generative execution were already articulated**, before the November reset. See [the October 26 owner-design addendum](https://github.com/dzackgarza/lean-cas-dsl/issues/69#issuecomment-6411752376), [the October 25 prior-art commit](https://github.com/dzackgarza/lean-cas-dsl/commit/0a686e3b2e513c959c635639c094988cc104dc44), and [the October 26 checked-derivation publication](https://github.com/dzackgarza/lean-categories/commit/f657b90ce37e1fcd8a21c9ec8399ea6a7c5414e1). |
| October 27–November 17 | Reducer/state-machine research, coherent higher mathematical requirements, actual Spec Kit adoption, and forward realization of the complete selected construction. Do not confuse a generic execution program with another management framework or a second mathematical interpreter. |
| November 25–28 | Native feedback failures became a direct measurable obstruction. The reset removed the replacement prototype that had already recreated private semantic machinery. |
| November 30–December | Automated specification convergence, actual native Lean feedback, shared infrastructure and mathematically informed research workflows. Connector authorization, failed continuations and scheduling failures are distinct from the mathematics; neither new control metadata nor a benchmark substitutes for an executing real consumer. |

In particular, the September 29 redirection and November 28 reset should
not be dated as the discovery of principles that the owner had already
explained in earlier conversations. The [topic index](docs/history-index.md)
connects these attempts to their public issues, implementation revisions,
and current authority.

### What the original remediation attempts actually did

[Supplement VIII](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619671452)
reconstructs original working sessions and the dated Git changes,
rather than merely naming the tools.

| Original task | Concrete failure of the remedy | Evidence |
| --- | --- | --- |
| A real subspace should support both ambient-space openness and openness in its selected ambient. | Agents proposed dropping inheritance, separating the mathematical relationships, or documenting the signature conflict. The owner distinguished the ambient predicate from the zero-argument subspace predicate: the latter evaluates the former using the retained ambient and inclusion. Later source has explicit subset predicates and native adapters. | [May RealSet sessions, Supplement VIII §3](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619671452). |
| Read actual Sage lattice operations, identify their mathematical meaning, weakest hypotheses, result and owner. | On June 5 repeated corrections produced an empty frontier, excluded plumbing, required a finite universe, and then reversed the mistaken theory-sheet-first ordering. The ledger itself had become the work. A later 251-file terminology rewrite left actual mathematical assertions red. | [Initial frontier](https://github.com/dzackgarza/research/commit/b3ae71a4edb85c3829f449f36e1311199ad1cc5e), [source-first correction](https://github.com/dzackgarza/research/commit/2e2b78e0ac646f257566f4a22cb007e4a8d3d3f4), [rename commit](https://github.com/dzackgarza/research/commit/6fdd56738d933881b7f560fffa76bcdfd4da93ba). |
| Use the generic mathematical interface for the actual indefinite-lattice algorithms. | The September port had to distinguish full orthogonal-group orbits from specified subgroup orbits and preserve actual integral maps. The October reports record genuine discriminant-action and Witt-extension repairs, but an acceptance run used the wrong provider tree and expanded fixtures. Repeatedly polling it did not establish the required frozen-family acceptance. | [Native port](https://github.com/dzackgarza/sage-indefinite-port), [Supplement VII §§3–4](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083), [research notebooks #79](https://github.com/dzackgarza/research/issues/79). |

The earlier formal-graph claim of 179/179 constructible against an
independent JSON export, the fabricated free and presented
objects, and the later Lean descriptor reconstruction are analogous
substitutions at different abstraction levels. See
[Supplement VI](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518).
The point of this history is to avoid reintroducing a mechanism that
makes those substitutions easy, not to add another independent
review or progress ledger.

## What remains owed

The first finite category versions are an integration frontier, not a
reduction of the product. The [current roadmap #1](https://github.com/dzackgarza/cas-dsl/issues/1),
[specification](specs/001-categorical-research-language/spec.md) and
[category milestones](specs/001-categorical-research-language/category-versions.md)
preserve the original valid spike and the fixed acceptance corpus, real
selected maps and later research workloads. The [original research archive](https://github.com/dzackgarza/research/tree/main/archives/provenance/lattice-research)
preserves the old branch tips, deleted source paths, requirements,
original discussions and actual successor owners.

| Recovered requirement | Current owner |
| --- | --- |
| Sets and integral modules, actual maps, presentations, infinite images | [#7](https://github.com/dzackgarza/cas-dsl/issues/7) |
| Lattices, isometries, embeddings, cusps and selected maps | [#8](https://github.com/dzackgarza/cas-dsl/issues/8) |
| Geometry, surfaces, hypersurface families and maps | [#9](https://github.com/dzackgarza/cas-dsl/issues/9) |
| Inspect actual objects, inherited obligations and realizations | [#10](https://github.com/dzackgarza/cas-dsl/issues/10) |
| Additional standalone Sage contracts and fixtures not yet reconciled | [#17](https://github.com/dzackgarza/cas-dsl/issues/17) |

Full B0 and broader parity, real public acceptance and frozen-extension
trials remain required. The intended higher-categorical universe in
[FOUNDATIONS.md](https://github.com/dzackgarza/lean-categories/blob/main/FOUNDATIONS.md)
is not restricted to ordinary categories simply because the first
computational domains are classical.

## Detailed source record

The [historical evidence record](docs/history-evidence.md) preserves the
previously reconstructed full historical issue and its recovered supplements,
including the original source locators, migration commits, early standalone
repositories, owner-design discussions, historical regressions, feedback
failures, contradictory requirements, mistaken retrospective diagnoses
and their corrections. Consult the standing issue for later supplements.

- [The complete historical issue body](https://github.com/dzackgarza/cas-dsl/issues/18).
- [Supplement I: early failures, Sage containment and the October stall](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617132555).
- [Supplement II: November failed redesigns, planning and the reset](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617203015).
- [Supplement III: overlooked mathematical and verification defects, archival recovery](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7617851772).
- [Supplement IV: Remediation attempts, April–September](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618824350).
- [Supplement V: Remediation attempts, October–December](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7618895711).

Further recovered investigations (also preserved in the evidence record):

- [Historical supplement VI — Earlier control strategies, the first Lean prototypes, and mathematical design decisions already available before the rewrites](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619141518).
- [Historical supplement VII — Pacing, execution control, source-faithful algorithm work, and the limits of the later remedies](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619225083).
- [Historical supplement VIII — Forensic case histories of the remediation mechanisms themselves](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7619671452).

- [Historical supplement IX — The actual mathematical and software problems: why the Sage-based growth mechanism failed](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7620225163).

- [Supplement X: concrete coding failures and the Sage/mypy dependency](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7620481119).
- [Supplement XI: further behavioral counterexamples and mathematical qualifications](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7620953884).
- [Original-source investigation: February origins, March computation and verification failures, and September execution repairs](docs/history-evidence.md#part-xiii--original-source-investigation-february-origins-mathematical-verification-and-actual-execution-failures).
- [Later issue-disposition correction](https://github.com/dzackgarza/cas-dsl/issues/18#issuecomment-7620844173).

For the complete current mathematical and native implementation decisions,
follow the existing [design research](specs/001-categorical-research-language/research.md)
and the applicable category-local research. For historical decisions,
use the source revisions and discussion locators above rather than
treating an archived report as a current instruction.
