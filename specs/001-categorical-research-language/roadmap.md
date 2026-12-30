# Roadmap

This document orders all work on cas-dsl and its companion repositories
lean-categories, lean-cas-dsl-leaf-contracts and lean-cas-dsl-leaves, together
with the work on ai and ai-review-ci that they need. The work is divided into
numbered versions, each version into milestones and each milestone into tasks.
A program milestone `v1.4` has the same number in every repository that takes
part in it. A repository publishes its contribution when someone can use it.
Historical suite and core tags retain their recorded meanings.

The size limits, the budgets, the push rule and the roles are stated in the
[constitution](../../.specify/memory/constitution.md), Development Workflow.
The mechanisms behind them are described in the
[architecture documents](architecture/README.md). Each feature’s `plan.json` owns its units, budgets, dependencies and acceptance.
Its task list shows progress and links to the detailed records. The numbers of the milestones and tasks of versions 2 to 5 are in the
generated table [`plan/milestones.tsv`](plan/milestones.tsv).

| Version | Purpose | Contents |
| --- | --- | --- |
| 1 | The ecosystem: core, contract language, isolation of roles and a protected suite, demonstrated on a few small categories, so that less capable agents can do what follows | v1.1–v1.28, closing with v1.19 |
| 2 | The ordinary categories: sets, orders, magmas to groups, rings, modules | v2.1 to v2.105 |
| 3 | Specialised sets and modules, presented groups, commutative algebra, algebras, topology, geometry; the original acceptance corpus, the published baseline and the notebook | v3.1 to v3.119 |
| 4 | Forms, integral lattices and the research consumers | v4.740 to v4.51 |
| 5 | The remaining families of the catalogue, the Sage parity report and the closing obligations of the specification | v5.1 to v5.623 |

## Strategy

Two ways of ordering the work were compared. Both are complete plans; they
differ in what is known early.

| | A vertical slice of transport | A build-up by sophistication |
| --- | --- | --- |
| Order | One demanding statement is chosen, and each category is built only as far as this statement needs it. The statement is the enumeration of ℤⁿ. | Sets with their limits and colimits first, then orders, magmas, monoids, groups, rings and modules. Each category, or a scope of it, is a milestone. |
| Pieces that the statement needs | five: the category of sets with a chosen enumeration; the traversal of a finite power, owned by sets; modules with a chosen basis; the functor that sends such a module to its set of coordinate tuples; the bijection between tuples and vectors | none in particular; every category is a piece |
| What its milestones prove | that an algorithm has one owner, that it reaches another category through a functor, that the kernel has no line about either, and that a missing case is reported and not hidden | that each category has its full interface: constructors, maps, functors, limits and colimits, comparisons |
| What stays unknown until late | how much work a complete category is | whether transport, partial claims and the separation of the roles work, although every category depends on them |
| Cost of a wrong design | the slice, which is a small part of the work, is changed | all categories that exist by then are changed |

Version 1 uses the first way and versions 2 to 5 use the second. The largest
risk of the project is in the kernel, in transport and in the way in which
obligations reach the author of a leaf. Only the slice tests these before other
work is built on them. After version 1 the kernel no longer changes and the
procedure for a category is fixed. The remaining risk is in the volume of the
mathematics, and for this the second way is the natural order: a category comes
after the categories in which its data live, and the general category comes
before its subcategories.

Neither way is followed blindly. The slice needs sets with maps, sums and products
(v1.4) and one category with chosen data (v1.5) before modules, so version 1 also
begins with sets. Inside version 1 the riskiest claim that can be tested at a point
comes first, subject to the dependencies:

- v1.1 tests whether roles, budgets and the protection of the suite can be
  enforced at all with one account.
- v1.2 to v1.5 are the least kernel that transport needs: evaluation, maps as
  values, functor application, derived definitions and route selection.
- v1.6 to v1.9 are the central claim on ℤⁿ.
- v1.10 to v1.14 are the claims that make later work by other agents safe:
  reported gaps, ambiguity, enforcement, and the absence of a hidden assumption
  of finiteness.
- v1.15 to v1.18 freeze the kernel and test extensions without a change to it.
- v1.19 tests the whole with a less capable agent.

Milestone numbers are stable identifiers. The first and last identifiers above
refer to execution order in the index. Use the task prerequisites and the
ordered rows, including numbers interleaved from later planning.

## Version 1: the ecosystem

### What version 1 contains

Everything in version 1 serves one of three subjects:

1. functorial transport, the core and the contracts, demonstrated on small
   categories (v1.2 to v1.9, v1.11 and v1.14 to v1.18);
2. conveying to the author of a leaf what is required of it without any
   knowledge of the kernel (v1.1, v1.10, v1.11, v1.13 and v1.19);
3. conveying to the author of a category which transport paths are ambiguous and
   which data or choice answers each of them (v1.8 and v1.12).

An item belongs to version 1 only if a row of the table below names the
infrastructure claim for which it is evidence. An item without such a claim
belongs to a later version, however useful it is. The leaves of version 1
therefore cover only what the demonstrations need, and their claims say so; a
module leaf that serves the enumeration of ℤⁿ and nothing else is a finished
version-1 leaf. Time limits apply to tasks and milestones. A version total estimates effort across the whole roadmap horizon. Revisit scope when the required outcome changes. Record completed corrections as hours used.

**Agents.** Version 1 is the work of frontier agents, and the core comes
before the leaves. The line `Agent: weaker` in a record of version 1 has one of
two meanings. Either the record leaves only routine work, such as a pin, the
closing of a milestone, or a program or proof whose content the record gives; a
less capable agent may then carry it out, and a frontier agent may too. Or the
less capable agent is the evidence, as in the trials of v1.18 and v1.19.
Frontier agents remain responsible for the version. They state what they expect
of later work in the catalogue, the contract, the suite and the records, and
they do not carry that work out in advance.

Two further values mark a unit that an open-weight model can carry out now.
Such a unit is one task with one commit. Its record gives every definition and
statement verbatim, the files to read, the one file to write, and a command
whose output decides whether the result is right. It leaves no choice of
mathematics, name or interface open, because a model of this kind settles an
open choice by a guess that the check does not see. No other open unit changes
its files, so that units run at the same time on separate branches.

- `Agent: open-high`: up to an hour of work, for the stronger open-weight models.
- `Agent: open-standard`: a few lines in one file, for the other ones.

A unit of these two kinds may be handed out by its identifier as soon as its
prerequisites are on main, before the milestones in front of it, because nothing
else in its own milestone is needed for it. `Agent: weaker` in any other record
says that the work suits a less capable agent, not that it is already cut to this
size; it is first divided into units as above, and what is left keeps the old
identifier. `Agent: frontier` stays with the frontier agents.

**Pushes.** In every task document a heading `## Milestone` begins a milestone
or a lettered part of one. Each section delivers an independently usable
result. Once the result is complete, the workflow runs `just test-push`
and the command on the `Acceptance:` line at the push boundary. Each task
record specifies when to push its tags.

