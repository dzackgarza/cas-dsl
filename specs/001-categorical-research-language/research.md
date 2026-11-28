# Design Research

## Decisions and alternatives

- **Formal semantics / thin executor.** Use a persistent Lean worker with the actual
  upstream catalogue; execute closed ANF in Python. This preserves the approved
  reset's authority boundary and avoids compiling process I/O and handle management
  in Lean. Reject both the old monolithic interpreter and the prototype's printed
  declaration metadata and local name tables. The archived
  [worked model](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/specs/architecture.md)
  and [constitution](https://github.com/dzackgarza/lean-cas-dsl/blob/db211fb/.specify/memory/constitution.md)
  retain the mathematical source, including first-binding routes and explicit preferred
  route declarations (designation, not agreement).
- **One execution contract.** Use one instruction discriminant, exact operation and
  input-form address, actual selected arguments and an explicit execution profile.
  Runtime equality is not mathematical inference: equality is formally discharged
  or a declared computed predicate. Reject ordered candidate forms and guessed
  category/carrier IDs. The leaf manifest and SDK are owned by the released contract;
  the prototype's vendored SDK is not another owner.
- **One session publication point.** The worker owns persistent typed context states;
  the runtime holds an opaque context token alongside its handles. Elaborate from the
  committed token, stage a successor and publish the pair only after success.
  Reject independent mutable current-context pointers and reconstructing selections
  from printed type strings. This needs no distributed commit protocol.
- **One environment.** Use the current single shared Lean/Mathlib image closure from
  [sage#13](https://github.com/dzackgarza/sage/issues/13). The historical 4.33 pin and
  symlink into the archived integration worktree conflict with that requirement;
  exact compatible dependency revisions are obtained from the shared image during
  T001, not invented or frozen in a planning document.
- **Real vertical delivery.** Preserve the five approved slices, use existing engine
  routines (including sage-categories and sage-extensions), and fix gaps at their
  owner. Reject a complete generic-kernel gate, synthetic positive acceptance,
  agent credential isolation and forensic timing/log machinery. Standard Spec Kit
  organizes these requirements; it does not prescribe those rejected practices.

Sources: [successor #1](https://github.com/dzackgarza/cas-dsl/issues/1),
[Slice 1 audit and recovery](https://github.com/dzackgarza/cas-dsl/issues/2),
[initial architecture](https://github.com/dzackgarza/cas-dsl/blob/f11582e/SPEC.md).
