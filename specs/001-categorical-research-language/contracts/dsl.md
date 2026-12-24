# Literal CAS language (v1 source contract)

The independently fixed questions in `tests/acceptance/` (32 files),
`tests/session/`, `tests/category-versions/` and `tests/spike/` are normative source inputs.
Their mathematical interpretation is supplied by lean-categories and the
[original mathematical input contract](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/contracts/mathematical-input.md).
This file fixes surface notation, not a second mathematical catalogue.
Fix source questions and expected relations before implementing any leaf.
The direct typed Lean session does not depend on parsing this syntax.

## First implementation boundary

The [core transport contract](functorial-transport.md) fixes the initial finite free-pointing, forgetting, product and nonidentity-arrow questions. The test role writes their source in the syntax below before the affected implementation begins; T168 executes those same fixed questions through the public session. Version 1 of the [roadmap](../roadmap.md) uses the forms marked *version 1* in the tables below. v2.18 parses every remaining form. All broader source cases in this document remain required in the version that owns their category.

The language does not change with an implementation. Neither the formalization role nor the leaf role edits this document, and a new category adds names, never grammar.

## Source syntax

Unicode identifiers (including Lean quoted names `«…»`) and mathematical
operator glyphs are accepted. Whitespace and line breaks separate tokens;
a multiline balanced expression is one expression. `--` begins a line comment.
Numerals are exact; a bare scalar numeral uses the admitted integer reading unless the selected formal domain determines another. The chosen real and complex exact domains retain their actual algebraic values. Approximation is an explicitly requested computation with its own result type. Double-quoted atoms denote formal symbols
with equality of their decoded strings, not variable names or engine expressions.
Double-quoted test descriptions are labels, not mathematical inputs.

A cell/file is a sequence of the following statements. Parenthesized comma lists
can be empty where the selected declaration admits zero arguments.

```ebnf
file        = {item} ;
item        = statement | test ;
test        = "test" testName string ":" body ;
testName    = identifier {"." identifier} ;
body        = statement {statement} ;
statement   = "let" identifier [":" expression] ":=" expression
            | identifier ":=" expression
            | "let" identifier ("in" | "∈") expression
            | "let" identifier "(" patterns ")" (":=" | "=") expression
            | "assume" identifier ":" expression
            | "context" "do" {item} "end"
            | "inspect" "assumptions" | "inspect" expression
            | "assert" ["implemented"] expression ["using" "(" expression ")"]
            | "#capabilities" | "#capability_gaps" [expression] | "#canonical_maps"
            | "#audit" [identifier] | "#routes" expression
            | "#explain_route" expression | expression ;
patterns    = pattern {"," pattern} ;
pattern     = identifier | "(" patterns ")" ;
arguments   = [argument {"," argument}] ;
argument    = expression | "..." ;

expression  = conjunct {"and" conjunct} ;
conjunct    = placed [relation placed] ;
relation    = "=" | "≠" | "∈" | "∉" | "⊆" | "≤" | "≥" | "<" | "is" ;
placed      = mapping {"in" mapping ["using" "(" expression ")"]} ;
mapping     = pattern "↦" mapping | arrow ;
arrow       = bound ["→" arrow] ;
bound       = binder | sum ;
sum         = product {("+" | "-" | "×" | "⊔" | "∪" | "\" | "∖" | "△") product} ;
product     = signed {["*" | "·" | "⋅" | "/" | "•" | "∩"] signed} ;
signed      = ("-" | "√") signed | power ;
power       = composite ["^" (signed | "{" expression "}")] ;
composite   = postfix {"∘" postfix} ;
postfix     = atom {"(" arguments ")" | "." identifier ["(" arguments ")"]
            | "[" arguments "]" | "[[" identifier "]]" | "²" | "³" | "⁻¹" | "ˣ"} ;

binder      = "∑" range sum | "∏" range sum
            | "∑" "_{" identifier "=" expression "}" "^{" expression "}" sum
            | "∏" "_{" identifier "=" expression "}" "^{" expression "}" sum
            | "lim" "_{" identifier "→" expression "}" sum
            | "∫" ["_{" expression "}" "^{" expression "}"] product "d" identifier ;
range       = "_{" identifier "∈" expression ["," expression] "}" ;

atom        = identifier | numeral | string | "(" expression ")"
            | "()" | "(" expression "," expression {"," expression} ")"
            | "{" arguments "}"
            | "{" identifier "∈" expression "|" expression "}"
            | "{" expression "|" identifier "∈" expression ["," expression] "}"
            | "{" expression {"," expression} "," "..." ["," expression] "}"
            | "{" [graphEntries] "}" ":" arrow
            | "{" [graphEntries] "}" (* an expected finite-support or indexed family type is required *)
            | "[" arguments {";" arguments} "]"
            | "|" expression "|"
            | "view" expression "along" postfix
            | "map" expression ("along" | "back" "along") postfix
            | "map" expression "to" postfix
            | "proof(" LeanTerm ")" ;
graphEntries = entry {"," entry} ;
entry       = expression "↦" expression ;
```

A line break outside every bracket ends a statement, unless the line ends with an
infix sign or with `:=`. Two factors without a sign between them are a product by
juxtaposition; the second factor then begins with neither `-` nor `|`, so `a -b` is a
difference, and a `|` after a complete operand closes the bars that are open or, directly
inside braces, begins the condition of a comprehension. An `entry` is read before a `mapping`: directly inside braces,
`a ↦ b` is an entry of a graph. The body of a test ends at the next `test` item or at the end
of the file, unless a statement begins at the column of the word `test`; such a
statement is an item of the file. Bindings of a body are local to its test, and
bindings outside a test are visible in the later items of the file.

The binders are exactly the productions `mapping`, `binder` and the two
comprehensions in `atom`. In `{e | i ∈ X, p}`, `{i ∈ X | p}`, `∑_{i ∈ X} e`,
`∏_{i ∈ X} e` and `i ↦ e` the identifier i is bound in e and p and nowhere else,
and X is evaluated outside its scope. An identifier bound by a pattern hides an
outer binding of the same name inside its scope only. The set X of a finite sum
or product is a finite set, and the operation is commutative there; over an
ordered index of a finite list the operation need only be associative.

The forms that version 1 uses are these.

| Form | Example | Version 1 |
| --- | --- | --- |
| Test with one or more statements | `test sums.card "2 + 3 = 5":` followed by `assert` and `let` lines | yes |
| Binding, with placement | `let X := Fin(2) in Sets` | yes |
| Finite map by its graph | `{0 ↦ 0, 1 ↦ 1} : A → B`, `{} : E → A` | yes |
| Element of finite support | `{0 ↦ -1, 1 ↦ -1} in S`, `{} in S` | yes |
| Formal symbols and finite sets | `{"a", "b"}` | yes |
| Numerals | `4`, `-41`, `-1/2` | yes |
| Tuples | `(-1, -1) in P`, `() in P` | yes |
| Operations between elements | `x + y`, `x * y` in a ring, `x · y` in a magma, `r • v` in a module | yes |
| Cardinality | `\|P.obj()\|` | yes |
| Composition, application, identity | `(f ∘ g)(2)`, `id(A)` | yes |
| Methods, properties and chained methods | `P.leg(0)`, `P.factor(u, v)`, `R.obj().structure()`, `X.indexOf(x)`, `G.identity` | yes |
| Position | `X[4]` | yes |
| Action of a functor | `view X along F`, `map (g ∘ f) along F(a)` | yes |
| Quoted registry name | `«fun.commutative_rings.ring»()` | yes |
| Relations | `=`, `≠`, `∈`, `e in C` | yes |
| Queries | `#explain_route`, `#capabilities`, `#capability_gaps`, `#canonical_maps`, `#audit`, `#routes`, `inspect`, `assert implemented` | yes |
| Comprehensions, finite sums and products, limits, integrals, map abstraction | `{x ∈ X \| p}`, `∑_{i ∈ X} e`, `x ↦ e` | v2.18 |
| Ellipses, matrices, coefficient and series forms, `assume`, `context` | `{0, 2, ...}`, `[1, 2; 3, 4]` | v2.18 |

### Equality

The relation `=` is read in the category that owns its two sides:

- between elements of one object it is equality of elements;
- between maps with the same source and target it is equality of maps, not of
  the graphs, matrices or programs that present them;
- between subobjects of one ambient object it is mutual containment;
- between presentations or matrices it is equality of the presenting data;
- between objects it says that both are the same object of the catalogue, with
  the same selected data.

An isomorphism is a map with an inverse and is written as such. No statement
form reports an isomorphism as an equality, and no matrix is accepted where a
map is expected: the map that a matrix presents is formed by a constructor that
takes the matrix and the two chosen bases. If a system cannot decide a relation,
the answer is `unknown`, not false.

### Outcomes

Every statement has one outcome. The names are the same in the runner, in
`expected.tsv` and in the messages of the session.

| Outcome | Meaning |
| --- | --- |
| `pass` | every assertion holds and every definition is admitted |
| `false` | an assertion was evaluated and does not hold |
| `refused invalid` | the expression has no meaning: ill-typed application, position out of range, missing hypothesis |
| `refused semanticAmbiguity` | two different mathematical readings remain, such as two functors with the same source and target and no selection |
| `refused noImplementation` | the expression is meaningful and lies in the residual of the loaded leaves; printed as a line `gap` with its obligation and region |
| `refused ambiguousRealization` | claims of two backends cover the request and the manifest selects none |
| `refused unavailable` | a leaf that claims the region cannot be started or does not speak the protocol |
| `refused malformed` | the text does not parse, or a reply does not have its declared form |
| `unknown` | the declared procedure ended without deciding the question; it is not false |
| `internal-error` | a defect of the kernel; the runner prints `FAIL core` |

In `tests/expected.tsv` a refusal is written `refused:CLASS`, for example
`refused:invalid`.

`invalid`, `semanticAmbiguity`, `noImplementation` and `ambiguousRealization` are
decided before the leaf that would compute the value is started. A hypothesis can
itself be a question that a leaf decides, for example whether a map is injective.
This decision is asked first; the answer no gives `invalid`.

### Precedence

The grammar above realizes the following table. Precedence, strongest
first (right associative powers and arrows; other binary operators associate
left except nonassociative relations):

| Form | Binding |
|---|---|
| Calls `f(x)`, method calls `X.m(args)`, subscripts, postfix `² ³ ⁻¹ ˣ`, polynomial/series `R[x]`, `R[x_0,...,x_9]`, `R[[t]]`, coefficient `[t^n]f` | 100 |
| Composition `∘` | 80 |
| Power `^`, unary minus, square root `√` | 75 |
| Product `* ·`, division `/`, action `•`, juxtaposition (`M v`, `2n`, `(1/2)x²`), intersection `∩` | 70 |
| `+ - × ⊔ ∪ \ △` | 65 |
| Registered binders `∑_{i ∈ X} e`, `∏_{i ∈ X} e`, `lim_{t → a} e`, `∫_{a}^{b} e dt`, `∫ e dx` | 60 |
| Arrow `→` | 55 |
| Map abstraction `x ↦ e`, tuple-pattern abstraction | 51 |
| Placement `e in C` and `e in C using (proof(...))` | 50 |
| Relations `= ≠ ∈ ∉ ⊆ ≤ ≥ < is` | 45 |
| Conjunction `and` | 35 |

A prefix construction or registered map selection is an expression at atom
precedence, with the following literal forms. Names and parameters refer to
actual registered declarations, never to a kernel switch over a category:

```
Spec R
𝒫(X)
𝒫_fin(X)
map x to Y
map x along F(args)
map x back along F
view X along F(args)
presentation(P(args))
inverse_presentation(P(args))
component(T(args), X, [parameters])
inverse_component(T(args), X, [parameters])
binder(B(args), f)
lift(X) along L(args) with i using proof(p)
composite_lift(l)
factor(g) through l with c using proof(p)
```

Named mathematical atoms and sugar already occurring in the fixed files
(`ℕ ℤ ℚ ℝ ℂ ℕ⁺ ℙ ℵ₀ ∞ C^∞`, `2ℕ`, `Mat₂(ℚ)`, `R ∖ 0`,
`(d/dx)(f)`, and `f dx`) are parsed in their indicated notation, not given
independent mathematical meanings by the reader. Resolve them through
registered literals, constructors, binders, operations and actual formal domains.
A juxtaposition or slash may have several mathematically distinct readings;
the source-selection rule, not syntax precedence or a backend, selects one.
Integral differentials and tuple-pattern domains are resolved with their bound
variables. Graph literals and matrices preserve their complete specified data.

## Claims, gaps and routes in the language

`#capability_gaps` prints the residual of every obligation under the loaded
leaves in the format of [residual](../architecture/residual.md);
`#capability_gaps X` prints the residual of the obligations that can be reached
from the object X, pulled back along the functors that reach them. `#audit`
prints the state of every obligation, claimed or not, and `#audit "cat.sets"`
restricts it to one category, given by its name or its quoted identifier.
`#routes F` prints the pairs of routes that start at the source of the functor F
and their answers ([ambiguity](../architecture/ambiguity.md)). None of these
queries starts a leaf, and their text goes to standard error.

A statement that needs an obligation in a residual is refused as
`noImplementation` before the program that would compute it is started. The runner
prints the line `gap FILE:LINE (<obligation> unclaimed on <region>)` and evaluates
the other statements of the file. Whether the region is in progress is printed to
standard error. A position that is out of range is a mathematical error and is
refused as `invalid`, with every manifest.

Two routes without a 2-cell are never chosen silently. If an answer prefers one
route, an expression without a name means this route, and `#explain_route` prints
the choice. Two named functors are two names: a ring R has `AdditiveMonoid(R)` and
`MultiplicativeMonoid(R)`, and no unnamed underlying monoid. The answer is
published by lean-categories or, for a pair that is open there, given in the
manifest of the leaf that offers the category. A statement of the suite about an
open pair names its route, unless its row names a manifest with an answer.

The surface names that version 1 uses are names of the registry of
lean-categories; the kernel holds no table of them:

| Names | Meaning |
| --- | --- |
| `Fin(n)`, `Coproduct(X, Y)`, `Product(X, Y)` | the standard set with n elements; a selected coproduct or product with `obj`, `leg` and `factor` |
| `CoreMap(A, B, f, g)` | the isomorphism from A to B with the forward map f : A → B and the inverse g : B → A, as a morphism of the category of isomorphisms |
| `PointedSet(X, x)`, `PointedMap(p, q, f)`, `PointedProjection()`, `FreePointing()` | pointed sets as sets under a one-element set, their maps, the forgetful and the free functor |
| `CosliceOb(q)`, `CosliceMap`, `CosliceForget`, `SelectPoint(0)`, `SelectPoint(1)` | sets X with a map q : {0, 1} → X, their maps, the functor to X, and the two functors that select q(0) or q(1) as the point |
| `Diagonal(P)` | the map P → P × P with both components the identity |
| `ArrowOb(h)`, `ArrowMap(a, b, u, v)` | the map h as an object of the category of arrows; the morphism from a = `ArrowOb(h)` to b = `ArrowOb(k)` with the components u and v, where k ∘ u = v ∘ h |
| `Domain()`, `Codomain()`, `ArrowDiagonal()` | the functors that send an arrow of pointed sets to its source, to its target, and to the diagonal of its source; a morphism (u, v) goes to u, to v, and to (u, u × u) |
| `RankedFin(n)`, `RankedIntegers()`, `RankedRationals()`, `RankedResidues(m)`, `RankedProduct(X, n)`, `RankedTransport(X, c)`, `Tuples` | sets with a chosen enumeration and their powers |
| `RankedFinSupp(X)` | the functions ℕ → X for a nonempty enumerated set X; outside a finite set of indices the value is the element of X at position 0 |
| `X[k]`, `X.indexOf(x)`, `X.initialSegment(k)` | the k-th element, the position of an element, the first k elements |
| `EnumeratedMap`, `EnumeratedToCountable`, `CountableToSets`, `EnumeratedToSets` | maps of enumerated sets and the functors that forget the enumeration |
| `Vec(R, n)`, `BasedVec(R, n)`, `PermutedBasedVec(R, n, σ)`, `PolynomialBased(R)`, `FinSupp(X, R)` | free modules, with a chosen basis where the name says so; functions of finite support |
| `SupportGraph` | the function of finite support that a list of index-value pairs denotes; it is written `{0 ↦ -1, 3 ↦ 2}`, and `{}` is 0 |
| `based_carrier(B)`, `sparse_based_carrier(B)`, `presentation(c)`, `inverse_presentation(c)`, `target(c)` | the coordinate bijection of a based module, with values in tuples for a finite basis and in functions of finite support for an infinite one; its two maps and its target |
| `FrameEnumeration(E)`, `SparseFrameEnumeration(E)` | the functor from based modules over a ring with enumeration E to enumerated sets, for finite and for countably infinite bases |
| `PowerRing(R, n)`, `PowerAlgebra(R, n)`, `AlgebraToRing`, `AlgebraToModule` | powers of a commutative ring and the two forgetful functors of algebras |
| `AdditiveMonoid`, `MultiplicativeMonoid`, `AdditiveMagma`, `MultiplicativeMagma` | the two named functors from rings in each case |

### Names of later versions

Statements of later versions use these names in addition to the names that the
sections below explain. Each is the `name` of a registry row and becomes usable with
the row; until then a statement that uses it is refused as `invalid`.

