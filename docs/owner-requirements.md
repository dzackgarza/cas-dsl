# Owner requirements: cas-dsl and its companion repositories

This register records what the project owner requires of cas-dsl, lean-categories, lean-cas-dsl-leaf-contracts and lean-cas-dsl-leaves, together with the examples that explain those requirements and the agent proposals that respond to them. Every entry is a paraphrase in neutral technical language.

**Kinds of entry**

- **R** entries are requirements set by the owner.
- **E** entries are worked examples given by the owner. An example shows what a requirement means. It does not order that mathematics to be scheduled.
- **A** entries are agent proposals and mathematical checks. An A entry binds only after the owning specification has verified and adopted it. Its status line says whether that has happened.

**Authority.** Owner requirements rank above the specifications, and the specifications rank above agent proposals. Where two entries differ, the later number wins, unless the entry or a note in its section says otherwise.

**Adding entries.** A new owner requirement is added here under the next free number, paraphrased in the same style. Entries are never renumbered. A superseded entry stays in place, struck through, and names its replacement.

**Role of this file.** The register is a record. The operative clauses live in the documents that own them. The words *Goes in* name the documents that must state the rule in operative form:

| Short name | Document |
| --- | --- |
| constitution | `.specify/memory/constitution.md`; a Roman numeral is a principle, and Development Workflow and Governance are sections |
| spec, plan, tasks, research, workflow, category-versions | the file of that name in `specs/001-categorical-research-language/` |
| contracts/dsl, contracts/execution, contracts/functorial-transport | the file of that name in `specs/001-categorical-research-language/contracts/` |
| AGENTS.md, justfile | the file of that name at the root of this repository, unless another repository is named |
| contracts | the contract documents between core and leaves, here and in lean-cas-dsl-leaf-contracts |
| lean-categories constitution, FOUNDATIONS, specs, AGENTS.md | documents in lean-categories |
| leaves specs, research files, AGENTS.md | documents in lean-cas-dsl-leaves |

## 1. Purpose and order of work

**R1. Version one builds the ecosystem.** Version one must establish infrastructure that makes later formalization, implementation and API work much easier over the long term. It must demonstrate that the core functions, that the parts are isolated and their responsibilities separated, and finally that less capable agents can work productively on the resulting system, which avoids many earlier mistakes. *Goes in:* constitution I, spec.

**R2. No wishlist in version one.** Version one must not try to include every desirable piece of mathematical functionality. A list of that kind is easy to accumulate while specifications are refined or derived from existing implementations, and it can seriously stall the work. Broad functionality is the long-term aim of the project, so part of it is reserved for the versions after v1. *Goes in:* constitution VIII, plan.

**R3. The core comes first.** The first priority is to land the core and to ensure that all the design principles governing core and leaves are respected. Leaf work must not take precedence over this. *Goes in:* constitution VIII, plan.

**R4. The hard problem is the kernel.** Planning must treat the core and kernel as much harder than the downstream work. The hard parts are: building the core and kernel correctly, making functorial transport correct, following the higher-categorical design, and conveying the actual 1-cell and 2-cell obligations to leaf implementers in a proper form. *Goes in:* constitution III and IV, spec.

**R5. Sophisticated mathematics is long tail.** Advanced mathematics follows a proof of concept. It must not be hurried or scheduled into early milestones. *Goes in:* plan.

**R6. Who does what.** Version one is set aside for frontier-class models. Frontier agents build the ecosystem and settle what they expect of downstream work. They must not drift into doing the whole of that downstream work themselves, since this wastes effort. After the core has been developed, much less capable agents can reverse engineer APIs, formalize them in Lean and implement leaves. *Goes in:* constitution VIII, workflow.

**R7. Version one still does some real mathematics.** The scope of version-one leaves is limited to whatever serves two demonstrations. The first is that a correct implementation of the basic invariants, contracts and design principles of cas-dsl exists and can be reached in the proper order, under the proper guidelines and principles. The second is that some mathematics beyond the trivial runs and satisfies part of the DSL test suite. Leaves must not grow into arbitrarily detailed mathematics. *Goes in:* plan, leaves specs.

## 2. Roadmap, milestones and tasks

**R8. Versions, milestones, tasks.** The roadmap must be divided into numbered versions, starting with v1, v2 and v3. Every version is divided into milestones, and every milestone into tasks. *Goes in:* plan, tasks.

**R9. Nothing is discarded.** No plan, functionality, idea or earlier work is thrown away. Reorganizing the roadmap changes only the place an item is assigned to and the choice of who may work on it. *Goes in:* constitution Governance, plan (reallocation table).

**R10. A milestone delivers something a human can inspect.** Every milestone must have a clear deliverable consisting of real, working functionality that a person can check. The check must establish that the part of the work concerned can be used, matches what that person expects of the project, and complies with all constitutional guidelines. *Goes in:* constitution Development Workflow, tasks.

**R11. Milestones are ambitious evidence.** Milestones must supply strong evidence that the design philosophy has been realized. They must be divided finely enough that stalled roadmap items are easy to see. *Goes in:* plan.

**R12. A task is one commit.** Each task must be an atomic unit that can be committed, so that the commit-level test recipe, with checks such as incremental compilation and linting, returns fast feedback. The scope of a task must not grow. *Goes in:* constitution VII and Development Workflow, tasks.

