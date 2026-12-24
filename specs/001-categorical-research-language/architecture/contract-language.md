# The contract language

This document explains how the formal repository, the contract, a leaf and the
kernel say to each other what is defined, what is implemented and what is
missing. It gives the principle and one worked example. Each rule has one owner,
and this document links to it:

| Rules about | Owner |
| --- | --- |
| obligations, their laws and their classes of maps; regions; extensions; published answers for parallel routes | [obligations.md](https://github.com/dzackgarza/lean-categories/blob/main/specs/013-obligations-and-routes/obligations.md) of lean-categories |
| the manifest of a leaf: claims, evidence, work in progress, answers for parallel routes that have no published answer, refusals of a manifest | [claims.md](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/docs/claims.md) of lean-cas-dsl-leaf-contracts |
| the computation of what is missing, along functors too, and the reports | [residual.md](residual.md) |
| what the kernel does with parallel routes | [ambiguity.md](ambiguity.md) |
| what the kernel does with a claim | [execution.md](../contracts/execution.md#claims-residuals-and-dispatch) |

If this document and an owner differ, the owner is right and this document is
corrected.

## 1. Principle

1. **An operation is specified on its whole category.** It is a functor
   `F : C ⥤ D`, a natural transformation of functors on C, or one of the three
   other kinds that lean-categories lists. C is the category of the mathematical
   definition. It does not shrink to what a program can do (R27, R48, R72).
2. **A leaf states where it works.** It names a subcategory `i : C′ ⥤ C` that
   lean-categories has published, a *region*, and implements the restriction
   `i ⋙ F`. It cannot invent a region, and it writes no proof (R47, R68, R71).
3. **The rest is computed.** The *residual* is the part of C that no claim covers.
   It follows from the manifest and from published facts. No program is started
   and none is trusted (R50, R52, R54).
4. **A claim is not evidence.** Whether the values on C′ are right is tested by a
   suite that does not depend on the leaf. The suite can refute a claim and never
   proves it (R56, R58).
5. **The author settles what an expression means.** For a category that the leaf
   offers, the manifest contains an answer for every pair of parallel routes that
   has no published answer (R36, R37). [ambiguity.md](ambiguity.md) explains it.

A region is given by two things: a property of objects, and a class of maps
between the objects with this property. The property is closed under isomorphism.
The class contains the identities and is closed under composition. If nothing
else is stated it consists of all maps, and the region is a full subcategory.
Other classes are published by name for a category, for example the injective
maps, the maps that preserve positions, and the isomorphisms. A claim is
therefore about mathematics and not about expressions. "Finite sets" is a region,
and so is "finite sets with injective maps". "Sets whose elements are stored in a
list" is not.

A claim names the property in `on` and the class of maps in `arrows`. The value of
`arrows` is `none`, if the leaf answers no request on maps, or the name of a
published class of the source, such as `isos` or `all`.

On which maps an operation is defined belongs to the operation and not to the claim. Cardinality
is defined on the isomorphisms of sets: a map `X → Y` gives no map between the
cardinals `|X|` and `|Y|`. The element at a position is natural for the maps that
preserve positions, and not for all functions: the exchange of a and b in the
enumerated set (a, b) moves the element at position 0. In both cases
lean-categories states the class of maps, with a proof, and the reports count no
other maps as missing.

## 2. Who writes what

| Role | Writes | Reads | Never writes |
| --- | --- | --- | --- |
| formalization | obligations with laws, regions with facts, extensions, comparisons of routes, each with its Lean proof | the mathematical catalogue | what a program can do |
| contract | the form of the manifest, the wire form of each request, the program `cas-peer`, the texts in `api/` | the registry of lean-categories | mathematics that is not in the registry |
| leaf | `leaves.json`, with its claims and its answers for open pairs of routes, and the programs that it names | `api/` of the contract | statements about other leaves, about functors into its category, or about the kernel |
| core | the selection of a claim and the reports, for all obligations alike | the registry and the contract library | the name of an obligation, a region or an engine |
| test | statements with values that Lean proves | the catalogue and the registry | which statements a leaf is expected to fail |

The leaf for modules says nothing about enumerations, and the leaf for sets says
nothing about modules, although the statement "the element of ℤ² at position 4 is
(-1, -1)" needs both. The connection is a functor in lean-categories.

## 3. When a part determines the whole

A program for finite objects says nothing about infinite ones. There is one
exception, a theorem. Let `i : C′ ⥤ C` be the inclusion of a region.

- If F is the pointwise *left* Kan extension of `i ⋙ F` along i, then F(X) is the
  colimit of the values F(Y) over the maps Y → X in C with Y in C′. For a natural
  transformation α : L ⟶ R it suffices that the source L has this property;
  nothing is needed of R.
- If F is the pointwise *right* Kan extension of `i ⋙ F` along i, then F(X) is the
  limit of the values F(Y) over the maps X → Y in C with Y in C′. For α : L ⟶ R it
  suffices that the target R has this property.

In both cases the statement is about F itself with the identity comparison on C′,
so the extension agrees with F there. The registry records the side, `left` or
`right`. The two are different conditions, and neither implies the other. The
extension of version 1 is a left one.

The theorem is not yet a computation. lean-categories registers an extension only
with a plan that computes the value at X from values on the region, and with the
list of further obligations that the plan calls. A leaf uses the extension by one
line in its manifest, and it covers a larger region only if the listed
obligations are claimed as well. The conditions and the table of positive and
negative cases are in
[section 9 of obligations.md](https://github.com/dzackgarza/lean-categories/blob/main/specs/013-obligations-and-routes/obligations.md#9-extension-from-a-region).

- The functor of positions on enumerated sets with position-preserving maps is
  the union of its values on finite initial segments. The element at a position
  extends from finite to all enumerated sets.
- The functor that sends a set to its power set and a map to the formation of
  images is not a left extension from finite sets: the colimit over the finite
  subsets of ℕ consists of the finite subsets of ℕ only. A leaf for the power sets
  of finite sets has no way to a claim for ℕ by this theorem.
- With inverse images in place of images, the power set is a functor on the
  opposite category of sets, and there it is a right extension from finite sets: a
  subset of X is the same as a compatible family of subsets of the finite subsets
  of X. This is an example of the second kind of theorem. Version 1 registers no
  row for it, because a subset of ℕ is not described by finitely many of these
  values and no plan computes it.

## 4. Worked example: the element at a position

**The mathematics.** An enumerated set is `(X, N, e)` with N a natural number or
infinite and a bijection e from the numbers below N to X. Maps preserve positions.
The operation `046.nth` is the natural isomorphism with the components
`k ↦ e(k)`, from the functor of positions to the functor of underlying sets.

**lean-categories** registers the obligation `046.nth` with four laws; the regions
`finite` and `infinite` with the facts that every object is in exactly one of
them; the fact that `RankedProduct(E, n)` is finite exactly if n = 0 or E is
finite; the image of `BasedVec(R, n)` under the enumeration of coordinates, which
is isomorphic to `RankedProduct(E, n)`; and the extension `ext.046.nth.finite`,
whose plan is `X[k] = X.initialSegment(k + 1)[k]`.

**The leaf** has three possible stages. Only `leaves.json` and its own program
change between them.

*Stage 1: finite sets.* The program lists finite sets, and the infinite ones are
planned.

```json
"claims": [
  { "obligation": "046.nth",
    "on": { "host": "cat.enumeration_preserving_sets",
            "inside": ["clf.enumeration_preserving_sets.finite"] },
    "arrows": "none", "dispatch": "byForm", "backend": "sage-sets" } ],
"inProgress": [
  { "obligation": "046.nth",
    "on": { "host": "cat.enumeration_preserving_sets",
            "inside": ["clf.enumeration_preserving_sets.infinite"] },
    "backend": "sage-sets", "note": "infinite sets are not served" } ]
```

Covered are ℤ/5, (ℤ/5)³ and ℤ⁰, also as modules with a basis. The residual is
`infinite`. The statement about ℤ² is a gap, and it is known before the program is
started.

*Stage 2: all sets.* The program computes positions in infinite products too. The
entry in `inProgress` is replaced by a second claim with the region `infinite`.
The residual is empty.

*Stage 3, in place of stage 2: a theorem.* The program does not compute positions
in infinite sets, but it can list the first m elements of one.

```json
"claims": [
  { "obligation": "046.nth",
    "on": { "host": "cat.enumeration_preserving_sets",
            "inside": ["clf.enumeration_preserving_sets.finite"] },
    "arrows": "none", "dispatch": "byForm", "backend": "sage-sets" },
  { "obligation": "046.initial-segment",
    "on": { "host": "cat.enumeration_preserving_sets",
            "inside": ["clf.enumeration_preserving_sets.infinite"] },
    "arrows": "none", "dispatch": "byForm", "backend": "sage-sets" } ],
"extensions": [
  { "obligation": "046.nth", "extension": "ext.046.nth.finite", "backend": "sage-sets" } ]
```

The residual of `046.nth` is empty, and the residual of `046.initial-segment` is
`finite`, because nothing claims it there. Without the second claim the extension
would cover nothing: the plan needs initial segments of infinite sets.

**The suite** has the same sealed statements for the three stages. They differ in
the rows that say which statement is a gap. A stage without a claim never makes a
statement false, and a false claim is never excused as a gap.

| Statement | Stage 1 | Stage 2 | Stage 3 |
| --- | --- | --- | --- |
| position 7 of (ℤ/5)³ holds (0, 1, 2) | holds | holds | holds |
| position 0 of ℤ⁰ | holds | holds | holds |
| position 4 of ℤ² holds (-1, -1) | gap | holds | holds |
| position 125 of (ℤ/5)³ | refused as `invalid` | refused as `invalid` | refused as `invalid` |

The last row has nothing to do with a claim: there is no such element.

## 5. What the language excludes

- **Hidden restrictions.** A leaf that works for finite sets only and claims all
  sets is refuted by a statement about ℤ. A leaf that says "finite" is consistent.
- **Guessing by running.** That a program fails for an object is not used to find
  out that it does not cover it. The object is placed in a region by a published
  fact, before the program is started.
- **Weak claims.** The manifest has no field for "mostly" and none for a test that
  is expected to fail.
- **Silent ambiguity.** A manifest that offers a category and leaves a pair of
  parallel routes without an answer is refused, with the identifier of the pair.
- **Contract by implementation.** A leaf cannot add a field to a request, make a
  region of its own, or change the meaning of an operation. If a published text
  is wrong or a region is missing, the correction is made by its owner; the
  procedure is in [roles.md](roles.md).
