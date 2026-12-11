# cas-dsl

A categorical computer-algebra language for mathematical research. Use existing
CAS and mathematical libraries together: construct objects and maps, compute
answers, and compose the results through independently formalized categorical
interfaces. The aim is to expose existing computations with minimal new code.

Each leaf implements a category. It can use any suitable engine or combination
of engines, in their natural languages. One common Lean kernel determines
mathematical meaning, selects the actual declared computations and composes
their results. The [constitution](.specify/memory/constitution.md) defines
the purpose and architecture of every implementation.

> Supersedes the archived [lean-cas-dsl](https://github.com/dzackgarza/lean-cas-dsl).
> The [roadmap](https://github.com/dzackgarza/cas-dsl/issues/1) owns delivery.

**[History and architectural provenance](HISTORY.md)** — the original
lattice research, Sage implementations and Lean predecessors; why each
redesign occurred; CAP, CompilerForCAP and Catlab/GATlab research and
actual integration; which decisions survived. Includes the complete
recovered [historical evidence](docs/history-evidence.md) and
[topic/source index](docs/history-index.md).

## Architecture

| Responsibility | Owner |
|---|---|
| Definitions, laws, interfaces, comparisons and formal obligations | [lean-categories](https://github.com/dzackgarza/lean-categories) (Lean) |
| Entire mathematical kernel: source reading, typed elaboration, route/realization selection, proof discharge, retained context | cas-dsl (Lean) |
| Language-neutral manifest, invocation, data and failure protocol | [leaf contracts](https://github.com/dzackgarza/lean-cas-dsl-leaf-contracts) |
| Category leaves (each implements one versioned category interface) | [leaves](https://github.com/dzackgarza/lean-cas-dsl-leaves), in any language |
| I/O, opaque handles and session mechanics | Lean using the existing CasContract transport |

## Adding a category implementation

Read the accepted category interface from lean-categories and the corresponding
public contract. Import the existing engine and the released contract binding.
Connect the declared constructors, maps and operations to the native engine
calls; register the category version. The shared binding handles invocation,
data codecs and native-value lifetimes. The kernel supplies categorical
selection and composition for all registered implementations.

For example, use Sage's `Set(points)` and `S.cardinality()` to realize
finite-set construction and cardinality. The leaf returns the declared data;
the kernel retains the selected object and composes it with other categories.

## Development

Build a usable graph of concrete category implementations: finite sets and
maps with their actual predicate/cardinality interfaces; exact scalar and
algebraic parents and maps; ordinary modules, kernels, quotients and ideals;
then deeper algebraic, symbolic and formed mathematics. Develop these
interfaces together as the actual selected mathematical dependencies permit.
Recover the original spike's valid mathematics and language capabilities as
well as the complete independently specified successor workloads.

A category version defines supported domains, not a new category or a
restriction on the mathematical meaning of its operations. Each has its own
specification and research at the computational owner. Specify the literal
mathematical questions first; establish the public typed contract with the
first real category implementations. Develop the common checked Lean runtime
and its surface reader with those consumers. See the [mathematical scaffolding](specs/001-categorical-research-language/research.md#mathematical-scaffolding)
and [category-version milestones](specs/001-categorical-research-language/category-versions.md).

The replacement implementation is under development. Use the shared research
container and [validation guide](specs/001-categorical-research-language/quickstart.md).

## Specification and development

[Constitution](.specify/memory/constitution.md) ·
[Feature specification](specs/001-categorical-research-language/spec.md) ·
[Implementation plan](specs/001-categorical-research-language/plan.md) ·
[Execution contract](specs/001-categorical-research-language/contracts/execution.md) ·
[Literal DSL](specs/001-categorical-research-language/contracts/dsl.md) ·
[Tasks](specs/001-categorical-research-language/tasks.md) ·
[Validation guide](specs/001-categorical-research-language/quickstart.md)

Each category has its own [specification and engine research](https://github.com/dzackgarza/lean-cas-dsl-leaves/tree/main/specs).
The current [category milestones](specs/001-categorical-research-language/category-versions.md)
start with finite symbolic Sets and Cardinals. The original mathematical
acceptance corpus remains unchanged.
