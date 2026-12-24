# Rules for a mathematical statement

These rules bind every item of the catalogue, every obligation of the registry
and every test. Lean-categories checks the mechanical parts on registry rows with
`scripts/check_statement.py`.

## 1. Three domains

Every statement has three domains, and they are kept apart:

- the domain on which it is **true**, which is mathematics;
- the domain on which its value is **computable**, which is the existence of an
  algorithm;
- the domain on which a given leaf **implements** it, which is a claim.

The catalogue item states the first two, the obligation states the first, and
the manifest of a leaf states the third. The first domain is never narrowed to
match the second or the third.

## 2. A reason for every hypothesis

Each hypothesis carries one of three reasons:

- `truth`: the statement is false without it, and a counterexample is given;
- `computability`: the statement is true without it but no algorithm exists,
  and the obstruction is named;
- `choice`: the value is defined only after data has been chosen.

A hypothesis without a reason is removed. Finiteness, finite generation,
commutativity of the base ring and the properties of a principal ideal domain
are never assumed for convenience. Example: the kernel of a linear map is stated
for all modules over all rings; that a submodule of a free module is free is
stated over a principal ideal domain with the reason `truth`, because over
ℤ[x] the ideal (2, x) is a submodule of a free module and is not free.

## 3. The most general category first

An operation belongs to the largest category in which its statement is true. A
subcategory owns only the operations that need its hypothesis. One algorithm
has one owner, and every other category reaches it through functors. Example:
repeated multiplication x·x·…·x with a chosen bracketing belongs to magmas; the
power xⁿ for n ≥ 1, which does not depend on the bracketing, belongs to
semigroups; x⁰ needs a unit and belongs to monoids.

## 4. Existence and chosen data

"A basis exists" and "a basis is given" define different categories, joined by
the functor that forgets the choice. The same holds for an enumeration and for a
generating family. The passage from existence to a choice is not computable and
has no obligation with a wire form. An operation that returns a position, a
coordinate or a matrix belongs to the category with chosen data. An operation
that needs only existence belongs to the category where the data exists.

## 5. Generating families and bases

A generating family of a module is a surjection from a free module with chosen
basis. A basis is an isomorphism from such a module. These are different
categories. Coordinates of an element are unique only for a basis.

Modules are left modules over an arbitrary ring. A right module over R is a left
module over the opposite ring. A free module on an index set is the module of
finitely supported families, for an index set of any size; the finite case has no
statements of its own where the general one holds. Commutativity of the ring is a
hypothesis like every other and needs a reason, for example that the scalar
multiplication by r is a linear map for every r only if the ring is commutative.
That two bases of one free module have the same cardinality is not true over every
ring, and a statement that uses it says for which rings.

A polynomial ring is also described without a basis: ℤ[x] is the free commutative
algebra over ℤ on a set with one element. The monomial basis is a second
description, and the comparison of the two is a statement.

## 6. Equality

A statement says which equality it uses:

| Relation | Meaning |
| --- | --- |
| equality of elements | two elements of one object are equal |
| equality of subobjects | each contains the other, inside one ambient object |
| equality of maps | two maps with the same source and target agree on every element |
| equality of presentations | the presenting data is equal |
| isomorphism | an invertible map exists, or is given |
| 2-cell | a natural isomorphism between two functors is given |

Equality of maps is decidable from finite data when the source is finite or when
the maps are determined by their values on a finite generating family and
equality of the target is decidable. Two presentations with different matrices
may present isomorphic modules, and two different matrices may present the same
map relative to different bases. No statement uses one relation where it means
another, and an isomorphism is never reported as an equality.

## 7. Matrices are not maps

A matrix presents a map between modules relative to chosen bases of its source
and target. An operation on matrices, such as the Smith normal form, belongs to
the category of matrices or of modules with chosen bases. A statement about maps
does not mention a matrix. In the same way an array of numbers is not a tensor
and an index is not a basis element.

## 8. Every operation is a functor or a transformation

The statement names the source category with its maps, the target, and the maps
on which it is natural. The cardinality of a set is a functor on sets and
bijections. The n-th element of an enumerated set is natural for the maps that
preserve positions and for no larger class, so its source category is the
category of enumerated sets with those maps. An operation whose value lies in
the object itself is stated as a lift or as a natural isomorphism, not as a
function into a fixed set.

## 9. Limits of computability

Where a property is undecidable the item says so, and the obligation is stated
only on data for which it is decidable. Equality of two arbitrary maps out of
ℕ and the finiteness of a set given by a program that lists it are undecidable;
an enumerated set therefore carries its cardinality, finite or countably
infinite, as part of its data.

## 10. General definitions

A notion is stated in its general form, not in the form that is valid in a
special case. An element m of a module over a commutative ring R is a torsion
element when r·m = 0 for some r in R that is not a zero divisor; the form with
r ≠ 0 is equivalent only over a domain.