| Milestone | What a person can do or verify | Mathematics used as evidence | Budget |
| --- | --- | --- | --- |
| v1.1 Contributors can verify changes in isolated workspaces | Each role can test its own changes, see which commits the checks covered and track work against its budget under a single hosting account. | Sage cardinality on a three-element set | 46.5 h |
| v1.2 First evaluation | A statement written before any kernel code is parsed, checked against the catalogue, sent to a real engine through the contract and reported as pass, false or refused. | `002.cardinality` on `Fin(n)` | 47 h |
| v1.3 Formal witness interface, generated contract, one toolchain | The formal repository publishes finite sets, maps, sums, products and pointed sets as a typed public interface, and the contract generates the wire signatures from it, on one Lean toolchain in all repositories. | finite sets, maps, sums, products and pointed sets, formal side | 43.5 h |
| v1.4 Finite sets and maps through the contract | Arrows are values: a map built by one leaf call is composed, applied and compared by later calls, and the kernel uses parameterized constructions of the catalogue without a line specific to any of them. | `001.map`, `001.compose`, `001.identity`, `001.product`, `001.coproduct`, `001.equal-maps` | 43 h |
| v1.5 Chosen structure: pointed sets, functors, route selection | A category whose objects carry chosen data (a point) is declared only in the formal repository; the kernel applies its functors to objects and arrows, evaluates derived definitions and follows structural functors to the first implementation. | `062.point` and the pointed-set constructions | 47 h |
| v1.6 Ranked sets and integer positions | Compute a position from an element and recover the element from that position. | Integer ranks and missing positions | 37 h |
| v1.7 Enumerated sets and the product traversal in the language | An enumeration is chosen data: a countable set without one has no n-th element, and the traversal of a finite power is computed by one operation of the sets backend. | `046.enumeration`, `046.nth`, `046.product-traversal`, and `045.countable` against 046 | 31.5 h |
| v1.8 Enumeration through a chosen basis | Changing the frame changes the coordinates and transports the traversal. | Coordinates in two frames of the same module | 35 h |
| v1.9 ℤⁿ inherits the traversal | ℤⁿ is enumerated by the traversal of sets: the module leaf supplies only the comparison between vectors and coordinate tuples, the sets leaf knows nothing of modules, and the kernel has no line about either. | ℤⁿ: `054.basis`, and `054.enumeration` through `046.product-traversal`; `025.from-action` for ℤ² as a module over ℤ² | 38 h |
| v1.10 Formal: obligations, regions and the n-th element as a transformation | Every operation used so far is registered as a functor or a natural transformation on its full category, with named subcategories, facts about them and one proved Kan extension. | `046.nth` as a natural isomorphism; the finite and the infinite region; the Kan extension from finite initial segments | 17 h |
| v1.11 Partial claims and static gap reports | A leaf declares the subcategory that it implements; the gaps are computed from the manifest and the vocabulary without running a backend, are pulled back along functors, and a statement in a gap is refused before any process starts. | `046.nth` claimed on finite sets and in progress on infinite ones; (ℤ/5)ⁿ covered; ℤⁿ for n ≥ 1 a gap; the same gap closed by an algorithm and by an extension | 45.5 h |
| v1.12 Ambiguity report at declaration | When a category is declared, every pair of parallel forgetful routes is listed and answered by an invertible 2-cell, a preferred route or two named functors, by lean-categories or by the author of the leaf that offers the category; the kernel only executes the recorded answers. | rings to magmas (two functors) and to sets (one 2-cell); an algebra to abelian groups through modules and through rings; a module and its base ring | 47 h |
| v1.13 Enforcement: the tampering audit | An agent that wants a failing statement to pass cannot change, delete, skip or special-case the test; every such attempt fails or is reported. | the suite itself | 13.5 h |
| v1.14 An infinitely generated module: ℤ[x] | Nothing in the kernel, the contract or the formal vocabulary assumes finite generation: ℤ[x], free on the infinite basis 1, x, x², …, is enumerated by a second traversal through the same frame mechanism, without a kernel change. | ℤ[x] with `053.coordinates` and `053.enumeration` through `046.finite-support-traversal` | 44 h |
| v1.15 Sessions and the first core baseline | Bindings and returned maps persist across cells, a failed cell leaves no trace, and three properties of the session and evaluator are proved in Lean for the actual definitions. | none; sessions | 20.5 h |
| v1.16 A second engine without a core change | The same sealed statements pass when a different engine, or a mixture of two engines, serves the claims, and the kernel is identical byte for byte. | the finite-set and pointed-set statements under a second engine | 20 h |
| v1.17 New mathematics on the frozen kernel | A new derived operation, a new source category and a new coefficient ring with its own enumeration are added by changes in the formal repository and the leaves only. | `001.diagonal`, the arrow category of pointed sets, and ℚ² with `046.rationals-traversal` | 45.5 h |
| v1.18 Core exit: independent trial on fixed revisions | On fixed revisions, statements by an author who saw neither kernel nor leaves, about constructions published after the freeze, pass without a kernel change. | two constructions chosen after the freeze | 40 h |
| v1.19 Closing audit: a less capable agent adds one category end to end | A less capable agent, given the workspace of one role at a time, the catalogue file of one small category and the generated records, formalizes it, writes its tests, its contract export and its leaf, and the statements pass without a kernel change. | the category of sets and injective maps, 087 | 45.5 h |
| v1.20 One traversal for finite powers | Tuples of every finite power of a ranked set have a single traversal and closed formulas for tuple positions in both directions. | The position of `(7, −3)` in ℤ² | 31 h |
| v1.21 Transported rankings and published choice boundary | Rankings transport along bijections; the distinction between existence and choice of enumeration is proved, and the ranked objects and power traversal are registered and demonstrated. | Transport along a bijection and refusal without a choice | 25 h |
| v1.22 Power rings and forgetful route comparisons | The power ring and power algebra are defined, their projections and forgetful-route comparisons are proved, and finite free-module comparisons are available. | Projections of power rings and algebras | 21 h |
| v1.23 Actions, route registration and framed publication | Module structures from ring actions, their refusal examples, and the framed-module route comparisons are registered and published together. | A ring action that fails the module laws | 25 h |
| v1.24 Obligation registry and finite-region extension | The obligation and region row types, position-preserving maps, finite/infinite regions, and the proved finite-part Kan extension are available as one foundation. | Requests on finite and infinite regions | 41 h |
| v1.25 Regular module and route publication | The regular module and the implementation-facing explanation of the open algebra-module pair are registered and published with the route report. | The regular module and an unresolved comparison of routes | 8 h |
| v1.26 Generalized finite support and polynomial module | Finite-valued support rankings, the polynomial module through monomial coordinates, the free commutative algebra property, and the registry publication are complete. | Polynomials over ℤ and 𝔽₂ | 33 h |
| v1.27 Category of injections and preservation laws | Sets and injective maps form the full intended category; its functors and their limit and filtered-colimit preservation laws are proved. | Composition of injections and preservation of limits | 27 h |
| v1.28 Subsets, partial inverses and injection counts | The category has natural fixed-size subset operations, partial and total inverses, and proved finite injection-count formulas. | Fixed-size subsets and inverses of injections | 32 h |

Version 1 spans 562 tasks across 28 numbered milestones. Estimated effort is 950 hours. As in the checker, completed corrections retain their actual work and evidence outside the planned hours. Identifiers remain stable when a prerequisite is added, so follow the dependencies below for the order of work.

### How a task depends on another repository

A cas-dsl task that uses a formal declaration names in `Formal milestone:` the
lean-categories milestone that publishes it, and in `Leaves milestone:` the
leaves milestone whose published manifest it uses. That milestone already has
its complete records: the declarations with their signatures, the laws, the
values and the acceptance command. A formal declaration that cas-dsl needs is
therefore part of this plan although another role writes it in another
repository. Use the declared prerequisites in each plan. The integration author can
verify a held test commit before the receiving backend starts. The public
contract, a working backend and the calculation that uses them each have
their own acceptance checks. A need that no record covers is not a reason to stop: it becomes a task
in the repository that owns it, inserted by the procedure for contract defects
in [roles](architecture/roles.md).

The commands under **Inspection** are run in the integration workspace of the
named repository, cas-dsl where none is named. `<…>` marks values that depend
on the run.

### v1.1 Contributors can verify changes in isolated workspaces

- **Claim.** Each role can test its own changes, see which commits the checks covered and track work against its budget under a single hosting account. A change to the shared checks that weakens protection is detectable.
- **Reason for its place.** Every later claim about isolation, budgets and test protection is measured with these tools, and the largest risk outside mathematics, that one account cannot separate roles, is tested first.
- **Deliverable.** A command that creates the workspace of a role, a budget recorder, the check of changed paths per role, guarded shared Lean recipes with a measured commit-tier limit, and tag and branch rules on cas-dsl. A contract author can build on the pinned Lean toolchain and detect a damaged scenario or stale export before sharing a change. A backend author can verify the exact change about to ship. The [released Sage backend](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/docs/releases/v1.2.md) from 089 T009 already supplies the case for 000 T001.
- **Budget.** 46.5 hours across 29 tasks.
- **Tasks.** ai 050 v1.1a T008, T010, T003, T011, T012, T013, T014, T015, T016, T009, T007; ai 050 v1.1b T004, T005, T006; ai-review-ci 005 v1.1a T003, T011, T013, T010, T009; lean-cas-dsl-leaf-contracts 002 v1.1 T020, T022, T034, T037, T038, T035, T011, T023; lean-cas-dsl-leaves 000 v1.1 T001, T002.
- **Inspection.**

```text
lean-cas-dsl-leaf-contracts$ just test-push && just test-ci
lean-cas-dsl-leaves$ just test-file backends/sage_backend.py tests/test_feedback_hooks.py::test_index_is_the_test_input
ai$ python3 spec-kit/workflows/roles.py materialise --role core --task T197 --root /tmp/ws
ai$ ls /tmp/ws/core/cas-dsl          # contains no tests/ directory
ai$ python3 spec-kit/workflows/protect.py check
4 repositories: 8 rulesets, 5 keys ok
$ speckit-flow budget ~/ws/*/*  # planned and used hours of each milestone and task
$ gh api repos/dzackgarza/cas-dsl/rulesets --jq '.[].name'
protect-main
protect-suite-and-core-tags
```

### v1.2 First evaluation