| Name | Belongs to | Meaning |
| --- | --- | --- |
| `f.is_injective()`, `f.is_surjective()`, `f.is_bijective()` | sets | whether the map f has the property |
| `Iso(X, Y)` | every category | the set of isomorphisms from X to Y |
| `End(X)` | every category | the monoid of maps from X to X under composition |
| `Units(M)` | monoids | the group of invertible elements of M; `Aut(X)` is `Units(End(X))` |
| `LeastElement(W, S)` | well-ordered sets | the least element of the nonempty subset S of W |
| `DivisibilityOrder(M)` | partial orders | the set M ⊆ ℕ⁺ ordered by divisibility |
| `TwoOperationMagma(X, m, a)` | sets with two binary operations | the set X with the operations m and a, with no relation between them |
| `TensorProduct(M, N)` | modules over a commutative ring | M ⊗ N, which represents the bilinear maps on M × N |
| `M.torsion()` | modules over a commutative ring | the submodule of the elements killed by an element of the ring that is not a zero divisor |
| `N.saturation()` | submodules N ⊆ M over a commutative ring | the elements m with r·m in N for some r that is not a zero divisor |
| `N.index()` | submodules and subgroups | the cardinality of the set of cosets of N |
| `I.colon(J)` | ideals of a commutative ring | the ideal of the elements r with rJ ⊆ I |
| `I.saturation(J)` | ideals of a commutative ring | the ideal of the elements r with r·Jⁿ ⊆ I for some n |
| `I.radical()` | ideals of a commutative ring | the ideal of the elements with a power in I |
| `I.is_prime()` | ideals of a commutative ring; elements of ℤ | whether I is a prime ideal; for an integer, whether it is a prime number |
| `OrthogonalComplement(B, N)` | modules with a symmetric or alternating bilinear form B | the submodule of the elements x with B(x, y) = 0 for all y in N |
| `LeftRadical(B)` | modules with a bilinear map B : M × N → P | the submodule of the elements x of M with B(x, y) = 0 for all y in N |
| `QuadraticField(d)` | fields | ℚ(√d) with its chosen root √d, for an integer d that is not a square |

## Test corpus

Tests are `.cas` files below `tests/`, with the layout and the rules of
[architecture/tests.md](../architecture/tests.md). They are written in this
language before the implementation of the behaviour they state, are sealed, and
are never edited or deleted. A new combination is a new file. Only the test role
writes them, and an acceptance run takes them from a published suite tag.

## First version: finite symbolic sets

The following are already the literal acceptance syntax, not pseudocode:

```cas
assert |{"a", "b"}| = 2
assert |{"a", "a", "b"}| = 2
assert |({} in 𝒫(Symbols))| = 0
assert "a" ∈ {"a", "b"}
```

A quoted atom is a point of the independently registered set Symbols (Lean
String, with its decidable equality). A finite literal denotes the finite subset
of that ambient set, ignoring repetition and order. Use its actual extent as
an object of Sets when an object is required, with its selected inclusion,
not a count of syntactic entries. The empty literal needs the ambient domain
when no type is inferable. The same registered mechanism applies to finite
literals in any admitted domain with decidable equality. The required formal
object, literal, extent construction, evidence and computational ports are
lean-categories work before the corresponding leaf version.

## Selected finite power Boolean algebras