**R13. Pushes at milestones.** Ideally, pushes happen only at milestones: every task is checked by a commit test and the milestone by a push test. A milestone may also use CI tests. The breakdown must state exactly where a push is required to run the push test suite, which may be more extensive. *Goes in:* Development Workflow, tasks.

**R14. Size limits.** The limits count continuous work: at most a few hours for a task, and at most two days for a milestone. *Goes in:* Development Workflow, tasks (a budget on each task and milestone).

**R15. Overruns trigger replanning.** Two events call for intervention: an agent goes far beyond the budget of several hours for its task, or a milestone goes far beyond the sum of its tasks' budgets. The intervention must come quickly, before the project drifts too far. It may decompose tasks, replan, refine plans, realign agents, or establish the exact nature of the drift. *Goes in:* workflow.

**R16. The planner chooses and records the strategy.** Several strategies exist for organizing milestones and deliverables, and they prove different things. The planner must choose among them and record the choice. E1 is one candidate, E2 the other. *Goes in:* plan, research.

**R17. Shared quality control.** Most recipes for commits, pushes and CI, including incremental compilation and linting for Lean, must come from the shared quality-control repository, and the justfile here should do little beyond delegating to it. A wrong shared Lean recipe is fixed in the shared repository. After that, recipes are extended only as far as specific use cases require. *Goes in:* Development Workflow, justfile.

## 3. Planning is finished before implementation

**R18. All planning now, in every repository.** The current planning work must cover every relevant repository and be finished now. No task may consist of further planning somewhere else. *Goes in:* workflow, tasks in all four repositories.

**R19. No blockers.** Work must not be left underspecified on the ground that it belongs to another repository, and no blocker of any kind may be declared. If the core requires a formalization, planning that formalization is part of the plan, and so is writing the API specifications it needs, in whichever repository they belong. *Goes in:* workflow.

**R20. No decision left for implementation time.** The plan must be complete: nothing underspecified, and no decision postponed to the implementer. *Goes in:* workflow, review criterion.

**R21. Cross-repository links are complete.** Task lists must be completely specified and must hand over to one another cleanly. A cas-dsl to-do such as formalizing the sets interface links to a lean-categories milestone that contains the entire specification, the API, the methods and everything else sets require. A later to-do for the sets leaf links to a milestone in the leaves repository that contains the entire sets specification, and it comes after the formalization. *Goes in:* tasks in all four repositories.

**R22. Decisions come from the record.** The owner's decisions and input are already recorded in the specifications, the GitHub issues and the months of history of three repositories: lean-cas-dsl, sage-categories, and the older research repository. Further records are the documentation, the memories and the agent transcripts across the owner's repositories. Agents must find and resolve every decision there. The work runs autonomously: no decision, permission request or similar question is sent back to the owner. *Goes in:* AGENTS.md, workflow.

**R23. Every category is fully specified up front.** Each category must have a specification of every one of its methods, constructors and functors and of everything else it needs; modules are the worked example. The items are partitioned or tagged by the version they belong to. The full specification comes first, and the allocation to versions follows it. Nothing may remain ambiguous or be postponed to later specification or planning. *Goes in:* lean-categories and leaves specs, category-versions.

**R24. Specifications are mined from existing systems.** The full specification must be collected in advance from two kinds of source. Existing computer algebra systems show what can be implemented at all; Sage, SymPy, Julia and GAP are named, and the list is open. Mathlib and further formalizations in Lean show what can reasonably be formalized. *Goes in:* research, leaves research files.

**R25. A first leaf may be partial.** A v1 leaf may offer partial functionality. For example, a v1 modules leaf may exist only to prove the milestone on functorial transport, with more functionality following in v2 and v3. *Goes in:* leaves specs, contracts.

## 4. Formalization

**R26. Most general category first.** Formalization in Lean must begin with the most general category and then specify its subcategories. For modules this means the category of all R-modules first, followed by the free, the finitely generated and the torsion-free R-modules. The theorems relating them are part of the work, for example the conditions under which a free module is torsion-free, and the classification theorem for modules over a PID. *Goes in:* constitution II, lean-categories constitution and FOUNDATIONS.

**R27. Implementations do not define categories.** Categories must not be formalized too closely after existing implementations. If all algorithms in an engine assume a PID and finite generation, formalizing only the corresponding category is the wrong way round. What is taken from an engine is the pure mathematics behind its features. Its specific implementation choices need not enter the formalization. *Goes in:* constitution II, lean-categories constitution.

**R28. No finiteness built in.** Polynomial algebras require infinitely generated R-modules, so the module category must handle these from the start. It must not be narrowed at once to finitely generated modules or to well-behaved base rings such as PIDs or Dedekind domains. In general, the formalization must not impose finiteness, finite dimension or finite generation without need. *Goes in:* constitution II, lean-categories specs.

**R29. A subcategory owns only what needs its hypothesis.** Every algorithm that does not depend on finiteness must be placed in the ambient category of sets. The formalization and implementation of finite sets contain only the additional methods whose definition or implementation is possible solely for finite sets. This applies almost from the start: by version two at the latest, sets are formalized first, then the subcategory of finite ones, and a formalization of finite sets alone does not suffice. Structures follow the same rule: an algorithm that depends only on a magma structure is implemented for magmas, one that depends only on a monoid structure for monoids. *Goes in:* constitution II and III, category-versions, leaves specs.

