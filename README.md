# cas-dsl

## Why this project exists

### The elementary mathematical problem in Sage

Suppose we want to enumerate the elements of a free module of finite rank over
a countable ring. There is essentially no new mathematics to implement. Given
a basis $(b_1,\ldots,b_n)$ of an $R$-module $M$, we have the bijection

$$
U(R)^n \xrightarrow{\ \sim\ } U(M),\qquad
(r_1,\ldots,r_n)\longmapsto\sum_{i=1}^n r_i b_i,
$$

where $U$ denotes the appropriate forgetful functor to sets. If the underlying
set of $R$ has an effective enumeration, enumerate the finite Cartesian product
using the ordinary enumeration algorithm for products of sets and apply this
bijection. For instance, given an enumeration $e:\mathbb N\twoheadrightarrow
U(R)$, enumerate the tuples of indices in order of increasing sum and apply
$e$ componentwise. Every tuple of coefficients appears, hence every element
of $M$ appears. With bijective factor enumerations the resulting enumeration
has no repetitions. Rank zero gives a singleton; the finite case uses the
finite product. The same construction gives $|U(M)|=|U(R)|^n$.

**In Sage, this mathematical relationship does not automatically supply
enumeration, cardinality, or the rest of the set interface to the module.**
Sage knows about categories of modules and sets, but knowing that a module
has an underlying set in the mathematical sense is different from constructing
that set and the maps relating it to the module, and using its actual operations.
One can implement a free module, even one with a chosen basis, without having
implemented its underlying set as an enumerated mathematical object.

This is not a hypothetical limitation. In the Sage 10.9 source:

- [FreeModule's constructor](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/free_module.py#L893-L901)
  adds an enumerated finite-set refinement for a finite coefficient ring or
  degree zero. It does not construct the enumerated-set image of a general
  free module from the chosen basis and the scalar set.
- [FreeModule_generic.__iter__](https://github.com/sagemath/sage/blob/10.9/src/sage/modules/free_module.py#L2489-L2594)
  implements a separate enumeration in the module class. It works for ordinary
  integer free modules, but the branch for infinite enumerated rings generates
  vectors of **integer** coefficients, irrespective of the enumeration of the
  actual ring. In particular it misses the vector $(0,1/2)$ in $\mathbb Q^2$.
  The other branch advances to the next coordinate only when the previous
  iterator ends; over an infinite coefficient set it never varies the second
  coordinate and misses the same vector. Neither is an enumeration of the
  mathematical product. In contrast, the
  [rational field already has an enumeration](https://github.com/sagemath/sage/blob/10.9/src/sage/rings/rational_field.py#L407-L436)
  of its elements, and the [generic Cartesian-product set iterator](https://github.com/sagemath/sage/blob/10.9/src/sage/categories/sets_cat.py#L2234)
  already has a fair product traversal. None of this requires a new vector-space
  enumeration algorithm.
- The separate [FiniteRankFreeModule implementation](https://github.com/sagemath/sage/blob/10.9/src/sage/tensor/modules/finite_rank_free_module.py#L555-L586)
  in Sage's tensor library is another way to construct the same kind of
  mathematical object. It has an actual [basis-dependent isomorphism with
  an ordinary free module](https://github.com/sagemath/sage/blob/10.9/src/sage/tensor/modules/finite_rank_free_module.py#L735-L1001),
  but does not thereby acquire the other implementation's enumeration and
  full set-theoretic interface.

The issue is not that no Sage free module has an iterator: native special
cases can and do work. The issue is that each implementation can lack a
mathematically applicable operation, or implement it incorrectly, even when
the correct operation already exists elsewhere in Sage. Adding a good iterator
to one module class does not equip every other mathematical module with it.
The examples above are consequences of the cited source, not a claim about
every Sage version or a new runtime benchmark.

### The intended mathematical interface

Let $C$ and $D$ be mathematical categories, $F:C\to D$ a specified structural
functor, and $P$ an operation on objects of $D$ with its declared codomain.
Then the operation read on $x\in C$ through $F$ is

$$
x.P() := P(F(x)).
$$

The corresponding statement on arrows uses the actual $F(f)$, not a guess
based on the type or coordinates of $f$. For example, a free module has an
underlying set constructed from its basis and coefficient ring; a formed module
has an underlying module; an integral lattice is a particular formed module.
Implement set enumeration **once**, and let the kernel apply it through
these actual structural functors. A lattice does not need a second enumeration
of integer tuples, and a new kind of lattice does not need a handwritten
forwarding method. A quotient presented by a surjection $q:F_R(I)\twoheadrightarrow
M$ similarly inherits an enumeration by composing $q$ with an enumeration of
the source, when one is supplied. That is a surjective enumeration; an
enumeration without repetitions requires the appropriate additional data or
computational hypotheses.

There is more to this than dynamic inheritance. For instance, two different
forms on the same module must remain different formed objects; changing the
basis or forgetting the form involves actual maps. A module's underlying set
is not its chosen set of generators. Forgetting structure can change the
morphism category and need not preserve universal constructions. Restricting
scalars from $\mathbb Q$ to $\mathbb Z$ does not preserve finite generation:
a finite family of rationals has a common denominator, whereas $\mathbb Q$
has unbounded denominators. A class-graph edge cannot express such a functor
by propagating every axiom indiscriminately. Mathematical property,
selected structure, and the availability of a native computation are distinct.

Sage's [category primer](https://doc.sagemath.org/html/en/reference/categories/sage/categories/primer.html)
explains its use of supercategories and dynamic method providers to share
implementation, and discusses the incomplete support for constructing actual
forgetful images. The aim here is to make the mathematical relationship
executable, rather than merely use the names of categories to organize
unrelated implementations.

### Why this becomes the dominant problem in research

The original work was lattice-theoretic and algebraic-geometric research in
Sage, particularly the Coble, Enriques and K3 surface programmes. It required
computing actual mathematical objects and then using them in new mathematical
constructions, not just obtaining a final list of numbers. For example:

- A toric variety's character lattice is a free integral module. Given a
  selected character basis, equip it with the standard Euclidean form
  in that basis. The resulting formed lattice should support the ordinary
  short-vector, enumeration, dual-lattice and isometry algorithms. The native
  toric and integral-lattice implementations are separate; having the same
  mathematical module data does not automatically connect their interfaces.
  The form is selected here, not canonical on an abstract free module.
- For a nondegenerate integral lattice $L$, construct its dual $L^\#$,
  inclusion $L\hookrightarrow L^\#$ and discriminant module $A_L=L^\#/L$.
  Its finite abelian-group/module operations, invariant factors and cardinality
  should come from the ordinary quotient and module constructions. For an
  even lattice the induced quadratic form supplies additional structure.
  That structure, the actual quotient map and its induced automorphisms must
  survive subsequent computations.
- $O(L)$ is the group of isometries of $L$, not merely a collection of matrices.
  Once the group and its action are constructed, the stabilizer of a primitive
  isotropic sublattice is a subgroup with its actual inclusion. The ordinary
  algorithms for group actions, orbits, stabilizers, cosets, images, kernels
  and intersections must apply in their supported computational domains.
  An induced action on the discriminant module is a group morphism, so its
  kernel is obtained by the existing kernel operation. There should be no
  separately implemented family of lattice-specific versions of each of
  these group operations.

The required indefinite-lattice and cusp computations combine precisely these
operations: primitive embeddings, isotropic lines and planes, their orbits
under specified arithmetic groups, and perpendicular quotients with their
induced forms. See the [original Sage computations](HISTORY.md#the-actual-mathematical-problems-came-first).
The algorithms may be difficult, but having to integrate their *elementary
mathematical inputs and outputs* repeatedly is a separate, avoidable problem.

When a new research problem needs a mathematical construction that Sage
does not already expose, the usual expedient is to add a new class, a wrapper,
a conversion, a narrowly specialized constructor or one more local method.
The next algorithm then has to know that new implementation exists. It has
to repair another missing inherited operation or translate between native
representations. A change to a common category may require fixing many such
implementations, and future extensions can reintroduce the same defect.
Adding more algorithms can thus make the research environment harder to
extend rather than more capable.

This was particularly destructive with agent-written code: an agent could
make one failing example work by copying a method, inserting a superclass
or refining a type, without establishing the mathematical relationship that
would make all future examples work. The successive fixes introduced multiple
representations of the same object, mutually dependent initialization paths,
wrong property propagation, and new copies of already available algorithms.
No amount of asking each contributor to remember all of these relationships
established a sustainable development trajectory.

The [temporal implementation history](HISTORY.md#temporal-implementation-history-why-elementary-requirements-consumed-months) documents this mechanism directly in Git, rather than inferring it from the number of projects. The May 3 requirement for generic product enumeration was followed by a July lattice-local iterator, repeated repairs to set products and rankings, an October module-local iterator and November repairs to that same iterator. One set-level construction was still generating owner-specific work 197 calendar days later. The history also traces repeated reconstruction of the Hom interfaces, a forwarding mechanism added and removed within 27 minutes, and a bisected regression in actual Coble plane-orbit enumeration caused by exhaustive factor hashing.

### How the project evolved

The original response was **to improve Sage itself**, not to replace it.
The [February lattice-engine research](https://github.com/dzackgarza/research/blob/5ca185bcecc4d16a7bd5ac46d57acca6375891c0/references/lattice-engines/INDEX.md)
compared existing Sage, Oscar/Hecke, GAP and other implementations, method
by method. The spring category-specification work in research sought to
place each operation on its weakest mathematically correct category, so
lattice, module, group and set algorithms could be reused. The
[sage-aware mypy plugin](https://github.com/dzackgarza/sagemath-mypy-plugin)
was necessary because ordinary static typing cannot see the actual method
inheritance Sage constructs at runtime. Its purpose was to check actual
category-derived obligations, not to silence override diagnostics.

The subsequent [first-class functor work in research](https://github.com/dzackgarza/research/commit/bbea1c84b7351baff89ce00464c9c940d27abfab)
and [sage-categories](https://github.com/dzackgarza/sage-categories)
attempted to make automatic propagation an actual generic mechanism:
implement a category and its selected mathematical functors to other
categories, and derive the applicable inherited behavior from those
constructions. The implementation still had to reconcile mathematical
structure with Sage's category graph, dynamically assembled classes,
constructor state, coercion, caching and static type projections. For
example, treating chosen framings as a global axiom broke coercion between
ordinary rings; category joins could shadow a formed-module operation
with its unformed counterpart. See the
[technical reconstruction](HISTORY.md#why-the-actual-sage-growth-mechanism-failed)
and the [September 29 owner discussion](https://github.com/dzackgarza/lean-cas-dsl/blob/df43c82e939d3b5a54c9b1126abcaa2927c62e3f/specs/owner/intent-discussion.md#L612-L781).
The useful native mathematical implementations were subsequently extracted
from research into [sage-extensions](https://github.com/dzackgarza/sage-extensions).
The move did not remove the need for a common, mathematically correct
composition mechanism.

The Lean CAS projects address the same original problem by removing the
authority of individual computational implementations to define the
mathematical relationships. [lean-categories](https://github.com/dzackgarza/lean-categories)
specifies the mathematics independently. The kernel interprets the actual
typed definitions, selects and applies the structural functors, and
composes the existing operations. A category implementation supplies its
public mathematical constructors and genuinely new computational
realizations using suitable existing engines. To implement a functor,
use the source object's public mathematical data to invoke the target's
actual constructor; the target object then exposes its ordinary interface
without the consumer needing to know its native representation.

There are two essential directions of growth:

- A new category or constructor should immediately acquire every applicable
  existing derived operation via its actual declared relationships.
- A new derived operation defined once at its mathematical owner should
  become available to existing eligible objects without editing every
  downstream implementation.

Genuinely new primitive computations still require native implementations.
Formal mathematics and checked composition do not prove every backend
algorithm correct. They are intended to prevent a backend from deciding that the
orthogonal group is not a group, or that a module has a different
mathematical interface merely because its native implementation is
inconvenient. Independent mathematical acceptance checks the actual
computations.

cas-dsl is the successor to [lean-cas-dsl](https://github.com/dzackgarza/lean-cas-dsl),
whose implementation reproduced the earlier problem by discarding selected
results and reconstructing them from expression shapes and producer traces.
The successor is **under development**, not a claim that the examples above
are all presently implemented. The [constitution](.specify/memory/constitution.md)
and [roadmap](https://github.com/dzackgarza/cas-dsl/issues/1) govern delivery.
The [history](HISTORY.md), [detailed evidence](docs/history-evidence.md)
and [topic/source index](docs/history-index.md) trace the original research,
Sage repairs, competing designs and repeated failures to their primary
sources.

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

Build a usable graph of concrete category implementations: finite sets and
maps with their actual predicate/cardinality interfaces; exact scalar and
algebraic parents and maps; ordinary modules, kernels, quotients and ideals;
then deeper algebraic, symbolic and formed mathematics. Develop these
interfaces together as the actual selected mathematical dependencies permit.
Recover the original spike's valid mathematics and language capabilities as
well as the complete independently specified successor workloads.

A category version defines supported domains, not a new category or a
restriction on the mathematical meaning of its operations. Each has its own
specification and research at the computational owner. Specify the literal
mathematical questions first; establish the public typed contract with the
first real category implementations. Develop the common checked Lean runtime
and its surface reader with those consumers. See the [mathematical scaffolding](specs/001-categorical-research-language/research.md#mathematical-scaffolding)
and [category-version milestones](specs/001-categorical-research-language/category-versions.md).

The replacement implementation is under development. Use the shared research
container and [validation guide](specs/001-categorical-research-language/quickstart.md).

## Specification and development

[Constitution](.specify/memory/constitution.md) ·
[Feature specification](specs/001-categorical-research-language/spec.md) ·
[Implementation plan](specs/001-categorical-research-language/plan.md) ·
[Execution contract](specs/001-categorical-research-language/contracts/execution.md) ·
[Literal DSL](specs/001-categorical-research-language/contracts/dsl.md) ·
[Tasks](specs/001-categorical-research-language/tasks.md) ·
[Validation guide](specs/001-categorical-research-language/quickstart.md)

Each category has its own [specification and engine research](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs).
The current [category milestones](specs/001-categorical-research-language/category-versions.md)
start with finite symbolic Sets and Cardinals. The original mathematical
acceptance corpus remains unchanged.