A point of `𝒫(X)` retains its selected ambient X. In a fixed power object,
`∪`, `∩`, `\`, `△` and `⊆` act on the actual two points of that
object. In the finite Boolean algebra the bounds are the whole subset
and the empty subset. WholeSubset(X) denotes the classified point of
𝒫(X) of the identity subobject id_X (the existing whole-subobject
functor followed by classification); it is not a new native port. Write
relative complement as that point minus the given subset. For a map f:X→Y, InverseImage(f) acts
from 𝒫(Y) to 𝒫(X) and preserves the Boolean operations and bounds.
BooleanPreimage(f) selects that arrow in BooleanAlgebras; its
underlying() is the actual InverseImage(f), under the declared power-object
identifications, not a new computation. Establish this formal lift upstream;
DirectImage(f) need not preserve meets or complements. Use the actual
typed map, not a Boolean structure inferred from a common cardinality.
Finite literals over Symbols also support the binary operations on their
finite extents without enumerating Symbols or computing its top.
The finite and named/symbolic domains are separated in the category versions.

For actual monos inc:S↪X and j:T↪Y, the ascription
`inc in Subobjects(Sets)` selects the mono-arrow object, not just its extent.
An `ArrowMap(inc,j,a,f) in Hom(S0,T0)` between these selected objects
requires f∘inc=j∘a. With f=id(X) this is a fixed-ambient factor.
The finite image/preimage adjunction uses ImageFactorization(f∘inc)
and Pullback(f,j) with the supplied mono. Its unit and counit are the
actual factors into the selected pullback and through the selected
target mono, respectively. A square transposes in either direction by
the existing pullback mediator or FactorThroughMono. `MonoOver(X)`
denotes the full subcategory of Sets/X on mono structure maps; a
`SliceObject(X,inc) in MonoOver(X)` retains the selected mono.
`SubobjectAdjunction(f)` is the declared image/pullback adjunction
MonoOver(X) ⇄ MonoOver(Y); use the same generic left/right, unit,
counit, transpose/untranspose and coherent selected functor values
as for SliceAdjunction below. Its structure() and underlying()
projections use the actual slice public API, without new primitive ports.
The classified extents use DirectImage and InverseImage. Distinct mono presentations
of an equal extent compare by inverse factors over the ambient, not
by object identity. The fixture finite-subobject-actions-v0.cas checks
both transposes and unit/counit with noninjective nonsurjective f;
reject noncommuting-subobject-square.cas.

## Selected finite algebraic structures

The independent source file tests/category-versions/algebra-v0.cas exercises
finite algebraic structures on actual labeled extents, not only structures
forgotten from named rings. The required mathematical constructors are
Magma(X,m), Semigroup(X,m), Monoid(X,m,u), Group(X,m,u,j), and their
Additive-prefixed analogues. Here m : X × X → X is an actual total map;
u : X is the chosen unit (additive zero), and j : X → X is the selected
inverse (additive negation). Construct the actual corresponding category
objects by the accepted declarations and classifier/structure maps; require
the appropriate associative, unit and inverse laws only for the relevant
structure. For the finite graph presentations, formal admission can use
independently checked finite decidability of those laws. GroupMap(G,H,h)
admits the actual map h on the selected underlying carriers with the
group-homomorphism laws. The same selected operation and map survive
forgetting. The constructor and evaluation interfaces must be registered
at lean-categories if absent; the spellings are source obligations, not
claims that those registrations already exist.

The flip table is nonassociative: m(m(a,a),a)=a but m(a,m(a,a))=b.
The left-zero operation is associative since both triple products equal
the first operand. The xor table is the transported addition table of
Z/2 under a↔0, b↔1, hence associative with identity a and both elements
self-inverse. These prove the fixture's actual structure admissions and
the negative semigroup case independently of any engine response.
Every table of the fixture uses the one two-element carrier X.
For a selected magma A or one of its refinements, A.is_commutative() is the
proposition m(x,y)=m(y,x) for all x,y of its carrier, and G.is_abelian()
is the same proposition for a selected group; both read the declared
commutativity classifier on the selected operation, not on the carrier.
The xor table is symmetric, m(a,b)=b=m(b,a), so the xor monoid and group
are commutative; the left-zero table has m(a,b)=a≠b=m(b,a), so the
left-zero semigroup is not. On these finite graphs both propositions are
decidable, and false is the displayed counterexample, not missing evidence.
The closing context of the fixture declares an arbitrary point t of X and
the magma P on X with m(a,a)=a, m(a,b)=a, m(b,a)=t and m(b,b)=b. A magma
requires no law, so P is admitted with no evidence about t.
P.is_commutative() holds exactly when t=a: t=a gives the symmetric table of
the minimum for a<b, and t=b gives the left-zero table. The context proves
neither t=a nor t=b, so the bare proposition displays unknown, which is
neither false nor a missing realization. After
`assume hP : P.is_commutative()` the same proposition displays true,
discharged by hP, and `inspect P` reports the same occurrence of P with its
carrier X and its table unchanged.

## Selected finite diagram constructions

The independent source file tests/category-versions/finite-diagrams-v1.cas
uses Equalizer(f,g) and Coequalizer(f,g) for the selected limit and colimit
constructions of the actual diagram of parallel maps X→Y. Both retain
the diagram, universal (co)cone and universal property. Their obj()
projection is the actual apex. For this diagram, leg(0) and leg(1)
denote the actual legs at X and Y respectively. For a limit they point
from the apex; for a colimit they point to it. Each index names an object
of the selected formal limit shape: leg(0) and leg(1) are the legs at the
objects that the pinned lean-categories `LimitEntry.objectNames` labels
"zero" and "one" for a parallel pair and "left" and "right" for a binary
product or coproduct, and leg(0), leg(1) and leg(2) of a cospan are the
legs at "left", "one" and "right". Each label resolves to its declared
shape object through `LimitEntry.objectName?`; it is never inferred from
Lean constructor order, from the order of `objectNames` or from a
provider's return order.
For a selected binary product P=Product(X,Y) in Sets, obj() is its actual apex and leg(0), leg(1) are its projections onto X and Y. P.factor(f,g) for a common source denotes the unique map with those two projection composites equal to f and g. This same reading applies to admitted named finite/countable factors at Sets@2; a product or its cardinality does not select an enumeration. For a selected binary coproduct C=Coproduct(X,Y) in Sets, obj() is its actual apex, leg(0), leg(1) are its injections from X and Y, and C.factor(f,g) for f:X→Z and g:Y→Z denotes the unique map with C.factor(f,g)∘leg(0)=f and C.factor(f,g)∘leg(1)=g. The source tests/category-versions/sets-defining-maps-v1.cas checks the product and coproduct equations; the two injections send a symbol common to X and Y to distinct points of the apex.
E.factor(h) for h:P→X requires f∘h=g∘h and denotes the unique map
P→E.obj() inducing the cone with legs h and f∘h. Q.factor(k) for k:Y→Z
requires k∘f=k∘g and denotes the unique descent Q.obj()→Z inducing
the cocone with legs k∘f and k. On the admitted finite graphs these
equations are decidable through the accepted formal domain. The actual
formal diagram constructors, structure and factor projections must be
declared at lean-categories; the selected native computation returns
their actual dependent data through the ordinary leaf contract.
The fixture uses the full factorization equations, not a particular
choice of native labels for a quotient. In finite-quotient-actions-v0.cas,
Coequalizer generates the equivalence relation of the supplied pairs; its
projection is an actual epi arrow. Pullback(q,q) is the kernel pair of q.
The two comparison maps between the original quotient and the quotient of
that pair are actual factors. A square of epi arrows is a map in the full
quotient-arrow subcategory. The ascription q in Quotients(Sets) admits the
actual surjective arrow as an object of that full subcategory; ArrowMap
followed by the Hom ascription selects the corresponding square there.
Use the same components and generic composition, with the right component
supplied by descent if not already selected. The following continuation of finite-quotient-actions-v0.cas uses the
already required Sets@1 image factorization. ImageFactorization(f:X→Y)
retains the actual image object I, the epi e:X→I and mono i:I→Y;
obj(), projection() and inclusion() project those selected fields.
FactorThroughMono(j,h) for j:J↪Y and h:W→Y is the unique map W→J
with j∘k=h, admitted exactly when the image of h lies in that of j.
For a supplied mono with the same image, the two comparison maps are
these factors in opposite directions. For K=Pullback(f,f) and
C=Coequalizer(K.leg(0),K.leg(2)), q=C.leg(1), the comparison c=C.factor(e) is an
isomorphism: q(x)=q(x′) iff f(x)=f(x′) iff e(x)=e(x′), and e is
surjective. Its inverse is FactorThroughMono(c,id(I)), after mono
admission. Neither the image extent, quotient cardinal nor a chosen
representative determines these maps. The supplied mono in the fixture reverses the two ambient image labels. Reject the
nonimage-mono-factor.cas control by the same image-containment
admission. Establish the typed image factorization and mono-factor constructor at the
formal owner lean-categories if not yet registered: data (I,e,i) with
Epi(e), Mono(i), i∘e=f, and a map (j,h, containment proof)↦k with
j∘k=h. Register the actual categorical declarations, not special kernel ports.

A selected subquotient presentation is the span X←S→Q with the first
leg mono and second epi, not a chain of composable arrows. A map to
Y←T→P is a map of these diagrams with components a:X→Y, b:S→T,
c:Q→P satisfying a i=j b and c q=r b. The selected span and both
squares are retained; for a specified a and admitted b the epi
determines c uniquely when the quotient relation is preserved. Use
the generic finite diagram interface, not an additional subquotient
representation. Span(i,q) selects the actual walking-span functor with
vertices 0,1,2 (left, common source, right); SpanMap(D,E,a,b,c) selects
its natural transformation with those components after both naturality
equations are admitted. These are registered readings of the generic
span and natural transformation at the formal owner, not new evaluators.
component(N,v) projects the actual map at the declared vertex v. Reject
noncommuting-subquotient-span.cas because the left square fails even
though the quotient square commutes.
The nonconstant-quotient-descent.cas request is invalid because
the proposed map does not equalize the pair. A representative is a point
of a selected fibre, not an inverse or a quotient equality oracle. Pullback(f,g) selects the universal
cone of X→Z←Y with shape positions 0, 1, 2 denoting the declared WalkingCospan.left, .one, .right respectively.
Its factor(a,b) requires f∘a=g∘b and gives the unique map into the apex
with the stated leg composites. Dually Pushout(f,g) selects the universal cocone of X←Z→Y with positions 0,1,2 in the declared walking span. Its factor(a,b) for a:X→T and b:Y→T requires a∘f=b∘g and gives the unique map out of the apex with those composites. The original lowercase pullback(f,g)
denotes the apex of that construction. For maps in FiniteSets, the accepted
creation lift transports the complete cone, including its mediator, from
the image diagram in Sets to the source diagram. The legs have the actual
source-diagram endpoints. For a selected created limit P, imageCone() projects the actual image cone used by the creation (including its selected apex, legs and factor operation); it is a generic dependent result projection, not a request to recompute another limit. The comparison from the forgotten lifted apex to the image apex is the factor of its forgotten legs through that image cone. Dually, imageCocone() projects the actual image cocone used to create a colimit; factoring the forgotten lifted legs through it gives the comparison from the image apex to the forgotten lifted apex. Both comparisons are isomorphisms, with actual inverses. The G-set product and coequalizer controls use these generic retained fields, not action-specific projections. A cardinal observation consumes the actual apex
through the selected structural action, not a new cardinality operation
specific to the construction form.

The selected finite structured-map cases in
[finite-structured-maps-v0.cas](../../../tests/category-versions/finite-structured-maps-v0.cas)
use the ordinary arrow, slice, coslice, pointed and core constructions,
as demanded by the maintained [native construction tests](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/categories/test_arrow_slice_and_core_categories_of_sets.sage).
ArrowMap(f,g,a,b) denotes the square b f = g a with its actual two components,
and composition is componentwise. In its first two places a map f stands for the
object ArrowOb(f); the two spellings denote the same morphism.
SliceObject(Y,f) is the arrow f with fixed
target Y; SliceMap(F,G,h) is the map satisfying G.structure ∘ h = F.structure.
CosliceObject(A,f) and CosliceMap are their dual constructions with fixed source A.
CosliceOb(q) is the object of the category under the fixed set with two elements.
For a selected slice or coslice object, structure() returns its actual
defining arrow and underlying() its carrier; on a morphism underlying()
is the actual map of carriers. In the finite base-change regression
[finite-slice-base-change-v0.cas](../../../tests/category-versions/finite-slice-base-change-v0.cas),
SliceAdjunction(h) for h:A→B denotes the declared postcomposition/pullback
adjunction Sets/A ⇄ Sets/B, and CosliceAdjunction(h) denotes the declared
pushout/precomposition adjunction A/Sets ⇄ B/Sets. For either selected
adjunction J, L=J.left(), R=J.right(), application of L or R to an object
or morphism is its actual declared action; J.unit(X):X→R(L(X)) and
J.counit(Y):L(R(Y))→Y are its selected natural components.
J.transpose(u) for u:L(X)→Y is R(u)∘J.unit(X), and J.untranspose(v)
for v:X→R(Y) is J.counit(Y)∘L(v). These are readings of the same generic
adjunction interface (including the selected comparisons), not separate
slice-specific computation ports. The relative fixture uses the one
selected adjunction J (or K) with its coherent object and arrow actions:
R(F) and the source of its counit use the same selected pullback value;
P(I) and the target of its unit use the same selected pushout value.
All applications in unit, counit, functor action and transpose equations
use these selected functor values on the given object occurrences,
including iterated actions. No fresh construction is requested by a
repeated application within this selected adjunction. An independently
constructed pullback/pushout remains a distinct occurrence and requires
its actual comparison preserving both legs; no carrier-, expression-
or endpoint-keyed registry identifies those constructions.
A choice of an object or map in a slice is not recoverable from its
underlying carrier, even when the base is unchanged. The protected
noncommuting-slice-triangle.cas refuses the carrier identity between
the two distinct arrows: their values at 0 differ. CosliceMap(I,J,f)
requires f ∘ I.structure() = J.structure(); the dual protected
noncommuting-coslice-triangle.cas rejects the carrier identity when the
two markings differ at 1. The same generic Product(F,G) in Sets/B
uses the pullback of the two defining arrows, with both legs lifted
over B; Coproduct(I,Ip) in A/Sets uses the pushout of the two defining
arrows, with both injections lifted under A. Their obj(), leg() and
factor() are the ordinary selected diagram interface, not distinct
relative computation ports. For limits over B, the structure map is the common composite to B;
for colimits under A it is the common composite from A. For the
opposite orientations the structure map is the unique induced mediator:
a slice colimit has the map to B induced by its cocone, while a coslice
limit has the map from A induced by its cone. In particular, the slice
coequalizer descends the actual target structure map along the quotient;
the coslice equalizer factors the actual source structure map through
the inclusion. Reject non-coequalizing and non-equalizing factors even
when they are otherwise valid triangles. For an empty diagram, explicitly
qualify the selected family by `Slice(Sets,B)` or `Coslice(Sets,A)` (the
registered generic slice/coslice constructors with the actual base point).
The slice terminal is id_B, its initial is ∅→B; the coslice initial is
id_A, its terminal is A→1. These are the nullary Product/Coproduct and
factor interface, not new category-specific ports. No implicit choice of
base from the carrier or from a previous operation is permitted.
Exercise the unit and counit on both sides of each adjunction:
the triangle equations and naturality compare actual selected arrows
at those coherent endpoints. The product factor from the five explicitly
listed compatible pairs covers its entire apex; the four distinct
coproduct injection values exhaust its apex, with the two required
identifications. These checks use the existing finite point maps and
finite-set literals, not a new comprehension or enumeration port.
PointedSet(X,ix) has ix:1→X; PointedMap is its actual triangle under the
terminal object. structure() retains ix, and underlying() forgets only the
pointed structure on the actual object or map. Product, Coproduct,
Equalizer and Coequalizer on pointed objects/maps are the same generic
diagram constructors at the pointed category, with the actual pointed
legs and factors. The category name PointedSets denotes the registered
Elements(id_Sets) expression, not another realization; Product() in
PointedSets and Coproduct() in PointedSets select its terminal and
initial pointed singletons and their unique factors. Their unique
comparison is an isomorphism; the zero map factors through it.
Use Pullback and Pushout at the same category, with the ordinary
ordered cospan/span legs (0 and 2) and factors. A pointed limit is
created by the carrier projection, with the induced compatible mark.
A nonempty connected colimit is the carrier colimit with its induced
mark, whereas a disconnected colimit also identifies the component
marks and the empty colimit is the pointed singleton, not the empty set.
In particular the coequalizer of two arbitrary pointed maps identifies
the generated pairs, not the entire image with the mark. The two
nonzero maps in finite-structured-maps-v0.cas impose 0~1~2 while
leaving mark 3 separate. Reject the valid pointed identity as a
coequalizing factor in non-coequalizing-pointed-factor.cas. For a parallel pair consisting of a pointed map and the
constant map at its target point, the equalizer and coequalizer are its
kernel and cokernel. Use the selected finite diagrams, not additive
subtraction or a second pointed-set evaluator. The nonpointed-identity.cas
control rejects the identity between different marks on one carrier. A core map retains its forward and inverse maps and both
inverse equations. In the finite core composition regression, on Fin(3)
let r=(0 1 2) and s=(0 1). The composite s∘r=(1 2), whereas r∘s=(0 2).
The inverse of s∘r is r⁻¹∘s⁻¹, with the same graph (1 2).
CoreMap(X,Y,f,g) requires g:Y→X at the exact selected endpoints and
both inverse equations; equal cardinalities of a different carrier do
not supply that typing.
In sets-maps-v0.cas, map e along «fun.sets.cardinality»() applies the
registered functor Core(Sets)→Cardinals to the selected core arrow e.
The result is the equality arrow of the two cardinal objects; source()
and target() are its actual categorical endpoints. The displayed identity
uses the equality of those objects. The first checked-API and public
session cases retain e.forward() and e.backward(); inspect the actual
typed application to verify that e is the supplied argument to the
formal functor action. Equality in a discrete category alone cannot
distinguish different isomorphisms with equal cardinal image.
Reject core-inverse-endpoints.cas and core-noninverse-maps.cas at this
admission boundary: the latter supplies two bijections of the correct
types whose composites are transpositions, not identities. Distinct core
maps at the same endpoints remain distinct selections; in sets-maps-v0.cas
the second isomorphism uses the swapped graph and its actual inverse.
Their cardinal images agree but their forward and inverse maps do not.
Aliasing one binding does not select another map.
These are the mathematical constructors and projections
of the actual category and its morphisms, not new engine types. The selected
wedge is the coproduct in pointed sets, with the given two base points
identified; it has 3+2−1 points. Its actual injections are pointed maps.
CoreMap on pointed objects takes actual pointed arrows and their inverse
equations; forgetting sends it to the very same pair of underlying set maps.
PointedProjection() denotes the registered fun.pointed_sets.projection;
map e along Core(PointedProjection()) uses the actual functorial core
construction on that projection and returns the selected set core arrow,
whose forward() and backward() are the actual two underlying maps.
In pointed-stabilizers-v0.cas, U=id(Sets) is the selected identity functor,
and Stab(U,P) is the actual subgroup inclusion of the automorphism group of
the underlying set that fixes the selected point of P. The supplied U is
the declaration parameter, not inferred from a backend or dropped. For
the generic con.stabilizers declaration, infer C from the supplied
U:C→Sets, check that the receiver is an object of Elements(U) (or the
actual arrow of its core for map action), and retain U and that receiver.
At the selected U=id(Sets), the formal owner defines PointedSets as
Elements(id_Sets); the generic construction reduces to the accepted
stabilizerDeclaration. Resolve that identification by the actual typed
declarations, not by spelling or label. Stab(P) is missing the required
functor parameter; reject missing-stabilizer-functor.cas at reading.
map e along Stab(U) is the actual arrow of subobjects of Groups:
its left() is the induced stabilizer homomorphism and its right() the
ambient conjugation. For the pointed bijection e, both are induced by
g↦e∘g∘e⁻¹. StabAmbient() denotes the accepted specialized natural
isomorphism cell core_pointed_sets.stabilizer_ambient at U=id(Sets).
Its component compares the actual codomain of the stabilizer inclusion to
Aut of the underlying set; its inverse and naturality are required.
The specialized cell's generic source/target functors are identified by
the defining declarations: for U=id(Sets) the left composite is
stabilizerDeclaration followed by inclusion and codomain, and the right
is Core(PointedProjection()) followed by coreSetsAutDeclaration. For
Aut(X) infer C from the selected category of X; for map u along Aut()
infer C from the exact Core(C) source of u, not a carrier forgetful route.
At C=Sets the generic con.automorphisms definition reduces to
coreSetsAutDeclaration. At these finite selected inputs use the actual
checked functor values and the formal cell; no other U or category is
admitted to this specialized cell. The formal component is the identity
on Aut(X), so decoded permutation graphs must agree for all generators,
not just one centralizing element.
Aut(X) and map e along Aut() at finite Core(Sets)@1 retain the actual
automorphism group and conjugation action. PermutationPoint and
PermutationMap on these finite automorphism groups use their selected
underlying labeled carrier, with the same inverse comparison as on Sym(n).
For the empty set this is the trivial group, with its actual empty
permutation graph. No public ranking or group enumeration is required. Repeated applications
within these selected functors/cell use coherent endpoints, rather than
fresh equal-order groups. SubgroupPoint uses the actual mono and rejects
a permutation moving the mark. The protected nonstabilizer-point.cas reaches the lift only after the ambient permutation is admitted, and uses a permutation fixing the other marked point.
A triangle or square that fails its defining equation is not a morphism of
that category. The independent module cases
[module-universal-v1.cas](../../../tests/category-versions/module-universal-v1.cas)
recover the maintained [ordinary module constructions](https://github.com/dzackgarza/sage-extensions/blob/576a2f3fc6f7328c7246135609f0a5ecef02cd1a/tests/categories/test_module_universal_constructions.sage):
the selected free module on Fin(n), abstract linear maps, equalizer and
coequalizer in the fixed module category, their actual legs and factors.
At rank one t denotes the coordinate of the actual chosen one-index
basis; at rank n≥2 an n-tuple denotes its n coordinates at the canonical generators. The coequalizer
of the inclusions is the quotient by the image of their difference,
with its descended sum isomorphism, not a new rank-one module substituted
without comparison. These definitions require the existing selected module
presentations and their actual universal arrows.

## Recovered spike notation and declared interfaces

CyclicModules(R) denotes the full property subcategory of left R-modules
admitting an epi from the regular left module R. The named residue module
ℤ/n in CyclicModules(ℤ) is the actual restriction of scalars of the regular
ℤ/n module along the quotient ℤ→ℤ/n, using its rank-one cover to establish
cyclicity; the full inclusion into Modules(R) preserves the actual scalar
action, annihilator ideal and underlying set. A cyclicity witness is not a
choice of generator unless the actual cover is selected.


The formal owner states the formal inputs of the restored readings in the
[catalogue-decision addendum of FOUNDATIONS.md](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9683-L10042):
selected inclusions for ⊆ and, by its Lemma 12.4, for bare = between two
sets; progressions with one written leading term; a scalar before a set;
S ≤ X in C; polynomial maps of affine space; the cardinal of a
power-series ring. Their formal declarations and the two proof obligations
of its Convention 12.2 belong to
[lean-categories#262](https://github.com/dzackgarza/lean-categories/issues/262).
The [concordance](../research.md#formal-catalogue-decisions-stated-at-the-formal-owner)
gives the place of each.

Use the historical [language requirements](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md#features)
and the independent [recovery source questions](../../../tests/spike/README.md).
(The latter are under tests/spike at the repository root.) The following
forms specify the mathematical reading; they are not names of private
engine methods. Register their actual declarations at lean-categories
before implementing their corresponding leaf ports.

- A declared ranked or encoded set admits indexing at its actual realized positions, the image of the selected encoding in ℕ. For a general Encodable use Mathlib decode₂, not the domain of raw decode: decode is required to undo encode but may return extra values outside its image. The formal owner must correct realizedPositions/nthMap and establish the two inverse equations on the image before exposing general indexing. `EncodedFinite(X,e)` selects the existing Encodable structure from the supplied finite injective graph e:X→ℕ and the inverse of its image factorization; it requires that actual graph and injection evidence. `RealizedPositions(E)` reads obj.enumerated_sets.realized_positions, with its selected subtype inclusion into ℕ. Membership reads the image subobject via that inclusion, and a natural supplied to nth must lift to that actual subtype; neither operation uses a contiguous rank range. The index map still returns a natural, with its unique factor through the image inclusion when that lift is required. No new computational protocol or implicit ranking choice is involved.
  X[k] is application of the selected nth map, not a polynomial constructor
  in that reading. RankedIntegers() and RankedRationals() denote
  EnumeratedSetCat objects with the chosen Mathlib Denumerable.ofNat
  bijections and their inverses. RankedSingleton(S) selects the unique
  ranking by Fin 1 of the extent of an admitted singleton S; its singleton
  evidence must come from the mathematical authority. A computed cardinal
  alone is not that formal evidence. An unranked set has no nth reading.
  The atoms ℤ and ℚ denote the number systems, which carry no selected
  ranking; their ranked objects are RankedIntegers() and RankedRationals().
  The [original source line](https://github.com/dzackgarza/lean-cas-dsl/blob/32e68723b7ee5938624f0108ebd249f279795cb0/tests/test_e2e.py#L542)
  ℤ[3] is therefore rejected at mathematical admission: the numeral 3 is
  no indeterminate, so the line has no polynomial reading either.
  RankedIntegers()[3] is −2.
- A bounded progression {a,b,...,c} in an admitted arithmetic domain uses
  the selected nonzero step b-a and the compatible endpoint; the extent
  consists of the terms up to that endpoint. One leading term selects the
  step 1: {a,...} has the terms a+k for k in ℕ, and {a,...,c} has those
  terms up to the compatible endpoint c. Further leading terms must
  continue the selected progression; {0,2,5,...} is rejected. An unbounded
  progression uses its selected index domain and is lazy. Comprehensions with a guard
  use the actual selected subset and image maps; the comma guard restricts
  the stated binder domain. An image of a constant on a nonempty domain
  is its singleton, not an enumeration of the domain.
- For nonzero integer input, factorization() returns the normalized unit
  and finite multiset of positive prime factors. The unit is an integer
  unit, support() gives its prime support, multiplicity(p) gives the
  count, and product() reconstructs the input. Zero does not admit this
  nonzero domain. On integers is_prime means the prime-element predicate
  (so negative associates are allowed), distinct from Nat.Prime.
  Polynomial factorization uses the existing declared nonzero input,
  polynomial unit and multiset of normalized factors. The returned
  factors_with_multiplicity() retains its multiset and admits size(),
  support() and multiplicity. For a nonzero polynomial p over a selected
  nontrivial commutative ring R, the root relation is p(a)=0 on the actual
  coefficient carrier. The multiplicity at a is the greatest n such that
  (X−a)^n divides p, bounded by deg(p) because the divisor is monic.
  root_multiplicity(a) observes this number, and root_support() denotes the
  subset of R on which it is positive. The formal owner fixes these
  definitions and the monic division comparison independently of any
  engine. A finite multiset of these roots is admitted when the support is
  finite, including the integral-domain case and finite coefficient rings;
  roots() and roots_with_multiplicity() denote that same multiset, with
  Mathlib Polynomial.roots as a checked realization on its actual domain.
  The finite multiset is not a general root-family representation. In
  particular a nonzero polynomial over a ring with zero divisors can
  have more distinct roots than its degree or infinite root support.
  The zero polynomial is not admitted to this bounded multiplicity map.
  Neither a missing enumeration nor the absence of a native routine
  changes the root relation or the pointwise multiplicity. Coefficient
  extension always uses an actual selected ring map and forms the new
  polynomial before asking its root question.
  The formal owner must attach these distinct readings to their actual
  declarations. A finite multiset M of points of X denotes its finite
  indexed family with occurrence set Σ x∈support(M), Fin(count(M,x))
  and label map (x,j)↦x. Its |M| is the cardinal of that occurrence
  set; size() is the corresponding finite natural observation. Finite
  commutative sums and products use all those occurrences. Membership
  and containment in an ambient set mean membership in, or containment
  of, the image of the label map. For equality against a finite subset,
  use the canonical inclusion Finset(X)→Multiset(X) assigning
  multiplicity one to every member. Do not silently apply support to the
  multiset to make the equality true. The fixed simple-root cases keep
  their original truth values, and a double root has total count two,
  distinct-support cardinal one, and is unequal to the simple singleton.
  The distinction is an actual mathematical comparison rather than
  provider-specific overload selection. On finite cardinal
  values, exponentiation is Cardinal.power with its finite result, not
  exponentiation on a syntactic set description.
- The notation sqrt(t) and √t must resolve to an independently fixed
  mathematical reading. In the real square-root reading the radicand
  must be a nonnegative real; the result is the unique nonnegative real
  whose square is t. Negative real inputs are inadmissible, not zero by
  totalization. A known nonnegative real root may subsequently be mapped
  along the actual selected real-to-complex inclusion, as in the original
  positive radical controls. In the complex root-family reading, an
  expected Multiset(ℂ) (the actual finite-multiset object of the formal
  coefficient carrier) requests all roots of X²−t in ℂ with their
  multiplicities; a nonzero t has two simple roots, and zero has the
  single root zero of multiplicity two. In particular sqrt(−3) on this
  reading contains ±i√3 once each, using the selected inclusion of the
  nonnegative real root √3. The unqualified negative radical cannot
  elaborate to a scalar complex root, even if an engine offers a default.
  No admissible unambiguous mathematical reading means rejection before
  provider selection; an admitted complex root-family request without a
  realization is instead a missing computation.
  The explicitly selected principal complex square-root map is separately
  applied as principal_complex_sqrt(t), retaining its branch and its
  defining square and range conditions with the actual selected result.
  Its value on the negative real axis has positive imaginary part. This
  preserves the explicitly selected historical branch without authorizing
  it as the default reading of an unqualified radical. Exact algebraic
  points retain the actual selected inclusion into the real or complex
  field, and a branch choice or embedding is displayed with the dependent
  result it qualifies. The earlier N18 selected-root question is kept
  with the selection explicit; the corrected unqualified radical
  questions and protected negatives in tests/spike/exact-algebraic.cas
  and tests/spike/negative/ are cumulative.
  For approximate(x, ε), admit ε as a positive rational.
  On the real reading the result retains the exact source x,
  rational value q, requested ε and a positive rational error
  bound δ ≤ ε with abs(q−x)<δ. On the complex reading
  (original FR-078), its value is a+ib in ℂ with a,b∈ℚ,
  selected from the actual rational-coordinate approximation
  fibre over (x,ε), with abs((a+ib)−x)<δ. Retain both rational
  coordinates and the original exact complex source. The named
  projections source(), value(), tolerance() and error_bound()
  read the actual fields/value projection in the selected domain.
  The approximation fibre point is not itself a scalar or a proof.
  The historical map x to ℝ/O(ε) notation is an alias for the
  real choice-bearing request, not formation of a quotient ring.
- For a selected commutative R, PrincipalIdeal(R,a) denotes
  Ideal.span {a} as a point of the ideal inclusion category.
  When the selected R is supplied in Rings, use its actual admitted
  commutative refinement; do not infer commutativity from a carrier.
  GeneratedIdeal(R,a) accepts an actual finite family a:S→U(R),
  with a selected finite index object; an ascribed vector in U(R)^n
  is its Fin(n)-indexed form. Return the ideal image of its free-module
  extension. Its actual inclusion into the regular module and
  factorization through the image are available through the declared
  subobject and free-cover interfaces. The notation I.generators()
  selects a finite free cover in the ideal presentation fibre, with
  its actual index object, cover and ideal inclusion; G.values()
  is the composite on the canonical generators, a map from the
  selected index set to U(R). Its generation recovers the actual
  ideal, but need not recover a previously selected family.
  I.cover() is the selected epi q:R^(S)↠I of the image factorization
  of the free-module extension of the original family a, and
  I.inclusion() is the ideal inclusion i:I↪R into the regular module;
  q.domain() is the standard free module R^(S) on the original index S.
  Hence i∘q is that free-module extension and sends the canonical
  generator at s to a(s). I.generators() is a separately selected point
  of the presentation fibre; it may choose another cover and does not
  denote q. For F=R^(Fin n), c=FiniteSupportComparison(F) selects
  Finsupp.linearEquivFunOnFinite R R (Fin n) : F ≅ Vec(R,n);
  presentation, inverse_presentation and target project its two maps
  and its target, and q∘inverse_presentation(c) presents the same cover
  on the coordinate module. The source
  tests/category-versions/ideal-cover-v0.cas checks these maps for the
  family (6,10,14).
  I.generator() on the admitted principal domain selects a point
  of the generator fibre and denotes its value projection in U(R), retaining the actual chosen lift, satisfying
  PrincipalIdeal(R,d)=I. The integer reading uses the nonnegative
  normalization, and the selected field-polynomial reading uses
  monic normalization with the zero case separately admitted.
  gcd(a,b,...) in the integer reading is generator of the ideal
  generated by the actual finite family; all arities (including
  the empty family for the selected zero ideal) use that same
  mathematical operation. An explicit R parameter or selected
  family determines a general ring reading; a general GCD-domain
  divisibility operation uses the meet of associate classes with
  the selected normalization. On ℤ[x] the polynomial gcd uses
  this interpretation, not a presumption that every generated
  ideal is principal; for field polynomials the two agree.
  The irreducibility predicate uses the actual polynomial
  ring, not its coefficient field after an implicit conversion.
  No arbitrary binary morphism admits extra positional arguments.
  Associative/unital folds require the selected coherent structure,
  and unordered finite-family operations also require the declared
  commutativity. A parenthesized tuple used as a single argument is
  a point of its actual product, not an implicit argument splice.
- RestrictedRegularModule(R,S,q) retains the actual scalar map q.
  Its annihilator is an ideal point in the same ideal category;
  its current discrete target compares with the core of that category.
  For a matrix A, A.rank() is the rank of the domain of the image
  mono of its selected linear map. For a module or span W over a field K,
  W.dim() is its vector-space dimension, the rank of that K-module.
  dim is admitted only on a field coefficient source; over another ring
  the invariant is rank(). The ℤ-module ℤ/2 has rank 0 and no dim, while
  ℤ/2⊗𝔽₂ has 𝔽₂-dimension 1. These are cardinal objects.
  A displayed finite numeral on the other side of a rank equality
  denotes its finite cardinal (as for cardinality). The named morphism-family call «mor.modules.matrix_linear_map»(n,R,A) denotes the actual registered matrix-linear-map constructor at the selected commutative coefficient ring R and matrix A. The explicit
  finrank() operation is the natural observation when the cardinal
  is proved finite. For a linear-map or matrix rank, reuse the
  actual image, module rank and finite comparison declarations.
  Do not compare an arbitrary infinite rank to an engine integer
  through a totalized natural projection.
- Modules(R) denotes the fixed-ring family application at the selected R.
  A tuple-pattern lambda into a module is admitted as a module morphism
  only by its actual linearity evidence; support the coordinate-linear
  formulas in the recovered source. A matrix acting on a tuple is a
  single application to that vector. PolynomialDerivativeLinearMap(K)
  for the selected commutative ring K denotes the K-linear polynomial
  derivative on the polynomial module K[x] (the source questions use
  K=ℚ), a K-linear map distinct
  from the universal K-derivation d:P→Ω¹_{P/K}. The universal derivation
  is K-linear with the Leibniz rule and is generally not P-linear; for
  univariate P=K[x], the selected P-linear comparison P≅Ω¹_{P/K},
  a↦a dx, has inverse determined by dx, and the underlying-set coordinate
  and inverse-coordinate observations come from that comparison through
  the declared forgetful functor, not separate native conversion
  primitives. The derivative's kernel is the constants when multiplication
  by every positive integer is injective on K (for example a
  characteristic-zero domain); over F_p it is F_p[x^p].
  ∫ω denotes the whole fibre {h:d h=ω}, an affine coset of the derivative
  kernel when nonempty and empty when ω is not in the image, never one
  arbitrary primitive with an omitted constant; a further normalization
  such as h(0)=0 selects inside that fibre. Preserve the readings d(f),
  (d/dx)(f) and f dx and the universal-differential display with its
  coordinate comparison. ConstantPolynomialSubmodule(K)
  denotes the subobject of that very module given by the constants map,
  not a different set object. Their kernel/equality uses the actual
  subobject interface.
- R[[t]]/(t^n) is the selected quotient by the ideal generated by t^n
  (n a natural number); the corresponding map is the quotient
  homomorphism. R[[t]]/O(t^n) denotes truncation to that precision for
  display, with the actual quotient value, not a new field. Compare
  truncated series in that quotient; [t^k]f for the untruncated f reads
  its actual coefficient map. For the quotient by (t^n), [t^k] reads
  the descended coefficient map only for k<n, since the ideal has
  zero coefficients in those degrees. The coefficientwise map of formal series
  along an admitted ring inclusion retains that map. The Taylor and
  series constructors keep the actual callable coefficient descriptions
  and summability evidence rather than eager finite approximations.
- For objects X and Y of Sets, X ⊆ Y is a proposition with a truth value.
  It is true exactly when the canonical monomorphisms that lean-categories
  selects at the pinned version contain an arrow m: X → Y; X is then the
  subset m(X) of Y. The source questions use the inclusion of a subobject
  in its ambient, the selected number-system inclusions, the maps that these
  induce coefficientwise on polynomial and series objects, and their
  composites. The arrows between two subobjects of one object Z are the
  factorizations over Z, so on 𝒫(Z) the relation is the order of the power
  object. When the family has no arrow X → Y the proposition is false, not
  rejected: ℤ ⊆ ℤ/5 is false, since every map ℤ → ℤ/5 sends two of the
  integers 0,…,5 to one class. The value false is a statement about the
  selected family. A missing leaf implementation or an interrupted
  resolution is reported as such and is not this value. The unique map from
  the empty set gives a true inclusion, displayed with a note that it is
  vacuous. Reject the sentence only when a side has no reading as an object
  of Sets, as for ℝ/O(ε).
- Bare = inserts no functor. Between two objects of one category it has
  three cases. Between two sets X and Y it is the proposition that X ⊆ Y
  and Y ⊆ X hold for the selected inclusions of ⊆ above; two such arrows
  are inverse to each other, and for two subsets of one set the
  proposition is their equality, the registered predicate set_eq
  ([Lemma 12.4](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9970-L9974)
  of the formal owner). Between two subobjects of one object Z of another
  category it is their equality in the subobject order of Z; Z is the
  greatest subobject of Z. For modules this is the equality of two
  submodules
  ([Proposition 1.1](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/FOUNDATIONS.md?plain=1#L9701-L9709)
  of the formal owner): W = phi.ker() compares two submodules of V.
  Between two other objects of one category the value is false. In the
  first two cases the value is true, false, or unknown when the context
  decides neither; for sets and for modules the value false has a point
  of one side that the other side does not contain. ℕ = ℤ is false
  because no arrow ℤ → ℕ is selected, and as for ⊆ this value is a
  statement about the selected family. ℤ/2 = ℤ/4 is false in
  CyclicModules(ℤ): neither side is ascribed as a subobject of a common
  object, and bare = selects no monomorphism. An isomorphism does not
  make the proposition true: ℤ/6 and the product of ℤ/2 and ℤ/3 are isomorphic ℤ-modules, and
  their equality is false. Between objects of different categories the
  proposition is false, not a rejected sentence: for the ℤ-module F on
  ℤ/4, F = {0,1,2,3} is false and F ≠ {0,1,2,3} is true, because a
  four-element set carries the non-isomorphic group structures of ℤ/4
  and (ℤ/2)² and so determines no module. Compare in a common category
  by an explicit operation: for the underlying-set functor U,
  F.set_eq(S) compares U(F) with S, and x ∈ F reads membership in U(F).
- S ≤ X in C, also spelled \leq, ascribes S as a subobject of the object X
  of the category C, and the ambient is checked. The original source line
  let W := span_QQ{u₁, u₂} \leq ℚ³ in Mod(QQ) binds W to the ℚ-submodule of
  ℚ³ generated by u₁ and u₂, with its selected inclusion; span_K{v₁,…,vₙ}
  is span({v₁,…,vₙ}) with the scalar ring K stated, and its generators must
  be points of X. QQ-Mod is an alias of Mod(QQ). Between two points of an
  ordered object ≤ is the order relation; the operands select the reading.
- For a scalar k acting on an admitted arithmetic domain D and a subset S
  of D, the juxtaposition kS denotes the direct image of S under the map
  x ↦ kx of D. Hence 2ℕ = {2n | n ∈ ℕ}, a finite subset scales elementwise,
  and for k ≠ 0 the progression with first term a and step d scales to the
  progression with first term ka and step kd. 2ℝ = ℝ because x ↦ 2x has
  the inverse x ↦ x/2.

The spelling aliases NN, ZZ, QQ, RR, CC and their backslash variants,
->, |->, and the historical relation aliases resolve to the same declared
mathematical notation. Bare assignment is checked binding syntax.
A bare expression displays its result; a bare proposition may display
true, false or unknown without being an assertion. An admitted local
binding can shadow a registered constant: e (Euler's number exp(1) in ℝ),
i (the imaginary unit of ℂ), d and π. The unchanged
[extension questions](../../../tests/acceptance/extensions/rx07-f9-transport.cas)
bind e to a selected ring isomorphism. Parenthesized receivers, explicit
ascriptions and local names use the same typed reader. The generic
contributed syntax extension must preserve the formal selection boundary.

The diagnostics above are inert queries over the committed checked
environment and public registrations. Expose the selected mathematical
route, actual comparisons, declaration anchors and available native
implementation provenance without executing a computation. Render the
mathematical value once, using LaTeX when available and useful plain text
otherwise. A choice or error bound accompanies the result it qualifies.
A real notebook cell may also contain an ordinary Lean command through
the supported Lean client; document-order rerun uses the same live
session. Preserve the full independent display, diagnostic, failure
and extension behavior of the original spike; the archived private
runtime, installers and provider-specific routes are not the architecture.

## Object-directed discovery and selected carrier comparisons

FR-014 and [issue #10](https://github.com/dzackgarza/cas-dsl/issues/10)
recover the object-directed query of the original
[Spec Core workflow](https://github.com/dzackgarza/lattice-research/blob/67c244a011c24c8870a9d84c7f1210add1457e92/category_specs/spec_core/README.md).
The independent [source cases](../../../tests/category-versions/object-discovery.cas)
and [inert inspection control](../../../tests/session/object-discovery-inert.cas)
fix the selected objects, operations, comparisons and continuation questions.

`inspect X` reads the checked occurrence or category expression X. It exposes
its actual category/family parameters, selected structure and declaration
references, and its mathematical constructors and available operations, including
ones available by composition. For each operation it presents the complete domain, codomain,
dependent parameters and hypotheses, what the checked data actually discharge,
what hypotheses still need evidence, the surviving structural routes and their
actual comparison or designation, and the available computational realizations.
It also lists the values already computed and retained for X in the committed
context, each with its result occurrence and the selected realization that
produced it; before such a computation it reports no value. Reading a retained
value reuses the retained typed result and dispatches no computation.
A mathematical operation with no eligible realization remains discoverable.
A construction that needs a missing hypothesis is distinguished from an
available construction with no realization. `#explain_route expression`
uses the same checked reading and route information without running the
expression. Neither query creates a second context, introduces a proof,
constructs a backend value, or launches an engine. A backend self-description
cannot supply the mathematical fields.