**R30. Existing data and chosen data are different categories.** For each kind of object the specification must settle whether data are supplied with the object or merely exist, and must keep the two cases in separate categories. Countable sets form one category, and countable sets equipped with a chosen enumeration form another. Free R-modules, and free R-modules equipped with a choice of generators, are likewise distinct; the project's earlier records already settle this case. *Goes in:* constitution II, lean-categories specs.

**R31. State which category owns each API, and the functors between.** Separating these categories is not enough. The specifications must also state clearly which category each API belongs to and which functors connect the categories. Some operations on modules need only the existence of a generating set and no choice of one. Where data exist, there should be a functor to the category with chosen data, and that category may be where most algorithms or implementations live. A2 and A3 qualify that functor. *Goes in:* lean-categories specs, contracts/functorial-transport.

**R32. A matrix is not a morphism.** A Smith normal form matrix presents a morphism between finitely generated free modules only relative to a choice of generators, and another choice gives another matrix. The specifications must therefore not identify matrices with functions. In general they must not identify indices or numeric arrays with general tensors or morphisms. *Goes in:* constitution II, lean-categories specs, contracts/dsl.

**R33. Equality is specified with care.** The specifications must define carefully how equality is checked between objects of the kinds in R32, such as presentations, matrices, modules and morphisms. *Goes in:* constitution II, contracts/dsl.

**R34. The formalized API is what lets leaves share constructions.** An API must be formalized before leaves build on it. Leaves pass their constructions and constructors on to other leaves through the formalized API and by no other route. *Goes in:* constitution III, contracts/functorial-transport.

## 5. Functorial transport and path ambiguity

**R35. One algorithm, one author, inherited by transport.** An algorithm at a very low level must be implementable once, by one leaf author, with one formalized source of truth. A category far downstream must then inherit it through functorial transport. Its author needs no knowledge of how the algorithm is implemented, nor of any direct map into the category where the algorithm lives. *Goes in:* constitution III, spec.

**R36. The leaf author is shown every ambiguous path.** A leaf may be any category at all, and its author may be the one who creates that category. When a leaf creates a category in which transport paths are a priori ambiguous, the system must find every ambiguous path, show them all to the leaf author, and request one of the answers in R37. *Goes in:* constitution IV, contracts, contracts/functorial-transport.

**R37. The permitted answers.** The answer is part of the leaf's contract. For each ambiguity the author gives one of these:

1. A 2-cell, given by its actual data. This expresses path independence, and the core may then choose either path freely.
2. A preferred path, with no 2-cell supplied. This answer exists because constructing a genuine 2-cell can be hard in some cases.
3. Two separate functors, where both paths are meaningful.

*Goes in:* contracts/functorial-transport, contracts.

**R38. The author is told exactly what to supply.** The author must receive all the information of R36, and then an exact statement of the mathematical data required for the implementation to make sense. Understanding this must not require any study of the formalization or of the core's internals. *Goes in:* constitution IV, contracts.

**R39. 1-cell and 2-cell obligations travel in the contract.** These obligations must be communicated so completely that a leaf implementer never has to look into the core to learn what is required. A need to do so would violate the separation of concerns. *Goes in:* constitution IV, contracts.

## 6. Isolation

**R40. Three sandboxes.** Governance and encapsulation must shield formalization from core, core from leaf, and leaf from formalization. Each part works in a sandbox of its own and sees the others only through the contracts and firewalls. Formalization, core work and leaf work are done by separate agents, and an actual contract between core and leaves is followed. *Goes in:* constitution IV, workflow, AGENTS.md of all four repositories.

**R41. The formalization agent.** This agent must never see the core. It works in pure Lean alone, where it writes APIs and reverse engineers them from sources available online. *Goes in:* workflow, lean-categories AGENTS.md.

**R42. The leaf agent.** This agent must never see any of the core. It sees the contract that its work has to meet before submission to the core. It may also be shown which share of the formal API its implementation has discharged. *Goes in:* workflow, leaves AGENTS.md, contracts.

## 7. Tests

**R43. Tests are written up front in the DSL and never change.** Tests must be expressible in the DSL as statements that remain true forever and never need modification. They are written in advance and do not change afterwards, because they are expressed in the DSL, and neither formalization work nor leaf work ever modifies or touches the DSL. *Goes in:* constitution V, contracts/dsl.

**R44. Gaming is impossible.** The framework itself must make it impossible for an agent to game or change a test. *Goes in:* constitution V, and an enforcement mechanism in version one.

**R45. A mathematician can read them.** DSL tests must be easy to read, and any mathematician must be able to recognize them as true, whatever language lies underneath. The DSL must be specified well enough for this to hold. The tests do not depend at all on what the implementation claims, and only in part on what the formalization claims. *Goes in:* constitution V, contracts/dsl.

**R46. Coverage shows the gaps.** There must be enough purely mathematical tests to make it obvious when, for example, enumeration succeeds on finite sets and fails on infinite sets. This visibility must follow from the quality of the test collection: every test is entirely true mathematically, and together the tests span many different combinatorial cases. *Goes in:* constitution V, acceptance specs.

## 8. Partial leaves and statically known gaps

**R47. A leaf's domain is part of the contract.** The contract must communicate whether a leaf's algorithm or implementation depends on finiteness. *Goes in:* constitution IV, contracts.

