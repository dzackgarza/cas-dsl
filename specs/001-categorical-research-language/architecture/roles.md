# Roles

Formalization, core and leaves are written by different agents that see one
another only through published contracts (R40 to R42 and R54 of the
[requirements register](../../../docs/owner-requirements.md)). Three more roles
follow from this: someone writes the contract, someone writes the tests without
knowledge of the implementation (R43, R58), and someone combines the published
revisions. One task has one role and is one commit in one repository.

## 1. The six roles

| Role | Working area | Writes | Receives | Hands over |
| --- | --- | --- | --- | --- |
| formalization | lean-categories | the Lean library, its registry and its specifications | the catalogue items of the task, Mathlib, mathematical sources | a published revision with new registry rows, and the route report |
| contract | lean-cas-dsl-leaf-contracts; lean-categories as a built dependency | the contract library, the export in `api/`, the program `cas-peer`, the scenarios | the lean-categories revision | a published revision with obligations, routes and regions as data |
| leaf | lean-cas-dsl-leaves; `api/`, `docs/claims.md`, `python/`, `tests/scenarios/` and `README.md` of the contract; the built program `cas-peer` | backends, their tests in `tests/`, and the manifest `leaves.json` with its claims and its answers for open pairs of routes | the exported obligations, the pages of parallel routes in `api/routes/`, and the scenarios | a published revision and the output of `cas-peer audit` |
| test | cas-dsl without `CasElaborator/`; lean-categories as a built dependency; the built program `cas-elaborator`, to read and type statements | `tests/` and the programs that generate and check it | the catalogue items, the names of the Lean definitions for the proofs, the [language](../contracts/dsl.md) | a commit that becomes a tag `suite-*` |
| core | cas-dsl without `tests/`; the statements that its task names, the registers and the files of the green rows, copied from the suite tag to `.suite/`; the pinned leaf package and lean-categories in built form | `CasElaborator/` and the Lake files | the contract library, the registry interface | commits that make the named statements pass |
| integration | all repositories | pins, rows of `tests/green.txt`, release files, README sections, tags, the shared programs in `ai` and ai-review-ci | all published revisions | a fixed combination of revisions, and the deliverable of the milestone |

What each role does not see follows from the table. The leaf role has no file of
cas-dsl and no Lean source. The formalization role has neither the contract nor
the kernel. The core role has no source of a backend and no test beyond the named
statements. The test role has no kernel source, so a test cannot be written to fit
an implementation. The texts of a role's tasks do not describe what it cannot see.

**Each part is a black box for the others.** The core uses the leaf package only by
starting the programs that the pinned manifest names, and lean-categories only
through its built modules. No task of the core, test or integration role reads or
scans the source of a backend. The rules for the source of a backend are checked by
`check_leaf_rules.py`, a program of the leaves repository that the leaf role runs on
that repository. No acceptance command of another repository uses it. Running the
suite of cas-dsl with a leaf is a task of the integration role in cas-dsl. The leaves
repository runs the scenarios of the contract and its own tests only.

**Pins and pushes.** A part of a milestone changes a pin at most once, in its first
task, and the integration role does it. A core task changes a pin only if the new
revision does not compile with the kernel as it is; its `Paths:` then name the pin.
Commits are pushed at the end of a part and not after each task.

**The category catalogue is the exception, and every role may read it.** It is the
directory `specs/012-category-interfaces/items` of lean-categories. It states for
each category its objects, constructors, functors, operations and laws in
mathematical language, with the version in which each item is due. It contains no
Lean proof, no kernel detail and no engine. Each working area has a read-only copy
in `~/ws/<role>/catalogue`. All roles can therefore speak about `046.nth` and mean
the same functor. Only the formalization role changes the catalogue; the other
roles report a defect as described in section 4.

## 2. How a role is set up

The table of the roles is one file, `spec-kit/workflows/roles.toml` in the
repository `ai`. The programs beside it read it.

