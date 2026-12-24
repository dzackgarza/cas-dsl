# Architecture of the ecosystem

The documents in this directory describe how the parts of the project meet: the
formal repository lean-categories, the contract lean-cas-dsl-leaf-contracts, the
leaves lean-cas-dsl-leaves and the kernel cas-dsl. The binding rules are in the
[constitution](../../../.specify/memory/constitution.md); these documents fix
the forms, the algorithms and the mechanisms that realize them. The
[roadmap](../roadmap.md) names the milestone in which each of them is built.

| Document | Contents | Used by |
| --- | --- | --- |
| [contract-language.md](contract-language.md) | obligations, claims, regions, marks for work in progress, extensions, and the manifest of a leaf | formalization, contract, leaf |
| [residual.md](residual.md) | the computation of what no leaf covers, its transport along functors, and the audit reports | contract, core, integration |
| [ambiguity.md](ambiguity.md) | the report of parallel routes, what the author of a leaf sees and answers, the three answers, and what the kernel does with them | formalization, contract, leaf, core |
| [tests.md](tests.md) | the suite: files, generated statements, expected values, the states of a claim, and how the suite grows | test, core, integration |
| [protection-and-audit.md](protection-and-audit.md) | the mechanisms that keep the suite unchanged, their limits, and the tampering audit | integration |
| [roles.md](roles.md) | the six roles, their workspaces and credentials, and the report of a contract defect | all roles |
| [budgets.md](budgets.md) | how time is measured and what happens when a budget is passed | all roles |
| [statement-rules.md](statement-rules.md) | rules for a mathematical statement in the catalogue, the registry and the suite | formalization, test |

The language in which statements are written is defined in
[contracts/dsl.md](../contracts/dsl.md), and the commands that evaluate them in
[contracts/execution.md](../contracts/execution.md).
