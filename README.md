# cas-dsl

Categorically typed mathematical CAS language whose sole semantic authority is [`dzackgarza/lean-categories`](https://github.com/dzackgarza/lean-categories) and whose computations delegate across a one-way firewall to untrusted computational leaves ([`dzackgarza/lean-cas-dsl-leaves`](https://github.com/dzackgarza/lean-cas-dsl-leaves)).

> Supersedes the archived prototype [`dzackgarza/lean-cas-dsl`](https://github.com/dzackgarza/lean-cas-dsl). The [roadmap and active work](https://github.com/dzackgarza/cas-dsl/issues/1) supersede its milestone plan.

## Architecture

```text
  .cas source / Jupyter cell
              │
              ▼
    CasElaborator (Lean 4)  ◄── imports LeanCategories.Catalogue
    • ContextTelescope (BindingId → CheckedType + SelectedStructures)
    • Structural route & whole-family agreement resolution (C6)
    • Classifier refinements & closed admission/evaluation tactics
              │
              ▼  flat closed ANF JSON (BindingId-indexed)
      cas_runtime (Python)
    • Semantics-blind ANF VM (cell commit/rollback, occurrence identity)
    • Zero mathematical inference or carrier-class dispatch
              │
              ▼  cas_port protocol (cas-computation/2)
  lean-cas-dsl-leaves (Sage / GAP / Catlab / PARI / Singular)
```

## Quickstart

Inside `sage-research` (`ghcr.io/dzackgarza/sage:develop`) or via host wrappers:

```bash
just build
just test
```

See [`SPEC.md`](SPEC.md) for the mathematical execution model and ANF wire specification, and [`PLAN.md`](PLAN.md) for vertical slices and acceptance gates.