**R48. The obligation stays on the full category.** A leaf that works only for finite sets has discharged an obligation in part, and not on the full category. The obligation continues to apply to the full category of countable sets with enumerations, and whatever lies outside the finite sets there is an unresolved obligation. Either another leaf or the same leaf may fill that gap later. See A25. *Goes in:* constitution I and IV, contracts, category-versions.

**R49. An unfinished branch is allowed.** A leaf may route on cases and hold a placeholder for the infinite case, saying that this case is still being worked on. Core and kernel must be able to handle such a leaf. R70 states what the placeholder means. *Goes in:* contracts.

**R50. Gaps are found statically.** Core and kernel must determine where the gaps are and make them very clearly auditable. They must catch gaps through static reports and analyses that cover kernel, leaves and formalizations, and must not leave them to surface as unexplained runtime errors. *Goes in:* constitution IV, contracts/execution.

**R51. No runtime error that was not statically knowable.** Runtime errors are not acceptable. The one exception is an error that could already have been known statically, for example that a leaf has not met its full obligation, reported with the exact gaps. Avoiding runtime errors is the reason the system is built in Lean. *Goes in:* constitution IV, contracts/execution.

**R52. A leaf's fulfilment is easy to audit.** It must be easy to audit whether a leaf has met every formalized obligation. Standard kernel code must express this naturally, and running that code must be enough to inspect it. The result covers every formalized obligation, not only those the leaf mentions, and shows which ones the leaf has really fulfilled. The data come from three sources: the formalization, the leaves that exist, and the content of their contracts. *Goes in:* contracts/execution, spec.

**R54. Black boxes.** Core, leaves and formalization must use one another only through specified formal contracts, each treating the others as complete black boxes. Code is never inspected, and no boundary between the three is ever crossed. Core and kernel cannot look into implementation code, and implementation code has no interaction of any sort with them. The static reports of R50 therefore read what leaves declare in their contracts, never their code. *Goes in:* constitution III and IV, contracts.

**R55. The contract can say exactly what is provided.** The contract must be expressive enough for a leaf implementer to state precisely what the leaf provides. All functionality and every obligation declared as discharged are communicated there. *Goes in:* contracts, constitution IV.

**R56. A declaration is a claim, not evidence.** A leaf can declare an empty function as its implementation, and nothing can really prevent that. The system therefore relies on R57 to R61 and not on prevention. *Goes in:* constitution IV, contracts.

**R57. Leaf writers test their own claims.** Leaf authors must check, with test suites of their own, that they meet what their contracts claim. This check must be easy for them, and a claim that is not met should be plain to its author. *Goes in:* contracts, leaves AGENTS.md and specs.

**R58. The core's test suite carries the trust.** The system must not depend on trusting leaf authors at all. Trust is decentralized by an extensive suite of tests that belongs to the core and kernel, and every test in that suite is a permanent mathematical truth. *Goes in:* constitution V, spec, tasks.

**R59. A combinatorial suite of provable facts.** Once an API is formalized, an extensive and combinatorially large suite of true mathematical facts must be written for it. The suite must cover a huge number of combinations of object types, constructions of objects and of categories, and method calls on them. It asserts equalities that have complete formal proofs. These DSL tests really execute the implementation code when they run. *Goes in:* constitution V, tasks (one test-writing task per formalized API).

**R60. Written up front, never changed, only extended.** The suite is written in advance, as soon as every API has been formalized in full. What has been written is never changed. New combinations are added continually, so that the suite catches the largest attainable number of edge cases. *Goes in:* constitution V, workflow.

**R61. False claims show in the output.** The output of the test suite must make clear whether the contract of a leaf contains false statements about how far the declared obligations are actually discharged. *Goes in:* constitution V, contracts/execution, spec.

**R68. A leaf declares the subcategory it covers.** A leaf must be able to declare honestly that its implementation is defined on a subcategory only. For a domain with specified functors `f_i`, the leaf can declare that its `f_i` are defined just on a subcategory that the formalization knows. *Goes in:* constitution IV, contracts.

**R69. The contract language expresses it.** The declaration in R68 must be expressible in the contract language that joins leaves and core, whichever DSL governs that language. *Goes in:* contracts, spec.

**R70. Unfinished is declarable.** A leaf author may know that one case of an algorithm, such as finite sets, is complete and usable, and that another, such as infinite sets, is unfinished but under way. The contract must allow the author to state both facts. This is what the placeholder in R49 means. *Goes in:* contracts.

**R71. Subcategories are known to the formalization and the core.** Formalization and core must both know the relevant subcategories. In particular, both must know that finite sets form a subcategory of countable sets. *Goes in:* lean-categories specs, contracts.

**R72. Every operation is a functor between categories.** Every operation must be formalized as a genuine functor from one specified category to another. This includes `nth_element`, whichever formalization is chosen for it. An ordinary type signature that takes a set and returns one of its elements is formalized in this way. The whole formalization must be higher-categorical, since it cannot be expressed properly otherwise. *Goes in:* constitution I and II, lean-categories specs.

**R73. Extending by proof instead of by algorithm.** A functor defined on a subcategory may extend to the full category; a Kan extension is one way. The contract and the formalization must support this case: the extension is formalized in lean-categories, and the algorithm need never be implemented on the full category. Theorems are proved instead, and they carry the algorithm from the smaller category to the larger one. *Goes in:* constitution III and IV, contracts, lean-categories specs.

## 9. Durability

Entries R62 to R67 record requirements that are older than all the others. Where one of them differs from any other R entry, the other entry wins.

