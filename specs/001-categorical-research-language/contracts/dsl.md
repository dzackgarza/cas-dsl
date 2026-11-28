# Literal CAS language (v1 source contract)

The independently fixed questions in `tests/acceptance/` (32 files),
`tests/session/` and `tests/category-versions/` are normative source inputs.
Their mathematical interpretation is supplied by lean-categories and the
[original mathematical input contract](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/001-categorical-research-language/contracts/mathematical-input.md).
This file fixes surface notation, not a second mathematical catalogue.
Fix source questions and expected relations before implementing any leaf.
The direct typed Lean session does not depend on parsing this syntax.

## Source syntax

Unicode identifiers (including Lean quoted names `«…»`) and mathematical
operator glyphs are accepted. Whitespace and line breaks separate tokens;
a multiline balanced expression is one expression. `--` begins a line comment.
Numerals are exact integer/rational expressions unless the selected formal
domain prescribes approximation. Double-quoted atoms denote formal symbols
with equality of their decoded strings, not variable names or engine expressions.
Double-quoted test descriptions are labels, not mathematical inputs.

A cell/file is a sequence of the following statements. Parenthesized comma lists
can be empty where the selected declaration admits zero arguments.

```ebnf
item        = statement | "test" identifier string ":" statement ;
statement   = "let" identifier [":" expression] ":=" expression
            | "let" identifier ("in" | "∈") expression
            | "let" identifier "(" patterns ")" ":=" expression
            | "assume" identifier ":" expression
            | "context" "do" {item} "end"
            | "inspect" "assumptions"
            | "assert" ["implemented"] expression ["using" "(" expression ")"] ;
patterns    = pattern {"," pattern} ;
pattern     = identifier | "(" patterns ")" ;
arguments   = [expression {"," expression}] ;
atom        = identifier | numeral | string | "(" expression ")"
            | "{" arguments "}"
            | "{" identifier "∈" expression "|" expression "}"
            | "{" expression "|" identifier "∈" expression "}"
            | "{" expression {"," expression} "," "..." "}"
            | "{" graphEntries "}" ":" expression
            | "(" expression "," expression {"," expression} ")"
            | "[" arguments {";" arguments} "]"
            | "|" expression "|"
            | "proof(" LeanTerm ")" ;
graphEntries = expression "↦" expression {"," expression "↦" expression} ;
```

The remaining expression forms below compose these atoms. Precedence, strongest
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
| Relations `= ∈ ∉ ⊆ ≤ < is` | 45 |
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
