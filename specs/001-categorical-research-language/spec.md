# Feature Specification: Categorical Mathematical Research Language

**Feature Branch**: `main` | **Created**: 2026-11-28 | **Status**: Specified, implementation open

**Input**: [Successor roadmap #1](https://github.com/dzackgarza/cas-dsl/issues/1), issues #2–#6,
the approved mathematical execution model and unchanged [acceptance corpus](../../tests/acceptance/).
[Historical source](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/spec.md)
defines the original complete questions, independent trials and later delivery scopes; its
kernel-first ordering and administrative machinery are not inherited.

## Purpose and responsibility boundary

Mathematical growth and computational growth are independent: formal categorical
relationships supply applicable interfaces and compositions; computational leaves
realize the selected obligations primarily by wiring to existing CAS implementations
and mathematical libraries, in any implementation language. Minimizing new
computational code and adapter glue is fundamental to the product. The mathematical kernel is entirely Lean over
lean-categories. The leaf contract is language-neutral; any host outside Lean is
only a mechanical bridge. This repository owns the generic kernel, public session
and independent acceptance, not concrete mathematical declarations or computational
implementations. Each leaf implements a version of a category's interface. The stories below preserve
the complete product behavior; [category versions](category-versions.md) are the
implementation milestones. The kernel is developed concurrently with real leaves,
not as a separate serial project. Formal declarations and realization code are
developed in their respective owner repositories. Kernel behavior is independently
testable with absent registrations or protocol peers; real mathematical acceptance
additionally requires actual leaves. See constitution I–V.

The [literal DSL](contracts/dsl.md) and the original source cases fix the acceptance
statements before implementation. Surface elaboration is not needed to begin
executing the same mathematical questions through a typed Lean runtime.

Recover the mathematically valid computations and required language features of
the original [spike specification](https://github.com/dzackgarza/lean-cas-dsl/blob/73bfb11/SPEC.md)
and [archived spike inventory](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md),
in addition to the entire fixed acceptance corpus. The [supplemental source questions](../../tests/spike/README.md) fix the
missing literal computations and protected negatives independently of the
implementation, with the selected mathematical corrections to historical
root and enumeration expectations. Establish their actual formal admission
at the affected declarations. The initial exact algebraic workloads should work
before general symbolic set or calculus support; the entire recovery scope
remains required, together with the original full-B0 and later parity scope.
The first product supplies the ordinary categorical construction and morphism calculus on concrete domains, including the actual basic CAS construction families in the category-local specifications. That is a requirement independent of the spike. Specialized research workloads and full parity follow their foundational interfaces; the complete original scope remains due.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Evaluate sets, cardinals and rings (Priority: P1)

A researcher defines objects and computes exact cardinals and arithmetic in a specified
ring, retaining named objects across cells. The researcher can tell a missing engine
implementation from an ambiguous or invalid mathematical expression.
**Why this priority**: First usable mathematical computation and shared composition path.
**Independent Test**: [#2](https://github.com/dzackgarza/cas-dsl/issues/2), real session,
selected original set/cardinal and ring statements, and negative controls.
**Acceptance Scenarios**:
1. Given the real category implementations, when the researcher asserts
   `|(ℤ/4)^3| = 64` and `2 · 3 = 6 in ℤ`, both hold by registered computation;
   numerals, multiplication and equality use the actual categorical constructions.
2. Given a named finite product or power, later cardinality and property operations use
   the retained object, structural transport and target constructor. Infinite and empty
   cases retain their actual cardinal meanings.
3. Given no implementation, the same meaningful request fails with NoImplementation;
   given genuinely unagreed routes, the source call fails with AmbiguousRoute before
   any leaf call. A failed cell leaves earlier objects unchanged.

### User Story 2 - Construct and compose maps and universal objects (Priority: P2)

A researcher constructs graphs, maps, products, coproducts, pullbacks and linear-algebra
objects, uses their actual legs and mediators, and admits constrained elements.
**Why this priority**: Subsequent calculations depend on actual selected maps.
**Independent Test**: [#3](https://github.com/dzackgarza/cas-dsl/issues/3), all of
sets.cas, finite_sets.cas, numbers.cas, fractions.cas, functions.cas, inverses.cas and
linear_algebra.cas.
**Acceptance Scenarios**:
1. Given a selected cone/cocone, applying its leg and universal factor uses that
   occurrence and the defining maps, not another equal apex. Independent
   equal-expression construction occurrences remain distinct; aliases and
   repeated projections retain their original selected result. The same
   requirement applies to core maps sharing endpoints, slice/coslice structure arrows and their adjunctions, and later lifts.
2. Given a map or matrix, composition, application, kernel/image and later operations
   preserve the actual source and target; inclusions and admissions require their
   independent evidence, including the declared domain of inversion.

### User Story 3 - Refine and transport structures; compute lattices (Priority: P3)

A researcher queries properties, keeps simultaneous refinements, changes presentations,
uses higher comparisons and fibration transport, and calculates with formed lattices.
**Why this priority**: Prescribed research depends on actual refined and transported data.
**Independent Test**: [#4](https://github.com/dzackgarza/cas-dsl/issues/4), lattices.cas,
RX01–RX08 and both RX-LIFT files in full.
**Acceptance Scenarios**:
1. Given independently justified classifier evidence, refine the binding without losing
   its identity or other selected structures. True, false and unknown remain distinct.
2. Given distinct presentations of F₉ or multiple structural routes, use the actual
   comparison, direction, map action and higher data; reject unresolved ambiguity.
3. Given the prescribed MonoLift, each of its four stages consumes the actual preceding
   data; the universal factor uses the complete selected lift and remains reusable.
   The full 22-binding continuation, negative and nonzero factor cases are unchanged.

### User Story 4 - Execute the full mathematical language (Priority: P4)

A researcher combines polynomial rings, affine algebra/scheme placement, factorizations,
differentials, exact and approximate calculus, formal series, progressions and callable or
indexed infinite families with earlier results.
**Why this priority**: The baseline must support connected research beyond elementary algebra.
**Independent Test**: [#5](https://github.com/dzackgarza/cas-dsl/issues/5), all 32 fixed files.
**Acceptance Scenarios**:
1. Given the specified rings, polynomials, domains, binders and maps, run every unchanged
   permanent assertion and every positive extension; preserve the required selected
   data, exact values, approximation relations and later uses.
2. Given RX09's rejected constant-one series or RX10's same-question implementation
   controls, reject at the prescribed stage or report the actual execution outcome.
   Lazy/infinite objects are not enumerated merely to construct or inspect them.

### User Story 5 - Continue live research and extend the language (Priority: P5)

A researcher runs connected notebook cells, inspects available operations and selected
data, recovers from failed cells, and uses independently added mathematical definitions
and leaf implementations without editing the existing kernel.
**Why this priority**: Usable research delivery and genericity are the final baseline.
**Independent Test**: [#6](https://github.com/dzackgarza/cas-dsl/issues/6), live executed
notebook, prescribed independent frozen-extension trials and lifecycle controls.
**Acceptance Scenarios**:
1. Given a live notebook, complete all prescribed connected real-engine workflows
   (at least four across three areas, 17 original connected assertions); retain
   intermediate bindings and actual maps, render mathematical output and expose
   selected context, provenance, applicable operations and unavailable implementations.
2. Given failed/cancelled cells, closed or replaced workers, retained/deferred results
   and stale references, preserve earlier valid bindings, refuse stale use and avoid
   partial publication or implicit replay; inert inspection performs no computation.
3. Given independently chosen extension entries and new or replaced leaves after the
   relevant baseline freeze, run every prescribed positive and negative trial with
   zero accommodating changes to the old kernel, contract, objects, leaves or consumer.

### Edge Cases

Same carrier or definitionally equal expression with different chosen structures (including two distinct arrows over the same base, whose base-change map actions and adjunction components retain their actual endpoints); competing
first-binding routes; multiple valid choices; missing upstream evidence; zero powers,
infinite and empty sets; wrong but well-formed replies; malformed or missing mandatory data;
failure/unknown/timeout/cancellation; stale generations and repeated deferred use;
unavailable backend with a valid question; negative admission; exact versus approximate
requests. An absent or changed leaf does not redefine any mathematical question.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Interpret every supported complete question using only independently fixed
  categorical declarations, domains, parameters, hypotheses, notation and proof procedures.
- **FR-002**: Keep meaning, applicability, selected questions and expected relations
  invariant under provider removal, replacement, order and arbitrary reply behavior.
- **FR-003**: Resolve first-binding structural inheritance and constructor-functor
  composition with actual object/morphism actions and whole-family agreement or explicit
  permitted designation; reject unresolved ambiguity before execution.
- **FR-004**: Retain occurrence identity and complete typed selected data, including
  refinements, maps, cones, lifts, cells, dependent parameters, comparisons and choices. Cardinal observations and products do not select rankings; a mixed finite/countable product retains its actual projections and mediator without enumerating its infinite carrier. Forgetful actions preserve actual arrows but do not reflect every source admission condition: two finite metrics with the same induced topology retain their distinct distance data and nonexpansive-map predicates. A group action restriction is determined by the selected group homomorphism, not one acted object; its transporter fibres and stabilizers retain their actual source-group inclusions even for nonfaithful actions. For module actions retain the coefficient-linear equivariant arrow, selected invariant inclusion and coinvariant projection, and their induced maps; a coefficient-linear arrow need not be equivariant, and coincident invariant factors do not identify these functors. Graded and filtered structures retain their selected components/terms and actual induced maps, including nonfree quotient pieces; neither a shared underlying carrier nor an available basis conversion proves preservation of the structure. The selected parity determines signed multiplication and symmetry, including actual swapped-tensor endpoints and even-map transport; an unsigned native tensor is not an alternative realization of signed multiplication. Monoid algebra linearization retains actual basis and coefficient inclusions and adds coefficients at colliding target basis labels; the group-like adjunction retains actual unit, counit and induced maps. A selected bialgebra is not automatically a Hopf algebra.
- **FR-005**: Execute the independently specified computational obligations using the
  selected operation and input form; separate formal discharge from computation and
  distinguish all declared error and unknown strata. An undecided comparison is not a negative mathematical answer. No backend fallback decides meaning.
- **FR-006**: The generic kernel must consume the upstream declarations and registered
  realizations needed for all set, cardinal, ring, morphism, universal, linear-algebra,
  classifier, lattice, polynomial, scheme, differential, calculus, series and indexed
  operations in the complete unchanged public corpus. No category-specific mathematical
  interpretation or computational implementation is supplied by the kernel. For the affine domain, the ordinary pullback of schemes uses the actual algebra pushout, including nonreduced fibres and the contravariant coordinate maps. The distinct structure-arrow and pullback-factor questions in [affine-fibre-maps-v1.cas](../../tests/category-versions/affine-fibre-maps-v1.cas) must use the generic selected constructions; an incompatible relative triangle is invalid.
- **FR-007**: Retain named bindings and actual result occurrences across successful
  cells; rollback failure/cancellation; maintain precise lifetime of owners, captures,
  lazy/deferred values, selected fields and subsequent uses.
- **FR-008**: Provide live notebook execution, mathematical output and inert discovery,
  completion and inspection with exact selected context and actual implementation status.
- **FR-009**: Permit both directions of generic extension and computational replacement
  through the public contract without accommodating changes to existing mathematics,
  kernel, leaf implementations or acceptance, including conforming providers written
  in different languages. Missing definitions are upstream work.
- **FR-010**: Independently assess complete selected questions, primitive correctness
  and real computations; establish generic preservation separately from actual delivery.
  Reject incomplete, substituted or weaker expectations.
- **FR-011**: Maintain fast warm cell feedback, reproducible compatible deployment and
  useful compact diagnostics; defer computation on construction/inspection until demanded.

- **FR-012 — Higher mathematics (restored original FR-021)**: Retain the
  universe-stratified (∞,2)-categorical semantics of the formal owner's
  FOUNDATIONS.md, including points, generalized elements, mapping objects,
  functors, natural transformations and higher modifications. Classifier
  membership retains the selected homotopy-fibre point. Operation and
  diagram-extension classifiers retain all boundaries, fillers and matching
  compatibilities. Use the actual ordinary categorical model for its admitted
  truncated domains; establish independently the adequacy of every reduction
  for each promised observation, action, substitution, composition and
  continuation. For bounded ordinary complexes retain the actual cycle and
  boundary inclusions, quotient maps and induced maps; apply degreewise
  scalar change before taking homology of the extended complex. An ordinary
  complex is not a derived resolution merely because its terms have
  presentations. The appropriate stable/derived ∞-category is the semantic
  object for homological constructions, not an ordinary-category substitute.
  This restores the full [original higher-mathematics requirement](https://github.com/dzackgarza/lean-cas-dsl/blob/main/specs/001-categorical-research-language/spec.md)
  and constitutional C7; it does not require general higher-cell execution
  before an ordinary mathematical workload can be implemented.
- **FR-013 — Coherent arity and presentation operations**: Use the admitted
  operation classifiers and their actual indexed/operadic action; preserve
  the difference between a binary map, an associative fold, a symmetric
  finite-family construction and a chosen inverse lift. For commutative
  rings, generate ideals from the actual free-module morphisms and their
  image factorizations. Select generator presentations in their fibres;
  normalized gcd is the principal-generator choice on its admitted domain.
  The cardinal-valued rank of a matrix is rank of its actual linear-map
  image, with an explicit finite-cardinal/natural comparison. Preserve
  the chosen scalar ring, index object, presentation and comparison through
  later calls. See [the mathematical analysis](research.md#higher-categorical-semantics-and-intrinsic-invariants).
- **FR-014 — Object-directed mathematical discovery ([#10](https://github.com/dzackgarza/cas-dsl/issues/10))**: Inspect an actual selected object or category expression, its inherited constructors and operations, domains, hypotheses, discharged and missing obligations, selected structural composites, actual comparisons, and eligible realizations. Inspect without computing or changing mathematical context. A missing realization is not a missing proof or an invalid reading. The selected basis of a free module gives its actual carrier comparison with a Cartesian power, hence cardinality and (when admitted) selected enumeration; do not invent module-local set operations. This post-baseline requirement includes the GF(5), ℤ, uncountable-field and rank-zero specimens in #10.

### Key Entities

- **Question/reading**: full independently selected judgement, including context and demand.
- **Binding**: a distinct occurrence with type, selected data and valid lifetime.
- **Computational obligation**: formal operation/input form and complete selected arguments.
- **Result/handle**: actual output and retained maps/fields/choices; not semantic authority.
- **Cell/session**: ordered source, committed context and actual outcomes; failed cells do not publish.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: US1 real positive and negative cases hold at their prescribed strata;
  warm cardinal/ring cell feedback <2 s after explicit worker/engine initialization.
- **SC-002**: US2 seven named files and US3 lattice/RX01–08/RX-LIFT files meet every
  unchanged expectation, preserving actual selected data and full continuations.
- **SC-003**: All 153 permanent questions and 134 positive extension questions in 14
  files, plus prescribed negative/control outcomes across all 15 extension files,
  are accounted for exactly once, with complete selected judgements and actual results. Execute all positive
  and negative spike-recovery source questions as well, with their actual
  selected interfaces and continuations.
- **SC-004**: US5 live notebook, all original connected workflows and frozen trials,
  with zero accommodating changes and all lifecycle/inspection controls, succeed.
- **SC-005**: Original source/meaning invariance, independent primitive assessment,
  generic composition/continuation preservation and actual delivery arguments hold
  separately. All original applicable fixed and independent controls hold; no test-only
  semantic authority, skipped prerequisites or proxy completion.
- **SC-006**: One published compatible implementation tuple passes the baseline, including
  final full 99-root 3×3 kernel <60 s on the measured host and full RX-LIFT shared 200000
  heartbeats/22 bindings; no shortened specimen or higher-limit substitute.
  Ordinary focused development feedback stays within the existing 300 s bound.
  The final performance phase does not block unrelated functionality.

## Assumptions

The original .cas corpus and independent mathematical sources are the acceptance oracle;
the mathematical responsibility boundary and shared container are given. The old specification's
V1 A–F obligations remain the full baseline: its SC-001–008, 010–013 and 015–017
fix the detailed controls and budgets, not an additional kernel-first sequence.
The old separate full-B0/broad parity, client, deployment and research scope
(SC-009, 018–029 and original issues #19–#23, #68, #34, #3, #8, #13) is not discarded
or moved into the first slices. The successor's later consumer recovery is separately
owned by [#7](https://github.com/dzackgarza/cas-dsl/issues/7),
[#8](https://github.com/dzackgarza/cas-dsl/issues/8) and
[#9](https://github.com/dzackgarza/cas-dsl/issues/9); every original valid assertion
must be recovered with independent evidence after the initial baseline.