**R53. Owner direction is written into the repositories.** Expectations, examples, requirements and design philosophy that the owner states in conversation must be recorded somewhere highly visible, such as the constitution, the specifications or the planner's instructions. A conversation is not a durable store. It must be mined completely, including the replies the owner received. This file and the documents it points to are that record. *Goes in:* constitution Governance, AGENTS.md.

**R62. Needs become tasks.** A task breakdown must not present something an agent supposedly cannot do as a blocker for its tasks. Whatever a task needs must itself become a task that leads to it being supplied, since this is the purpose of planning. The fault lies in the workflow guidance as a whole, and is corrected there and not in single task lists. *Goes in:* constitution Development Workflow, tasks.

**R63. Formalization work is in the cas-dsl task tree.** If a cas-dsl milestone needs an API that has not been formalized, its task breakdown must contain that formalization. Another agent carries it out in lean-categories, and it is still a cas-dsl task. It branches out to a whole lean-categories feature, which serves as a step or prerequisite. Under R21 that feature is already specified there. *Goes in:* tasks.

**R64. Existing inventories are the starting point.** The owner's repositories already hold lists of nearly every Sage method. These inventories must be reused or consolidated as the starting point and not rebuilt, and no specification may forbid this. Their purpose is to reduce the present work, and they must not become a source of invented procedure. Differences between Sage releases do not disqualify them. *Goes in:* spec, tasks.

**R65. The Sage inventory is static analysis.** All mathematically relevant Sage methods are documented, so the inventory is made by simple static analysis that hardly requires even a copy of the Sage source. There must be no gate that checks it against a live Sage. *Goes in:* spec, tasks.

**R66. Reviews use the agent's own subagents when nothing else is available.** For any review task, the defined fallback is that the agent uses its own subagents. A task breakdown must therefore not require a review on one particular host or service. *Goes in:* workflow.

**R67. Agent-written clauses are not owner decisions.** A clause that no owner statement, rule or mathematical reason supports must be corrected, without first proving who wrote it. *Goes in:* constitution Governance.

### Entries appended after a second comparison with the source

R74 to R77 complete the entries above and replace none of them. Where one of them seems to differ from an earlier entry, both are read together.

**R74. Lean language server.** Agents may use a language server for Lean if they wish. It is one source of the fast feedback in R12 and is optional. *Goes in:* workflow.

**R75. Tasks and milestones embody the principles.** Core first, limited scope, the separation of core, leaves and formalization, the contract, and permanent tests must be visible in the tasks and milestones themselves and not only in the specifications, so that implementation can start from them directly. *Goes in:* plan, tasks.

**R76. Access for the planning work.** Any agent that plans or refines these specifications may use whichever of the owner's GitHub repositories the work requires. What such an agent needs for specification and documentation work is authorized in advance. This entry covers that work only. *Goes in:* AGENTS.md, workflow.

**R77. Content of version one.** Everything placed in version one must serve one of three subjects: demonstrating functorial transport, the core and the contracts; conveying requirements to leaf authors without revealing kernel internals; and conveying to the author of a category which transport paths are ambiguous and which data or choice is required (R36 to R38). *Goes in:* constitution VIII, plan.

**R78. Feedback on one edit.** A public check selects one file or an exact test in it and returns a result in seconds, within one minute. It preserves the native assertions and refuses an empty test selection. It can diagnose a source error in Lean or the literal language without preparing a toolchain or rebuilding imports. Shared checks belong to ai-review-ci. The workflow owns preparation and the commit and milestone checks. Formatting, suites and checks of accumulated debt stay private. *Goes in:* the development recipes and their tests.

**R79. Generated tokens per task.** Record an integer budget for reasoning and output in each task record and carry it into the task document. Base the limit on measured usage for comparable completed work. Report gaps in the measurements, keeping input and cached input separate when available. An unfinished task at its cap stays incomplete with its remaining acceptance obligation recorded. Never raise the cap implicitly. *Goes in:* the task records and budget rules.

## 10. The owner's examples

**E1. Vertical slice: enumerating ℤⁿ.** Build sets, monoids, rings and modules as minimal categories. A module constructor takes the ring morphism that encodes the action. Encode the functor sending a set to its free ℤ-module, and canonical sets such as {1, …, n}, possibly realized as the point set of the standard simplex Δⁿ. The milestone shows, in a form that can be audited, that ℤⁿ as a free module can be enumerated although the authors of the module leaf know nothing about the enumeration algorithm and only define functors into neighboring categories. Enumeration is asked of the module once a specific generating set has been chosen, such as the standard generators eᵢ. The illustrated route leads from the module to the product ring ℤⁿ and on to its underlying set, possibly by way of monoids or magmas. The set ℤⁿ, possibly modeled as functions from {1, …, n} to ℤ, inherits a standard enumeration algorithm. The structure can be forgotten additively or multiplicatively, and a 2-cell must witness that they are interchangeable on sets. Shows: R35, R36. See A4.

**E2. Build-up by sophistication.** First comes a solid set theory with products, coproducts, fiber products, pullbacks, pushouts and various colimits (small or filtered). It covers finite sets and at least the countable ones, potentially also uncountable ones. Partially and totally ordered sets, magmas, monoids and rings follow. Each milestone is a category, or at least a specific scope of implementations and functionality for one, fixed in advance. For every structured category the critical concerns are separated from what can safely wait, so that the scope stays reasonable. Rings offer almost unlimited material, so this matters most there: Gröbner bases may be worth having early, while Puiseux series are long tail. Shows: R5, R16, R29.

