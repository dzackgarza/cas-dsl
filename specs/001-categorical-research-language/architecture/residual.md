# The residual

This document defines what a set of claims leaves open, how this is carried along
functors, and the reports that show it. It is the owner of these rules. Claims and
manifests are explained in
[claims.md](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts/blob/main/docs/claims.md),
regions and the facts about them in
[obligations.md](https://github.com/dzackgarza/lean-categories/blob/main/specs/013-obligations-and-routes/obligations.md#6-regions).

One function computes all of it: `residual` in `CasContract/Coverage.lean` of
lean-cas-dsl-leaf-contracts. The program `cas-peer` and the kernel both call it.
Its inputs are the registry of lean-categories and the manifest. It starts no
backend, and its result does not depend on whether an engine is installed.

## 1. Cells

A region of C consists of a property of objects that is closed under isomorphism
and of a class of maps between the objects with this property. Objects are treated
here, and maps in section 4. Let C be the source of an obligation and κ₁, …, κₙ the
published properties of objects of C. A **cell** is a choice of "inside" or
"outside" for every κᵢ that the published facts allow:

- `κ implies κ′` excludes inside κ and outside κ′;
- `no object is in κ and κ′` excludes inside both;
- `every object is in one of κ, κ′` excludes outside both.

The objects of a cell are those with these answers. Every object of C lies in
exactly one cell, so the cells are a partition of the objects of C into sets that
are closed under isomorphism, some of them possibly empty. A category with the two
properties `finite` and `infinite` and both facts has two cells. A category without
a published property has one cell, `all`. There are at most 12 properties on a
category, so at most 4096 combinations are examined.

If a fact is missing, the list may have a cell without an object. It is never too
short: without the fact that every object is finite or infinite, the report has a third cell
`not finite and not infinite` and shows it as open.

A cell is written with the last words of the regions that are inside. If none is
inside, it is written as `not <word>` for each region, joined by ` and `.

## 2. The state of a cell

A claim with the regions `inside: [κ, κ′, …]` contains a cell if the cell is inside
all of them. The empty list contains every cell. For a manifest and an obligation
the state of a cell is the first line of this table that applies:

| State | Condition |
| --- | --- |
| `empty` | it is published that the cell has no object |
| `covered` | a claim without `forms` contains the cell; or an extension applies whose base claim exists and whose needed obligations are covered by claims on the whole region where they are needed |
| `in-progress` | an entry of `inProgress` contains the cell |
| `undetermined` | a published fact is missing without which a claim cannot be compared with the cell |
| `open` | none of the above |

- A claim with a list `forms` never makes a cell `covered`. It concerns
  expressions and not a region. Its forms are printed behind the state.
- An extension does not serve the need of another extension. This keeps the rule
  free of circles.
- If claims of two backends contain a cell, it is `covered` and **doubly
  covered**. A request there is refused as `ambiguousRealization`, unless the
  field `routes` of the manifest selects a backend for a region that contains the
  cell. Two claims of one backend may not overlap.

## 3. The residual

The **residual** of an obligation under a manifest is the list of its cells that
are neither `covered` nor `empty`. In terms of objects it is

```text
Ob(C) without the union of Ob(C₁), …, Ob(Cₘ)
```

for the claimed regions C₁, …, Cₘ, enlarged by the admitted extensions, up to
cells about which nothing is known. The theorem `mem_residual_iff` of the contract
library states that a cell is in this list exactly if no line of the report calls
it covered.

The residual is a statement about what was claimed. It is not a list of failures.
A leaf with a large residual is correct if its claims are.

## 4. Maps

An obligation of kind `functor` is defined on a class of maps A of its source, for
example `all` or `isos`. A claim has the class W that its field `arrows` names, or
`none`. All classes are published by lean-categories for the category, with the
facts which class is contained in which. `all` contains every class.

If a claim on C₁ and a claim on C₂ are made, the maps from an object of C₁ to an
object of C₂ belong to neither. For an obligation of kind `functor` with requests
on maps the report therefore has a second table, for ordered pairs of cells. If A
consists of isomorphisms, only equal cells are listed, since isomorphic objects lie
in one cell. A pair has the first state that applies:

| State | Condition |
| --- | --- |
| `empty` | it is published that no map of A leads from the first cell to the second |
| `covered` | one single claim contains both cells, and A is contained in its class W |
| `open`, remark `covered for <W> only` | one single claim contains both cells, and it is not published that A is contained in W |
| `open`, remark `objects covered by different claims` | both cells are covered, by different claims: the value F(f) connects F(X) and F(Y), and nothing says that two programs represent them in the same way |
| `open` | none of the above |

A claim with `arrows` `none` contains no pair. A request on a map f of A that is
covered for W only is accepted if f is known to be in W, by the form of the
expression or by a claimed decision, and is refused as `noImplementation`
otherwise.

Maps outside the class A are not counted at all. The operation is not defined for
them, so they are not missing. A transformation has no table of maps. Its
naturality is a law, and laws are tested by the suite.

## 5. Along functors

Let `G : B ⥤ C` be a registered functor and F an obligation on C. The composite
`G ⋙ F` is an operation on B. It is computed by F at the object G(b), and no leaf
claims it. Its coverage is computed.

**The preimage.** For a region P of C let G⁻¹(P) be the full subcategory of the
objects b with G(b) in P. It is closed under isomorphism, because G preserves
isomorphisms. If a claim covers F on P with the class of maps W, then `G ⋙ F` is
covered on G⁻¹(P) for the maps g with G(g) in W. For W = `all` these are all maps
of B between objects of G⁻¹(P), and for W = `isos` they contain all isomorphisms.
For another class the registry states which published class of B is sent into W; if
it states none, the maps are `undetermined`. If b is not in the preimage
of a covered region, `G ⋙ F` is not covered at b by these claims. The preimage is
found from the action of G on objects alone.

Pulling back commutes with unions, intersections and complements of regions. The
residual of `G ⋙ F` is therefore the preimage of the residual of F.

**How a preimage becomes known.** There are two kinds of published facts.

1. A *preservation row* relates a region P′ of B to P. If it is exact, P′ is
   G⁻¹(P). If it is not exact, only P′ ⊆ G⁻¹(P) is known: then the state on P′ is
   the state of P, and the state outside P′ is `undetermined`.
2. A *form image* gives an isomorphism `G(b(p)) ≅ c(q(p))` for a constructor b of
   B and a constructor c of C with parameters. The condition under which c(q)
   lies in P, for example `n = 0 or E finite`, is then the condition on p. No
   object is constructed, and the report prints the condition. An isomorphism
   suffices, because regions are closed under isomorphism.

**Composites.** For a route `G₁ ⋙ G₂ ⋙ F` the preimage is taken twice, from the
right to the left. If a definition calls several obligations, it is covered at an
object if each call is covered at the object to which the definition applies it.
The first call that is not covered is named.

**Extensions.** They are pulled back as claims are: once F is covered at an object
of C by an extension, so is `G ⋙ F` at the objects over it. Nothing is said about
whether `G ⋙ F` itself is a Kan extension, and nothing is needed. In general it is
not one.

**Example.** Let B be the free modules Rⁿ with a chosen ordered basis, over a ring
with an enumeration E, and G the enumeration by coordinates. Then G(Rⁿ) is
isomorphic to the enumerated set `RankedProduct(E, n)`, and

| Module | Image | Region |
| --- | --- | --- |
| (ℤ/5)ⁿ, any n | n-tuples over a set with 5 elements | `finite`, with 5ⁿ elements |
| ℤ⁰ | the empty tuple | `finite`, with one element |
| ℤⁿ, n ≥ 1 | n-tuples of integers | `infinite` |

A claim of `046.nth` for finite enumerated sets covers positions in (ℤ/5)ⁿ for
every n and in ℤⁿ only for n = 0. The leaf for modules does not mention
enumerations, and the leaf for sets does not mention modules.

## 6. What can be decided

| Question | Answer |
| --- | --- |
| Which cells do the published facts allow? | decidable: finitely many combinations |
| Does a claim contain a cell? | decidable: comparison of two finite lists |
| Does the object of an expression lie in a region? | decidable for a constructor with a published condition whose parameters are closed terms; decidable if the object was built with the property as part of its data; otherwise only by a claimed decision operation |
| Does an arbitrary object lie in a region? | not decidable in general. Whether a finitely presented group is finite is an example |
| Has a cell an object? | known if an example or a proof of emptiness is published. A cell without either is printed as `open` with the remark `no object known`, and it stays in the residual |
| Is a covered cell computed correctly? | not answered here. The suite reports a claim as failing, as untested, or as without a counterexample in N tests |

The residual as a list of cells is always computable. The residual as a set of
objects is decidable only where the regions are. An object that cannot be placed
in a region is `undetermined` there. A claim serves it if the claim contains
every cell in which the published facts allow the object to lie. Otherwise the
object is never treated as covered: the statement is refused as
`noImplementation`, with the missing fact, and a fact is then added by the
formalization role. A program is never run to find out whether it covers an
object.

## 7. The report

```text
just audit [--leaves FILE] [--category ID] [--claimed] [--states FILE] [--strict] [--require FILE]
cas-elaborator gaps [--leaves FILE] [EXPR]
```

The audit has one header line, one block for each obligation of the published
interface in the order of the identifiers, one line for each entry of the field
`answers` of the manifest, and one summary line. An obligation that the manifest
does not mention has a block like every other, with all of its cells `open`. A
derived obligation has the one line `<id>  derived from <ids>`, a construction
without a request `<id>  no request`; neither is counted. A derived obligation whose
body contains no request, such as the source of an arrow, has the second line. The
option `--claimed` leaves out the blocks of the obligations for which the manifest
has no entry. It does not change the summary line.

```text
audit <manifest>  format 3  vocabulary <8 digits>  contract <8 digits>
<obligation>  <kind>  on <category>
  objects  <cell>  <state>  <backends or ->  <evidence or remark>
  arrows   <cell> -> <cell>  <state>  <backends or ->  <arrows or remark>
  forms    <constructor>  undetermined  <missing fact>
  via  <form> -> <form>  <state>  <cell>: <condition>
  via  <functor>  <state>  <region of its source> -> <cell>
  tests  <cell>  <state of the claim>  <detail>
  residual: <cells joined by a comma, or none>
answer  <category>  <pair>  <cell ID, prefer ROUTE, or distinct NAME, NAME>
summary: obligations <n>  complete <n>  partial <n>  none <n>  cells <n>  covered <n>  in-progress <n>  open <n>  undetermined <n>  doubly-covered <n>
```

- The two numbers in the header are the revisions of lean-categories and of the
  contract. Columns are separated by two or more blanks.
- The first four numbers of the summary are the discharged share of the interface.
  An obligation is `complete` if its residual is `none` and no pair in its table of
  maps is open or undetermined. It is `none` if no cell is covered, and `partial`
  otherwise. The three numbers add up to the number of obligations. With
  `--category` only the obligations on this category are listed and counted.
- The other numbers count lines `objects` of all these obligations.
- A line `answer` shows an answer that the leaf gives because no answer is
  published ([ambiguity.md](ambiguity.md)). Published answers are in the report of
  the routes and not here.
- The lines `via` and `tests` are added by the kernel. `cas-peer audit`, which a
  leaf author runs, prints all others in the same words.
- Lines `via` come from form images and from preservation rows. A form image gives
  one line for each cell that it can reach.
- Lines `tests` appear if a file of states for exactly this manifest exists. The
  default is the file of the last acceptance run. The states are
  `claimed-passing  no counterexample in <n> tests`, `claimed-untested`, and
  `claimed-failing  <FILE:LINE>` with the first statement that shows it.

`gaps` without EXPR prints the obligation and the residual cells of every
obligation that is not complete. `gaps EXPR` places one object and prints a line for
each published obligation that can be asked about it and is not covered there:

```text
046.nth   infinite  in-progress  sage-sets
046.rank  infinite  open         -
residual: 046.nth, 046.rank
```

| Command | Exit status |
| --- | --- |
| `audit`, `gaps` | 0 if the manifest is admitted. A residual is not an error |
| `audit --strict` | 1 if a claim is failing |
| `audit --require FILE` | 1 if a promised cell is not covered (`required cell not covered: …`) or failing (`required cell not passing: …`) |

FILE of `--require` has lines `<obligation>  <cell>`. A release promises its cells
in `releases/<version>.cells`. This is the only place where missing coverage is an
error, and it is an error of the release and not of the leaf.

## 8. Examples

**Finite sets first.** A manifest that claims `046.nth` on finite enumerated sets
and marks the infinite ones as in progress:

```text
046.nth  transformation  on cat.enumeration_preserving_sets
  objects  finite    covered      sage-sets  byForm
  objects  infinite  in-progress  sage-sets  note: infinite sets are not served; witness RankedIntegers()
  via  BasedVec(R, n) -> RankedProduct(E, n)  covered      finite: n = 0 or E finite
  via  BasedVec(R, n) -> RankedProduct(E, n)  in-progress  infinite: n ≥ 1 and E infinite
  residual: infinite
```

The two conditions are the negations of each other, as they must be: the first is
the condition of the region `finite`, the second that of `infinite`.

**A theorem in place of a program.** The infinite sets are covered by the
extension, because `046.initial-segment` is claimed there. This obligation has a
residual of its own.

```text
046.initial-segment  functor  on cat.enumeration_preserving_sets
  objects  finite    open     -          witness RankedFin(3)
  objects  infinite  covered  sage-sets  byForm
  residual: finite
046.nth  transformation  on cat.enumeration_preserving_sets
  objects  finite    covered  sage-sets  byForm
  objects  infinite  covered  sage-sets  ext.046.nth.finite; needs 046.initial-segment on infinite
  residual: none
```

**A functor on isomorphisms.** Cardinality with a claim on finite sets that
includes bijections. There is no line for maps from finite to infinite sets: no
such map is a bijection, and cardinality has no value at the others.

```text
002.cardinality  functor  on cat.sets
  objects  finite    covered  sage-sets  byForm
  objects  infinite  open     -          witness ℤ
  arrows   finite -> finite      covered  sage-sets  isos
  arrows   infinite -> infinite  open     -
  residual: infinite
```

**Two programs, one functor on all maps.** The table of maps for a functor on
enumerated sets, with the claims of `one` on `finite` and of `two` on `infinite`,
both with `"arrows": "all"`:

```text
  arrows   finite -> finite      covered  one  all
  arrows   finite -> infinite    open     -    objects covered by different claims
  arrows   infinite -> finite    empty    -    no map
  arrows   infinite -> infinite  covered  two  all
```

A position-preserving map from an infinite enumerated set to one with M elements
does not exist, because the element at position M would have no image. The inclusion of a finite
initial segment into ℤ exists, and neither claim contains it.

**Two programs on one region.** `one` claims `046.nth` on the finite sets and
`two` on all objects:

```text
  objects  finite    covered  one, two  doubly covered; routes selects none
  objects  infinite  covered  two       byForm
  residual: none
```

The residual is empty, and a request about a finite set is still refused, as
`ambiguousRealization`, until the manifest selects a backend for this region.
