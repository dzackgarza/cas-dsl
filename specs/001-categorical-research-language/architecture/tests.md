# The suite

The suite is the definition of correct behaviour for the kernel and for every
leaf. It is written by the test role only. Its protection is described in
[protection-and-audit.md](protection-and-audit.md).

## 1. What a test is

A test is a mathematical statement in the surface language, in a `.cas` file. It
names objects, constructions and operations of the catalogue and asserts an
equation, a membership, a false equation or a class of refusal. It names no
engine, no leaf, no backend function and no wire form. A mathematician can read the file
and decide whether each line is true. Tests obey the
[rules for a mathematical statement](statement-rules.md).

A test is executed. The kernel evaluates the statement with the claimed programs,
so the suite tests the implementation and not only the text of the statement. That
its expected value is right is known beforehand, from a proof and an independent
source (section 5).

The statements of an interface are written and sealed as soon as its formalization
is published, and before the kernel or a leaf serves them. Every kernel task and
every leaf task that serves a statement has the task that sealed it among its
direct or indirect prerequisites. Nothing in a test depends on whether an
implementation exists.

The suite stays in this repository, where the kernel is, and is not moved to one of
its own. What protects it is that it can only grow, the sealed tag, and the record
of that tag in ai-review-ci. The limit of this protection, that one account can
rewrite all three, is stated in
[protection-and-audit.md](protection-and-audit.md#5-what-is-prevented-and-what-is-detected).

## 2. Files

```text
tests/
  fixed/<category slug>/<name>.cas          statements written by hand, each with a reason
  fixed/<category slug>/refused/<name>.cas  statements that must be refused
  families/<item id>.family.toml            specifications of generated statements
  generated/<item id>/<seed>.cas            files generated from the families, committed
  checked/<Category>.lean                   Lean proofs of expected values
  checked/<Category>.py                     the same values by another formula or from a cited table
  checked/Withdrawn.lean                    theorems that negate withdrawn statements
  audit/<name>.txt                          expected blocks of the audit for a manifest of fixtures/
  fixtures/*.json                           manifests used by tests
  expected.tsv                              FILE  OUTCOME  LEAVES  AFTER  LINES
  withdrawn.tsv                             FILE  REASON  REPLACEMENT  LEAN
  sealed.sha256                             the hash of every sealed file
  green.txt                                 rows that have passed on a release
  SUITE                                     one line with the suite version, such as 1.6
scripts/suite_generate.py                   families to generated files, deterministic
scripts/check_corpus.py                     checks of seal, growth and form
```

The directories `tests/core`, `tests/core-transport`, `tests/slice` and
`tests/session` keep their paths; other fixed statements are below
`tests/fixed/`. A comment line in a `.cas` file begins with `--`. The reason of a
fixed statement is a comment above it that names the theorem, the definition or
the source from which its value follows.

A row of `expected.tsv` gives a file, its outcome, the manifest under which it is
run, the files that must run before it in the same session, and details about
lines. `OUTCOME` is `pass`, `false` or `refused:CLASS`, where CLASS is one of
`invalid`, `semanticAmbiguity`, `noImplementation`, `ambiguousRealization`,
`unavailable` and `malformed`. No other value exists, in particular none that skips
a test. The fifth column is `-` or `gap:<line>`: under this manifest the first
statement that needs an unclaimed region is in this line. The file is still
evaluated in full, and the outcome is that of its other statements.

## 3. Generated statements

A family fixes a set of statements as a product of finite lists:

```toml
item          = "046.nth"
prefix        = "nth"
template      = "ranking"
objects       = ["RankedFin(0)", "RankedFin(1)", "RankedFin(7)", "RankedIntegers()"]
constructions = ["X", "RankedProduct(X, 0)", "RankedProduct(X, 1)", "RankedProduct(X, 2)", "RankedProduct(X, 3)"]
methods       = ["nth", "indexOf"]
parameters    = { k = { fixed = [0, 1, 2, 4, 17], random = 6, bound = 5000 } }
laws          = ["position of the element at a position", "distinct"]
value         = "LeanCategories.Foundation.RankedSet.nth"
```

The fields `item`, `prefix`, `objects`, `constructions`, `methods`, `parameters`,
`laws` and `value` are common to all families. A `template` is a form of statement
in the generator, and each template is described in the task that adds it.
The families of versions 2 to 5 use the template `schema`, which needs no program
of its own; it is described at the end of this section.

`scripts/suite_generate.py` forms every combination of an object, a construction
and a method. The random parameters are drawn from the hash of the item id, the
seed, the name of the parameter and a counter. A position outside the range of a
finite set gives a statement that must be refused as `invalid`. Each expected
value is the evaluation of the Lean definition named in `value`; the evaluation
imports lean-categories only. The result is one `test` block for each combination,
for example

```cas
test nth_0041 "position 4 of the traversal of ℤ²":
  let X := RankedProduct(RankedIntegers(), 2)
  assert X[4] = (-1, -1)
  assert X.indexOf(X[4]) = 4
```

Generated files are committed and sealed like fixed ones.
`just suite-regenerate --check` generates them again and compares the hashes. The
published suite contains the seeds 0, 1 and 2 of every family.

An acceptance run generates one more file for each family. Its seed is the hash
of the tree of the leaves repository, the contract revision and the suite
version. The author of a leaf cannot know this seed while writing the leaf,
because it depends on the finished leaf, so stored answers for the published
seeds fail.

Families are extended by adding a family file or a seed, never by changing one.

### The families of version 1

Every obligation that a leaf of version 1 claims has a family, or a stated reason why
it has none:

| Obligation | Family | Task |
| --- | --- | --- |
| `001.map`, `001.evaluate` | `001.map` | T303 |
| `001.compose`, `001.identity`, `001.equal-maps`, `001.product`, `001.coproduct` | the family of the same name | T303 |
| `002.cardinality` | `005.cardinality` for finite sets. The infinite sets of version 1 are ℤ, ℚ and named sets made from them, so there is nothing to draw; T506 states their cardinalities in fixed files | T300 |
| `062.pointed-set`, `062.point` | `062.point` | T304 |
| `062.forget` | `062.add-point` | T304 |
| `002.iso` | `002.iso` | T214 |
| `061.object`, `061.morphism`, `061.codomain` | `061.object` | T214 |
| `046.nth`, `046.rank` | `046.nth`, `046.rank`, and the traversals `046.integers-traversal`, `046.product-traversal` (T305), `046.finite-support-traversal` (T340) and `046.rationals-traversal` (T279) | T305 |
| `046.initial-segment` | `046.initial-segment` | T310 |
| `054.coordinates` | `054.enumeration` | T306 |
| `025.from-action` | `025.from-action` | T503 |
| `010.op`, `075.forget-to-modules` | the family of the same name | T555 |
| `041.arrow`, `041.square` | `041.arrow` for pointed sets. The arrow category of sets has no name in the language in version 1; the contract scenarios of the two obligations test it | T223 |
| `087.*` | four families | T356 |

### The template `schema`

A family of this template states its laws as patterns:

```toml
item     = "001.finite-set"
prefix   = "fin"
template = "schema"

[parameters]
n = { fixed = [0, 1], random = 2, bound = 40 }
k = { fixed = [0], random = 3, bound = 40 }
s = { permutation = 4, random = 2 }

[[laws]]
id     = "v"
title  = "Fin(?n) ⊔ Fin(3) has ?value elements"
let    = ["C := Coproduct(Fin(?n), Fin(3))"]
assert = "|C.obj()| = ?value"
value  = "Fintype.card (Fin ?n ⊕ Fin 3)"

[[laws]]
id     = "m"
title  = "?k is an element of Fin(?n)"
assert = "?k ∈ Fin(?n)"
domain = "decide (?k < ?n)"
```

`?n` stands for the value of the parameter n. A parameter has one of these forms.

| Form | Values |
| --- | --- |
| `{ fixed = [0, 1], random = 2, bound = 40 }` | the fixed numbers, then two numbers from 0 to 40 that depend on the seed |
| `{ terms = ["Fin(3)", "PosReal()"] }` | the written terms of the language; objects, constructions and methods are combined in this way |
| `{ list = 3, low = -2, high = 2, random = 2, fixed = [[0, 0, 0]] }` | lists of three numbers from −2 to 2, written `1, -2, 0`; with brackets in the pattern this is a tuple, the entries of a matrix, or the coefficients of a polynomial |
| `{ permutation = 4, random = 2 }` | permutations of 0, …, 3; `?s` is the graph `0 ↦ 3, 1 ↦ 0, …` and `?s_list` the list of the values |

The keys `random` and `fixed` may be left out. A law has

- `id`, one or more lower-case letters, and `title`, the sentence in mathematics that the statement expresses;
- `let`, a list of bindings, and `assert`, one relation or a list of them;
- `value`, a Lean term over lean-categories and Mathlib with an instance of
  `ToString`, whose value is written at `?value`. It is the definition of the
  expected value, never a call of an engine;
- `domain`, a Lean term of type `Bool`. A case in which it is false is left out. It
  states a hypothesis of the law, for example that a divisor is not zero;
- `cases`, the largest number of statements for one seed, 24 if it is not given.

There is one statement for each combination of the values of the parameters that the
law names. If there are more than `cases`, a choice that depends on the seed is
taken. The test ids are `<prefix>.s<seed>.<law id><two digits>`, for example
`fin.s0.v01`.

A family relates two inputs or two operations in at least one law: the image of a
composite and the composite of the images, a value and the value at an isomorphic
object, an element and its position. A law with a value alone is passed by a table.
Inputs that must be refused, and false sentences, are fixed statements and not laws
of a family.

## 4. Laws

A constant answer or an empty function must fail. Every obligation therefore has
statements of these kinds, as far as its interface allows:

| Kind | Form | What fails |
| --- | --- | --- |
| round trip | `X.indexOf(X[n]) = n` | a constant, a shift by one |
| distinctness | `X[m] ≠ X[n]` for m ≠ n; two inputs with different values | a constant |
| membership | `X[n] ∈ X`; the result lies in the declared target | an answer in another object |
| cardinality | the number of distinct values `X[0]`, …, `X[N-1]` of a finite X is `\|X\|` | a partial or repeating list |
| functoriality | `F(g ∘ f) = F(g) ∘ F(f)`, `F(id) = id` | a functor implemented on objects only |
| naturality | `f(X[n]) = Y[n]` for a map f that preserves positions | an implementation that reorders |
| transport | the value along a functor equals the value at the image | a special case for one route |
| refusal | an ill-typed or out-of-range input is refused as `invalid` | an implementation that answers everything |
| agreement | the same statement under two manifests has the same value | two engines that differ on a common region |
| fixed value | an equation proved in Lean, section 5 | every other error |

The registry accepts an obligation only if one of its laws relates two inputs or
two operations, so no constant backend function satisfies all of its statements. For each
reason of refusal in a category, `refused/` has a file: an ill-typed
application, a position out of range, an object outside every claim of a fixture
manifest, a use of two functors without a selection, and a region covered twice
without a rule. A false equation is tested by a row with outcome `false`.

## 5. Expected values

An expected value has two origins that do not depend on each other. A proof about
a definition shows that the value follows from the definition. It does not show
that the definition is the one that the mathematics means. The second origin
catches a wrong definition.

- **The law.** The test role writes the form of a law from the sentence of the
  mathematical catalogue, in the surface language. It does not derive the form
  from the Lean declaration of the operation. If the published theorem says
  something else than the sentence, the test role reports a contract defect.
- **The proof.** For every fixed equation between closed terms of computable
  definitions, `tests/checked/<Category>.lean` has an `example` with the Lean form
  of the statement and a proof. The file imports lean-categories only and is built
  by `just test-ci`. `scripts/check_corpus.py` checks that each such assertion has
  an example whose comment quotes it.
- **The independent value.** For every obligation at least one fixed value also
  has a source outside lean-categories: a sequence of the OEIS with its number, a
  textbook with the statement number, or a computation by another formula in
  `tests/checked/<Category>.py`. The comment above the statement names the source.
  The Python file uses the standard library, contains the formula with its reason,
  and is run by `just test-ci`. For example, the Lean definition computes the pair of
  integers at a position. The Python file computes the position of every pair with
  small entries from the formula that the catalogue states for positions, sorts the
  pairs, and compares the list.

A statement about a choice that is not computable, such as an enumeration of an
arbitrary countable set, is stated as a law that holds for every choice and is
proved as a theorem. A refusal has no Lean proof; its reason names the sentence
of the catalogue from which it follows. Generated statements are correct by
construction, because their value is the evaluation of the definition, and are
checked against each other by the laws.

## 6. States and output

Running the suite with a leaf is a task of the integration role in this repository.
It uses the published revision of the leaf and starts its program; nobody reads the
source of the program. The author of a leaf runs the scenarios of the contract and
the tests in `tests/` of the leaves repository
([roles.md](roles.md)). A scan of the source of a backend is a check that the leaves
repository makes on itself, and no result of the suite depends on it.

For each obligation and region under a manifest the runner reports one state:

| State | Meaning |
| --- | --- |
| `unclaimed` | no claim covers the region; a statement that needs it is refused before dispatch and printed as a gap |
| `claimed-failing` | the region is claimed, and at least one statement about it is false, malformed or refused by the backend; the first one is printed |
| `claimed-untested` | the region is claimed and no statement of the suite reaches it; this is not a pass |
| `claimed-passing` | the region is claimed and all of its N ≥ 1 statements pass; printed as `no counterexample in N tests` |

A region that is marked as in progress is unclaimed and is printed with its
mark. The line for a file is one of:

```text
pass FILE
false FILE:LINE
refused CLASS FILE:LINE
gap FILE:LINE (<item id> unclaimed on <region>)
withdrawn FILE
FAIL core FILE:LINE
```

A `gap` line appears only when the audit of the manifest predicts the refusal. A
refusal on a claimed region is a failure of the claim. An error in parsing,
elaboration, route selection or the session, on a statement whose regions are
otherwise served, is printed as `FAIL core`. When only some statements of a file
lie in a gap, the file has one `gap` line, for the first of them, and after it the
line of its other statements, which is `pass FILE:LINE` with the last line that was
evaluated, or a line `false` or `refused`.

Every run ends with a summary:

```text
suite 1.6  manifest leaves.json  tuple LC 4c1e9a02 CT 7d20b6f1 LV 836edc6a
statements 409  pass 371  gap 38  false 0  refused-unexpected 0  core-fail 0
claims 31  claimed-passing 27 (no counterexample in 371 tests)  claimed-untested 4  claimed-failing 0  unclaimed 9
result: CONSISTENT
```

The last line is `result: CONSISTENT`, with exit status 0, when no claim is
failing, the core has no failure and every row has its expected outcome. A leaf
that covers little and says so is consistent. The share of the interface that it
covers is in the last line of `just audit`, which counts every published obligation,
also those that no manifest mentions ([residual.md](residual.md#7-the-report)). A
release also runs
`just audit --require releases/<version>.cells`, which fails when a promised
region is not covered.

## 7. Growth without change

- A sealed file never changes. `scripts/check_corpus.py` compares
  `tests/sealed.sha256`, `tests/expected.tsv` and `tests/green.txt` with `HEAD` and
  with the latest tag `suite-*`: every line of both is still there, unchanged, and
  lines are only added. Work is committed on `main`, so a merge base with `main`
  would be the examined commit itself and show nothing.
- The files in `tests/checked/` are not sealed, because the file of a category gains
  values in later milestones. They are evidence: values are added and never changed.
  `scripts/check_corpus.py` refuses a commit in which a line of a `.py` file or a
  quoted assertion of a `.lean` file is missing. The proof of an assertion may be
  repaired when a library changes.
- Every statement is believed to be true when it is sealed. A statement that is
  later found to be false is not edited. The test role adds a row to
  `tests/withdrawn.tsv` that names a `theorem` in `tests/checked/Withdrawn.lean`.
  The theorem states the negation of the quoted assertion. The test role also adds
  a file that replaces the statement. A withdrawal without that theorem is rejected,
  and so is the withdrawal of an assertion that `tests/checked/` proves. The file
  stays in the tree and in the seal.
- No false statement is sealed in this suite for an exercise. The withdrawal
  procedure is tried out in a temporary repository with a small suite of its own.
  `scripts/check_corpus.py --self-test` creates both and removes them.
- A suite version is a tag `suite-<n>.<m>`, or `suite-<n>.<m>.<k>` between two of
  them, on a commit that only adds files. Acceptance uses the latest tag and never
  the tests in the working tree. A tag inside a milestone part is local. All tags of
  a part are pushed at its end.
- When an interface is finished, its suite is not. Combinations of new
  categories with old ones are added in every later milestone as new families.