**E3. Countable and counted sets.** For countable sets, work through what the nth element means, and whether an enumeration is given or merely exists. If the two notions are separate categories, both are formalized, and countable sets should have a functor to sets with a chosen enumeration, since existence should make it possible to produce an actual enumeration (A2 qualifies this). Mathlib already contains much of the set theory, and what remains to be formalized is the API. Shows: R30, R31.

**E4. Free modules and modules with chosen generators.** Every free module has some generating set, so there should be a functor from such modules to pairs consisting of a module and a chosen generating set. The base ring may be commutative or noncommutative. Shows: R30, R31.

**E5. The two magmas.** Forgetting to sets through the additive magma or through the multiplicative magma gives one underlying set, not two, so a 2-cell mediates; a preferred route is also an acceptable answer there. Forgetting only to magmas leaves a genuine ambiguity, and the author specifies two functors. The correct source category for this example is ℤ-algebras in place of ℤ-modules; there the problem of the two magmas occurs exactly. The specifications must spell out this ambiguity. Whether algebras enter version one is the planner's decision; they are an essential category that will be needed later. Shows: R36, R37.

**E6. Polynomial algebra.** Polynomial algebras in one variable, and in general free R-algebras on a set, are needed. The free algebra on a set requires a free module whose generators are all the monomials in that set, so infinitely generated modules are needed at once. Shows: R28.

**E7. Version tags for modules.** The constructor from the ring action appears to be a v1 concern, and a cokernel possibly v1. Isotypic decomposition for a G-action is certainly outside v1, although research needs it, and may fall in v2 or v3. (p,q)-tensors, the tensor algebra and graded modules may fall in v3 or v4. These placements are illustrations and fix no item to a version. Shows: R8, R23.

**E8. Smith normal form.** Sage represents finitely generated modules over a PID by a presentation matrix ℤⁿ → ℤᵐ in a chosen basis, the module being its cokernel. That is an implementation, not the definition of the category. Shows: R27, R32.

**E9. A Haskell leaf.** A leaf implemented in Haskell can easily enumerate an infinite set with a lazy list. So enumeration is formalized without finiteness even if Sage enumerates only finite sets. Shows: R27, R28. See A5.

**E10. The third element.** Take pairs (x, f) with f an enumeration of x, and ask each object for its third element. A leaf that can answer only for finite x has discharged the operation on that subcategory. Shows: R47 to R51.

**E11. The sets to-do.** One cas-dsl to-do, the formalization of the sets interface, leads to a lean-categories milestone. Another, the implementation of the sets leaf, leads to a leaves milestone. Shows: R21.

**E12. The empty function.** A set leaf claims enumeration for finite and for countably infinite sets, with one function for each, and the function for infinite sets has an empty body. The declaration is accepted. The core's tests on infinite sets then fail inside the claim. Shows: R56, R58, R61.

**E13. Provable facts.** {1, 2, 3, 4, 5} has cardinality 5, and ℤ has cardinality ℵ₀. Shows: R59.

**E14. `nth_element` on a subcategory.** The API states it on countable sets, the formalization knows finite sets as a subcategory, and the leaf declares the obligation fulfilled there, with the infinite case in progress. An element of X is a functor * → X, where * is the terminal category and X is viewed as discrete. The Grothendieck construction on the functor of points of X is another possible way to express elements. The target category of `nth_element` is left open; a discrete or thin category, or even the one-point category, is suggested. Shows: R68 to R72.

## 11. Agent proposals and mathematical checks

Each proposal is to be verified, then adopted in the owning specification or rejected there with a reason. Some proposals restate part of an R entry in order to build on it. That part binds through the R entry, whatever happens to the proposal: R37 in A7, R39 in A9, R48 and R68 in A19, R54 in A26, R59 and R60 in A30, R68 and R70 in A32.

**A1. One table per pair.** For each pair of categories with existing and with chosen data, the specification states both categories, their morphisms, the functors, the owner of each method, and, where a method descends, the theorem that its result does not depend on the choice.

Status: adopted

**A2. Existence to data uses choice.** In Lean, an enumeration or basis obtained from mere existence is noncomputable. A leaf therefore takes chosen data from a public constructor and never from that functor. If all functions are morphisms, choice gives a quasi-inverse to forgetting the enumeration. If morphisms must preserve the enumeration, there is in general no such functor. The same holds for bases: the functor lands in based modules with all linear maps (`Coord`).

Status: adopted

**A3. Basis and cover differ.** A free module has a basis. Finite generation gives only a surjection from a free module. lean-categories already separates `FreeCover`, `BasedModule` and `Coord`. Coordinates and matrices need the basis. Trace and determinant over a commutative ring belong to the module, with a proof that they do not depend on the basis.

Status: adopted

**A4. Corrections to E1.** No forgetful functor leads from modules to rings, so ℤⁿ is built as a ℤ-algebra, which forgets to both. A further 2-cell relates the free module on {1, …, n} to the functions {1, …, n} → ℤ. The traversal of ℤⁿ must be fair, because lexicographic order never leaves the first line. The case n = 0 must work. The audit checks that the module leaf declares no enumeration operation and that the executed route is the composite of declared functors.

Status: adopted

