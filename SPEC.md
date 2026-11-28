# Mathematical Execution Model & Wire Specification

This document specifies required behavior, not the capabilities of the recovered prototype. The historical mathematical model is in [lean-cas-dsl/specs/architecture.md](https://github.com/dzackgarza/lean-cas-dsl/blob/main/specs/architecture.md). See [the roadmap](https://github.com/dzackgarza/cas-dsl/issues/1) for the implementation status.

## 1. Authority and the One-Way Evidence Firewall

1. **Single semantic authority (`lean-categories`).** Every category, category family, functor, fibration, classifier, constructor, method, element operation, limit/colimit, `MonoLift`, natural cell, presentation comparison, inclusion, binder, and literal form comes from `LeanCategories.Catalogue`. Neither `CasElaborator` nor `cas_runtime` defines mathematical objects, synonyms, or fallback routes.
2. **Untrusted computational leaves.** A leaf registers `(operation, input_form) -> backend` in `leaves.json` and speaks `cas-computation/2` frames over stdio (`cas_port`). Nothing a leaf returns is trusted as mathematical truth; answers are checked exclusively against `LeanCategories` formal judgements and the immutable `.cas` acceptance corpus (`tests/acceptance/`).
3. **Formal discharge before leaf dispatch.** Any statement or obligation decidable or provable in Lean (`X in C`, `x ∈ S`, `A ⊆ B`, `proof(...)`, `ObjectEntry.evidence`, `LiteralEntry.evaluation`, `SubsetLiteralEntry.evaluation`, `PresentationComparisonEntry.evaluation`, route-ambiguity refusal) is settled inside `CasElaborator` with zero leaf calls. Leaves execute only computational realizations.

## 2. Categorical Inheritance, Constructor-as-Functor, and Route Agreement

1. **Category as implementation unit.** An object binding `b : BindingId` carries its selected `CategoryExpr`, explicit declaration parameters, and retained `SelectedStructure` graph. Multiple bindings with definitionally equal Lean expressions keep distinct `BindingId` occurrence identities.
2. **Structural vs. non-structural functors.** Only functors marked `structural := true` in `FunctorEntry` (faithful isofibrations/forgetful functors/inclusions/fibre inclusions `ι_R : Mod_R ⥤ ∫ Mod`), classifier-forgetting projections (`classifierForget`), and functorial actions of unary category constructors (`constructMap`) license method and property inheritance. Parameter projections (e.g., `∫ Mod ⥤ Ring`, `Bil ⥤ ∫ Mod` by values) expose parameter data without granting the target category's methods to the source object.
3. **Constructor-as-functor `(P ∘ F)(x)`.** When an object `x` in `C` is constructed by `P` and transported along a structural composite `F : C ⥤ D`, `CasElaborator` resolves the target presentation through public `D`-constructors (`functorAction` / `objectPresentation`), preserving exact selected endpoints on functor map actions `F.map f : F.obj X ⟶ F.obj Y`.
4. **Route preference and C6 ambiguity refusal.**
   - Direct registrations at the receiver's category precede inherited structural routes.
   - Two distinct structural routes `r₁, r₂ : C ⥤* D` to a method/operation owner are reconciled **only** when `LeanCategories.Catalogue` publishes an upstream `operation-agreement` witness or invertible `CellEntry` (`L ≅ R`) identifying them. Otherwise `CasElaborator` refuses the call at elaboration time with `AmbiguousRoute` before any leaf runs.
   - Semantic availability is distinct from computational availability: a uniquely resolved operation with no registered leaf raises `NoImplementation` at runtime, never a type error or silent fallback.

## 3. Refinements, Retained Universal Data, and `MonoLift`

1. **Classifier refinements.** Properties (`PropertyEntry`) query a `ClassifierEntry` host via structural transport (`Option Bool`: `some true`, `some false`, `none`). Confirmed classifier evidence refines the binding's active structure set (e.g., `FiniteSets` on a `Sets` binding) without mutating its `BindingId` or discarding simultaneous refinements.
2. **Limits, colimits, and cones.** A `LimitEntry` call returns a structured cone/cocone attached to the exact `BindingId` occurrence:
   - `.apex` projects wire port `0` (`constructionApex`),
   - leg projections (`π₁`, `π₂`, `ι₁`, `ι₂`, pullback legs) project `constructionField` at their declared non-proof port index,
   - universal factorization (`factor` / `desc` / `lift`) invokes `limit_id#isLimit` (or `#isColimit`) against the retained cone occurrence, never by matching endpoint types globally.
3. **Prescribed and explicit `MonoLift`.** A `LiftEntry` (`subobjects` or `createsLimits`) executes sequentially across its four data ports (`#obj`, `#hom`, `#forward`, `#backward`), passing the exact prefix of preceding outputs in `LiftInput`, and factors cones through `#factor` (`LiftFactorInput`) using all four retained lift outputs of that `BindingId`.

## 4. Typed Context Telescope and Closed ANF Wire Contract

`CasElaborator` runs as a persistent stdio JSON-line worker (`cas-elaborator`) holding the loaded `LeanCategories` environment across session cells.

### 4.1 Worker Request & Response (`CasElaborator` ↔ `cas_runtime`)

- **Request:**
  ```json
  {
    "op": "elaborate_cell",
    "cell_id": "cell-1",
    "context": [{"binding": "b0", "name": "X", "category": "...", "type_sig": "...", "refinements": []}],
    "source": "let X = (ℤ/4)^3\nassert |X| = 64"
  }
  ```
- **Response (`ok`):**
  ```json
  {
    "status": "ok",
    "program": {
      "bindings": [
        {"id": "b1", "name": "X", "kind": "let", "category": "cat.sets", "expr": {"op": "value", "descriptor": {...}}},
        {"id": "b2", "name": null, "kind": "call", "operation": "meth.cardinality", "input": "cat.sets", "args": {...}},
        {"id": "b3", "name": null, "kind": "assert_eq", "lhs": "b2", "rhs": {"op": "literal", "value": {"ctor": "finite", "args": [64]}}}
      ],
      "exports": [{"binding": "b1", "name": "X", "category": "cat.sets", "type_sig": "...", "refinements": []}]
    }
  }
  ```
- **Response (`error`):**
  ```json
  {"status": "error", "stratum": "elaboration" | "admission" | "ambiguous_route" | "syntax", "message": "..."}
  ```

### 4.2 Closed ANF Instruction Set (`cas_runtime`)

Every instruction in `program.bindings` is closed over earlier `BindingId`s (`b_i` with `i < k`):

| Instruction `op` | Semantics in `cas_runtime` |
| --- | --- |
| `value` | Bind pure structured descriptor / literal JSON without leaf I/O. |
| `formal_true` / `formal_false` | Record proposition settled formally by `CasElaborator` (`in`, `∈`, `⊆`, `proof(...)`, decidable Lean equality). |
| `call` | Dispatch `(operation, input, args)` to the leaf registered in `leaves.json` (substituting `$ref: b_i` handles); raise `NoImplementation` if unregistered. |
| `project` | Deterministically extract field/leg `index` from a structured cone, lift, or tuple handle at `b_i`. |
| `lift_sequence` | Execute `#obj`, `#hom`, `#forward`, `#backward` in order, threading the exact prefix of outputs into each stage. |
| `lambda` | Construct a session-scoped callable/symbolic arrow handle retaining captured `BindingId` environment. |
| `assert_eq` / `assert_bool` | Compare evaluated normal forms / truth values; abort cell and roll back staged bindings on mismatch. |

### 4.3 Cell Commit & Rollback Invariant

`cas_runtime` stages new `BindingId` handles in a cell-local transaction frame. Only if every instruction and assertion in the cell succeeds are `exports` committed to the session telescope; any `elaboration`, `admission`, `ambiguous_route`, `no_implementation`, `unavailable`, or `assertion_failed` error discards the staged frame and leaves prior session bindings intact.
