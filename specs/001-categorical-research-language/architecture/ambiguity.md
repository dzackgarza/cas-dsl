# Parallel routes

This document explains how the ecosystem finds out that an expression has two
meanings, who answers, and what the kernel does with the answer. Three texts own
the rules:

| Rules about | Owner |
| --- | --- |
| the row types, the checks and the report in lean-categories | [section 11 of obligations.md](https://github.com/dzackgarza/lean-categories/blob/main/specs/013-obligations-and-routes/obligations.md#11-two-routes-with-the-same-ends) |
| the page that a leaf author reads, the field `answers` of a manifest and its checks E13 and E14 | [claims.md](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/docs/claims.md) |
| the use of the answers by the kernel | section 5 of this document |

## 1. The question

The language inserts forgetful functors without their names. "The cardinality of
the ring R" is the cardinality of its underlying set. If two composites of
forgetful functors lead from A to T, the expression "the T of X" has two values
G(X) and H(X), and there are three cases:

1. G and H are naturally isomorphic by an isomorphism that everybody has in mind.
   Then there is one meaning.
2. They are different, and one of them is what every reader means.
3. They are different, and both are in use.

Which case holds is a matter of mathematics and usage. It cannot be found by a
program, and it cannot be read off from values at examples. The author who offers
a category answers it, once, for every pair of parallel routes that starts at the
category. A pair is answered in one of two places:

- lean-categories publishes the answer as a row of its registry, with a proof
  where the answer is a mathematical statement. From then on it is fixed for
  everybody.
- If no row is published for the pair, the leaf that offers the category answers
  it in its manifest. The answer is part of the contract of the leaf.

A pair is never left without an answer where it matters: a manifest that offers a
category and leaves a pair open is refused.

## 2. The report of lean-categories

`lake exe cas-catalogue-routes --category ID` lists all pairs of routes that start
at a category. A route is a composite of functors that visits no category twice,
so there are finitely many. Two routes are in one *class* if registered natural
isomorphisms connect them, also when they are applied inside a longer composite.
The commit check runs the report for the whole registry. A pair without a
published row can be registered as open, with its two names and its question in
words; it is printed as `OPEN` and left to the author of the leaf. A pair is left
open only if both readings occur in the literature and no theorem decides between
them. A pair that is neither answered nor registered as open is printed as
`UNANSWERED` and stops the publication of the functor that creates it.

| Answer | What it consists of | Meaning |
| --- | --- | --- |
| a cell | a natural isomorphism `G ≅ H` with a Lean proof, and how its components are computed: they are identities, or an obligation computes them | the routes have one meaning |
| a preferred route | the route that is meant; the other route keeps its name | an expression without a name means the preferred route |
| two names | a name for each route; the published row has a proof that G and H are not isomorphic | an expression without a name is refused |

Three points need care.

- **Only an isomorphism identifies.** A natural transformation that is not
  invertible, such as the family of constant maps with value 1, relates many
  functors and identifies none.
- **An answer does not travel unchanged.** From rings to monoids the additive and
  the multiplicative route are distinct. After forgetting the operation they
  agree: both give the underlying set. A distinct pair is inherited by longer
  composites only as long as no cell identifies them there.
- **Three isomorphisms can disagree.** If the routes p, q, r are related by cells
  p ≅ q, q ≅ r and r ≅ p, going around gives an automorphism of p. If it is not the
  identity, a value depends on the way in which it was moved. The report asks for
  a proof of the equation for each independent loop. It holds without a further
  proof if all components are identities.

## 3. What the author of a leaf sees and answers

A leaf *offers* a category if it claims an obligation whose source is that
category. The contract publishes one page for each category,
`api/routes/<category>.txt`. It lists every pair of parallel routes from the
category and needs no Lean to be read. For each pair it prints

- the identifier of the pair and the target T;
- both routes as named functors, in the order in which they are applied;
- their values on a generic object X and on a generic map f : X → Y;
- the published answer, if there is one, and otherwise the three possible answers
  with the exact data that each needs:
  - *a cell*: a bijection c_X : G(X) → H(X) for every X, which is an isomorphism
    in T, such that `H(f) ∘ c_X = c_Y ∘ G(f)` for every map f : X → Y;
  - *a preferred route*: the name of one of the two routes;
  - *two names*: one name for each route.

The answer is an entry of the field `answers` of the manifest:

```json
"answers": [
  { "of": "<category>", "pair": "<id>", "answer": { "prefer": "<route name>" } },
  { "of": "<category>", "pair": "<id>", "answer": { "distinct": ["<name>", "<name>"] } },
  { "of": "<category>", "pair": "<id>", "answer": { "cell": "<published cell id>" } } ]
```

| Case | What the manifest contains | Refusal |
| --- | --- | --- |
| the pair has a published answer | no entry is needed; an entry must agree with it | E14 `answer differs from the published answer <a>` |
| the pair has none | one entry | E13 `pair <id> of <category> has no answer` |

`prefer` and `distinct` take effect at once and need no formal work, because
neither states an equality: the first says how an expression is read, and the
second refuses an expression without a name. The audit prints both. `cell` states
that two functors agree, so it can only name a cell that is published with its
proof. If the author knows an isomorphism that is not published, the author writes
its components in words in an issue of lean-categories, as for a missing region,
and answers with one of the other two forms until the cell is published. The
integration role turns the issue into the next task of lean-categories for this
category ([roles, section 4](roles.md#4-when-the-contract-is-wrong-or-incomplete)):
the components become the definition of the cell, and its naturality is proved. When
lean-categories next publishes, the answer of the leaf becomes a row of the
registry. It is then fixed, and the manifest needs no entry for it.

The field `routes` of the manifest is another thing: it chooses between two
backends that compute the same value.

## 4. Worked examples

**Rings: two names.** A ring gives a monoid by its multiplication and, through its
additive group, one by its addition. The report for `cat.rings` contains

```text
  to cat.magmas: 4 routes, 2 classes
    inherited  class 1 vs class 2  from rc.rings.monoids  names AdditiveMagma(), MultiplicativeMagma()
  to cat.sets: 13 routes, 1 classes
```

The names stand in the order of the routes of the registry row, and the numbers of the
classes follow the order in which the report finds them; class 1 is here the
multiplicative route.

All composites from rings to sets have one meaning. `|R|` and
`x in R` need no name. "R as a magma" is refused, with the two names. In ℤ/6 the
elements 2 and 3 have the product 5 in `AdditiveMagma()` and 0 in
`MultiplicativeMagma()`. The two functors are not isomorphic. For the ring ℤ, a
bijection e with e(xy) = e(x) + e(y) for all x and y satisfies
e(0) = e(0) + e(y), so it is 0 at every y.

**Algebras: a cell.** Let A be an algebra over a commutative ring. Its additive
group is reached through the module and through the ring. An algebra has one
addition, and the comparison of the two routes is the identity on elements. It is
published as a cell. The unnamed additive group of A is accepted, and the unnamed
magma of A is refused, because the pair is inherited from rings.

**Algebras: an open pair, answered by a preferred route.** An algebra A over R is a module over R, and
through its underlying ring it is a module over A. The two functors to modules,
A ↦ (R, A) and A ↦ (A, A), are not isomorphic: ℂ as an algebra over ℝ has rank 2
by the first and rank 1 by the second. Both readings are in use. lean-categories
registers the pair `pair.associative_algebras.modules_total` as open, with the
names `ModuleOverScalars()` and `ModuleOverItself()`. The leaf that offers
algebras answers it. With

```json
{ "of": "cat.associative_algebras", "pair": "pair.associative_algebras.modules_total",
  "answer": { "prefer": "ModuleOverScalars()" } }
```

"the module of A" means the module over R, and the other one is written with its
name. With `"distinct"` and both names, "the module of A" is refused.

**Modules: no pair.** The projection that sends a pair of a ring R and a module M
to R is a functor, and it is not forgetful: M has a ring of scalars and is not one.
It is registered without the mark `structural` and takes no part in the report. If
it were marked, |M| could mean |R|. No cell could answer the new pair: over the
field with two elements the module of rank 2 has 4 elements and its ring has 2.

**Sets under a set with two elements: two names.** An object is a set X with a map
`s : {0, 1} → X`. There are two functors to pointed sets, with the points s(0) and
s(1). The answer consists of the names `SelectPoint(0)` and `SelectPoint(1)`. After
forgetting the point both agree with the underlying set, by cells with identity
components. "The underlying set of X" needs no name, and "the point of X" is
refused.

Milestone v1.12 shows the three answers. The pair of the two modules of an algebra
is open in v1.12, answered by the leaf, and published in v1.14. A manifest that offers the category without an entry is refused
with E13, and the same manifest with an entry is admitted.

## 5. What the kernel does

The kernel reads the classes and the published answers with the functions
`routeClasses` and `pairAnswer` of lean-categories, and the remaining answers from
the manifest. It does not search for isomorphisms and does not compare functors.

1. For an object of A in a place where an object of T is needed it takes all
   routes from A to T. A route that contains a *conversion*, such as the change
   from additive to multiplicative notation, counts for the classes and is never
   inserted without its name.
2. The answer for two classes is the published row. If there is none, it is the
   entry of the manifest. If there is neither, the pair is treated as two names.
3. No route: `invalid`. Two classes with two names: refused as
   `semanticAmbiguity`, with a line
   `<A> -> <T> has <n> distinct routes: <names>`. Two classes with a preferred
   route: that route. One class: its first route without a conversion.
4. A value that was computed along one route is moved to another route of the same
   class by the components of the cell. If they are identities, nothing is done.
   If an obligation computes them, that obligation is called, and it needs a
   claim like every other. If the cell does not say how, the statement is refused
   as `noImplementation`.
5. A name such as `AdditiveMagma()` is read from the row, or from the manifest, and
   stands for its route.
6. `#explain_route` prints the route that was used, with the answer that selected
   it and its origin, the registry or the manifest. `cas-elaborator routes FUNCTOR`
   and `#routes F` print the report of the source category of F.

The refusal comes before any leaf is started. For a pair with a published answer it
is the same with every manifest. A statement of the suite about an open pair names
its route, unless its row in `tests/expected.tsv` names the manifest that answers
the pair. Which backend computes a value is another question. It is asked after the
route is fixed, and its ambiguity has another name, `ambiguousRealization`.

A value is never moved between two distinct routes, and never between a preferred
route and another one. A preferred route is a rule for reading an expression, not
a statement that the functors agree.

## 6. What a program of a leaf receives

If an operation depends on the choice of a route, the request contains the
identifier of the route. The operation of the magma of a ring is requested with
`rc.rings.monoids#0` for the addition and `rc.rings.monoids#1` for the
multiplication, and a request without the identifier is refused as `malformed`. The
answer is given in the manifest, once. A program never chooses while it runs.
