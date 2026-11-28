# cas-dsl

A categorical computer-algebra language for mathematical research. Its purpose is
to make independently defined mathematical constructions, operations and their
compositions reusable across objects and computational engines. Adding mathematics
must extend the applicable interfaces through the categorical structure, not by
editing a second runtime hierarchy. Adding an engine must not change the mathematics.

This repository is the generic Lean kernel, not a repository of category-specific
implementations or computational leaves. It contains the independent acceptance
suite. Mathematics and computation are supplied by separate packages; the kernel
contains neither a sets subsystem nor an algebra subsystem.

> Supersedes the archived [lean-cas-dsl](https://github.com/dzackgarza/lean-cas-dsl).
> The [roadmap](https://github.com/dzackgarza/cas-dsl/issues/1) owns delivery.

## Architecture

| Responsibility | Owner |
|---|---|
| Definitions, laws, interfaces, comparisons and formal obligations | [lean-categories](https://github.com/dzackgarza/lean-categories) (Lean) |
| Entire mathematical kernel: source reading, typed elaboration, route/realization selection, proof discharge, retained context | cas-dsl (Lean) |
| Language-neutral manifest, invocation, data and failure protocol | [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts) |
| Algorithms and actual computational realizations | [leaves](https://github.com/dzackgarza/lean-cas-dsl-leaves), in any language |
| I/O, opaque handles and session mechanics | Generic host/bridge, only as needed |

The kernel determines the complete mathematical question; the leaf computes it.
There is no mathematical interpreter outside Lean and no required Python runtime.
A Python-based SageMath leaf, a native Rust leaf, or another executable can implement
the same contract without changes to the kernel. Engine-specific libraries belong
to leaves, not the core. See [constitution IV](.specify/memory/constitution.md#iv-the-kernel-is-lean-computational-leaves-are-language-agnostic)
and the [execution contract](specs/001-categorical-research-language/contracts/execution.md).

## Quickstart

Once the implementation exists, use `sage-research` (`ghcr.io/dzackgarza/sage:develop`) or the host wrappers:

```bash
just build
just test
```

## Specification and development

[Constitution](.specify/memory/constitution.md) ·
[Feature specification](specs/001-categorical-research-language/spec.md) ·
[Implementation plan](specs/001-categorical-research-language/plan.md) ·
[Execution contract](specs/001-categorical-research-language/contracts/execution.md) ·
[Tasks](specs/001-categorical-research-language/tasks.md) ·
[Validation guide](specs/001-categorical-research-language/quickstart.md)

Use the standard Spec Kit implement/converge workflow on the active feature,
starting with Slice 1. The rejected prototype is not the implementation baseline.
The original acceptance corpus, public-behavior requirements and mathematical
authority remain unchanged.