For commutative R and n a natural number, `BasedVec(R,n)` selects the actual
object of BasedModule R (Fin n) whose underlying module is the vector module
`Vec(R,n)` and whose augmentation is the standard linear isomorphism
from Fin n →₀ R to Fin n → R. Use the existing
[BasedModule construction](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Modules/TruncatedResolutions.lean),
the actual `Finsupp.linearEquivFunOnFinite R R (Fin n)` (also used by
[the based-lattice construction](https://github.com/dzackgarza/lean-categories/blob/main/LeanCategories/Lattices/Valued/Based.lean)),
and the registered module vector object. For any selected finite based module
B with frame e, `based_carrier(B)` denotes the selected underlying-set
isomorphism from its actual module carrier to the finite Cartesian power of R.
Its forward map is the underlying e⁻¹ followed by the finite-support
comparison, and its inverse is the inverse comparison followed by the
underlying e. `presentation` and `inverse_presentation` are the already
specified selections of those two maps. This is a required generic
mathematical comparison at the formal owner, not an engine name or a
specialized cardinality method. The target is the actual registered set vector
object `Vec(U(R),n)` (the function type Fin n → U(R)), where U(R) is the
selected coefficient carrier. `target(c)` projects the retained target of the
selected comparison, not an independent construction with an equal-looking
carrier. The source of this comparison is the carrier obtained through the
selected BasedModule → Coord → Mod_R → total modules → Sets route.
Both composites are identities by the inverse
laws of e and the finite-support comparison. For a selected permutation σ
of Fin n, `PermutedBasedVec(R,n,σ)` selects the object of BasedModule R (Fin n)
with the same underlying module Vec(R,n) and augmentation the standard one
precomposed with `Finsupp.domLCongr σ`, so its i-th frame vector is e_σ(i).
The source cases use the standard frame, including the empty one, and the
frame of the permutation exchanging 0 and 1 on the same GF(5)³ module;
changing to a different chosen frame changes the actual comparison maps even
if the cardinality is unchanged.

`RankedResidues(p)` selects the usual Fin(p) ranking of the nonzero-modulus
residue set by the canonical representative 0,…,p−1.
`RankedProduct(E,n)` is the chosen ranking of a Cartesian power of the
already ranked carrier of E, with the ordered index Fin(n), using the same
registered set vector construction and actual factor carrier. In the residue
case the factor is the carrier of the selected ZMod(p) ring; in the integer
case it is the selected integer carrier. Transport requires the actual
comparison target to be that carrier, not merely a set of equal size.
For a finite carrier, use the mixed-radix ranking, with the last coordinate
least significant. For a denumerable carrier and positive n, rank tuples of
factor ranks in order of increasing total rank, then lexicographically among
tuples of that total. Each total has finitely many tuples; every tuple occurs
exactly once, and hence this is a bijection with ℕ. For n=0 the carrier is a
singleton regardless of the original factor. These are selected instances
of the actual RankingData and realized-position interface, not a requirement
to enumerate an arbitrary countable type. `RankedTransport(E,c)`, for E a
ranking on the codomain of a selected isomorphism c, transports its ranking
to the domain using rank_E ∘ c.forward and c.inverse ∘ unrank_E.
The inverse equations follow from the two original pairs of inverse equations.
The mathematical owner must expose these existing constructions at their
actual signatures; the provider uses the selected maps, not an unrelated
native iteration order.

**Independent inspection expectations.** For the five checked objects in
object-discovery-inert.cas, run inspection with the normal manifest and with
tests/session/empty-leaves.json. Check the actual typed category, selected
frame, carrier comparison and cardinality applicability in both runs. Check
the same actual declaration and surviving routes in both: the frame and
finite-support comparison lead to the existing set cardinality functor
from Core(Sets) to Cardinals. For the finite and denumerable coefficients
the selected product ranking followed by transport supplies both maps;
for the positive-rank real carrier no ranking into ℕ is possible (projection
onto its first coordinate has the section putting that coordinate in the
first position and zero in the others, so its cardinal is at least that of
ℝ). For the rank-zero real module the empty power is a singleton and its
unique Fin(1) ranking is available without any ranking of ℝ. Countability
or freeness alone does not select a ranking. Under the empty manifest
the valid cardinality and ranking computations have no installed
realization; their mathematical signatures and applicability are unchanged.
No inspection call may invoke the leaf. For B5s, with frame (e₂,e₁,e₃),
inspection reports a selected frame distinct from that of B5 on the same
underlying module, and retains both comparisons. After that inert control,
execute the literal continuations of object-discovery.cas with the normal
manifest. There `inspect B5` before the cardinality computation reports no
retained cardinality; after `let n5 := |B5|` computes 125 through the
ordinary typed path, `inspect B5` reports the retained value 125 with its
result occurrence n5 and the selected realization that produced it. Neither
inspection dispatches a computation or changes the committed context. The
positive finite rank and rank-zero cases must preserve both directions of
the selected comparison and consume its actual maps. In the two frames,
v=d5((1,0,0))=e₁ has e5(v)=(1,0,0) but e5s(v)=(0,1,0); with the mixed-radix
rank 25x+5y+z, EB5.indexOf(v)=25 but EB5s.indexOf(v)=5, and EB5s[25]=e₂, so
e5(EB5s[25])=(0,1,0). The [missing-evidence control](../../../tests/session/object-discovery-missing-evidence.cas)
asks for an inverse at an arbitrary rational point without nonzero
evidence; membership of a in the field ℚ does not supply it. It must report
the unsupplied unit/nonzero hypothesis rather than missing realization, and
must not dispatch an inverse. Before the assumption, `inspect a` reports the
same unsupplied hypothesis of the inverse operation as the route
explanation. After `assume ha : a ≠ 0` on the same occurrence, `inspect a`
reports that hypothesis discharged by ha and the inverse applicable, without
executing the inverse or selecting a realization. Run this control with the
normal manifest and with tests/session/empty-leaves.json: the missing
evidence stays missing under both, and under the empty manifest the
applicable inverse reports no installed realization. All of these
are the recovered post-baseline #10 obligation, not a new prerequisite to
the first ordinary category computation.

## Original spike surface and live-client controls

The 38 behavior families in the [archived spike inventory](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/research/spike-inventory.md#features) remain independent requirements, including these concrete source continuations and observations. Preserve the mathematical/user-facing behavior, not the retired native value tags or kernel implementation.

- **Scope and spelling:** preserve original let ascriptions, function/indeterminate binders, bare assignments, tuple-pattern binders, Mod(QQ) / QQ-Mod, and braced exponents. A local binder must not leak after a comprehension, map or finite sum. Local bindings shadow registered constants, including e and i, notation aliases such as R, and prefix-method names. The original pin(x) substitution and ASCII φq source are recovered in the spike corpus. An independently contributed production such as tripleof x denotes the actual checked multiplication map with scalar three through its declared translator; evaluate it without edits to the core parser or old providers.
- **Exactness and display:** map x to ℝ/O(ε) selects the same rational-approximation fibre as approximate(x,ε), not a quotient ring. Retain the exact source, tolerance, achieved positive bound and rational coordinate data. Bare arithmetic on an approximate-result object and bare numeric equality between approximations do not coerce it into the exact field. Access its selected value projection explicitly; the exact source remains usable. A valid but unrealized tolerance (a provider refusing the requested precision) reports the tolerance and inability, not invalid mathematical input. A real approximation of a nonreal complex point is rejected. See the source cases and the original [exact-value and tolerance tests](https://github.com/dzackgarza/lean-cas-dsl/blob/32e6872/tests/test_e2e.py#L1504-L1668).
- **Mathematical output:** on the live notebook protocol produce one display bundle for each requested result, with plain text and LaTeX where the value has an actual natural mathematical rendering. Keep the existing public mathematical-value MIME type application/vnd.casdsl.value+json for complete represented data (e.g. a multiset, selected progression or approximation); derive its value layout from the public typed interface, not the old private tags. A merely denoted set may have no materialized value payload. Do not compute or enumerate a lazy object to display it. A root or factor census states the selected coefficient ring and actual multiplicities; the degree-deficit non-splitting advisory for a nonzero polynomial is justified on the integral-domain locus, where the sum of root multiplicities equals its degree exactly when it splits into linear factors up to its nonzero leading coefficient. Do not use that criterion on arbitrary rings with zero divisors or on a mere subset or incomplete enumeration of roots. A selected branch or embedding is displayed with the result it qualifies; a rational square root with its unique nonnegative value needs no artificial warning. Display a span by its actual chosen basis and ambient, a vector as a tuple, a series by its rule, and a truncation by its quotient precision. Display the relative universal differential and its coordinate comparison to the one-form dx; the primitive fibre is the affine coset of the derivative kernel, not a selected antiderivative with an arbitrary omitted constant.
- **Diagnostics and failure:** #explain_route, #capabilities, #capability_gaps and #canonical_maps expose the complete actual mathematical route, declaration, selected comparison and eligible computation with native provenance. Missing implementations do not erase mathematically available operations. A defective or ambiguous canonical inclusion is not silently selected. Conjunction identifies the failed conjunct and commits once, while a bare false or unknown proposition can be displayed without asserting it. Report actual domain/type failures, including the recovered nonreal approximation, scalar Krull dimension and mixed-ambient union controls. A valid affine or nonlinear map of Sets is not automatically a module hom; an arrow is not an object of its source category. Never drop a constant or nonlinear term to make a linear map.
- **Independent reply correctness:** on the actual selected factors multiply back with their unit and multiplicities; evaluate returned roots in the selected polynomial and coefficient ring; compare actual characteristic polynomial, determinant and companion-matrix maps with the independent expected relations. These are independent mathematical assertions or admitted formal proof procedures, not a kernel CAS implementation. Malformed number, denominator, graph, shape, reference and result layouts are rejected by the typed contract. Unknown operations cannot gain meaning from a provider advertisement.
- **Document execution:** use the real installed Jupyter protocol and the existing lean-jupyter-kernel integration, with a plain Python control notebook unaffected by the CAS kernel. Ordinary Lean commands in a CAS notebook remain ordinary Lean. Re-execute the original demo in document order through its selected live session, compare stored mathematical outputs to the live outputs, retain timing observations locally, and stop the dependent suffix after an upstream cell failure. An edited cell reruns the visible suffix against its correct prefix, not surviving hidden state; a failed cell publishes neither checked context nor native handles. Retain explicit interpreter selection, missing-engine error and restart of stale kernels. The old installer command and adapter process spelling are historical deployment choices, not another required runtime.

The held affine-space notation AA^n(K) denotes the selected relative spectrum of the polynomial K-algebra on the specified finite variable set. The actual structure map is induced by the coefficient homomorphism; use the existing scheme/algebra interface. A tuple-pattern map AA^n(K) -> AA^m(K) with components f_1,…,f_m in the polynomial K-algebra on its n binders denotes the morphism over Spec K whose K-algebra map sends the j-th coordinate of the target to f_j. Applied to a K-point (a_1,…,a_n) it returns (f_1(a),…,f_m(a)): the original example (x,y,z) ↦ (3x², y³−z², x²+3y²+z²) on AA^3(QQ) sends (1,1,1) to (3,0,5). CC[x_0, x_1] and the original ellipsis spelling select the actual multivariate polynomial ring. dimension() is Krull dimension of an admitted ring, not of its point 3. The original is_prime spelling on a nonzero polynomial in a UFD uses the actual prime-element predicate (equivalent to irreducibility there); no unconditional equivalence of these predicates on arbitrary rings.

## Reading and execution

`let` retains a checked binding and every selected map, parameter, refinement,
choice and actual computational result required by later uses. `assert P`
requires the declared proposition or computed predicate to be true, not a
host-language truthy value. An authorized formal proof can discharge a
proposition without computing a leaf result. `implemented` is an inert query
on the exact selected operation/realization. It does not execute it.

Ambiguous/invalid readings fail at elaboration/admission; lack of a real
implementation does not alter a valid question. Keep actual unknown, failure,
wrong answer and failed assertion distinct. Commit a cell only on success.
See [execution contract](execution.md). The fixed negative controls prescribe
their actual refusal/outcome, rather than false mathematical acceptance or
shortened substitutes.

No parser implementation, engine choice or implementation experiment can
change these questions. T001 fixes this source contract and checks coverage
against every original file; T003 implements the surface reader over the
already working typed runtime and runs those literal inputs.

## Ordinary categorical construction continuations

The additional literal files in tests/category-versions/ exercise the
source-backed native construction families in the category-local
specifications. The names below are requested notation for mathematical
declarations at the formal owner, not asserted existing registry IDs or
private backend operations. Each call keeps its selected objects and maps.
A finite indexed family written {i ↦ x_i} in an argument with an expected
family type supplies every value of its selected finite index object; it is
not an untyped dictionary. All actual family members are checked against
the dependent types. A family indexed by a displayed finite interval of
integers uses that finite interval. For a bounded complex, omitted terms
are the zero object and omitted maps involving them are zero maps.

For the affine fibre controls, PolynomialMap(R,A,{"t" ↦ a}) denotes the actual unital rational algebra map from the selected polynomial parent R sending its named generator to the point a of A (with the fixed rational coefficient map). SpecMap(f) is the contravariant Spec action. CoordinateRing(X) and CoordinateMap(g) are the affine global-sections object/map, with the actual comparison to the selected presentation; on an explicit Spec of R, transport the map through the canonical Γ(Spec R)≅R comparison so that its endpoint is the selected R. For a map z:A→CoordinateRing(X), AffineMap(X,z):X→Spec A is SpecMap(z) composed with the selected affine unit X≅Spec(CoordinateRing(X)); it does not identify equal printed affine presentations. Use SliceObject(Spec R,SpecMap(f)) for the relative affine object; a supplied SliceMap must commute over the selected base. Pullback(f,g) at Schemes uses obj(), leg(0), leg(2) and factor(u,v) from the generic diagram interface (the common-base component is fixed by either composite). No extra fibre-product evaluator or coordinate-ring inference from labels is licensed. The coordinate map of the projection to Spec A carries the actual generator x into the pushout. The source affine-fibre-maps-v1.cas exercises the same algebra pushout, selected scheme arrows and two distinct mediators, including a nonzero nilpotent. Use the native presentation comparison when identifying the coordinate ring, not printed equations or raw host equality.

- In finite-endofunctors-v0.cas, `«fun.sets.power_set»()` denotes the
  registered covariant power functor P. `SingletonTransformation()` reads
  the actual natural transformation Id⇒P to be registered from the
  existing singleton components. `view X along F` and `map f along F`
  use the selected object and morphism actions (without implicit structural receiver lookup).
  Fun(Sets,Sets) selects the actual functor category. Product and Coproduct
  on its objects select the pointwise cones/cocones; their leg and factor
  maps are natural transformations, and component applies them at the
  supplied X. Composition of functors and vertical composition of cells
  use the corresponding typed reading of ∘. HorizontalCompose(β,α)
  selects horizontal composition for α:F⇒G and β:H⇒K, with component
  β_G(X) ∘ H(α_X) = K(α_X) ∘ β_F(X). These are generic categorical
  readings, not extra leaf operations. In list-functor-actions-v1.cas
  the quoted registered `fun.sets.list`, `cell.sets.list.unit`,
  `cell.sets.list.join` and `cell.sets.list.reverse` names select their existing typed declarations. A bracket list with
  expected List(X) type is the ordered finite sequence of the supplied
  points (possibly empty or nested), not a set or a matrix. List(X) here
  denotes the value of the registered List functor at X, and the selected
  component maps act on supplied lists without enumerating their parent.
- For u:X′→X and v:Y→Y′, ExponentialAction(u,v) is the map
  Y^X→Y′^X′ taking f to v∘f∘u. DirectImage(f) and InverseImage(f) are
  the actual direct/preimage maps on power objects; on selected affine maps ℤ→ℤ they act on exact integer cosets, singletons and empty extents without enumeration. A comprehension of the image retains its source map and inclusion; comparing its extent does not compare the source map. SingletonMap(X) sends
  x to {x}. FixedSubsets(X,n) is the subset of 𝒫(X) of cardinal n.
  FixedSubsetsMap(n,f) is the direct-image action on that family in the
  wide subcategory of injective maps; it requires f to be admitted as
  a mono on its whole selected source, even when n=0 or the source
  subset family is empty. The parameter n is a nonnegative finite arity
  literal, not a demand for the named infinite natural carrier. The
  induced map is itself a mono: equality of direct images under an
  injection implies equality of the source subsets. FixedSubsetsInclusion(X,n)
  denotes the actual inclusion into the selected power object 𝒫(X);
  its naturality compares FixedSubsetsMap with DirectImage on the same
  supplied injection. Both preserve identity and composition. The existing
  core TwoSubsets action is the restriction of this n=2 construction to
  bijections, with its actual inclusion/comparison, not a second computation.
  Register the natural isomorphism `cmp.mono_sets.two_subsets_core` at the
  formal owner, from the registered core TwoSubsets functor to the
  underlying Sets-valued restriction of FixedSubsets(−,2) to Core(Sets).
  Its component and inverse_component are identity on subset extents.
  An empty graph with expected function type is the unique map from an
  empty source; it is not admitted for a nonempty source.
- LinearOrder(X,R) returns the selected object of LinearOrders on the finite extent X with weak relation exactly R, using the same exact partial-order table admission and additionally requiring totality on every pair, including the empty extent. It does not select a linear extension. MonotoneMap on two selected linear orders admits exactly the same functions as between their underlying partial orders, including noninjective functions; strict order need not be preserved. OppositeOrder and OppositeOrderMap on linear orders use the actual linear-order dual functor, retain its selected objects and underlying maps, and do not reverse the direction of a morphism. Register the unit of the actual Mathlib LinOrd.dualEquiv as `cmp.linear_orders.double_dual`, an invertible natural transformation Id→dual∘dual; its components and inverse components are the selected monotone identity-on-label maps, not identifications of arbitrary equal-looking carriers. The existing carrier comparison `cmp.linear_orders.carrier` compares the composite forgetful route via PartialOrders to the direct route, with actual inverse components and naturality. A PartialOrders product is not automatically a LinearOrders product.
- PartialOrder(X,R) selects the exact reflexive partial-order relation R on X, given here as the full subset of X×X of ordered pairs, including the diagonal. It requires the three partial-order laws; generating relations are a different construction. MonotoneMap(P,Q,f) selects the actual map in the full category of partial orders with monotone maps, retaining its underlying f. It does not require injectivity or reflection of order. OppositeOrder(P) reverses the relation and OppositeOrderMap(f) applies this functor on maps, preserving the underlying function. UpperBounds(P,S) and LowerBounds(P,S) give the subobjects of the carrier satisfying the indicated bound predicates for every member of S; LeastUpperBoundExists and GreatestLowerBoundExists are the corresponding existence predicates, and LeastUpperBound and GreatestLowerBound select the unique extremal point when admitted. InducedSubposet(P,j) for an admitted injection j:S→U(P) returns the selected order on S with s≤t iff j(s)≤j(t), its actual monotone inclusion and factor(h) for every monotone h into P whose underlying image lies in j(S). The factor has codomain the selected order on S; it is not a new arbitrary ordering of the image. An injective monotone map need not reflect order: IsOrderEmbedding(P,Q,f) tests that the underlying function f is injective and preserves and reflects the selected orders; IsOrderIsomorphism(P,Q,f) additionally requires surjectivity (with the actual inverse when admitted as an isomorphism). Product(P,Q) uses the componentwise order and actual monotone legs and pairing. Finite limits in PartialOrders use the selected set cone with coordinatewise order (equalizers and pullbacks restrict that order; the empty product is the singleton order). Finite colimits use the selected set cocone followed by the posetal reflection of the preorder generated by the image relations: identify mutually reachable points and order the classes by reachability. Coproducts are disjoint orders, including the empty order. Equalizer and Coequalizer retain the actual monotone cone/cocone, use the ordinary factor notation and require the same diagram equations; the colimit projection is the composite through the set quotient and the mutual-reachability quotient. The checked formal restriction of the linear weak relation to the partial-order interface is a whole-family equality; do not replace it with observed agreement at selected points.
- OrderArrow(a,b) is the unique arrow in the selected thin category
  when a≤b has been established. CardinalSumMap, CardinalProductMap
  and CardinalPowerMap take two actual such arrows and apply the
  corresponding monotone operations; exponentiation here requires a
  positive source base. Hom(A,B) is the actual mapping object in the
  selected common category, including the empty hom. Ordinal(n) is the
  finite ordinal; FirstInfiniteOrdinal() is ω. OrdinalProduct,
  NaturalOrdinalProduct and OrdinalPower are the ordinary product,
  Hessenberg product and ordinary exponentiation, not cardinal operations.
  OrdinalSum and NaturalOrdinalSum are the ordinary and Hessenberg sums.
  NaturalOrdinalSumMap and NaturalOrdinalProductMap apply the actual
  registered natural sum/product maps on two ordinal inequality arrows; other finite arities use the
  registered list maps with the same ordered family of arrows (in
  particular the empty list gives identity at 0 and 1).
  OrdinalsCard() names fun.ordinals.card; OrdinalCardinal uses its object
  action, while map along OrdinalsCard() uses its actual arrow action.
  It can identify distinct ordinal endpoints without identifying the
  original ordinal arrows. CardinalPowerMap rejects the zero-source-base
  control before dispatch (0^0=1>0^1=0).
  OrderType and OrderComparison on an admitted finite well-order retain
  its ordinal and its order isomorphism to the increasing Fin(n);
  RankedFin(n) selects that increasing ranking and inverse.
  RankedFinite(X,r) is the existing ranked_fin construction with a selected
  set core arrow r:X≅Fin(n), not a new ranking algorithm or the later
  RankedTransport operation. EnumeratedMap(E,F,f) is the all-function
  arrow with underlying f, available through underlying();
  EnumeratedMonotoneMap(E,F,f) admits that same
  arrow in the wide subcategory exactly when it is monotone for the
  two selected encodings. EnumeratedMonotoneInclusion() and
  EnumeratedMonotoneToWellOrdered() name the registered inclusion and
  induced-order functors; FiniteToCountable() and EnumeratedToCountable() name the existing registered source-owned lifts; CountableToSets() names the classifier forget[clf.sets.countable]. In countable-actions-v0.cas their object action retains the actual underlying carrier and their arrow action retains the supplied function, including noninjective arrows. These are registered readings, not native computations or selections of a ranking. The refinement X in CountableSets requires Countable X of that actual carrier; at the admitted real-carrier frontier uncountable-refinement.cas is invalid by the uncountability of ℝ, not a failed provider lookup. For countable endpoints Product selects the lift of the actual set product, with actual countability evidence and projections/mediator; its forgetful comparison uses the retained set product. EnumeratedToSets() and WellOrderedToSets() name
  the existing classifier projection `forget[clf.sets.enumerated]` and
  registered `fun.well_ordered_sets.sets`, respectively. `view E along EnumeratedMonotoneToWellOrdered()`
  uses E admitted in EnumeratedMonotoneSets (the same objects as
  EnumeratedSets). The two composite routes to
  Sets agree by the formal natural isomorphism, not by an engine-specific
  sort order. MonotoneMap at selected well-orders uses their full monotone
  Hom, including constant maps. OrderTypeFunctor() names the core functor;
  its map on a selected order isomorphism is the unique arrow between
  equal ordinal types. The named `ℕ in WellOrderedSets` selects the
  actual usual natural-number order (order type ω), not a provider
  enumeration. OrderComparison(W) retains the actual order
  isomorphism and inverse; presentation and inverse_presentation denote
  its two arrows. No order-type action on arbitrary monotone arrows is
  admitted.
- RegularAction(G) and TrivialAction(G,X) are the left regular action
  and constant action, as actual functors BG→Sets. act(X,a,x) uses
  the action of X at a, then evaluates it at x. Torsors(G) is the
  nonempty free transitive property subcategory; transporter(x,y)
  returns the unique element taking x to y. TorsorComparison(T,x)
  is the equivariant isomorphism from the regular action to T
  selected by x, with its actual inverse. OrbitObject and FixedObject
  retain the colimit quotient and limit inclusion of the action.
  FreeActionAdjunction(G), CofreeActionAdjunction(G),
  OrbitTrivialAdjunction(G) and TrivialFixedAdjunction(G) select respectively
  F⊣U, U⊣C, O⊣Triv and Triv⊣Fix using the generic adjunction interface above.
  For the selected left action, F(S)=G×S with g·(h,s)=(gh,s), C(S)=Map(U(G),S)
  with (g·φ)(h)=φ(hg). Their map actions are id_G×k and φ↦k∘φ.
  The free unit sends s to (e,s), its counit sends (g,x) to gx;
  the cofree unit sends x to (h↦hx), its counit evaluates at e.
  Thus a free extension sends (g,s) to g·k(s), and a cofree transpose sends
  x to (h↦k(hx)). The orbit unit is the orbit projection read as an equivariant
  map to the trivial action; the fixed counit is the fixed inclusion read from
  the trivial action. Their other components identify the orbits and fixed
  points of a trivial action with the original set, using actual maps.
  U and Triv act on maps by the selected underlying arrow; in this ordinary
  realization U(Triv(S)) is the selected set S, with the native carrier
  comparison retained if its representation differs. O and Fix act by
  descent and restriction respectively. Neither F nor C requires a selected
  public enumeration of G: an internal finite coordinate layout for the
  existing product/mapping-object implementation is compared with U(G)
  by both maps and does not refine G to an enumerated object. Do not infer an action object from its
  underlying set or construct a new adjunction evaluator. Retain the selected
  values of all functor applications in the component and transpose equations.
  The S₃ control in group-actions-v0.cas distinguishes ab from ba through
  the cofree evaluation at the unit and checks actual free/cofree arrow
  actions; the same finite test exercises orbit and fixed induced maps.
  ActionRestriction(q) is
  the actual precomposition functor along q:H→G on BG→Sets; it retains q,
  the chosen action, carrier and underlying arrow on both restricted endpoints.
  EquivariantMap(A,B,f) admits f only when f(gx)=g f(x) for every g,x;
  its underlying() returns that selected set map. ActionAt(A,x):U(G)→U(A)
  sends g to gx, using the selected action. Stabilizer(A,x) selects the
  subgroup with inclusion into G. TransporterFibre(A,x,y) is the selected
  finite set pullback of ActionAt(A,x) and y:Fin(1)→U(A), with its actual
  legs and factor; it may be empty. The legs use the ordinary finite
  diagram convention; UnderlyingSet acts on the actual group or action
  object and its morphisms. The regular action uses the selected group's
  underlying carrier. Product, Coproduct, Equalizer, Pullback, Coequalizer and Pushout on actions of the same selected G lift the corresponding selected finite set diagram: its actual legs are equivariant and its compatible factors are the actual underlying set factors. On products act componentwise; on colimits act on the representative before projection. Restriction preserves the construction with comparison and inverse induced by the actual legs. In a coequalizer use the relation generated by the two equivariant maps, not the orbit relation of G. The explicit category expression Fun(B(G),Sets) selects the functor category from the delooping of the selected group G (not a registry string); the empty coproduct and empty product in this category are the empty and singleton trivial actions. These constructions use existing declared operations,
  not a separate evaluator. The restricted regular C₂ action along C₄→C₂
  has a two-element stabilizer; reject its torsor refinement and reject
  the empty action even though the empty action comparison is invertible.
- FreeModule(R,I) is the free left module on I with its canonical
  generators. RegularModule(R) is R with its multiplication action.
  LinearMapByGenerator(M,N,x,y) uses the selected cyclic presentation
  of M: the map q_x:R→M, r↦r·x, must be surjective, and
  ker(q_x)⊆ker(q_y) for q_y:R→N, r↦r·y. It returns the unique
  linear map f with f∘q_x=q_y. A cyclicity property alone does not
  establish that the supplied x generates. For named integer residue
  modules these admissions are required at Modules@0: x mod n generates
  iff gcd(x,n)=1 (including the zero module n=1); the relation is nℤ,
  so n·y=0. Transport the selected generator through the actual quotient
  and its map; neither a different generator nor an unchecked carrier
  function is a valid replacement. The tuple and single-variable lambda forms
  with expected Hom(M,N) are actual linear maps admitted by their
  checked linearity, using the selected coordinates.
- FittingIdeal(M,i) takes the admitted finitely presented module M and a nonnegative integer index i, not a presentation; its value is the ideal of (n−i)-minors of any finite presentation R^m→R^n→M→0, independent of the presentation. This is the unit ideal for n−i≤0 and the zero ideal for positive n−i exceeding either m or n. The mathematical convention Fitt₋₁(M)=0 is used in the rank-locus formula, not as a negative index admitted by FittingIdeal. ExtendIdeal(q,I) denotes the ideal image of S⊗_R I→S along the selected commutative ring map q:R→S, retaining the inclusion into S; this is not in general an injective tensor of the original inclusion. PrimePoint(R,I) selects the point of Spec R determined by the admitted prime ideal I. FibreDimension(M,p) is the finite natural dimension of the actual residue fibre. IsLocallyFreeAt(M,p) decides whether the actual localization is free, not whether the fibre has a basis. For a natural dimension d, FibreDimensionStratum(M,d) is the locally closed subobject V(Fitt_{d−1}(M))∩D(Fitt_d(M)) of the selected spectrum. Local freeness of rank d at p instead requires Fitt_d(M)_p=R_p and Fitt_{d−1}(M)_p=0. LocalFreenessLocus(M) is the subobject defined by the latter predicate for some d; reuse the existing subobject constructor. LocalFreeTrivialization(M,p) selects the actual isomorphism from a finite free module over the selected local ring to the localized module, with its inverse; it is admitted only on the locally free locus. These readings use the declared presentation, scalar-change, ideal and local module interfaces, not a kernel implementation of minors or prime predicates.
- For a module M admitted as finitely generated over a PID R, InvariantFactorDecomposition(M) selects the formal owner's intrinsic decomposition c:M≅R^r⊕⊕_{i=1}^k R/(d_i); it takes the module, not a presentation. c.free_rank() is r, and c.invariant_factors() is the Fin(k)-indexed family of the nonzero proper ideals (d_1)⊇…⊇(d_k) under the selected normalization; a displayed tuple of two or more ideals denotes its Fin(k)-indexed form. In a comparison with this family, a finite indexed-family literal {0 ↦ I} denotes exactly the family on Fin(1) with sole value I, not a partial specification of a larger family. Equality of these invariant families means equality of their lengths and of the ideal at each common index, not an equality of arbitrary dependent function types. target(c) is the direct-sum object determined by these invariants, and presentation(c) and inverse_presentation(c) are the selected isomorphism and its inverse. Decompositions with equal invariants have the same target, so inverse_presentation(c′)∘presentation(c) is the selected isomorphism M≅M′; equality of the invariants alone is not that map. For a selected linear map d:ℤ^m→ℤ^n between finite free modules, SmithForm(d) is a separate construction on that presentation: target_change(), source_change() and diagonal() select invertible P on ℤ^n, invertible Q on ℤ^m and the diagonal map D with P∘d∘Q=D, whose nonnegative diagonal entries each divide the next; P⁻¹ and Q⁻¹ denote the retained inverses. If s is the number of nonzero diagonal entries, the intrinsic free rank of coker(d) is n−s (including unused target coordinates of a rectangular matrix). The intrinsic invariant-factor ideals are exactly the ideals generated by the nonzero nonunit diagonal entries in divisibility order: a unit contributes a zero quotient summand, not an invariant factor, and zero entries contribute free summands. This is the reading of the fixed [A08/A09 mathematical obligations](https://github.com/dzackgarza/lean-categories/blob/a0b01d9fb2048cd8141ecf1c71cf192fc234a26a/specs/010-public-api-functorial-transport/api-obligations.md#030-core-modules-r-a09), not a second operation or required native representation. Since Q is surjective, P maps im(d) onto im(D), so P descends to an isomorphism coker(d)→coker(D) whose inverse descends from P⁻¹; on the Coequalizer presentations these are the factors of the composites with P and P⁻¹. The source tests/category-versions/invariant-factors-v1.cas checks both constructions on ℤ/4⊕ℤ/6⊕ℤ and the unit/zero boundary diag(1,6,0), with rank one and sole ideal (6).
- Extend(q,M)=S⊗_R M and Restrict(q,N) along q:R→S are the selected
  extension and restriction functors, ExtendMap and RestrictMap their
  map actions. ExtensionUnit and ExtensionCounit are the adjunction
  components (m↦1⊗m and s⊗n↦sn). Coextend(q,M)=Hom_R(S,M)
  with left S-action (s·h)(t)=h(ts) is the right adjoint to restriction.
  CoextendMap(q,f) is the covariant postcomposition action h↦f∘h on
  the actual Hom module (not the tensor action); CoextensionCounit evaluates
  at 1, and CoextensionTranspose sends
  h:Restrict(q,N)→M to n↦(t↦h(tn)). Both adjunctions preserve the
  selected comparison maps. For g:M→Restrict(q,N), the extension
  transpose is ExtensionCounit(q,N) ∘ ExtendMap(q,g), and its inverse
  on k:Extend(q,M)→N is RestrictMap(q,k) ∘ ExtensionUnit(q,M).
  The coextension inverse transpose is CoextensionCounit(q,M) ∘
  RestrictMap(q,k). The coextension unit is the forward transpose of
  the identity of Restrict(q,N). These are the generic adjunction
  constructions, not extra native ports. The component and map actions
  in each equation use the one adjunction selected by q and its object
  actions on the given occurrences. The scalar-change fixtures use these
  same selected actions throughout; they do not request fresh presentations.
  Where independent constructions give distinct selected
  occurrences, use their admitted comparison maps to type the equation,
  never identify occurrences by equal expressions, ranks or endpoints.
  The displayed tensor in the extension unit is read in the restriction
  of the selected extension, using
  its underlying comparison; PureTensor(E,s,m) uses E's actual
  pure-tensor map, not a new tensor object.
- InternalHom(M,N) selects the R-module of R-linear maps for the
  admitted commutative coefficient ring, with its actual evaluation
  and comparison between points and arrows. A supplied linear arrow
  f:M→N may be read as a point of that selected internal Hom; evaluating
  such a point uses the comparison, not an untyped function. For
  u:M′→M and v:N→N′, InternalHomMap(H,K,u,v) maps the selected
  H=Hom_R(M,N) to K=Hom_R(M′,N′) by φ↦v∘φ∘u; endpoints must agree
  through admitted comparisons. The ordinary algebraic dual is
  InternalHom(M,RegularModule(R)); its map action is the special case
  v=id(R), and DoubleDualMap(M,D,DD) reads the canonical M→DD for the selected
  D=Hom_R(M,R), DD=Hom_R(D,R), sending m to evaluation at m.
  Neither an algebraic dual nor a double-dual arrow supplies a rigid
  coevaluation or inverse without the required finite projective structure.
  These are readings of the declared internal Hom and its actual functor
  and evaluation, not extra native algorithms.
- TensorPower, SymmetricPower, ExteriorPower and DividedPower
  return the degree-d modules of the indicated constructions, with
  their defining maps. For a selected SymmetricAlgebra(M), AlgebraGeneratorUnit(A)
  is the linear generator map M→U(A), not the coefficient unit R→A.
  UnderlyingModule acts on the selected R-algebra and its arrows.
  For a presented generating module, SymmetricModuleCover(A) reads its
  selected free cover q:F→M and SymmetricCoverProjection(A) reads the
  selected Sym(F)→A; the latter is the induced algebra map of q.
  Their sources and targets retain their actual occurrences. These are
  projections of the retained construction, not new computations.
  SymmetricAlgebraMap(A,B,f) reads the unique commutative algebra extension
  of AlgebraGeneratorUnit(B) ∘ f, for the selected generating modules of A and B.
  SymmetricPowerMap(S,T,f,d) is the induced map between the selected
  degree-d pieces, with the actual degree inclusions and comparisons.
  DegreeInclusion(A,d) and DegreeProjection(A,d) read the actual
  inclusion and projection of that degree piece in the underlying module
  (using its admitted comparison with an independently selected power).
  Their source/target supply the selected degree module; on degree one
  the projection composed with the generator unit is an isomorphism.
  SymmetricAlgebraTranspose(A,B,h) is the same free commutative-algebra
  adjunction extension of an admitted linear h:M→U(B); reject h if the
  source relations do not vanish. These are the existing free/graded
  functor actions, not additional computation engines or independent
  definitions of the symmetric power. DividedPowerElement(M,d,x) is the
  degree-d universal homogeneous polynomial-law point γ_d(x) in the
  selected DividedPower(M,d), not a linear map M→Γ^d(M).
  DividedPowerMap(f,d) acts on actual selected degree modules of the
  endpoints of f, carrying γ_d(x) to γ_d(f(x)); when compared to
  independently selected degree modules use the declared comparisons.
  DividedPowerProduct(M,i,a,j,b) reads the actual homogeneous
  multiplication Γ^i(M)⊗Γ^j(M)→Γ^{i+j}(M) on the supplied points.
  These are readings of the declared divided-power structure, not
  independent ports per cyclic order. On the cyclic integral domain,
  retain its divided relation quotient: the free-domain invariant
  inclusion is not an isomorphism there. A supplied linear map taking
  an order-two generator to an order-four divided-square point is invalid. TensorPermutation acts on the factors
  by the supplied permutation; Polarization and DividedInvariantInclusion
  are the specified canonical maps between tensors and divided
  powers on the finite free domain. The integral scalar action
  on endomorphisms is the actual additive Hom-module action.
- MonoidAlgebraAdjunction(R) selects the monoid-algebra/group-like
  adjunction at R. MonoidAlgebra(R,M) and GroupLike(B) read its left
  and right object actions, respectively; the latter retains its actual
  multiplicative submonoid inclusion. MonoidMap(M,N,h) admits a supplied
  carrier map by the unit and product equations. MonoidBasis(A,m) is
  the monoid-algebra basis inclusion (not a unit-group inclusion).
  CoefficientInclusion(A) is the actual algebra unit as a ring map.
  TensorMap(T,U,f,g) reads the ordinary module tensor functor's action
  on the selected tensor constructions, using the declared forgetful
  linear actions of algebra maps when necessary.
  IsGroupLike(B,b) tests both coalgebra equations on the selected element.
  Use the generic adjunction notation above: for J=MonoidAlgebraAdjunction(R),
  J.left()(f) is the actual linear extension, J.right()(g) the actual
  restriction, J.unit(M) the basis map into group-likes, and J.counit(B)
  the linear extension of their inclusion. Both transposes use these
  same selected components and endpoint comparisons. On a noninjective
  f, linear extension adds coefficients with the same target basis label.
  Augmentation and Comultiplication also apply to monoid algebras;
  Antipode requires the selected Hopf structure. The monoid algebra
  of a non-group monoid need not admit that refinement.
- GroupAlgebra(R,G) retains the basis indexed by G. GroupBasis
  is the inclusion of a group element as its basis unit; GroupAlgebraMap
  is linear extension of the supplied group morphism. Augmentation,
  Comultiplication and Antipode are the maps sending [g] to 1,
  [g]⊗[g] and [g⁻¹], respectively. target(delta) retains the actual
  tensor codomain. TensorAlgebra and ExteriorAlgebra retain their
  generator maps; AlgebraGenerator(A,j) is the image of the chosen
  free generator j. HomogeneousComponent(A,z,d) is the actual
  degree-d projection followed by its inclusion into A.
- GradedModule(R,I,P) uses the selected discrete degree index I (with its
  additive monoid structure for convolution) and module
  family P (zero pieces outside a displayed finite support).
  GradedUnderlying(A) is the selected direct sum; DegreeInclusion(A,d)
  and DegreeProjection(A,d) are its actual inclusion and projection.
  GradedMap(A,B,f) is the lift of the supplied linear arrow on those
  direct sums if each degree is preserved. DegreeMap(g,d) evaluates
  the actual component of a graded arrow. GradedTensor(P,Q) uses the
  selected degree-index addition and module tensor convolution, retaining
  its underlying tensor's comparison, pure tensor map, and degree maps.
  For parity, select the additive group of ZMod(2); its discrete index
  has addition modulo two, not integer addition.
- FilteredModule(M,F) retains the specified increasing family of
  submodules and inclusions (zero below the displayed finite
  filtration, the last selected term above it (M for an exhaustive
  flag), and the preceding term at omitted internal degrees). FiltrationTerm(F,d) returns the
  selected submodule arrow. FilteredMap(F,G,f) admits the actual
  underlying module map only if it factors on every selected term.
  AssociatedGraded(F) retains the family of actual successive quotient
  constructions. AssociatedGradedPiece(F,d) returns F_d/F_(d−1)
  and its actual projection. For A=AssociatedGraded(F),
  AssociatedGradedPiece(A,d) projects that selected quotient construction.
  AssociatedGradedMap(f,A,B) acts on the selected graded constructions
  A,B of the endpoints of f. DegreeMap(g,d) returns its actual
  component, uniquely characterized by q'_d f_d = g_d q_d.
  WholeSubmodule(M) uses the identity inclusion.
  FilteredTensor(F,G) retains the tensor of the selected underlying
  modules and its pure tensor map. Its term in degree k is the sum of
  the images of the maps F_i⊗G_j→M⊗N for i+j≤k, not a direct sum
  of tensor products of submodules. For finite flags use their finitely
  many jump degrees. FilteredUnderlying(U) reads the retained ambient;
  FiltrationTerm(U,k) is the actual inclusion of that image sum.
  FilteredTensorMap(U,V,f,g) restricts the actual underlying tensor map
  to these terms. For P=GradedTensor(AssociatedGraded(F),AssociatedGraded(G))
  and A=AssociatedGraded(U), FilteredTensorComparison(P,A) is the
  canonical graded arrow P→A, induced in degree i+j by the term
  inclusion followed by the successive quotient projection. On classes
  it sends [x]⊗[y] to [x⊗y], using the selected restrictions and quotient
  maps. Require the actual endpoint constructions and naturality with
  respect to filtered tensor maps. It is surjective in each degree on
  the admitted finite flags; it need not be injective over ℤ. Only an
  admitted isomorphism supplies its inverse (e.g. selected split flags with complementary summands in the ambient modules).
  PureTensor(U,x,y) uses the retained underlying tensor map, not a
  separately computed graded tensor.
- SignedTensor(A,B) retains the selected parity-graded algebra tensor,
  with product (a⊗b)(a′⊗b′)=(−1)^(|b|·|a′|)(aa′⊗bb′) on homogeneous
  terms, where |−| is the selected parity in ℤ/2. An I-graded input
  needs its selected monoid homomorphism I→ℤ/2 for parity coarsening;
  an arbitrary degree label supplies no sign. Exterior generators
  have odd parity and exterior degree reduces modulo two.
  PureTensor uses the named construction's selected bilinear map.
  SuperSymmetry(U,W), for the selected tensors U of A,B and W of B,A,
  is the actual even arrow U→W sending a⊗b to (−1)^(|a|·|b|) b⊗a,
  extended linearly across the actual parity summands. The same
  symmetry applies to selected parity-graded module tensors.
  ExteriorAlgebraMap(A,B,f) is the actual exterior extension of the
  supplied underlying linear map on the generator modules of the
  selected A,B. SignedTensorMap(U,V,f,g) is the tensor action of
  supplied even factor maps on the selected source and target tensors;
  it sends a⊗b to f(a)⊗g(b). A parity-changing underlying map does
  not admit an even lift. The signs are taken in the selected scalar
  ring, including characteristic two; the exterior square-zero
  relation is independent of the sign rule. Neither a native unsigned
  tensor fallback nor equality of dimensions supplies these maps.
- CochainComplex(R,C,d) retains the bounded finite indexed presentation
  and cohomological differentials d:C^n→C^(n+1), admitted by d∘d=0.
  This is distinct from a homological chain differential d_n:C_n→C_{n−1};
  a change of convention is the explicit reindexing C^n=C_{−n} with its
  functor/comparison, not a silent sign or degree change. This bounded
  presentation does not assert that every complex or resolution is bounded.
  Omitted terms are zero
  objects; omitted differential or cochain-map components are typed zero
  maps at the selected endpoints. Cohomology(C,n) is the actual quotient of the degree-n cycles by boundaries,
  retaining both subobject data and its projection. Cycle(C,n,x)
  admits x into the selected kernel. classOfCycle applies the
  selected quotient map to that cycle, not to a guessed representative.
  CochainMap(C,D,f) retains the given degreewise linear maps, admitting
  every square d_Dⁿ fⁿ=fⁿ⁺¹ d_Cⁿ on the selected terms. CohomologyMap(f,H,K)
  applies the actual cohomology action using the selected degree-n
  constructions H of C and K of D. Its defining equation is
  H(f)([z])=[fⁿ(z)], using the actual cycle maps and quotient projections.
  CochainHomotopy(f,g,h) admits the supplied degree-minus-one components
  satisfying f−g=d_D h+h d_C; it is not a declaration that equal homology
  implies homotopy. ExtendComplex(q,C) is degreewise application of the
  selected scalar extension, not extension of the homology of C. ExtendComplexMap(q,f,E,F) applies the same
  functor to the components of f using its selected extended source E
  and target F, retaining their actual term and differential data.
  ComplexTerm(C,n) and ComplexDifferential(C,n) return the actual retained
  degree-n term and differential. DegreeMap applies to the actual
  underlying graded map of a cochain arrow.
  MappingCone(f) selects the ordinary cochain model of the cofiber of
  the selected arrow f:C→D. Its obj() has term D^n ⊕ C^(n+1) and
  differential (y,x) ↦ (d_D y + f^(n+1)x, −d_C x). Its inclusion()
  is the cochain map D→obj(), and projection() is the cochain map
  obj()→shiftedSource(), the selected C[1] with differential −d_C.
  sourceInclusion(n) is the degreewise inclusion of C^(n+1), not a
  cochain map; retain it with the other biproduct maps. These are
  accessors to the same selected construction and its generic maps,
  not independent native computation ports. The cone triangle is in
  the homotopy category; passage to the derived category is a separate
  comparison. Acyclicity does not in general supply a contraction.
  FreeResolution(M,P,a) denotes an augmented complex P of free modules
  with a cochain augmentation a to the selected target complex supported
  at M in degree zero whose induced cohomology maps are isomorphisms in
  every degree (equivalently the selected quasi-isomorphism). Boundedness,
  termwise finite generation/freeness, projectivity and finite projective
  dimension are extra restrictions or independent classifiers, not the
  definition of every free resolution. This literal form may represent a
  chosen bounded finite-free model when that model is the admitted one;
  obj() and augmentation() retain P, a, its actual differentials, syzygies
  and comparison maps. A requested finite range of Tor or Ext selects an
  adequate model with enough terms and its comparison, without asserting a
  globally bounded resolution. For R=k[ε]/(ε²) and k=R/(ε), the infinite
  free resolution with every differential multiplication by ε is exact in
  positive degrees since ker(ε·)=im(ε·)=(ε), and after tensoring with k
  every differential vanishes, so Tor_n^R(k,k)≅k for every n≥0; no bounded
  projective resolution exists. Tensor/Hom derived readings require the
  selected model's adequate flatness/projectivity and comparison
  hypotheses. Neither exactness alone nor a free term list supplies this
  selected resolution. Any derived reading additionally requires the
  chosen adequate model and its comparison: extend the retained free
  model, not its augmentation target or its cohomology. Ordinary extension
  of a quasi-isomorphism of arbitrary presented terms need not be a
  quasi-isomorphism.
- GroupModule(G,M,rho) requires the actual action homomorphism
  G→Aut_R(M); each family member is the selected invertible map
  with its inverse. The sign actions have identity and negation,
  both self-inverse. Invariants and Coinvariants retain the common
  equalizer of the action maps with the identity and the corresponding
  coequalizer, with their inclusions/projections. For these sign
  examples the relation map is multiplication by −2.
  GroupModuleMap(X,Y,f) admits the supplied coefficient-linear map
  precisely when f ρ_X(g)=ρ_Y(g) f on the selected action generators;
  the same carrier with a different action need not admit its identity.
  InvariantsMap(f,I,J) and CoinvariantsMap(f,C,D) use the actual
  selected invariant inclusions and coinvariant projections at its
  endpoints: j f^G=f i and f_G q=p f. They are the ordinary universal
  factors, not separately chosen invariant modules or a reconstruction
  from their invariant factors. TrivialModuleAction(G,M) is the
  actual constant action, and TrivialInvariantsAdjunction(G,R) and
  CoinvariantsTrivialAdjunction(G,R) use the generic adjunction
  interface and selected inclusion/projection comparisons above.
  In particular, the counit of the former and unit of the latter
  forget to the selected inclusion and projection, respectively.
  In the adjunction fixture use the previously selected invariant and
  coinvariant results for the transpose endpoints (or transport by
  their unique defining-map comparisons before comparing arrows).
  GroupModuleTensor(X,Y) selects the ordinary tensor of the underlying
  modules over their common commutative coefficient ring, with the
  action of each g given by ρ_X(g)⊗ρ_Y(g), not the action of only one
  factor or the tensor over R[G]. It retains that tensor and its pure
  tensor map; PureTensor(T,x,y) reads that map. GroupModuleTensorMap(T,U,f,h)
  is the equivariant lift of the actual tensor map between the selected
  tensors. The generic underlying reading T.underlying() returns the
  retained coefficient module, and act(X,g,x) evaluates the retained
  action there. These readings use the existing module tensor and
  group-action interfaces, not another tensor or representation engine.
  GroupModuleBaseChangeAdjunction(q,G) selects the pointwise lift of
  ordinary extension⊣restriction along the supplied commutative
  coefficient map q, with G fixed. Its left action on X retains the
  selected ordinary extension E of X.underlying() along the actual
  ring-map image of q under the structural functor and transports
  each ρ_X(g) by ExtendMap; its arrow action transports the actual
  coefficient arrow. Its right action restricts coefficients without
  changing G. Its unit/counit and transposes are the ordinary
  adjunction components with their equivariant lifts. Use those actual
  selected endpoints and underlying comparisons; no reconstruction
  from dimension or character. PureTensor on the extended action
  reads the retained ordinary scalar-extension tensor. Invariants
  need not commute with this extension: the induced comparison
  from the extension of the fixed inclusion factors through the
  new invariant inclusion, but is not necessarily invertible. For the
  comparison in group-modules-v0.cas use the same selected ordinary
  extension as the underlying module of the extended action, or
  transport the extended inclusion through its admitted comparison
  before taking the invariant factor. The original zero fixed module
  admits the finite-free zero presentation for this control.
- TopologicalSpace(X,O) retains the exact specified family of open subsets
  closed under arbitrary unions and finite intersections. The empty union and
  the empty intersection are included, so ∅ and X are in O. If O is a finite
  family, this is checked as: ∅ and X are in O, and with U and V also U ∪ V and
  U ∩ V are in O. This is not generation from a basis. Reject invalid exact families. Product and
  Coequalizer of actual Top objects/maps use the chosen underlying set
  constructions with initial/final topology and retain continuous legs and
  mediators (finite-topology-maps-v0.cas). Equalizer(f,g) restricts the
  topology to the selected set equalizer; Pullback(f,g) restricts the
  product topology to the selected set pullback. Use the generic leg and
  factor readings with the actual selected carrier comparison. Reject a
  continuous arrow that does not satisfy the equalizing equation. The
  topology of the empty equalizer consists of its single empty open.
  Finite diagram cones carry the initial topology for all their legs;
  finite cocones carry the final topology for all their legs. In particular
  the terminal and initial objects are the singleton and empty spaces,
  respectively (Product() in Top and Coproduct() in Top, with factor(H)
  selecting the source and target respectively). A pushout is the
  coequalizer of the two legs into their selected coproduct; use the
  actual composed injections and unique factor.
  Coproduct uses the selected set disjoint union with the final topology
  and its actual continuous injections and factor. Subspace(T,j) takes a
  selected injective set map j:J→U(T), not a preselected continuous arrow
  with an assumed source topology. Its obj() has precisely the distinct
  inverse images j⁻¹(V) of all open V in T; inclusion() retains j with
  the actual carrier comparison, and factor(h) lifts a continuous arrow
  h into T whose underlying map factors through j, uniquely through that
  inclusion. Neither the openness of j(W) nor of its largest extension
  outside im(j) characterizes openness of W. For finite T use inverse
  images of the actual opens, not a search over ambient subsets.
  DiscreteAdjunction() selects Discrete⊣Forget and IndiscreteAdjunction()
  selects Forget⊣Indiscrete. Their left(), right(), unit(), counit(),
  transpose() and untranspose() are the existing generic adjunction
  readings on actual selected endpoints. A transpose retains the same
  underlying set arrow with the indicated carrier comparisons. Where a
  bare set arrow forgets a topology endpoint, supply the selected pair
  explicitly: A.untranspose(X,T,f) for Discrete⊣Forget, and
  H.transpose(T,X,f) for Forget⊣Indiscrete. These are the same generic
  adjunction operations with explicit object arguments, not new ports.
  DiscreteSpace, IndiscreteSpace, OpenSubsets, Interior and Closure
  use the actual topology. IsContinuous decides inverse-image
  preservation of opens; ContinuousMap requires that property and
  returns the supplied map as a continuous arrow. underlying()
  is its forgetful action. MetricSpace(X,d) requires a nonnegative,
  symmetric, separating distance satisfying the triangle inequality;
  NonnegativeReals is the actual ordered subtype of ℝ. On metric objects,
  underlying() selects the actual carrier via the same forgetful functor.
  Product(M,N)
  retains the max-metric product and projections (the empty product `Product() in MetricSpaces` is
  the selected singleton with zero distance, with `factor(H)` selecting
  the unique arrow from H (its source is explicit because there are no legs)). Subspace(M,j) takes a
  selected injective set map j:J→U(M); its obj() has carrier J and
  distance d_M(j(x),j(y)), not a metric chosen from its cardinality or
  topology. Its inclusion() is the isometric arrow with underlying j.
  For a nonexpansive h:H→M whose underlying map lands in im(j),
  factor(h) retains the unique nonexpansive lift through that inclusion;
  reject a noninjective j or a factor whose image is not contained.
  Equalizer(f,g) for parallel nonexpansive arrows uses the selected set
  equalizer inclusion with this restricted metric. Pullback(f,g) uses the
  selected set pullback into the product with its restricted max distance.
  The same generic leg and factor readings apply: each factor must satisfy
  the actual equalizing equation, not merely be nonexpansive. Retain the
  entire metric cone and the carrier comparison with the set cone, including
  empty equalizers and pullbacks. These are lifts of existing diagram
  constructions, not independent metric solvers.
  The induced topology of this subspace agrees with the topological
  subspace along the same selected j via the isomorphism with underlying
  identity on J; retain both maps and the inclusion equation. distance is the
  selected distance evaluated at the two points, with its real
  inclusion when compared in ℝ; OpenBall uses strict inequality.
  IsNonexpansive(M,N,f) decides the distance inequality on all pairs of
  the selected domain; NonexpansiveMap(M,N,f) admits precisely those maps
  and retains their actual endpoints. IsIsometricEmbedding(M,N,f)
  decides preservation of every pairwise distance by the supplied set map;
  IsIsometry(M,N,f) additionally requires surjectivity. These are properties
  of the same map, not new morphism representations. A bijective
  distance-preserving map and its actual inverse are nonexpansive.
  InducedTopology(M) gives the
  selected metric topology, and InducedTopologyMap(f) the actual continuous
  arrow on those induced spaces. For the admitted finite separating
  metrics the topology is discrete; the metric is not recovered from it.
  The max-product factor is nonexpansive and its two projections recover
  the supplied maps. Neither equal topologies nor an unchecked native
  metric label admits an expansive map. Reject invalid exact tables,
  including a triangle violation; do not generate shortest-path distances.
- TwoOperationMagma(X,m,a) retains the two given binary operations
  with independent multiplicative/additive notation; neither
  operation implies any law for the other. QuaternionAlgebra(K,a,b)
  is the four-dimensional algebra with i²=a, j²=b, ji=−ij and
  QuaternionGenerator selects i or j. The rational Hamilton algebra
  is admitted in DivisionRings by positivity of the norm of a
  nonzero quaternion. RightQuotient(x,y)=xy⁻¹; LeftQuotient(y,x)=y⁻¹x,
  both with the nonzero denominator hypothesis. RegularBimodule(R)
  retains both regular actions; LeftAction and RightAction apply
  them in the indicated order, including the actual ring-to-regular
  carrier comparison. RelativeTensor is the selected balanced
  tensor product and RegularTensorComparison is the isomorphism
  R⊗_R R→R taking r⊗s to rs, inverse r↦1⊗r. Its two inverse laws
  follow from the unit and balancing relation. RelativeTensorMap(E,F,f,g)
  is the declared bifunctor's map on compatible actual factor morphisms
  between the selected tensors E and F, not a new tensor construction.
  It is characterized by f⊗g on their selected pure tensors. The integer
  multiples of the identity in the regular bimodule example are admitted
  maps of both actions by additivity; the integer action is repeated addition.
  QuadraticField(-1) is the exact field ℚ[t]/(t²+1) with its selected
  generator (QuadraticGenerator); Conjugation(K) is the actual field
  automorphism taking that generator to its negative. TwistedRightBimodule(K,q)
  retains ordinary left multiplication and right multiplication through
  the selected endomorphism q:K→K. RelativeTensorFactor(E,L,b) reads
  the existing selected balanced quotient mediator: for
  E=M⊗_S N and L∈Bimod(R,T), b is a biadditive rule on the actual
  carriers of M,N with values in L, balanced for the selected middle
  actions and equivariant for the outer actions. It returns the
  bimodule map E→L, uniquely characterized by its values on pure
  tensors. The rule is checked against these typed hypotheses before
  descent; it is not a new leaf evaluator or a formed-module dependency.
  For B=TwistedRightBimodule(K,σ) with σ²=id, the factor
  B⊗_K B→RegularBimodule(K) of (x,y)↦xσ(y) has inverse
  z↦z⊗1; ordinary multiplication on those same carriers is not
  balanced, even with twisted codomain B where it preserves the outer
  actions. The annotations in K and in B use the actual selected
  carrier comparisons, not an identification of the scalar actions.
  These names read the typed ring, action and relative tensor
  declarations; no kernel matrix or field
  special cases are licensed.

The displayed finite examples follow from these formulas. In particular
finite order arithmetic uses 2+4=6, 3+5=8, 2·4=8, 3·5=15, 2⁴=16
and 3⁵=243. Regular C₃ equivariant maps are right translations,
whereas the trivial three-point action admits all 27 maps; no map
from a nonempty trivial action can land in the regular action.
The Sierpiński topology has opens ∅,{1},X, so the identity into the
indiscrete topology is continuous but the reverse is not. On ℤ
the kernel of doubling is zero and its cokernel has two points;
the quotient ℤ/4→ℤ/2 has kernel {0,2} and zero cokernel. These
expectations and the divided-power identities in the associated
category research are independent of any implementation. The two
new protected negative files reject the inadmissible mono-action
and noncontinuous map at mathematical admission, not at dispatch.

### Fixed-value forms: handed radicals and quotient admission

[fixed-formed-quotients-v0.cas](../../../tests/category-versions/fixed-formed-quotients-v0.cas)
uses the fixed-value fibre BilinModule(ℚ,ℚ), not the variable-value category.
A lambda in Hom(B,C) for fixed-value forms is an actual carrier-linear
map preserving the pairing in the common selected value module. FixedValue(B)
and FixedValueMap(f) are the object and morphism actions of the declared
fixed-value inclusion; the latter has value component id_W. The existing
FormedCarrier, CarrierMap and formed_pairing readings then apply to those
actual images. LeftRadical(B) and RightRadical(B) denote the selected
ordinary module kernels of x↦b(x,-) and y↦b(-,y), respectively, with their
actual inclusions and compatible-map factors, not the ranks of these kernels.

For parallel fixed-value maps f,g:S→B, Coequalizer exists precisely when
K=im(f-g) lies in both radicals of B. Then its carrier is M/K, its value
remains W, and its pairing is uniquely defined by
b̄(qx,qy)=b(x,y). For any compatible formed map h the unique ordinary quotient
factor preserves the pairing by surjectivity. Conversely any equalizing
formed arrow kills K, so pairing preservation forces both b(K,M)=0 and
b(M,K)=0. If either fails there is no cocone in this fibre; reject the
requested coequalizer on mathematical grounds, not by changing the value
module. The same formula gives fixed-value quotient descent along a supplied
relation. The subtraction here is of underlying module maps, not a claim
that fixed-value formed Hom is an additive group. The variable-value
coequalizer below instead has a separate value quotient.

### Formed cokernels and discriminant maps

[formed-cokernel-v1.cas](../../../tests/category-versions/formed-cokernel-v1.cas)
uses the actual variable-value formed category over ℤ. FormedCarrier(X)
and FormedValue(X) select the two declared module projections; CarrierMap(f)
and ValueMap(f) select their actual morphism actions. FormedMap(X,Y,f,a)
admits the supplied linear components only when the selected pairing
square commutes. These readings bind the actual declared functors and
constructor (including the checked map condition), not duplicate kernel
operations. Coequalizer uses the ordinary selected diagram and factors as
above; the historical cokernel spelling denotes its apex.

For the declared negative A₂, G=[[-2,1],[1,-2]], take
x=G⁻¹e₁=(-2/3,-1/3) in the dual submodule of the original rational
carrier. Gx=e₁; 3x is integral, x is not. Thus its image generates the
order-three quotient (det G=3), and xᵀGx=-2/3. Its negative class is
different because 2x is not integral. The value relations are precisely ℤ:
the inclusion on values already has image ℤ, and both mixed pairings
of L with its dual are integral. Therefore the value projections of
-2/3 and +2/3 differ, and the first is nonzero. The formed endomorphism
(-id,id) preserves the bilinear pairing; its composite with the quotient
kills the same input arrow and has a different descent. In the second
control the zero form on ℤ maps by t↦(t,0) and the zero value map into
the hyperbolic plane. The mixed pairing with (0,1) is 1, forcing the
whole value module to vanish although the image of the original value
map is zero; the carrier quotient is the second coordinate. These are
independent exact mathematical expectations, not backend-derived labels.

### Free objects and group-diagram continuations

The ordinary native free-object and group-diagram workloads are specified
by [free-algebraic-constructions-v0.cas](../../../tests/category-versions/free-algebraic-constructions-v0.cas).
FreeMagma(S), FreeSemigroup(S), FreeMonoid(S), FreeGroup(S) and
FreeAbelianGroup(S) select
the actual free construction on the supplied finite index S in the
indicated category, not a provider word type. FreeUnit(F) returns the
unit S→U(F) of that selected construction; UnderlyingSet(M) selects the
declared underlying-set object via its structural functors. FreeTranspose(F,M,h)
for h:S→U(M) denotes the unique morphism F→M with U(FreeTranspose(F,M,h))
∘ FreeUnit(F)=h. The selected index and unit remain part of F's construction
context. The underlying map of a supplied free extension is its actual
structural map action. FreeMap(F,T,h) for free objects F,T on S,I is
the extension of FreeUnit(T)∘h for h:S→I. These operations refer to
the declared free/forgetful adjunction, including its counit and triangle
equations. The generator index S and the points of U(F) are different
mathematical objects: use the selected unit to translate the index into
the actual native generators. Neither a displayed generator name nor a
native positional convention defines that translation. The two FreeMap
calls with the same endpoints in the fixture must retain their respective
label maps; composition with FreeTranspose obeys
FreeTranspose(T,M,k) ∘ FreeMap(F,T,h) = FreeTranspose(F,M,k ∘ h)
in Hom(F,M). Equality of homomorphisms from these finite-rank free
groups is determined by agreement on the complete selected generator
family, not enumeration of the infinite carrier. In the ordinary empty-index case a free monoid/group has only
its unit; a free abelian group likewise has only its unit. A free
magma/semigroup has no elements.

Coproduct(X,Y) in Groups selects the free product and its two actual
injections; in AbelianGroups it selects the abelian biproduct. Its
factor(f,g) accepts actual morphisms from X,Y to a common target in the
selected category and denotes the unique copair satisfying both leg
equations. Product(X,Y) selects the product with its projections;
factor(f,g) for a common source denotes its pairing. Abelianization(G)
selects the quotient construction of G by its derived subgroup;
obj() and projection() return the actual abelian group and quotient
map (the latter has target the included abelian group in Groups).
Its factor(f) is the unique map to the included abelian target of f
whose composite with that projection is f. The abelianization map
on arrows is the actual functorial descent. `AbelianizationAdjunction()`
selects this declared adjunction Ab ⊣ U, with the ordinary left(), right(),
unit(), counit(), transpose() and untranspose() interfaces; U is the full
inclusion into Groups. For the selected unit q_G:G→U(Ab(G)) and an actual
arrow f:G→H, the arrow Ab(f):Ab(G)→Ab(H) is uniquely determined by
U(Ab(f))∘q_G=q_H∘f. Its target is the whole selected Ab(H), not the
image of Ab(f). The unit and counit are natural; the unit on an included
abelian object is inverted by the included counit. The fixture uses sign
S₃→C₂, the inclusion C₂→C₄ given by 1↦2 and the zero map on the same
endpoints. The two induced maps send q_C₂(1) to q_C₄(2) and q_C₄(0),
respectively. These points differ since q_C₄ is an isomorphism. This tests
nonsurjective descent with the actual target, selected quotient maps and
composition, rather than just object order or the identity arrow. The two
adjunction triangles and the actual transposes use those same units and
counits. For u:Ab(G)→A, transpose(u)=U(u)∘q_G; for v:G→U(A),
untranspose(v)=ε_A∘Ab(v). If Abelianization(G) and the adjunction
select different quotient occurrences, their comparison and inverse
are the unique factors over G through their respective projections.
The fixture checks both factor equations and inverse composites.

On a finite-rank free group G with chosen generator unit on S,
Ab(G) and FreeAbelianGroup(S) have the same free abelian universal
property. Select the forward and inverse comparisons by their actual
generator maps: the forward factor descends the free-group extension
of the free abelian unit; the inverse extends the projected free-group
unit. For the full inclusion U, let c_A be the declared invertible
forgetful comparison UnderlyingSet(A)→UnderlyingSet(U(A)).
Use the ordinary typed canonical transport rule: in a required
map S→UnderlyingSet(U(A)), an argument h:S→UnderlyingSet(A)
elaborates to c_A∘h; in a required UnderlyingSet(A) point,
a point of UnderlyingSet(U(A)) elaborates by c_A⁻¹. In a point
equality with left endpoint UnderlyingSet(U(A)), transport the
right-hand UnderlyingSet(A) point by c_A. Thus in the fixture the
forward free extension transports FreeUnit(abFree), the reverse
generator graph transports each qFree point by the inverse
comparison, and the forward generator equalities transport the
free abelian unit points. Use only the unique declared comparison
of the selected forgetful routes, including its actual maps;
absent or ambiguous evidence does not permit an untyped cast.
The projected generator points are a generating family for Ab(G),
so equality of homomorphisms is agreement on them, not an enumeration
of its infinite carrier. Check both comparison composites and the
projected commutation relation, then check the actual induced arrows
of the two different finite generator relabelings. For parallel group homomorphisms
f,g:A→B, Coequalizer(f,g) in Groups selects q:B→B/N, where N is
the normal closure in B of f(a)g(a)⁻¹ for a in a generating family of A.
The family may be the actual generators of a selected subgroup, not a
separate chosen presentation. The construction retains the original pair
and the actual quotient projection as leg(1). factor(h) requires h:B→D
with h∘f=h∘g and returns the unique d:B/N→D with d∘q=h.
This is not GroupQuotient(B,H) by an arbitrary nonnormal subgroup:
the latter remains invalid. In S₃ a transposition normally generates S₃,
so coequalizing its subgroup inclusion and the trivial homomorphism
gives the trivial group, not the three-element coset set. The sign map
does not coequalize that pair; reject
[noncoequalizing-group-factor.cas](../../../tests/spike/negative/noncoequalizing-group-factor.cas)
at mathematical admission. For the free group on one generator x,
coequalizing x↦x³ and id imposes x²=1; the actual reduction to C₂
descends and its factor is an isomorphism. No general word-problem
decision is implied by construction of a finite presentation.

For finite admitted group homomorphisms, Equalizer(f,g) selects the subgroup
of the common domain on which the two maps agree, with its actual inclusion
as leg(0); factor(h) requires f∘h=g∘h. In particular the identity and
inversion on C₄ equalize at exactly 0 and 2. Inversion here is a homomorphism
because C₄ is abelian; no general nonabelian inversion homomorphism is implied.
In S₃ the equalizer of identity and conjugation by a transposition is its
order-two centralizer, a nonnormal subgroup; it is not a group kernel.
Pullback(f,g) selects the subgroup of the actual group product on compatible
pairs, with the two restricted projections as leg(0) and leg(2).
factor(h,k) requires f∘h=g∘k and returns the unique homomorphism with
those projections. The projections need not be surjective. For sign:S₃→C₂
and reduction C₄→C₂ the twelve compatible pairs include the image of
C₄→S₃×C₄ taking its generator to (a,1), where a is a transposition.
Replacing reduction by the trivial map gives ker(sign)×C₄; compare the
two selected constructions by their defining legs in both directions.
The empty product and coproduct in Groups give selected trivial groups,
with the unique actual maps and their zero-map composite. Execute
[finite-group-limits-v0.cas](../../../tests/category-versions/finite-group-limits-v0.cas);
reject a noncompatible pullback pair or nonequalizing equalizer factor
before dispatch, not as a native map-construction error.

For parallel arrows in AbelianGroups, Coequalizer(f,g) selects the quotient
by the image of f−g (additive notation), with its actual projection and
factor as in the selected finite diagram interface. For C₂→C₄ given by zero
and doubling, specify their graphs on the actual UnderlyingSet carriers;
GroupMap followed by the Hom ascription selects the map in the full abelian
subcategory, not a coercion inferred from matching cardinalities. The image
of the difference is ⟨2⟩. The projection identifies
0 with 2 but not with 1. Reduction C₄→C₂ has this kernel and descends to an
isomorphism. The two projected maps agree, while the original maps differ;
Unknown is neither a proof of equality nor a decision of inequality.
The same selected coequalizer applies to the admitted finitely generated abelian presentations with Modules@1. FreeTranspose on a rank-one free abelian group supplies parallel maps sending its generator to 3x+2y and x in additive coordinates on the selected rank-two group. Their difference is 2(x+y); the quotient has a nonzero order-two point, the image of that sum, and the common projected map is nonzero. GroupMap from C₂ into this infinite carrier uses the actual two-point source graph, checking multiplication and unit on that finite source, not enumerating the target. The factor to the selected coproduct C₂⊕ℤ sends the two free generators to j(1)·k(t) and k(t)⁻¹, respectively. Its inverse is the coproduct factor sending 1 to the quotient of the product of the two free generators and t to the inverse of the second projected generator. Both composites are identities. Reject the identity of the rank-two group as a proposed factor before dispatch.
For the same admitted mixed abelian presentations, Equalizer(f,g) selects
ker(f−g) with its inclusion and unique factor as in the ordinary diagram
interface. In the selected coproduct B=C₂⊕ℤ use the copairs f(a,n)=2a+3n
and g(a,n)=n into C₄. The free generator map to the product of the
two selected generators equalizes them and has common value 1 in C₄.
Its factor through the equalizer and the restriction of the second
biproduct projection are inverse maps. Reject the identity on B as
a proposed factor, since the two maps disagree on the torsion generator.
No infinite enumeration is used.
The selected abelian group and its actual maps, not merely its isomorphism
type, determine the retained quotient and the next call. Free generators, coproduct
legs and quotient projections must not be reconstructed from cardinalities,
native display names or an abstract isomorphic object. These forms select
formal constructors and dependent projection maps to expose at
lean-categories, not privately defined kernel methods.

### Selected finite coset constructions

For the selected symmetric group G=Sym(n) on Fin(n), PermutationPoint(G,f)
selects the actual permutation corresponding to the bijection f:Fin(n)→Fin(n)
in its declared permutation presentation. PermutationMap(G,a) returns that
bijection, with multiplication interpreted as composition (a·b acts as
a after b). These are the two directions of the actual permutation
comparison, not independent native ports. GeneratedSubgroup(G,S) selects
the subgroup generated by the given finite family of points of G and
retains its inclusion. SubgroupPoint(H,a) is the unique point of the
selected subgroup whose inclusion is a, admitted only for members; it is
the ordinary mono point-lift, not a separate membership algorithm.
RightCosets(G,H) selects the set quotient H\G
by left multiplication, LeftCosets(G,H) selects G/H by right multiplication.
Use the ordinary orbit quotient interface: obj(), projection() and
factor(f), the unique set map descending an invariant f from U(G).
The right-multiplication action is written as a left action by inversion.
GroupQuotient(G,H) selects the normal subgroup quotient in Groups and
requires normality; it is not an alternative spelling of either set quotient.

DoubleCosetAction(G,H,K) selects the action of the actual product of the
two subgroup domains on U(G), (h,k)·g=i_H(h)g i_K(k)⁻¹. OrbitObject of
that action is H\G/K. Reuse its projection, factor, stabilizer, action
and transporter fibres. Its projection factors through RightCosets(G,H)
and LeftCosets(G,K); the factors are actual maps of sets. The stabilizer
in H×K retains its inclusion into that product, not just an abstract
isomorphic intersection. If a section is selected, it is a right inverse
of the actual set quotient, without any requirement of group structure.
These spellings elaborate to the existing formal constructions and
selected native maps at their owners; no separate coset DSL evaluator.

### Selected localization constructions

`Localization(R,a)` selects the principal localization of the actual
commutative ring R at the powers of the point a. Its `obj()` is the
localized ring, `projection()` the actual ring arrow R→R[1/a], and
`factor(f)` the unique arrow to the target of the supplied ring map
f:R→B when f(a) is a unit. This is a universal construction, not
a set of fractions in an implicitly selected field. Use
`integerCoefficients(B)` for the actual initial ring map; a denominator
with image zero in a nonzero residue ring is not invertible. The inverse
image point in a localization is a unit via the declared unit lift;
the control uses the existing unit-group inverse reading Lˣ, followed
by its actual inclusion into L. This is not a field-division reading. The zero localization is an actual zero ring.
`RingQuotient(R,I)` denotes the selected quotient by the ideal I of R;
`obj()`, `projection()` and `factor(f)` are its ring object, quotient
arrow and unique descent (I in the kernel of f). Retain the actual
structure maps when using a quotient as the source of a localization.
In the polynomial controls the quotient generator is obtained by
application of the selected projection, not by reusing the old variable.
Distinguish the quotient ring R/I, the field quotient R/m for a maximal
ideal m, the residue field κ(p)=Frac(R/p) at a prime ideal p, and the
fraction field Frac(R) only on an integral domain. Retain their actual
quotient and localization maps (R→R/p→κ(p) and the injection R→Frac(R));
for maximal m, R/m is already a field and compares with κ(m) by the
canonical isomorphism. They are distinct from a principal or prime
localization, and a zero-divisor ring does not acquire a fraction field
through a convenient backend totalization.
`ContractIdeal(f,J)` is the actual ideal comap along the selected ring map f,
not the ideal generated by preimages of the displayed generators. At
CommutativeRings@3, `PrimeLocalization(R,I)` selects localization at R∖I
for an admitted prime ideal I of R. Its `obj()`, `projection()` and
`factor(g)` have the same universal meanings as above, with the whole
complement required to map to units. When J is prime in S and I=f⁻¹(J),
the factor of the composite S→S_J with f is the local map R_I→S_J on
those exact selected endpoints. Its induced map sends a/b to f(a)/f(b).
Use the formal prime contraction/complement implication for admission, not
enumeration of the complement or the images of the ideal generators. A
known nonunit image of a denominator rejects the factor; an undecided
universal condition is not success. In the local controls `PolynomialMap`
uses the same rational coefficient and generator-map interface for two
variables, and the existing unit lift gives inverses in the selected
local rings. These readings expose the formal universal interfaces; no
new kernel fraction, quotient or stalk evaluator is licensed.


### Selected isotropic quotients and lattice reductions

[isotropic-quotient-v2.cas](../../../tests/category-versions/isotropic-quotient-v2.cas)
uses a symmetric fixed-value integral form B and a supplied monic formed map
i:S→B with zero source form. IsotropicQuotient(B,i) selects the perpendicular
W=im(i)^⊥ by the actual adjoint kernel, the restricted form on W, the
factor j:S→W of i, and the fixed-value quotient W/im(j). Its perpendicular()
is the selected formed subobject (obj(), inclusion(), factor(f)); relation()
returns j, projection() the formed quotient map q, obj() the quotient
formed module, and factor(f) the unique descent of any compatible
fixed-value formed map on W. These are readings of the existing restriction,
kernel and quotient interfaces, not a new native computation. No saturation
is performed. The two arguments of the restricted pairing vanish against
im(j), by the definition of W and symmetry, so the fixed-value quotient is
admitted even when its carrier has torsion.

IsotropicReduction(B,i) additionally selects the integral lattice
refinement of the given ambient and the quotient, on the finite free
nondegenerate symmetric integral domain and with primitive im(i).
It retains the same selected perpendicular, relation, projection and
universal factor data; obj() is the resulting lattice, and the projection's
target is its actual fixed-value form ForgetForm(obj()), the object action
of fun.integral_lattice.forget_form. Its factor(f) is the unique formed
map from that selected form, characterized by composition with q. Use the formal
IsotropicReductionData and its projective/nondegenerate conclusions;
normalization of a native quotient must transport the actual projection.
Primitivity is torsion-freeness of the ambient quotient, not divisibility
one of a primitive vector. The latter is a separate hypothesis for the
even integral hyperbolic-plane splitting. A nonprimitive relation does not
admit this lattice reduction. The independent proof and native evidence
are in [research.md](../research.md#literal-isotropic-quotient-versus-primitive-lattice-reduction).


### Selected overlattice discriminant comparison

For the existing even-overlattice construction of IntegralLattice@2, let
π:L#→A be the selected discriminant projection, H↪A the supplied quadratic-isotropic
subgroup, M=π⁻¹(H) the actual pullback, and K=H^⊥↪A. Let j:M#↪L# be the
actual inclusion in the common rational span, k:K↪A the orthogonal inclusion,
r:K→K/H the selected quotient, and p:M#→A_M the discriminant projection.
The retained comparison c:A_M→K/H is the unique factor of r d through p,
where d:M#→K is the factor of π j through k. Require k d=π j and c p=r d;
return the actual inverse and preserve both bilinear and quadratic values
in the selected value quotients. The image of d is K, and ker(r d)=M,
so the ordinary quotient universal property proves the isomorphism. For a
supplied integral isometry s:L→L with induced discriminant action a, an
endomorphism of this selected M is admitted precisely when a(H)=H.
Restrict the rational extension to M, transport it to M#, and descend to
A_M; its comparison with the induced map on K/H must commute with c.
A map moving H has a possible target over a(H), not this same selected M.

Independent control (exact coordinates in the original rational span):
let L=U(2)⊥U(2) on e,f,u,v, and H=⟨π(e/2)⟩. Construct M, the selected
K and K/H, and c as above. Assert that π(f/2) is not in K; π(e/2),
π(u/2), π(v/2) are in K; r(d(e/2))=0, while r(d(u/2)) and r(d(v/2))
are distinct nonzero classes of order two. Evaluate c on p(u/2),p(v/2)
and verify these exact class equations and the two inverse composites.
The pairing on these two classes is 1/2 mod ℤ (not zero), and their
quadratic values are zero mod 2ℤ, whereas their sum has value 1 mod 2ℤ.
The isometry fixing e,f and swapping u,v stabilizes H; exercise its actual
induced arrows on A_M and K/H, checking the commuting comparison and the
exchange of these two classes. The isometry swapping e,f and fixing u,v
moves H: reject its requested restriction as an automorphism of M, not as
an isometry of L. The U(2) self-dual and odd-glue controls remain required.
These are equations on the selected constructions and maps, not a new
kernel operation or a demand for an arithmetic stabilizer enumeration.