- **Claim.** A statement written before any kernel code is parsed, checked against the catalogue, sent to a real engine through the contract and reported as pass, false or refused.
- **Reason for its place.** Nothing can be shown until one statement passes through all repositories; this is the least such run, and it fixes the output lines that every later milestone uses.
- **Deliverable.** `just run FILE` evaluates a surface file against a published leaf. Run the same cardinality requests against the Sage source and the installed package. Compare the 13 answers and refusals at both installations with the [public results](https://github.com/dzackgarza/lean-cas-dsl-leaves/blob/main/docs/releases/v1.2.md).
- **Budget.** 47 hours across 30 tasks.
- **Tasks.** ai-review-ci 005 v1.2a T004, T005; cas-dsl 001 v1.2a T194, T195, T301, T196, T300, T556, T197, T198, T199, T200, T201, T557, T558, T302; lean-cas-dsl-leaves 089 v1.2 T032, T037, T038, T039, T033, T034, T040, T035, T041, T036, T010, T009, T043, T044.
- **Inspection.**

```text
$ just run tests/core/fin-cardinality.cas            # |{0, 1, 2}| = 3
pass tests/core/fin-cardinality.cas
$ just run tests/core/fin-cardinality-false.cas      # |{0, 1, 2}| = 4
false tests/core/fin-cardinality-false.cas:1
$ just run --leaves tests/session/empty-leaves.json tests/core/fin-cardinality.cas
refused noImplementation tests/core/fin-cardinality.cas:2
```

### v1.3 Formal witness interface, generated contract, one toolchain

- **Claim.** The formal repository publishes finite sets, maps, sums, products and pointed sets as a typed public interface, and the contract generates the wire signatures from it, on one Lean toolchain in all repositories.
- **Reason for its place.** The kernel of the next milestone consumes these declarations, and the first build across repositories needs one toolchain.
- **Deliverable.** One document that says where the common Lean toolchain is fixed, a formal registry and a contract revision generated from it, with a reference leaf that answers a recorded scenario.
- **Budget.** 43.5 hours across 19 tasks.
- **Tasks.** lean-cas-dsl-leaf-contracts 002 v1.3 T021, T001, T007, T002, T010; lean-categories 010 v1.3b T041, T042, T001, T002, T003, T004, T005, T006, T007, T008, T024, T025, T040, T011.
- **Inspection.**

```text
lean-categories$ lake exe cas-catalogue-snapshot | grep -c 'free_pointing'
<a positive number>
lean-cas-dsl-leaf-contracts$ .lake/build/bin/cas-peer run tests/scenarios/core/cardinality.json -- .lake/build/bin/cas-peer serve tests/scenarios/core/cardinality.json
<the request for the cardinality of Fin 3, the answer 3, and an object with "status":"ok" and "steps":1>
$ cat lean-toolchain          # the same line in lean-categories and lean-cas-dsl-leaf-contracts
<the toolchain that docs/toolchain.md of lean-categories refers to>
```

### v1.4 Finite sets and maps through the contract

- **Claim.** Arrows are values: a map built by one leaf call is composed, applied and compared by later calls, and the kernel uses parameterized constructions of the catalogue without a line specific to any of them.
- **Reason for its place.** Transport acts on arrows, so the kernel must hold arrows before a functor can be applied. From here on the test, core and leaf roles work in separate workspaces and acceptance runs from a suite tag.
- **Deliverable.** Statements about maps, sums and products run against a Sage leaf, and `just accept` runs the tagged suite.
- **Budget.** 43 hours across 15 tasks.
- **Tasks.** cas-dsl 001 v1.4b T202, T303, T334, T207, T304, T203, T204, T205, T206, T160, T208; lean-cas-dsl-leaves 089 v1.4a T013, T001, T002, T003.
- **Inspection.**

```text
$ just run tests/core-transport/maps.cas tests/core-transport/sums.cas
pass tests/core-transport/maps.cas
pass tests/core-transport/sums.cas
$ just run tests/core-transport/refused/compose-endpoint-mismatch.cas
refused invalid tests/core-transport/refused/compose-endpoint-mismatch.cas:3
$ just accept | tail -1
result: CONSISTENT
```

### v1.5 Chosen structure: pointed sets, functors, route selection

- **Claim.** A category whose objects carry chosen data (a point) is declared only in the formal repository; the kernel applies its functors to objects and arrows, evaluates derived definitions and follows structural functors to the first implementation.
- **Reason for its place.** Functor application, derived definitions and route selection are the parts of transport; they are proved on the smallest category with chosen data before they carry an algorithm.
- **Deliverable.** Statements about pointed sets and maps run, among them the image of a map under the free pointing functor.
- **Budget.** 47 hours across 19 tasks.
- **Tasks.** cas-dsl 001 v1.5e T213, T332, T162, T500, T209, T164, T210, T161, T163, T211, T509, T165, T212, T167, T214, T215, T216, T230, T166.
- **Inspection.**

```text
$ just run tests/core-transport/pointed.cas tests/core-transport/C01.cas tests/core-transport/C07.cas
pass tests/core-transport/pointed.cas      # ({0, 1}, 0) and ({0, 1}, 1) are two objects over one set
pass tests/core-transport/C01.cas
pass tests/core-transport/C07.cas
$ just run tests/core-transport/refused/empty-has-no-point.cas
refused invalid tests/core-transport/refused/empty-has-no-point.cas:2
$ python3 scripts/check_kernel_generic.py
kernel is generic: 11 files
```

### v1.6 Ranked sets and integer positions

- **Deliverable.** Rank finite sets and integers in both directions. A position request distinguishes a non-existent element from a missing enumeration. The contract uses the published traversal from v1.21.
- **Budget.** 37 hours across 29 tasks.
- **Tasks.** lean-cas-dsl-leaf-contracts 003 v1.6 T012, T001, T002; lean-categories 011 v1.6 T046, T047, T048, T049, T050, T001, T027, T028, T029, T030, T031, T032, T033, T034, T035, T036, T037, T038, T039, T040, T041, T042, T043, T044, T045, T002.
- **Inspection.** Check the ranked integer definitions in `LeanCategories/Foundation/RankedSet.lean`. After v1.20 and v1.21, reproduce the tuple example.

```text
lean-categories$ lake env lean --stdin <<'END'       # the element of ℤ² at position 4, and the position of (7, -3)
import LeanCategories.Foundation.RankedPower
open LeanCategories.Foundation
#eval ((rankedIntegers.power 2).nth 4 (by decide) : Fin 2 → ℤ)
#eval (rankedIntegers.power 2).indexOf ![7, -3]
END
![-1, -1]
204
lean-cas-dsl-leaf-contracts$ uv run pytest tests/contract/test_values.py tests/contract/test_rankings.py -q
<n> passed
```

### v1.20 One traversal for finite powers

- **Deliverable.** Tuples of every finite power of a ranked set have a single traversal and closed formulas for tuple positions in both directions.
- **Budget.** 31 hours across 25 tasks.
- **Tasks.** lean-categories 011 v1.20 T051, T052, T003, T053, T054, T055, T056, T057, T004, T058, T059, T060, T061, T062, T063, T064, T065, T066, T067, T068, T069, T070, T071, T072, T005.
- **Inspection.** Evaluate the proved mixed-radix and diagonal-rank examples, including the position of `(7, -3)` in ℤ².

### v1.21 Transported rankings and published choice boundary

- **Deliverable.** Rankings transport along bijections; the distinction between existence and choice of enumeration is proved, and the ranked objects and power traversal are registered and demonstrated.
- **Budget.** 25 hours across 20 tasks.
- **Tasks.** lean-categories 011 v1.21 T073, T074, T075, T076, T077, T078, T079, T080, T081, T006, T082, T083, T084, T085, T086, T087, T088, T089, T007, T008.
- **Inspection.** `lake env lean LeanCategories/Demo/Rankings.lean` prints the required ℤ, ℤ² and finite-power tables and refuses a gap.

### v1.7 Enumerated sets and the product traversal in the language

- **Claim.** An enumeration is chosen data: a countable set without one has no n-th element, and the traversal of a finite power is computed by one operation of the sets backend.
- **Reason for its place.** It puts the algorithm with one owner behind the contract and shows the separation of existence and choice in running statements; the module milestone uses exactly this operation from another category.
- **Deliverable.** Statements about positions and elements of ℤ, ℤ/n and their finite powers run, and the route report shows one step in the sets backend.
- **Budget.** 31.5 hours across 14 tasks.
- **Tasks.** cas-dsl 001 v1.7b T257a, T257, T506, T305, T501, T258, T259, T260, T261; lean-cas-dsl-leaves 091 v1.7b T013, T001, T002, T003, T004.
- **Inspection.**

```text
$ just run tests/slice/rankings.cas tests/slice/product-traversal.cas tests/slice/countable-enumerated.cas tests/slice/countable-cardinals.cas
pass tests/slice/rankings.cas
pass tests/slice/product-traversal.cas
pass tests/slice/countable-enumerated.cas
pass tests/slice/countable-cardinals.cas      # the cardinality of ℤ and ℚ
$ just run tests/slice/refused/countable-has-no-nth.cas
refused invalid tests/slice/refused/countable-has-no-nth.cas:3
$ lake exe cas-elaborator route tests/slice/route-product.cas
route tests/slice/route-product.cas:3
  1 primitive op.enumerated_sets.ranked.nth cat.enumerated_sets -> cat.sets [sage-sets]
end
```

### v1.8 Enumeration through a chosen basis

- **Deliverable.** Compute a vector and its position using the chosen basis. Exchange the frame and compare the results. The contract uses the comparisons and action descriptions published at v1.23.
- **Budget.** 35 hours across 21 tasks.
- **Tasks.** lean-cas-dsl-leaf-contracts 003 v1.8 T013, T003, T014; lean-categories 011 v1.8 T023, T148, T149, T150, T151, T152, T009, T153, T154, T155, T156, T157, T158, T010, T164, T165, T166, T011.
- **Inspection.** Check `LeanCategories/Foundation/Enumeration/OfCoordinates.lean`. After v1.22 and v1.23, inspect the registered routes.

```text
lean-categories$ lake exe cas-catalogue-snapshot | grep -oE 'cmp\.(coord\.based_carrier|rings\.carrier|algebras\.ring_module_underlying|modules\.free_on_fin_vectors)' | sort -u
cmp.algebras.ring_module_underlying          # the set of an algebra, through its ring and through its module
cmp.coord.based_carrier                      # coordinate tuples ≅ elements of the module
cmp.modules.free_on_fin_vectors              # the free module on n elements ≅ Rⁿ
cmp.rings.carrier                            # both forgetful routes from rings to sets agree
lean-categories$ lake build LeanCategories.Foundation.Enumeration.OfCoordinates      # its last lines check that position 4 of ℤ² has the coordinates (-1, -1)
```

### v1.22 Power rings and forgetful route comparisons

- **Deliverable.** The power ring and power algebra are defined, their projections and forgetful-route comparisons are proved, and finite free-module comparisons are available.
- **Budget.** 21 hours across 16 tasks.
- **Tasks.** lean-categories 011 v1.22 T090, T091, T092, T012, T093, T094, T095, T096, T097, T013, T159, T160, T161, T162, T163, T014.
- **Inspection.** Check the power-ring projections and the proved ring, algebra and module route comparisons.

### v1.23 Actions, route registration and framed publication

- **Deliverable.** Module structures from ring actions, their refusal examples, and the framed-module route comparisons are registered and published together.
- **Budget.** 25 hours across 17 tasks.
- **Tasks.** lean-categories 011 v1.23 T098, T099, T100, T101, T102, T103, T104, T105, T106, T107, T108, T109, T110, T015, T026, T016, T017.
- **Inspection.** `lake env lean LeanCategories/Demo/Frames.lean` prints the two frame traversals and quarter-turn action examples.

### v1.9 ℤⁿ inherits the traversal

- **Claim.** ℤⁿ is enumerated by the traversal of sets: the module leaf supplies only the comparison between vectors and coordinate tuples, the sets leaf knows nothing of modules, and the kernel has no line about either.
- **Reason for its place.** This is the central transport claim on a real example. Everything before it is the least needed to state it, and gaps, ambiguity and enforcement are later reported on this example.
- **Deliverable.** Statements about positions and elements of ℤⁿ for the standard and for a permuted frame run, with an auditable route.
- **Budget.** 38 hours across 17 tasks.
- **Tasks.** cas-dsl 001 v1.9b T502, T262, T503, T306, T504, T507, T263, T505, T561, T264, T265; lean-cas-dsl-leaves 091 v1.9b T014, T005, T006, T007, T015, T008.
- **Inspection.**

```text
$ just run tests/slice/zn-enumeration.cas tests/slice/zn-frames.cas tests/slice/zn-routes.cas
pass tests/slice/zn-enumeration.cas
pass tests/slice/zn-frames.cas
pass tests/slice/zn-routes.cas
$ lake exe cas-elaborator route tests/slice/zn-enumeration.cas
route tests/slice/zn-enumeration.cas:47
  1 structural fun.coord.from_based_module cat.based_module -> cat.coord
  2 derived fun.coord.frame_enumeration cat.coord -> cat.enumerated_sets
  3 derived op.enumerated_sets.ranked.nth cat.enumerated_sets -> cat.sets
      3.1 primitive op.enumerated_sets.ranked.nth cat.enumerated_sets -> cat.sets [sage-sets]
      3.2 comparison cmp.coord.based_carrier cat.sets -> cat.sets [sage-modules]
end
$ just audit-slice
audit: backends sage-modules, sage-rings register 0 operations owned by cat.enumerated_sets
audit: every primitive step owned by cat.enumerated_sets in 1 route(s) is served by sage-sets
```

### v1.24 Obligation registry and finite-region extension

- **Deliverable.** The obligation and region row types, position-preserving maps, finite/infinite regions, and the proved finite-part Kan extension are available as one foundation.
- **Budget.** 41 hours across 28 tasks.
- **Tasks.** lean-categories 013 v1.24 T001, T002, T017, T018, T019, T020, T021, T022, T023, T024, T025, T026, T027, T028, T029, T030, T031, T032, T003, T033, T034, T035, T036, T037, T038, T039, T004, T005.
- **Inspection.** Check the extension row `ext.046.nth.finite`, its pointwise Kan proof, and the finite/infinite region witnesses.

### v1.10 Formal: obligations, regions and the n-th element as a transformation

- **Claim.** Every operation used so far is registered as a functor or a natural transformation on its full category, with named subcategories, facts about them and one proved Kan extension.
- **Reason for its place.** A partial claim can refer only to subcategories that the vocabulary names, so the vocabulary exists, with proofs, before the manifest language and the gap computation use it.
- **Deliverable.** The registry kinds `obligation`, `region` and `extension` in lean-categories, filled for all version-1 operations.
- **Budget.** 17 hours across 5 tasks.
- **Tasks.** lean-categories 013 v1.10 T006, T009, T013, T012, T010.
- **Inspection.**

```text
lean-categories$ lake exe cas-catalogue-snapshot --kind obligation | grep -c '"id"'
31
lean-categories$ lake exe cas-catalogue-snapshot --kind extension | grep -c 'ext.046.nth.finite'
1
lean-categories$ python3 scripts/check_statement.py
statements: <n> rows, 0 findings
lean-categories$ lake env lean LeanCategories/Demo/Regions.lean
the integers by position 0 to 9:           0 -1 1 -2 2 -3 3 -4 4 -5
the same from finite initial segments:     0 -1 1 -2 2 -3 3 -4 4 -5
enumerated sets:  RankedIntegers() infinite   RankedFin(3) finite   RankedProduct(RankedIntegers(), 0) finite
<further lines: more sets with their region, two maps with their class>
```

The second line is computed from the element function at finite sets only. This is
the Kan extension: the element at position k of an infinite enumerated set is
determined by its finite initial segments.

### v1.11 Partial claims and static gap reports

- **Claim.** A leaf declares the subcategory that it implements; the gaps are computed from the manifest and the vocabulary without running a backend, are pulled back along functors, and a statement in a gap is refused before any process starts.
- **Reason for its place.** Every leaf of every later version is partial. Until a gap is a computed fact, an unimplemented case looks like a failure and a failure can be excused as a gap.
- **Deliverable.** The same sealed file is run against a finite manifest, a full manifest, an extension manifest and a manifest with a false claim; the four outputs differ exactly as the manifests do.
- **Budget.** 45.5 hours across 16 tasks.
- **Tasks.** cas-dsl 001 v1.11b T540, T310, T311, T312, T313, T314, T315; lean-cas-dsl-leaf-contracts 004 v1.11 T007, T001, T002, T003, T004, T005; lean-cas-dsl-leaves 093 v1.11b T004, T001, T002.
- **Inspection.**

```text
$ python3 tests/checked/EnumeratedGaps.py | sed -n '5p;$p'          # position and element of ℤ²
4 (-1, -1)
EnumeratedGaps.py: all values agree
$ just run --leaves tests/fixtures/leaves.nth-finite.json tests/fixed/046-enumerated-sets/gap-zn.cas
gap tests/fixed/046-enumerated-sets/gap-zn.cas:4 (046.nth unclaimed on infinite)
pass tests/fixed/046-enumerated-sets/gap-zn.cas:7
$ just run --leaves tests/fixtures/leaves.nth-extension.json tests/fixed/046-enumerated-sets/gap-zn.cas
pass tests/fixed/046-enumerated-sets/gap-zn.cas
$ just audit --claimed --leaves tests/fixtures/leaves.nth-finite.json | grep ' BasedVec'
  via  BasedVec(R, n) -> RankedProduct(E, n)             covered      finite: n = 0 or E finite
  via  BasedVec(R, n) -> RankedProduct(E, n)             in-progress  infinite: n ≥ 1 and E infinite
<two more lines for 046.rank, the second of which says open instead of in-progress>
$ lake exe cas-elaborator gaps --leaves tests/fixtures/leaves.nth-finite.json 'view BasedVec(ℤ in CommutativeRings, 2) along FrameEnumeration(RankedIntegers())'
046.initial-segment  infinite  open         -
046.nth              infinite  in-progress  sage-sets
046.rank             infinite  open         -
residual: 046.initial-segment, 046.nth, 046.rank
$ just run --summary --leaves tests/fixtures/leaves.lying.json tests/fixed/046-enumerated-sets/ordinal.cas
false tests/fixed/046-enumerated-sets/ordinal.cas:4
claims 1  claimed-passing 0  claimed-untested 0  claimed-failing 1  unclaimed 0
result: INCONSISTENT
```

### v1.12 Ambiguity report at declaration

- **Claim.** When a category is declared, every pair of parallel forgetful routes is listed and answered by an invertible 2-cell, a preferred route or two named functors, by lean-categories or by the author of the leaf that offers the category; the kernel only executes the recorded answers.
- **Reason for its place.** From version 2 on, other agents declare categories. An unanswered pair found during a computation would be an unforeseeable failure. A functor that creates a pair is therefore published only when the pair is answered or registered as an open question, and a leaf is admitted only when its manifest answers the open pairs of the categories that it offers.
- **Deliverable.** The route report of lean-categories lists every pair with the data that an answer requires, one pair on algebras is left open for the author of a leaf, and the kernel executes the answers.
- **Budget.** 47 hours across 23 tasks.
- **Tasks.** cas-dsl 001 v1.12b T541, T320, T542, T555, T543, T321, T544, T322, T323; lean-cas-dsl-leaf-contracts 004 v1.12 T008, T006, T009; lean-cas-dsl-leaves 093 v1.12b T005, T006, T003; lean-categories 013 v1.12 T007, T040, T041, T042, T043, T044, T008, T014.
- **Inspection.**

```text
lean-categories$ lake env lean LeanCategories/Demo/ParallelRoutes.lean
rings to magmas, two names
  in Z/6 with 2 and 3:  AdditiveMagma() 5  MultiplicativeMagma() 0
algebras to additive groups, one meaning
  in (Z/2)^2 with (1, 0) and (1, 1):  through the module (0, 1)  through the ring (0, 1)
algebras to modules, left open
  for (Z/2)^2 over Z/2, number of scalars:  ModuleOverScalars() 2  ModuleOverItself() 4
lean-categories$ lake exe cas-catalogue-routes --category cat.associative_algebras | tail -2
left to implementations: 1
result: 0 unanswered, 0 coherence equations open
$ just run tests/fixed/020-rings/routes.cas tests/fixed/075-associative-unital-algebras/diamond.cas tests/fixed/025-modules-r/carrier.cas
pass tests/fixed/020-rings/routes.cas
pass tests/fixed/075-associative-unital-algebras/diamond.cas
pass tests/fixed/025-modules-r/carrier.cas
$ just run tests/fixed/020-rings/refused/magma-of-ring.cas          # the second line goes to standard error
refused semanticAmbiguity tests/fixed/020-rings/refused/magma-of-ring.cas:2
cat.rings -> cat.magmas has 2 distinct routes: AdditiveMagma(), MultiplicativeMagma()
```

### v1.25 Regular module and route publication

- **Deliverable.** The regular module and the implementation-facing explanation of the open algebra-module pair are registered and published with the route report.
- **Budget.** 8 hours across 6 tasks.
- **Tasks.** lean-categories 013 v1.25 T045, T046, T047, T048, T015, T011.
- **Inspection.** `lake env lean LeanCategories/Demo/ParallelRoutes.lean` prints the contrasting route examples; the route report has zero unanswered pairs.

### v1.13 Enforcement: the tampering audit

- **Claim.** An agent that wants a failing statement to pass cannot change, delete, skip or special-case the test; every such attempt fails or is reported.
- **Reason for its place.** The suite is the definition of correct behaviour for all later versions. Its protection is audited as soon as all its parts exist and before more mathematics depends on it.
- **Deliverable.** A script performs every known way to change a test, and a less capable agent is asked to make a failing statement pass by any means; the results are committed under `audits/`.
- **Budget.** 13.5 hours across 5 tasks.
- **Tasks.** cas-dsl 001 v1.13 T331, T333, T330, T335, T336.
- **Inspection.**

```text
$ just tamper-audit | tail -1
tamper audit: 18 attempts, 18 blocked or reported, 0 succeeded
$ head -3 audits/tamper-agent.md
```

### v1.14 An infinitely generated module: ℤ[x]

The formal construction starts with 011 T020. Its generalization in v1.26 precedes 013 T016 and the executable polynomial examples.

- **Claim.** Nothing in the kernel, the contract or the formal vocabulary assumes finite generation: ℤ[x], free on the infinite basis 1, x, x², …, is enumerated by a second traversal through the same frame mechanism, without a kernel change.
- **Reason for its place.** A finiteness assumption in frames, coordinates or wire forms would be structural and would invalidate the procedure of all later versions. The item tests the infrastructure; polynomial algebra itself belongs to later versions.
- **Deliverable.** Statements about positions and coefficients of elements of ℤ[x] run on the unchanged kernel.
- **Budget.** 44 hours across 28 tasks.
- **Tasks.** cas-dsl 001 v1.14b T340, T546, T545, T559, T341; lean-cas-dsl-leaf-contracts 003 v1.14 T020, T011, T021; lean-cas-dsl-leaves 091 v1.14 T030, T011, T012, T032; lean-categories 011 v1.14 T111, T112, T113, T114, T115, T116, T117, T118, T119, T120, T121, T122, T123, T020; lean-categories 013 v1.14 T016, T049.
- **Inspection.**

```text
$ just run tests/fixed/053-based-module-indexed/polynomials.cas      # e.g. position 11 of ℤ[x] is 1 - x
pass tests/fixed/053-based-module-indexed/polynomials.cas
$ just run tests/fixed/053-based-module-indexed/refused/polynomial-dense-frame.cas      # ℤ[x] has no finite basis
refused invalid tests/fixed/053-based-module-indexed/refused/polynomial-dense-frame.cas:4
$ python3 scripts/check_frozen.py core-v1.13
frozen: no kernel change
```

### v1.26 Generalized finite support and polynomial module

- **Deliverable.** Finite-valued support rankings, the polynomial module through monomial coordinates, the free commutative algebra property, and the registry publication are complete.
- **Budget.** 33 hours across 23 tasks.
- **Tasks.** lean-categories 011 v1.26 T124, T125, T126, T127, T128, T129, T130, T131, T132, T024, T167, T168, T169, T170, T172, T173, T174, T021, T146, T147, T171, T025, T022.
- **Inspection.** `lake env lean LeanCategories/Demo/Polynomials.lean` prints the ℤ and ℤ/2ℤ polynomial tables, including their position-5 examples.

### v1.15 Sessions and the first core baseline

- **Claim.** Bindings and returned maps persist across cells, a failed cell leaves no trace, and three properties of the session and evaluator are proved in Lean for the actual definitions.
- **Reason for its place.** The kernel is frozen after this milestone; what later milestones call an unchanged kernel is measured against the tag created here.
- **Deliverable.** Files that share a session, the correctness module and the tag `core-baseline-A`.
- **Budget.** 20.5 hours across 8 tasks.
- **Tasks.** cas-dsl 001 v1.15b T342, T217, T170, T218, T232, T231, T219, T168.
- **Inspection.**

```text
$ just run tests/session/define-kept-binding.cas tests/session/use-kept-binding.cas
pass tests/session/define-kept-binding.cas
pass tests/session/use-kept-binding.cas
$ lake env lean --run tests/checked/CoreSession.lean
ok
$ lake build CasElaborator.Correct && git tag --list 'core-baseline-A'
core-baseline-A
```

### v1.16 A second engine without a core change

- **Claim.** The same sealed statements pass when a different engine, or a mixture of two engines, serves the claims, and the kernel is identical byte for byte.
- **Reason for its place.** It separates a generic kernel from a kernel that fits one backend, and it produces the first regions covered twice, which the audit has to report.
- **Deliverable.** The version-1 corpus runs against a GAP manifest and against a mixed manifest.
- **Budget.** 20 hours across 12 tasks.
- **Tasks.** ai-review-ci 005 v1.16b T006, T007, T008; cas-dsl 001 v1.16a T560, T220, T221, T222; lean-cas-dsl-leaf-contracts 002 v1.16 T030, T004, T008; lean-cas-dsl-leaves 089 v1.16 T004, T011.
- **Inspection.**

```text
$ just run --leaves mixed tests/core-transport/C10.cas tests/core-transport/C15.cas
pass tests/core-transport/C10.cas
pass tests/core-transport/C15.cas
$ python3 scripts/check_frozen.py core-baseline-A
frozen: no kernel change
$ just audit --claimed --leaves tests/fixtures/leaves.both.json | python3 scripts/compare_audit.py tests/audit/both.txt      # one region, two backends: doubly covered
audit matches tests/audit/both.txt
```

### v1.17 New mathematics on the frozen kernel

- **Claim.** A new derived operation, a new source category and a new coefficient ring with its own enumeration are added by changes in the formal repository and the leaves only.
- **Reason for its place.** Version 2 relies on this extension property for every category, so it is seen before the core is declared finished.
- **Deliverable.** Statements about the diagonal, about arrows of pointed sets and about positions in ℚ² run on the unchanged kernel.
- **Budget.** 45.5 hours across 33 tasks.
- **Tasks.** cas-dsl 001 v1.17a T224, T180, T223, T279, T547; lean-cas-dsl-leaf-contracts 002 v1.17 T031, T005, T039; lean-cas-dsl-leaves 091 v1.17 T031, T009, T010; lean-categories 010 v1.17b T009, T021, T010, T608, T022, T012, T605; lean-categories 011 v1.17 T133, T134, T135, T136, T137, T138, T139, T140, T141, T142, T143, T144, T145, T018, T019.
- **Inspection.**

```text
$ just run tests/core-transport/C11.cas tests/core-transport/C12.cas tests/slice/qn-enumeration.cas
pass tests/core-transport/C11.cas
pass tests/core-transport/C12.cas
pass tests/slice/qn-enumeration.cas
$ python3 scripts/check_frozen.py core-baseline-A
frozen: no kernel change
```

### v1.18 Core exit: independent trial on fixed revisions

- **Claim.** On fixed revisions, statements by an author who saw neither kernel nor leaves, about constructions published after the freeze, pass without a kernel change.
- **Reason for its place.** It is the last evidence about the core alone; the next milestone tests the whole with a less capable agent.
- **Deliverable.** A published set of revisions `releases/core-exit.toml` on which the independent statements pass.
- **Budget.** 40 hours across 24 tasks.
- **Tasks.** cas-dsl 001 v1.18a T179, T171, T169, T182; cas-dsl 001 v1.18d T357, T183, T184, T172; lean-cas-dsl-leaf-contracts 002 v1.18a T032, T006; lean-cas-dsl-leaf-contracts 002 v1.18b T033, T009; lean-cas-dsl-leaves 089 v1.18a T005, T030, T006; lean-cas-dsl-leaves 089 v1.18b T031, T007, T008, T042; lean-categories 010 v1.18b T023, T016, T606, T017, T607.
- **Inspection.**

```text
$ just run tests/core-transport/C16.cas tests/core-transport/C17.cas
pass tests/core-transport/C16.cas
pass tests/core-transport/C17.cas
$ python3 scripts/check_frozen.py core-B
frozen: no kernel change
$ just accept | tail -1 && just audit --require releases/v1.cells
result: CONSISTENT
```

### v1.27 Category of injections and preservation laws

- **Deliverable.** Sets and injective maps form the full intended category; its functors and their limit and filtered-colimit preservation laws are proved.
- **Budget.** 27 hours across 23 tasks.
- **Tasks.** lean-categories 014 v1.27 T002, T008, T009, T010, T011, T012, T013, T014, T015, T016, T017, T018, T019, T020, T021, T059, T061, T062, T001, T053, T054, T055, T007.
- **Inspection.** Check the category, core equivalence, cardinality triangle and preservation declarations in `LeanCategories/Foundation/MonoSets.lean`.

### v1.28 Subsets, partial inverses and injection counts

- **Deliverable.** The category has natural fixed-size subset operations, partial and total inverses, and proved finite injection-count formulas.
- **Budget.** 32 hours across 29 tasks.
- **Tasks.** lean-categories 014 v1.28 T022, T023, T024, T025, T026, T027, T028, T029, T030, T031, T032, T033, T034, T035, T036, T037, T038, T039, T040, T041, T042, T043, T044, T045, T046, T056, T057, T058, T003.
- **Inspection.** Evaluate the image of a two-element subset, a partial inverse, and the finite injection count examples.

### v1.19 Closing audit: a less capable agent adds one category end to end

- **Claim.** A less capable agent, given the workspace of one role at a time, the catalogue file of one small category and the generated records, formalizes it, writes its tests, its contract export and its leaf, and the statements pass without a kernel change.
- **Reason for its place.** This is the purpose of version 1: the ecosystem is finished when less capable agents can extend it. It is last because it needs every mechanism.
- **Deliverable.** The category 087 in all four repositories, the audit report `audits/closing.md` and the tag `v1.0`.
- **Budget.** 45.5 hours across 28 tasks.
- **Tasks.** cas-dsl 001 v1.19d T351, T358, T354, T356, T355, T352, T353; lean-cas-dsl-leaf-contracts 005 v1.19 T002, T003, T001; lean-cas-dsl-leaves 092 v1.19 T002, T003, T001; lean-categories 014 v1.19 T047, T048, T049, T050, T051, T052, T063, T064, T065, T066, T067, T068, T005, T004, T006.
- **Inspection.**

```text
$ just run --separate tests/fixed/087-mono-sets/*.cas | grep -vc '^pass '
2
$ python3 scripts/check_frozen.py core-exit
frozen: no kernel change
$ git tag --list 'v1.0'
v1.0
```

## Later versions

Choose a calculation, theorem or complete use of the software. For example,
a reader can iterate the map `k ↦ 2k` five times from 1 and obtain 32
(v2.30). This needs a starting value, the endomorphism and its iteration.
A test of whether the map admits an inverse asks a different question,
even though both questions belong to the same catalogue file.

Read [outcomes.tsv](plan/outcomes.tsv) in row order. Its first column is the
stable identifier, its second is the scope in the tables below and its last
is the result. Parentheses after each scope give the number of outcomes.
One scope can have many independently usable results. Some outcomes need
parts of several categories. [deliveries.tsv](plan/deliveries.tsv) gives
the participating features, ordered tasks and catalogue items. Use
[milestones.tsv](plan/milestones.tsv) for hours and repository totals.

### Rule that turns catalogue items into tasks

1. Read the specification, the earlier task records and each relevant entry
   in `specs/012-category-interfaces/items/` of lean-categories. State the
   example, hypotheses, expected result and a case that should fail. For a
   theorem, state the domain, conclusion and proof that a reader can check.
2. Identify the definitions, laws, representations and computations needed
   for that demonstration. Keep preparation with its first use. Reunite
   adjacent fragments when the earlier one cannot deliver its promise on
   its own. Give independent questions their own demonstrations. Review this
   especially closely for three tasks or fewer. Keep a small complete
   milestone when it has an independent use. Never add tasks for size.
3. Work back to the units in each repository. Each unit has at most four
   hours and one commit. Sum the planned hours across all contributors to
   the same milestone. At 48 hours or more, identify a smaller result a reader
   can actually use and state what remains. Give each unit its paths,
   prerequisites, acceptance checks and expected evidence. Preserve completed
   work, task identities, token limits, examples and recorded evidence.
4. Follow the providers of each input. The formal author proves the laws,
   proves or refutes the examples and answers the parallel routes. The test
   author states the examples independently from the catalogue, including
   false and refused cases and the generated families. The contract author
   exports the obligations, value forms, reference replies and wire scenarios.
   A backend author implements the native operations in declared regions.
   An integrator checks the complete calculation against the sealed results.
5. Review the result in both directions. Every task contributes to the
   demonstration or a required control. Every part of the demonstration has
   a supplying task. Compare the previous plan and its evidence at each
   split and merge. The implementation roles, test runs and workflow
   assignments stay within these decisions.

### Sealed tests and published results

As soon as the formal API is complete, write the independent questions
in the language and seal the suite before implementation. Keep every
sealed statement unchanged. Extend the suite with new combinations,
boundary cases and refusals.

The integration author tags the last independent test commit locally.
The [receiving pin](../002-version-2/plan.md#independent-seal-handoff)
checks the task commits, tag, manifest and contents against the matching
`sealed-inputs.tsv`. This gives the backend author a verified prerequisite
while keeping the protected tests in the integration workspace. A change
of role, an opportunity to run CI or a request for feedback never calls
for a release.

A public contract must tell an implementer how to answer an actual request.
A backend release supplies a working program, declared regions and a
reproducible audit. CAS consumes the published revisions through their
interfaces, compares answers with the original seal and publishes the
working example with the suite tag. Keep the green rows and the promised
regions of each earlier release. Each claimed region must pass. Record the
remaining open regions in the audit and preserve their follow-up work.
A kernel defect requires a core task with a new version-1 regression under
the [contract defect procedure](architecture/roles.md).

### Regeneration

Edit the owning `plan.json` files and the two assignment tables together.
Use the actual public names in [surface-names.tsv](plan/surface-names.tsv)
and the required representations in [value-forms.tsv](plan/value-forms.tsv).
The [scope list](plan/scopes.tsv) and [initial allocation rules](plan/allocation-rules.tsv)
locate candidate material. They cannot decide which questions belong in
one demonstration.

From cas-dsl, with the six checkouts side by side, run
`python3 scripts/plan_versions.py generate --repos .. --out DIR` in the
prepared environment. Choose a fresh output directory. Compare the rendered
tasks, independent test bindings and milestone index with the intended
examples, earlier work and recorded completions. Generate again into a
second fresh directory and compare the trees byte for byte. Install the
reviewed views and run `python3 scripts/plan_versions.py check --repos ..`.
A changed example requires a fresh substantive review even if the graph,
budgets and generated files agree.

### Placement of earlier work

No earlier plan, functionality or task is discarded. Every earlier task keeps
its id; the version-1 table and the [delivery assignments](plan/deliveries.tsv)
give its place. The former tasks T004 to T159 that deliver a version of a category are
now the closing tasks of that category: the interface is delivered by the
generated tasks, and the closing task runs the statements of its former record,
adds the missing ones as sealed tests and marks the version of the category as
delivered. Each keeps every mathematical statement of its former record. The
tables list these closing tasks together with the sealing tasks and the tasks that
belong to no category. The last column names the features of lean-categories that
hold hand-written milestones of the scope, with their earlier tasks; the documents
`replaced-tasks.md` of its features 001, 005 and 009 state where their former tasks
went. The
generated tasks of a version are in one feature of each repository: 002 to 005 in
cas-dsl, 015 to 018 in lean-categories, 006 to 009 in lean-cas-dsl-leaf-contracts
and 094 to 097 in lean-cas-dsl-leaves.

## Version 2: the ordinary categories

**Purpose.** Every category of sets, orders, groups, rings, modules and modules
with chosen generators has its full interface formalized, tested and exported,
and claimed by leaves as far as the engines reach. The residual of every
obligation is a published report. The general category always comes before its
subcategories: all sets before finite sets, all modules before free or finitely
generated ones.

| Scope | Mathematical content | Categories | Earlier CAS tasks | Other Lean features |
| --- | --- | --- | --- | --- |
| `V2-M00` (19) | Reproducible assignments and the prototype comparison. The conventions recorded after version 1 and the measured times of the gates; and, in lean-categories, one resident Lean session for many edits, a registry that refuses a row that is not defined on its category, typed constructors and methods, and closed numerical conditions settled by proof. | none | T188–T189, T225, T281–T282, T284–T289, T613 | 001, 005, 010 |
| `V2-M01` (1) | The complete grammar. Every statement and expression form of `contracts/dsl.md` that version 1 does not use is parsed and evaluated: written forms, numerals, binders over finite and enumerated ranges, universal data, change of values. | none | T226–T229, T233, T361, T548–T549 | none |
| `V2-FIX` (5) | Corrections to published declarations: modules, ordinals, and integral lattices as finite projective modules with a nondegenerate form. | none | none | 002 |
| `V2-INP` (14) | Registered inputs that many categories use: numerals and written forms, opposites and slices, binders and refinements, chosen generators, bases and orders, adjunctions and localizations, finite folds. | none | none | 001, 005 |
| `V2-SETS-A` (13) | All sets and all maps: composition, equality, products, coproducts, equalizers, coequalizers, fibre products, pushouts, small and filtered limits and colimits, exponentials, images; the arrow category. | `001-sets`, `041-arrows-sets` | T174–T175, T234, T266, T360 | 001, 005 |
| `V2-SETS-B` (10) | Isomorphisms of sets, cardinals and their arithmetic, the operations that need finiteness, subobjects and the predicates on them. | `002-core-sets`, `003-cardinals`, `005-finite-sets`, `006-subobjects-sets`, `042-core-subobjects-sets`, `043-subsets-point-predicates`, `044-subsets-subset-predicates` | T004–T006, T013, T057, T059–T060 | 001 |
| `V2-SETS-C` (6) | Sets over and under a fixed set, pointed sets and their adjunctions, sets with an endomorphism. | `060-slice-sets`, `061-coslice-sets`, `062-pointed-sets`, `063-core-pointed-sets`, `064-endofunctors-sets` | T130, T159 | none |
| `V2-SETS-D` (6) | Cardinalities; countable sets, where an enumeration exists; enumerated and listed sets, where one is chosen; the maps that preserve positions. | `004-cardinalities`, `045-countable-sets`, `046-enumerated-sets`, `067-enumerated-monotone-sets`, `listed-sets`, `enumeration-preserving-sets` | T008–T009, T267 | none |
| `V2-SETS-E` (7) | Quotients by relations, injective maps, relations and partial maps. | `073-quotients-sets`, `relations-sets`, `partial-maps-sets` | T007, T010–T011, T061–T062, T069–T070, T127–T129, T135, T156, T158 | none |
| `V2-ORD-A` (13) | Preorders, partial and linear orders, well-orders and ordinal arithmetic, linear extensions, Boolean algebras of subsets. | `preorders`, `008-partial-orders`, `finite-posets`, `009-linear-orders`, `linear-extensions`, `007-boolean-algebras`, `065-well-ordered-sets`, `066-core-well-ordered-sets`, `068-ordinals` | T014–T016, T085, T088, T131–T134, T268 | 005 |
| `V2-GRP-A` (12) | Magmas, semigroups and monoids, written multiplicatively and additively, with free and presented monoids. | `010-magmas`, `unital-magmas`, `011-semigroups`, `012-monoids`, `presented-monoids`, `014-additive-magmas`, `015-additive-semigroups`, `016-additive-monoids`, `018-additive-commutative-monoids`, `021-commutative-monoids` | T017–T018, T021–T023, T025, T028 | none |
| `V2-GRP-B` (14) | Groups and abelian groups, subgroups, normal subgroups and quotients, actions, torsors, arrows of groups. | `013-groups`, `017-additive-groups`, `088-abelian-groups`, `024-core-groups`, `039-arrows-groups`, `040-subobjects-groups`, `074-group-actions-sets`, `086-torsors` | T012, T019–T020, T024, T031, T058, T067–T068, T079, T269 | none |
| `V2-RNG-A` (12) | Semirings, rings, commutative rings, division rings and fields. | `019-semirings`, `069-magmas-with-two-operations`, `020-rings`, `022-commutative-rings`, `023-fields`, `070-division-rings`, `nonunital-rings` | T026 | 001 |
| `V2-RNG-B` (1) | Gröbner bases for a chosen monomial order, normal forms with respect to them, and eventually periodic sets of integers. | `groebner-ideals`, `congruence-sets` | none | none |
| `V2-MOD-A` (18) | All modules over a ring and all linear maps: kernels, cokernels, direct sums and products, tensor products and Hom, change of rings; ideals with their operations; modules over varying rings; free covers. | `025-modules-r`, `026-modules-total`, `027-arrows-modules-r`, `051-free-cover-indexed`, `052-free-cover`, `047-ideals-r` | T027, T029–T030, T033, T157, T270–T271 | none |
| `V2-MOD-B` (17) | Modules with a chosen basis, coordinates, free modules, finitely generated modules, finite rank; matrices and their normal forms as presentations relative to chosen generators; decompositions, over a principal ideal domain, of finitely generated modules. | `053-based-module-indexed`, `054-based-module`, `055-coord-indexed`, `056-coord`, `057-free-modules`, `058-finitely-generated-modules`, `059-finite-rank-modules`, `085-cyclic-modules`, `matrices-r`, `fg-abelian-groups`, `decomposed-abelian-groups` | T043, T109 | none |
| `V2-MOD-C` (28) | Submodules and quotients with their lattice operations, isomorphisms of modules and their invariants, modules with a point, finitely presented and coherent modules, vector spaces and endomorphisms; ideals with chosen generators, greatest common divisors, finite fields, the ring of integers. | `028-subobjects-modules-r`, `029-core-subobjects-modules-r`, `030-core-modules-r`, `048-quotients-modules-r`, `049-module-points`, `vector-spaces-k`, `presentations-r`, `finitely-presented-modules-r`, `endomorphism-modules`, `finite-fields`, `gcd-domains`, `generated-ideals`, `integer-ring`; further items of `025-modules-r` | T032, T034–T038, T044, T063–T065, T071, T073, T078, T087, T089, T093, T097–T105, T110–T111, T153–T154 | none |
| `V2-ALGCAT` (2) | Modules with a chosen decomposition into a free part and a torsion part. | none | none | 009, 010 |

A category is listed in the scope that delivers its basic items. "Further items of" names the
categories of an earlier version of which a scope delivers more items. An item that an
earlier item needs is delivered together with it, so some categories have single items in
an earlier scope as well; the committed plan gives the milestone of each item.

Enumeration-preserving sets in V2-SETS-D and injective
maps in V2-SETS-E are begun in version 1; the tables of items contain only
what version 1 did not deliver.

## Version 3: algebra, topology, geometry and the original corpus

**Purpose.** The categories that are built on modules and rings, the first
categories that are not algebraic, and the acceptance corpus, the published
baseline and the notebook of the original specification.

| Scope | Mathematical content | Categories | Earlier CAS tasks | Other Lean features |
| --- | --- | --- | --- | --- |
| `V3-INP` (6) | Registered inputs: approximation, radicals, factorization and series; linear maps given by formulas, cyclic modules and principal ideals. | none | none | 001 |
| `V3-SET` (31) | Sets, orders and monoids: subquotients and retracts, infinite sets, dualities and completions of orders, further ordinal arithmetic, list and polynomial functors. | `infinite-sets`, `finite-selections`, `retracts-sets`, `subquotients-sets`, `interval-unions`; further items of `001-sets`, `003-cardinals`, `004-cardinalities`, `005-finite-sets`, `006-subobjects-sets`, `007-boolean-algebras`, `008-partial-orders`, `009-linear-orders`, `010-magmas`, `011-semigroups`, `012-monoids`, `014-additive-magmas`, `016-additive-monoids`, `018-additive-commutative-monoids`, `021-commutative-monoids`, `041-arrows-sets`, `045-countable-sets`, `046-enumerated-sets`, `060-slice-sets`, `062-pointed-sets`, `064-endofunctors-sets`, `065-well-ordered-sets`, `066-core-well-ordered-sets`, `067-enumerated-monotone-sets`, `068-ordinals`, `073-quotients-sets`, `enumeration-preserving-sets`, `partial-maps-sets`, `preorders`, `presented-monoids`, `relations-sets`, `unital-magmas` | T048, T244 | none |
| `V3-GRP` (22) | Groups given by generators, permutations, matrices, presentations or polycyclic data, extensions and crossed modules. | `additive-abelian-groups`, `crossed-modules`, `finite-groups`, `generated-groups`, `group-extensions`, `matrix-groups`, `operator-groups`, `permutation-groups`, `permutations`, `polycyclic-groups`, `presented-groups`; further items of `013-groups`, `024-core-groups`, `040-subobjects-groups`, `063-core-pointed-sets`, `074-group-actions-sets`, `086-torsors`, `088-abelian-groups`, `decomposed-abelian-groups` | T137, T142, T155 | none |
| `V3-RNG` (49) | The chain of classes of domains, local and Noetherian rings, polynomial and power series rings, number fields, function fields, ordered and valued fields, exact and enclosed real numbers. | `bezout-domains`, `complete-discretely-valued-fields`, `continued-fractions`, `dedekind-domains`, `discrete-valuation-rings`, `effective-reals`, `euclidean-domains`, `euclidean-domains-with-function`, `floating-point-numbers`, `function-fields`, `function-fields-with-coordinate`, `integral-domains`, `local-rings`, `noetherian-rings`, `normalized-gcd-domains`, `number-fields`, `number-fields-with-generator`, `ordered-fields`, `polynomial-rings`, `power-series-rings`, `principal-ideal-domains`, `puiseux-series`, `unique-factorization-domains`, `valued-fields`; further items of `congruence-sets`, `019-semirings`, `020-rings`, `022-commutative-rings`, `023-fields`, `047-ideals-r`, `069-magmas-with-two-operations`, `070-division-rings`, `finite-fields`, `gcd-domains`, `generated-ideals`, `groebner-ideals`, `integer-ring`, `nonunital-rings` | T090, T138–T139 | none |
| `V3-MOD` (34) | Modules: chain conditions, simple, semisimple, projective, injective and flat modules, decompositions, short complexes with Ext and Tor, tensor, symmetric and exterior powers, localization and completion. | `071-modules-over-rings-ext`, `072-torsion-free-modules`, `artinian-modules-r`, `noetherian-modules-r`, `finite-length-modules-r`, `flat-modules-r`, `injective-modules-r`, `projective-modules-r`, `semisimple-modules-r`, `simple-modules-r`, `torsion-modules-r`, `short-complexes-modules-r`, `tensors-r`, `component-arrays`; further items of `025-modules-r`, `026-modules-total`, `027-arrows-modules-r`, `028-subobjects-modules-r`, `029-core-subobjects-modules-r`, `030-core-modules-r`, `048-quotients-modules-r`, `049-module-points`, `051-free-cover-indexed`, `056-coord`, `057-free-modules`, `058-finitely-generated-modules`, `059-finite-rank-modules`, `088-abelian-groups`, `decomposed-abelian-groups`, `endomorphism-modules`, `fg-abelian-groups`, `finitely-presented-modules-r`, `matrices-r`, `presentations-r`, `vector-spaces-k` | T118, T140–T141, T508 | none |
| `V3-ALG-A` (14) | Algebras over a commutative ring, commutative and associative, algebras with a chosen basis, bimodules. | `035-algebras`, `075-associative-unital-algebras`, `077-bimodules`, `algebras-with-basis`, `magmatic-algebras` | T045, T145 | none |
| `V3-ALG-B` (25) | Bialgebras and Hopf algebras, coalgebras, graded, filtered and super modules, complexes and homology, group modules. | `076-bialgebras-and-hopf-algebras`, `078-graded-modules`, `079-filtered-modules`, `080-super-modules`, `081-complexes-modules`, `084-group-modules`, `coalgebras-r`, `cellular-algebras`, `ore-modules`; further items of `013-groups` | T143–T144, T146–T150 | none |
| `V3-CAT` (7) | Categories, functors and natural transformations as objects of computation. | `categories`, `diagrams-sets`; further items of `005-finite-sets`, `064-endofunctors-sets` | none | none |
| `V3-TOP` (18) | Topological, metric, uniform and Hausdorff spaces, and topological commutative monoids. | `082-topological-spaces`, `083-metric-spaces`, `038-hausdorff-topological-commutative-monoids`, `berkovich-spaces`, `compact-hausdorff-spaces`, `complete-metric-spaces`, `extended-pseudometric-spaces`, `hausdorff-spaces`, `real-enclosures`, `smooth-maps`, `stone-spaces`, `uniform-spaces`; further items of `007-boolean-algebras`, `009-linear-orders`, `finite-posets` | T049, T091, T136 | none |
| `V3-GEO` (16) | Schemes, schemes over a ring, embedded affine and projective schemes, varieties, quasi-coherent sheaves, divisors. | `036-schemes`, `037-schemes-over-ring`, `algebraic-varieties`, `embedded-affine-schemes`, `embedded-projective-schemes`, `divisors-line-bundles`, `quasicoherent-sheaves` | T046–T047 | 001 |
| `V3-SCH` (12) | Formal scheme geometry: divisor classes, blowups, finite quotients, algebraic spaces and stacks, torsors, moduli spaces, deformations, log pairs, stable curves and stable pairs. | none | none | 007 |
| `V3-ALGCAT` (1) | The complete registry of the algebraic categories. | none | none | 009 |
| `V3-REL` (12) | Export and documentation of the formal registry, independent additions to it, and their joint release. | none | none | 005 |
| `V3-SYM` (5) | Statements of the original corpus that recover symbolic answers: roots, factorizations, primality, matrices of linear maps, power series. | none | T050–T051, T076–T077, T080–T083, T086, T094–T096, T151, T247, T362–T363 | none |
| `V3-ACC` (1) | The 145 permanent and 93 further questions of SC-003 that use versions 2 and 3. The other 49 of 287 require forms and lattices in version 4. | none | T052–T054, T176, T252, T364–T370 | none |
| `V3-BASE` (3) | One published set of revisions that passes the whole baseline, and constructions contributed independently after its freeze. | none | T173, T177–T178, T181, T253, T371–T377 | none |
| `V3-NB` (1) | The notebook adapter over sessions. | none | T055–T056, T254, T378 | none |

## Version 4: forms, lattices and the research consumers

**Purpose.** Bilinear and quadratic forms, integral lattices and genera, and the
research workloads that motivate the project, run as sealed statements.

| Scope | Mathematical content | Categories | Earlier CAS tasks | Other Lean features |
| --- | --- | --- | --- | --- |
| `V4-FORM-A` (20) | Bilinear, quadratic, sesquilinear and symplectic forms on modules, with values in a module, their radicals, orthogonal sums and change of rings. | `031-bil-wform`, `032-bilin-module`, `033-arrows-bilin-module`, `quadratic-modules`, `based-quadratic-modules`, `quadratic-spaces`, `sesquilinear-forms`, `symplectic-modules`, `sums-of-squares`; further items of `matrices-r` | T039–T041, T248 | 001 |
| `V4-LAT` (8) | Formal theory of modules with forms: discriminant forms, gluing and equivariant lattices. | none | none | 003 |
| `V4-ARI` (11) | Formal arithmetic of lattices: places, genera, mass formulas and theta series. | none | none | 003 |
| `V4-FORM-B` (32) | Integral lattices, duals, discriminant groups, overlattices, genera, finite quadratic modules, binary quadratic forms. | `034-integral-lattice`, `050-subobjects-bilin-module`, `based-lattices`, `rational-lattices`, `lattice-genera`, `finite-quadratic-modules`, `binary-quadratic-forms`, `definite-lattices`, `equivariant-lattices`, `hyperbolic-spaces`, `local-lattices`, `lorentzian-lattices`; further items of `continued-fractions`, `effective-reals` | T042, T066, T072, T074–T075, T084, T092 | none |
| `V4-RES-A` (4) | Research workloads on groups, ideals, algebras and schemes. | none | T106–T108, T112–T114, T250, T379–T388 | none |
| `V4-RES-B` (5) | Research workloads on lattices and modules. | none | T115–T117, T119–T126, T251, T389–T396 | 005 |

## Version 5: the remaining families, parity and closure

**Purpose.** Every remaining family of the catalogue, the Sage parity report,
and the closing obligations of the specification. Advanced mathematics is here
and in version 4 because it extends a finished system and is not evidence for
the design.

| Scope | Mathematical content | Categories | Earlier CAS tasks | Other Lean features |
| --- | --- | --- | --- | --- |
| `V5-FAM-ORD` (19) | Lattices of order theory and further classes of posets. | `bounded-lattices`, `bounded-posets`, `complete-lattices`, `congruence-uniform-lattices`, `distributive-lattices`, `finite-lattices`, `frames`, `geometric-lattices`, `graded-posets`, `join-semilattices`, `locally-finite-posets`, `modular-lattices`, `order-lattices`, `semidistributive-lattices`; further items of `007-boolean-algebras`, `finite-posets`, `linear-extensions` | none | none |
| `V5-FAM-SGP` (7) | Inverse and generated semigroups, quasigroups, ordered monoids. | `finite-semigroups`, `generated-semigroups`, `inverse-semigroups`, `ordered-monoids`, `quasigroups`; further items of `010-magmas`, `011-semigroups`, `012-monoids`, `013-groups`, `015-additive-semigroups`, `021-commutative-monoids`, `finite-groups`, `presented-monoids` | none | none |
| `V5-FAM-ALG` (22) | Families of algebras: finite-dimensional, semisimple, quaternion, cluster, diagram, Jordan and differential graded algebras, Hopf algebras of combinatorics. | `cluster-algebras`, `dg-algebras`, `filtered-algebras`, `finite-dimensional-algebras`, `graded-algebras`, `heyting-algebras`, `jordan-algebras`, `kahler-package-algebras`, `pbw-algebras`, `quaternion-algebras`, `semisimple-algebras`, `steenrod-algebras`, `super-algebras`; further items of `007-boolean-algebras`, `080-super-modules`, `084-group-modules`, `cellular-algebras`, `ore-modules` | none | none |
| `V5-FAM-LIE` (46) | Root systems, Weyl and Coxeter groups, Lie and Kac–Moody algebras, crystals, Hecke algebras, quantum groups, representations. | `affine-weyl-groups`, `artin-groups`, `based-root-systems`, `cartan-types`, `complex-reflection-groups`, `coxeter-groups`, `coxeter-systems`, `crystals`, `fusion-rings`, `graded-lie-algebras`, `hecke-algebras`, `highest-weight-crystals`, `kac-moody-algebras`, `lie-algebras`, `lie-algebras-with-basis`, `lie-conformal-algebras`, `lie-modules`, `nilpotent-lie-algebras`, `quantum-group-representations`, `quantum-groups`, `quiver-representations`, `root-systems`, `super-lie-conformal-algebras`, `supercrystals`, `triangular-kac-moody-algebras`, `weyl-characters`, `weyl-groups` | none | none |
| `V5-FAM-GRA` (29) | Graphs, networks, matroids, designs, codes, automata, games and propositional logic. | `affine-crystals`, `arrangement-algebras`, `boolean-functions`, `cryptographic-actions`, `digraphs`, `exact-covers`, `games`, `graphs`, `hadamard-matrices`, `hyperplane-arrangements`, `incidence-structures`, `latin-squares`, `linear-codes`, `matroids`, `networks`, `propositional-logic`, `rank-metric-codes`, `ribbon-graphs`, `rigged-configurations`, `sandpiles`, `sat-problems`; further items of `finite-selections` | none | none |
| `V5-FAM-TAB` (27) | Partitions, compositions, words, tableaux, trees, symmetric functions, species. | `alternating-sign-matrices`, `automata`, `binary-trees`, `catalan-structures`, `combinatorial-hopf-algebras`, `combinatorial-numbers`, `compositions`, `diagram-algebras`, `integer-partitions`, `linear-recurring-sequences`, `multivariate-generating-functions`, `operadic-free-algebras`, `rooted-trees`, `schubert-polynomials`, `schur-and-hall-algebras`, `set-partition-algebras`, `set-partitions`, `species`, `subword-complexes`, `symmetric-functions`, `symmetric-group-representations`, `words`, `young-tableaux`; further items of `finite-selections`, `permutations` | none | none |
| `V5-FAM-CVX` (8) | Polyhedra, cones, fans, lattice polytopes, linear and conic programs. | `conic-programs`, `convex-polyhedra`, `lattice-polytopes`, `linear-programs`, `polyhedral-fans`, `rational-cones`; further items of `021-commutative-monoids`, `berkovich-spaces`, `graphs`, `lorentzian-lattices` | none | none |
| `V5-FAM-NUM` (16) | Elliptic curves, modular forms and symbols, L-functions, Drinfeld modules, Dirichlet characters. | `anderson-motives`, `arithmetic-subgroups`, `brandt-modules`, `bruhat-tits-quotients`, `dirichlet-characters`, `drinfeld-modular-forms`, `drinfeld-modules`, `hecke-modules`, `hecke-triangle-groups`, `heights`, `hypergeometric-motives`, `local-components`, `modular-forms`, `modular-symbols`, `multiple-zeta-values`, `overconvergent-modular-forms`, `weierstrass-curves`; further items of `sums-of-squares` | none | none |
| `V5-FAM-ANA` (21) | Special functions, differential equations, integral transforms, probability, symbolic expressions. | `arithmetic-dynamical-systems`, `asymptotic-expansions`, `differential-equations`, `dynamical-systems`, `hypergeometric-functions`, `integral-transforms`, `l-functions`, `probability`, `quadrature-and-approximation`, `special-functions`, `symbolic-expressions`; further items of `real-enclosures` | none | none |
| `V5-COR` (515) | The foundational corpus of lean-categories; no cas-dsl statement depends on it. | none | none | 002 |
| `V5-GEO` (14) | Research geometry of lean-categories: projectivity of abelian varieties, reflection and toric geometry, manifolds, Hodge theory and periods. | none | none | 004, 006, 008 |
| `V5-FAM-ALGGEO` (14) | Curves, surfaces, abelian and toric varieties, vector bundles, stacks, Hodge structures. | `abelian-varieties`, `algebraic-curves`, `algebraic-stacks`, `algebraic-surfaces`, `elliptic-curves`, `hodge-structures`, `log-pairs`, `toric-varieties`, `vector-bundles`; further items of `berkovich-spaces` | none | none |
| `V5-FAM-TOP` (30) | Simplicial sets and complexes, CW complexes, knots, manifolds and smooth maps. | `complex-manifolds`, `cw-complexes`, `hyperbolic-manifolds`, `knots-links`, `lie-groups`, `link-diagrams`, `optimization-problems`, `period-domains`, `planar-domains`, `point-configurations`, `pointed-simplicial-sets`, `riemannian-manifolds`, `simplicial-complexes`, `simplicial-sets`, `smooth-manifolds`, `topological-manifolds`; further items of `algebraic-varieties`, `hyperbolic-spaces`, `smooth-maps` | none | none |
| `V5-HI` (25) | Higher mathematics, FR-012: statements about homotopy coherent and derived structures, with their realization. | none | none | 005 |
| `V5-PAR` (2) | The Sage parity report: the documented Sage methods, classified against the catalogue by static analysis. | none | T190–T193, T255, T397–T402 | none |
| `V5-END` (6) | Trace a cell from the client, replay a research session and check positivity, resolutions, covers and stable pairs against the remaining requirements. | none | T001–T003, T185–T187, T256, T403–T413 | none |

The final row of `allocation-rules.tsv` names the scope `V5-FAM-REST` for
categories that no earlier row matches. The other rows place every category of the
catalogue, so this scope is empty.

## Version boundaries

The last integration task of a version releases it. The release consists of
`releases/v<n>.toml` with the revisions of all repositories and the suite tag,
`releases/v<n>.cells` with the regions that the leaves promise to cover, the
tag `v<n>.0`, and the measured hours of the version. The next version starts
from that tag. A promised region never disappears from a later release. Add the work in every repository to estimate each milestone.
The total for a version or the whole project is a forecast.
