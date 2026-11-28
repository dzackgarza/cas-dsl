# cas-dsl

A categorical computer-algebra language for mathematical research, designed
to make existing computer algebra systems and mathematical libraries compose
through a common formal interface with minimal new code. Each leaf reuses
existing computational implementations first and is normally just thin
wiring to them. Leaves are completely language-agnostic. Mathematical growth
through categorical relationships and computational growth through independent
category implementations are separate. Results retain their selected structure
for reuse in subsequent work. The project does not implement another CAS.

**This repository is the one generic Lean kernel. A leaf is a category
implementation.** A computational operation is one port of that category;
an engine may realize several categories. The kernel consumes the mathematical
authority and the published typed leaf interface. It contains neither concrete
category definitions nor computational leaves. It owns the public session and
independent mathematical acceptance.

The [constitution](.specify/memory/constitution.md) fixes these responsibilities
and the development invariants for every feature, regardless of the current plan.

> Supersedes the archived [lean-cas-dsl](https://github.com/dzackgarza/lean-cas-dsl).
> The [roadmap](https://github.com/dzackgarza/cas-dsl/issues/1) owns delivery.

## Architecture

| Responsibility | Owner |
|---|---|
| Definitions, laws, interfaces, comparisons and formal obligations | [lean-categories](https://github.com/dzackgarza/lean-categories) (Lean) |
| Entire mathematical kernel: source reading, typed elaboration, route/realization selection, proof discharge, retained context | cas-dsl (Lean) |
| Language-neutral manifest, invocation, data and failure protocol | [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts) |
| Category leaves (each implements one versioned category interface) | [leaves](https://github.com/dzackgarza/lean-cas-dsl-leaves), in any language |
| I/O, opaque handles and session mechanics | Lean using the existing CasContract transport |

The kernel determines the complete mathematical question; a leaf computes its
selected obligations. The checked Lean runtime is usable without the surface
reader. The kernel is Lean, with statically typed shared contract machinery.
Leaves, including their adapters, can use any language and directly invoke
their engine's existing API. Engine libraries are leaf dependencies, not
kernel dependencies. Do not impose another host language on leaf authors.

Fix the literal DSL and its independent mathematical acceptance before
implementation. Establish and freeze the typed kernel–leaf contract with the
first real leaf. Develop the common kernel and successive versions of actual
categories concurrently. Every version specifies its formal prerequisites,
supported interface, real computational implementation and mathematical
acceptance. Surface elaboration uses the same checked runtime.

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
[Literal DSL](specs/001-categorical-research-language/contracts/dsl.md) ·
[Tasks](specs/001-categorical-research-language/tasks.md) ·
[Validation guide](specs/001-categorical-research-language/quickstart.md)

The current [category milestones](specs/001-categorical-research-language/category-versions.md)
start with finite symbolic Sets and Cardinals. The original mathematical
acceptance corpus remains unchanged.