**A5. Limits of enumeration.** A list indexed by ℕ enumerates only countable sets, so ℝ has none. The order of the list need not be the set's own order. Every element must appear at a finite position, and results are requested in finite pieces.

Status: adopted

**A6. Computability of set constructions.** Countable sets are closed under finite products but not under countably infinite products. The elements of a pullback of enumerated sets can be listed, but a request for its nth element may never return. Equality in pushouts and filtered colimits is in general only semidecidable, so decidability is an explicit input. Gröbner bases need monomial orders, and hence need ordered sets and monoids first.

Status: adopted

**A7. A 2-cell giving path independence must be invertible.** The constant map at 1 is a natural transformation (R,+) → (R,·) and must not merge the two magmas. This is a test that must fail. The cell is recorded as data, since invertible cells need not be unique: x ↦ 1 − x is a natural automorphism of the forgetful functor from rings to sets. With three or more routes, the pasted cells must agree. A preferred path is part of the published contract.

Status: adopted

**A8. Three cases for route tests.** (1) Ring to sets: identity 2-cell. (2) Ring to magmas: two named functors. (3) Pairs (R, M) to sets: the sets differ, so a preferred path is declared; for 𝔽₂² over 𝔽₂ the right route has 4 elements and the wrong one 2. For algebras, Alg → Mod → Ab and Alg → Ring → Ab agree by an identity 2-cell. This argues for a minimal algebra category in version one.

Status: adopted

**A9. Contents of an obligation.** An obligation states the functors or composites, the comparison map, the law, the data types, and who discharges it. If a leaf implementer needs the core to understand an obligation, that is a defect of the contract and is fixed in the contract. Error messages name obligations in the contract's terms.

Status: adopted

**A10. Enforcement of R44.** On 2026-12-24 only the rule protecting accepted tests was found, and no mechanism that enforces it. Version one builds a mechanism and audits it by having an agent try to change a test and fail. Test results still depend on the formal definitions, so false statements that must fail are included. A leaf could store known answers, so some checks use inputs that its author cannot predict.

Status: adopted

**A11. Final version-one audit.** A less capable model adds one small category, from API survey to passing tests. It sees only what its role allows and makes no edit to the core.

Status: adopted

**A12. Drift.** Project and version totals forecast effort over the full planning horizon. Apply time limits to individual tasks and milestones. A milestone that finishes on budget without proving its claim counts as stalled. The riskiest claims come first: transport on a real example, a 2-cell between two routes, and a leaf written from the contract alone.

Status: adopted

**A13. Checks on the full specifications (R23).** Every source row for a category is specified, derived from a named item, or excluded with a mathematical reason. No item has an earlier version than something it needs. Each item is marked native or derived, because a system such as Sage lists inherited methods on the class itself. Enumeration of ℤⁿ is derived.

Status: adopted

**A14. Ownership.** Isotypic decomposition belongs to modules with a G-action. The tensor algebra is a functor from modules to algebras. Graded modules are a category of their own. Matrices are a category of their own, with a functor to modules.

Status: adopted

**A15. Generality check.** Every hypothesis of finiteness, or of working over a PID, in a formal statement carries a mathematical reason. Three things are recorded separately: where a statement is defined, where it is computable, and where an engine implements it. Free algebras in lean-cas-dsl-leaves specs/035 are stated only for finite variable sets, and no forgetful functor to modules was found there.

Status: adopted

**A16. Torsion.** If torsion means killed by any nonzero scalar, free does not imply torsion-free over ℤ/6, since 2·3 = 0. The definition therefore uses non-zero-divisors. The implication from torsion-free to free needs finite generation over a PID (counterexample: ℚ over ℤ).

Status: adopted

**A17. Separate equality notions.** Equal maps, equal elements of a cokernel, equal submodules and isomorphic modules get separate decision procedures. An isomorphism is never reported as an equality.

Status: adopted

**A18. ℤ[x] as a version-one candidate.** Enumerating ℤ[x] needs one new set algorithm, for finitely supported functions, and nothing in the module or algebra leaf. It would show that finiteness is not built in.

Status: adopted

**A19. Coverage records.** There are three records: the obligation on the full category, the leaf's claim on a named subcategory, and the residual computed by the kernel. Full coverage is a checked Lean proof. Coverage of objects and coverage of the maps between them are recorded separately.

Status: adopted

~~**A20. Placeholders.** An unfinished branch inside native code is invisible to Lean. Each branch is declared in the contract, and an unfinished one is left unclaimed. A not-implemented result returned inside a claim is a contract violation, distinct from a gap.~~ Superseded by R54 to R56, R70, A26 and A32: the placeholder is a declaration in the contract, and the core does not look for one in code.

Status: rejected, superseded as stated above

**A21. Case splits need evidence.** Dispatch on finite or infinite needs a decision procedure or evidence carried by the object. Providing it is an obligation of its own.

Status: adopted

**A22. Gaps pull back along functors.** An enumeration limited to finite sets covers (ℤ/5)ⁿ and leaves ℤⁿ, n ≥ 1, as a reported gap, with no module leaf involved.

Status: adopted

**A23. The nth element.** The operation is defined for n < |x|, or it returns an explicit none. That a two-element set has no third element is mathematics, not a gap. The specification fixes whether an enumeration may repeat elements.

Status: adopted

**A24. Tests against claims.** Tests carry no skip or expected-failure mark for a particular leaf. A failure outside a claim is a known gap; a failure inside it is a leaf defect. Lean guarantees that nothing is dispatched outside a claim. It cannot prove that native code is correct or terminates inside one, so the tests are the evidence there.