```console
$ python3 ~/ai/spec-kit/workflows/roles.py materialise --role core --task T197 --root ~/ws
$ python3 ~/ai/spec-kit/workflows/roles.py check --role core --root ~/ws
role core: cas-dsl ok (tests/ absent, push key cas-dsl-core)
role core: catalogue ok (read-only)
```

The first command creates `~/ws/<role>/` with sparse checkouts that leave the
excluded paths out, one remote for each, and `ROLE.md`, the instructions of the
role. The procedures of a role that belong to one repository, for example how a
statement is added to this suite, are in `docs/roles/<role>.md` of that repository.
`--source REPOSITORY=PATH` takes a repository from a local path, for every role.
`--peer FILE` gives the leaf role the program `cas-peer`; it is left out when the
pinned contract does not have this program yet. A worker is started in this
directory. It may use a language server for Lean
([quickstart.md](../quickstart.md)); no task requires one. Each of the five working roles has a
key of its own that can push to one repository only. The integration role uses the
owner's credentials.

## 3. How a role is enforced

- The role of a task is the line `Role:` of its record. The record is read in the
  state before the commit, so a commit cannot give itself another role. The commit
  message needs no extra line.
- `check_role_diff.py` compares the changed paths with the paths that the role may
  write. A commit that completes tasks of two roles is refused. A commit that
  completes no task has the default role of the repository. The program exists in
  the repository `ai` only, and the other repositories call it from there.
- The check runs in the commit step of the workflow, in the suite guard at each
  push, in the hourly watch for all four repositories, and in `just accept`. Only
  the first can be skipped. A skipped check is reported by the others.

Test and core work in the same repository with two keys. GitHub cannot limit a key
to a directory, so between these two roles the check on the commit is the
boundary. All repositories are public, so the absence of a file in a working area
prevents a mistake and no more.
[Protection of the suite](protection-and-audit.md) lists what is prevented and
what is detected.

## 4. When the contract is wrong or incomplete

A role can find that what it receives is not sufficient: a law of an obligation is
false, the exported form cannot carry a value, a fact about a construction is
missing, a region that a leaf needs is not published, or a catalogue item
contradicts another. The role does not work around the defect and does not look
into the other side's sources. It reports the defect.

A pair of parallel routes without a published answer is no defect for the author of
a leaf that offers the category. The author answers it in the manifest
([ambiguity.md](ambiguity.md#3-what-the-author-of-a-leaf-sees-and-answers)). Only an
isomorphism of the two routes that is not published is reported in this way, with
its components in words.

1. The role opens an issue in the repository that owns the defect:

   ```text
   contract-defect: <item id>: <one line>

   Observed: what happened, with the command and its output
   Expected by: the catalogue line, or the clause of the contract
   Smallest example: a statement, a manifest entry or a request
   Proposed row or text: the exact addition or correction
   ```

   The owner is lean-categories for a law, a form fact, a route or a catalogue
   item, the contract repository for the export or the protocol, and cas-dsl for
   the language or a test.
2. The role pauses its own run with `speckit-flow block` and names the issue. The
   time until `speckit-flow unblock` does not count as used
   ([budgets](budgets.md)).
3. The integration role turns the issue into a task of the owning repository. The
   task has the next free id, the role of the owner, a budget and an acceptance
   command, and stands before the reporting task in the order. When the correction
   needs a new export or a new pin, these are tasks as well.
4. When the correction is published, the reporting run continues with
   `speckit-flow unblock` and completes its task with the text that it had.

The answer to a report is the corrected contract. It is never an explanation of the
internals of the other side. A correction of a mathematical error in the
catalogue changes the affected statements by the withdrawal procedure of the
[suite](tests.md), section 7.

A report is also right when an implementation is only easier with another
contract. The owner then rejects it with a reason in the issue, and the role
continues with the contract as it is.