Status: adopted

**A25. Contract state found on 2026-12-24.** `Registration` in lean-cas-dsl-leaf-contracts had no field for the domain a leaf covers, and `PortPayload.restriction` came from the catalogue. cas-dsl raised `AmbiguousRoute` at the call, and no clause was found that reports ambiguity when a category is declared. `#capabilities` and `#capability_gaps` in contracts/dsl.md are the place to extend. Two existing texts conflict with R48 and need amending: the constitution's sentence that every implementation must make its entire applicable interface usable, and the use of versions of `obj.sets.fin` to express finite against countable.

Status: adopted

**A26. What the core sees of an unfinished function.** The core sees only the value that crosses the contract. A test fails, and is recorded against the claim, if a claimed call returns no value of the declared result type, a wrong value, an error, or nothing within the time limit. The reason is not inspected.

Status: adopted

**A27. Four states per claim.** The audit lists every obligation, on each named subcategory, in one of four states: unclaimed; claimed and failing (with the failing tests); claimed with no test reaching it; claimed with all its tests passing. The third state matters because a false claim is visible only where a test reaches it. Writing the missing tests is a task for the core.

Status: adopted

**A28. What passing shows.** On an infinite set, finitely many tests can refute a claim and cannot prove it. The last state in A27 is therefore reported as `no counterexample in N tests`, never as `proved`.

Status: adopted

**A29. Constants do not test algorithms.** A leaf can answer ℵ₀ for |ℤ| while its enumeration is empty. So the suite also relates methods to each other. The first n values are distinct and lie in the set. A given element is found at a finite position. Position and value are mutually inverse. Enumeration agrees with cardinality on finite sets, and with transport along products and functors.

Status: adopted

**A30. Tests stay true by proof.** Each expected equality carries a Lean proof from the formalization where that is feasible, and otherwise an independent source. The exception for infeasible proofs is part of the proposal only; R59 asks for equalities that can be proved completely. This is what allows an accepted test never to change. The combinations are generated from the formalized constructors and methods, so a new API extends the suite, and additions never edit accepted tests.

Status: adopted

**A31. An impossible test outcome.** An earlier agent proposal listed passing outside the claim as a test outcome. Nothing is dispatched outside a claim, so that outcome cannot occur, and it is withdrawn.

Status: adopted

**A32. Form of a claim.** For a specified functor F : C → D, a claim names an inclusion i : C′ → C from the formalization's vocabulary and provides F∘i. A separate declaration marks a subcategory as in progress. It carries no coverage, and nothing is dispatched to it. It therefore changes the report (`in progress` against `nobody working on it`) and never the behavior.

Status: adopted

**A33. `nth_element` as a functor.** The target varies with X, so the operation is a lift and not a functor to one fixed category. Let E be the category of sets with a chosen enumeration (a bijection from an initial segment of ℕ, or from ℕ) and enumeration-preserving maps, and let U : E → Set give the underlying set. For fixed n, on the full subcategory of X with more than n elements, `nth` is a functor to pointed sets, X ↦ (X, eₙ), lifting U. Pointed sets are the category of elements (Grothendieck construction) of the identity functor on Set. Equivalently, `nth` is a natural transformation from the constant one-point functor to U. Taking all n together, it is the natural isomorphism L ⇒ U with L(X) = {n : n < |X|}, that is, the enumeration itself.

Status: adopted

**A34. The maps matter.** With arbitrary functions as morphisms, `nth_element` is not natural, since a function need not preserve the nth element. The specification of each operation states the morphisms for which it is a functor. With enumeration-preserving maps, E is equivalent to the ordered set {0, 1, 2, …, ∞}.

Status: adopted

**A35. The Kan extension for `nth_element`.** Every enumerated set is the filtered colimit of its finite initial segments, so U is the left Kan extension of its restriction to finite objects, and so is L. The isomorphism on finite sets therefore extends uniquely: the nth element of an infinite X is the nth element of its initial segment of length n + 1. The theorem belongs in lean-categories.

Status: adopted

**A36. What a proved extension still needs.** There are three separate obligations. The first is a proof that F is the Kan extension of F∘i, not only that an extension exists. The second is a way to compute the colimit on a given object; for A35 this means producing the initial segment of length n + 1 of an infinite X. The third is the claim on C′. The second can move the work instead of removing it, since listing the first n + 1 elements is itself an algorithm. The contract records such a cover as `extended from C′ by theorem T`.

Status: adopted

**A37. A negative example.** The power set functor on sets, with direct images, is not extended from finite sets: the left Kan extension of its restriction gives only the finite subsets of X. The kernel accepts an extension only with the comparison proved to be an isomorphism, and this case is a test that must be refused.

Status: adopted

**A38. Residuals are not only complements of objects.** Claims on finite and on infinite sets leave the maps from finite to infinite sets uncovered. For an operation used functorially, these maps are part of the residual.

Status: adopted

## 12. Traceability

The file `owner-requirements-traceability.tsv` beside this one maps every R, E and A entry to the clause that states it and to the task or test that realizes it, in each repository concerned. For an A entry it also records whether the proposal was adopted, with the clause, or rejected, with the reason. `scripts/check_requirements.py` checks the file against this register and the repository.

A rule with no clause, or a clause with no task or test, is unfinished work. It is planned here and not deferred.
