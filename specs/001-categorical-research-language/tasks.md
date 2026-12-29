<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks for Categorical Mathematical Research Language (dzackgarza/cas-dsl#2)

- **Feature:** `001-categorical-research-language`
- **Workflow:** `owner-sdd`

## Milestone v1.2a: The first evaluation
- **Deliverable:** A command that reads a statement written before any kernel code, checks its meaning against the catalogue, has a real engine compute it through the contract and reports pass, false or a refusal.
- **Inspect:** `in a clean clone, `just setup`, then `just run tests/core/fin-cardinality.cas` prints `pass tests/core/fin-cardinality.cas`; the other commands and their output are in the section "Run it" of README.md`
- **Acceptance:** `just test-milestone v1.2a`
- **Budget:** 28h

### U01 (T194) — 4h [frontier]
Paths: justfile, lakefile.lean, .gitignore, leaves.pin, sage-image.pin, scripts/setup.sh, scripts/run_corpus.py, scripts/milestones/README.md
- [ ] T194 Bootstrap a clean clone and wire the corpus into the recipes. Role: integration. Agent: frontier. Proves: every later check runs from a clean clone with one command. Full text: [records/v1.2.md](records/v1.2.md), section T194. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: dzackgarza/ai-review-ci#589:T003, dzackgarza/lean-cas-dsl-leaves#11:T009)*
  - Acceptance: ```console
$ just setup | tail -1
setup ok
$ just run tests/session/implemented.cas
no kernel yet
$ python3 scripts/run_corpus.py --self-test
run_corpus self-test: 12 cases ok
$ readlink .leaves/current | diff - leaves.pin && echo same
same
$ grep -cE '^ghcr\.io/dzackgarza/sage@sha256:[0-9a-f]{64}$' sage-image.pin
1
$ find -L .leaves/current -name '*.py' | wc -l
0
$ just test-corpus
no kernel yet
```

`just --list` shows the seven recipes of item 2. `just test-commit` and `just test-push` exit with 0 on this commit. The first command was run in a clone made by `git clone https://github.com/dzackgarza/cas-dsl.git` with this commit applied and no `.lake/` or `.leaves/` directory.

### U02 (T195) — 3h [frontier]
Paths: scripts/check_corpus.py
- [ ] T195 Write the check of the sealed corpus. Role: integration. Agent: frontier. Proves: a published statement and its expected outcome cannot be edited unnoticed. Full text: [records/v1.2.md](records/v1.2.md), section T195. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T194)*
  - Acceptance: ```console
$ python3 scripts/check_corpus.py --self-test
corpus self-test: 13 cases ok
$ python3 scripts/check_corpus.py
corpus: not sealed
```

### U03 (T301) — 1h [open-standard]
Paths: tests/sealed.sha256, tests/expected.tsv, tests/green.txt, tests/withdrawn.tsv, tests/SUITE, tests/checked/Withdrawn.lean, tests/README.md
- [ ] T301 Seal the existing corpus and open its registers. Role: test. Agent: open-standard. Proves: the independent questions are fixed before any implementation reads them. Full text: [records/v1.2.md](records/v1.2.md), section T301. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T195)*
  - Acceptance: At the root of the repository:
```console
$ python3 - <<'PY'
import hashlib
from pathlib import Path

lines = Path("tests/sealed.sha256").read_text().splitlines()
paths = [line[66:] for line in lines]
assert len(lines) == 207 and paths == sorted(paths) and len(set(paths)) == 207
assert all(line == f"{hashlib.sha256(Path(path).read_bytes()).hexdigest()}  {path}" for line, path in zip(lines, paths))
assert sum(path.endswith(".cas") for path in paths) == 205
assert set(paths) - {path for path in paths if path.endswith(".cas")} == {"tests/session/empty-leaves.json", "tests/spike/README.md"}
registers = {
    "expected.tsv": "# FILE\tOUTCOME\tLEAVES\tAFTER\n",
    "green.txt": "# FILE\tLEAVES\tAFTER, in sections that begin with a milestone number\n",
    "withdrawn.tsv": "# FILE\tREASON\tREPLACEMENT\tLEAN\n",
    "SUITE": "1.0\n",
}
for name, text in registers.items():
    assert Path("tests", name).read_text() == text, name
print("accepted")
PY
accepted
$ sha256sum tests/README.md tests/checked/Withdrawn.lean
aefcd5856f71917e571d6733b3338263966eae32af3058f4542f318f5fc78580  tests/README.md
254b293658413b15fdce60734077ed80029f8d4e82b31aa37a73519cae779a8c  tests/checked/Withdrawn.lean
$ python3 scripts/check_corpus.py
corpus: 207 sealed, 0 expected rows, 0 green rows ok
$ lake env lean tests/checked/Withdrawn.lean; echo $?
0
```
The check with `check_corpus.py` needs T195, and the last one the build of the pinned lean-categories.

### U04 (T196) — 1h [open-standard]
Paths: tests/core/fin-cardinality.cas, tests/core/fin-cardinality-false.cas, tests/sealed.sha256, tests/expected.tsv
- [ ] T196 State the cardinality of the standard finite sets. Role: test. Items: `005.cardinality`. Agent: open-standard. Proves: the expected outcomes of the first evaluation exist before the kernel. Full text: [records/v1.2.md](records/v1.2.md), section T196. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T301)*
  - Acceptance: At the root of the repository:
```console
$ sha256sum tests/core/fin-cardinality.cas tests/core/fin-cardinality-false.cas
0163550ffb58cd07de6e36888eafe571539c82c1dffa29046ac7daec22c20538  tests/core/fin-cardinality.cas
bbab14470993b90c786e73a06685579f03dec8ee564103d5e13fcb86782fb2a8  tests/core/fin-cardinality-false.cas
$ python3 scripts/check_corpus.py
corpus: 209 sealed, 4 expected rows, 0 green rows ok
```

### U05 (T300) — 3h [frontier]
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/005.cardinality.family.toml, tests/generated/005.cardinality/0.cas, tests/generated/005.cardinality/1.cas, tests/generated/005.cardinality/2.cas, tests/expected.tsv, tests/sealed.sha256
- [ ] T300 Generate cardinality statements from a family. Role: test. Items: `005.cardinality`. Agent: frontier. Proves: statements with values that no implementer has seen can be added at any time. Full text: [records/v1.2.md](records/v1.2.md), section T300. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T196)*
  - Acceptance: ```console
$ just test-file scripts/suite_generate.py
suite_generate self-test: 5 cases ok
$ just suite-regenerate --check
families 1  files 3  unchanged 3
$ sha256sum tests/generated/005.cardinality/*.cas | cut -c1-64
7dfc3a0bcfc4128e979abb2aa6d86864d88ad172921673fb901d729b102d8df4
770c134af336893bbb7d97d76bb025abf28931de9e58ff1ba19e29be9a99d7a9
108d897d00e9cafeb4263f22d9d45ff354e43a35b079d9e838ab55222a846e0b
$ python3 scripts/check_corpus.py
corpus: 213 sealed, 10 expected rows, 0 green rows ok
```

### U06 (T556) — 1h [frontier]
Paths: AxiomAudit.lean, lakefile.lean, scripts/check_kernel_generic.py
- [ ] T556 Write the checks that judge the kernel. Role: integration. Agent: frontier. Proves: the author of the kernel does not write the checks that judge it. Full text: [records/v1.2.md](records/v1.2.md), section T556. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T300)*
  - Acceptance: ```console
$ just test-file scripts/check_kernel_generic.py
kernel_generic self-test: 6 cases ok
$ python3 scripts/check_kernel_generic.py | tail -1
kernel is generic: 0 files
```

### U07 (T197) — 1h [frontier]
Paths: CasElaborator.lean, CasElaborator/Outcome.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Surface.lean, lakefile.lean, lake-manifest.json
- [ ] T197 Load the registry and look up objects and methods by name. Role: core. Items: `005.cardinality`. Agent: frontier. Proves: the kernel takes names and meanings from the published catalogue and from nowhere else. Full text: [records/v1.2.md](records/v1.2.md), section T197. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T556)*
  - Acceptance: ```console
$ just _in-image lake build CasElaborator AxiomAudit; echo $?
...
0
$ python3 scripts/check_kernel_generic.py | tail -1
kernel is generic: 5 files
```

### U08 (T198) — 4h [frontier]
Paths: CasElaborator.lean, CasElaborator/Syntax.lean, CasElaborator/Main.lean
- [ ] T198 Parse the statements of the first tests. Role: core. Agent: frontier. Proves: the kernel reads the independently written files themselves. Full text: [records/v1.2.md](records/v1.2.md), section T198. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T197)*
  - Acceptance: In the checkout of the core role the paths begin with `.suite/`; the lines are then the same with that prefix.

```console
$ just _in-image lake build cas-elaborator; echo $?
...
0
$ just _in-image lake env .lake/build/bin/cas-elaborator parse tests/core/fin-cardinality.cas tests/session/implemented.cas tests/generated/005.cardinality/0.cas; echo $?
parsed tests/core/fin-cardinality.cas
parsed tests/session/implemented.cas
parsed tests/generated/005.cardinality/0.cas
0
$ just _in-image lake env .lake/build/bin/cas-elaborator parse tests/session/object-discovery-inert.cas; echo $?
refused malformed tests/session/object-discovery-inert.cas:1
1
```

The last file begins with `let R5 := ZMod(5) in CommutativeRings`; a later milestone reads that form. `python3 scripts/check_kernel_generic.py` ends with `kernel is generic: 7 files`.

### U09 (T199) — 4h [frontier]
Paths: CasElaborator.lean, CasElaborator/Checked.lean, CasElaborator/Elaboration.lean, CasElaborator/Main.lean
- [ ] T199 Check the meaning of a statement against the catalogue. Role: core. Items: `005.cardinality`. Agent: frontier. Proves: a statement has a checked meaning before any engine exists. Full text: [records/v1.2.md](records/v1.2.md), section T199. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T198)*
  - Acceptance: ```console
$ just _in-image lake env .lake/build/bin/cas-elaborator check tests/core/fin-cardinality.cas tests/core/fin-cardinality-false.cas tests/session/implemented.cas; echo $?
checked tests/core/fin-cardinality.cas
checked tests/core/fin-cardinality-false.cas
checked tests/session/implemented.cas
0
```

Four files in `.tmp/`, which Git ignores, each with the one line shown, give these lines:

| Text | Output of `check` |
| --- | --- |
| `assert \|Nope(3)\| = 3` | `refused invalid .tmp/a.cas:1` |
| `assert \|Fin(3, 4)\| = 3` | `refused invalid .tmp/b.cas:1` |
| `assert Fin(3) = 3` | `refused invalid .tmp/c.cas:1` |
| `assert Fin(3) = Fin(3)` | `refused noImplementation .tmp/d.cas:1` |

`python3 scripts/check_kernel_generic.py` ends with `kernel is generic: 9 files`.

### U10 (T200) — 4h [frontier]
Paths: CasElaborator.lean, CasElaborator/Invocation.lean, CasElaborator/Runtime.lean, CasElaborator/Main.lean
- [ ] T200 Compute through a leaf and compare. Role: core. Items: `005.cardinality`. Agent: frontier. Proves: a real engine answers a checked statement through the published contract. Full text: [records/v1.2.md](records/v1.2.md), section T200. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T199, dzackgarza/lean-cas-dsl-leaves#11:T009)*
  - Acceptance: ```console
$ just test-file tests/core/fin-cardinality.cas
ok tests/core/fin-cardinality.cas [default]
ok tests/core/fin-cardinality.cas [tests/session/empty-leaves.json]
$ just test-file tests/core/fin-cardinality-false.cas
ok tests/core/fin-cardinality-false.cas [default]
$ just test-file tests/session/implemented.cas
ok tests/session/implemented.cas [default]
$ just test-file tests/generated/005.cardinality/0.cas
ok tests/generated/005.cardinality/0.cas [default]
ok tests/generated/005.cardinality/0.cas [tests/session/empty-leaves.json]
```

The files for the seeds 1 and 2 give the two corresponding lines. `just run --leaves .tmp/none.json tests/core/fin-cardinality.cas`, with a manifest that does not exist, prints `refused unavailable tests/core/fin-cardinality.cas:1`. `python3 scripts/check_kernel_generic.py` ends with `kernel is generic: 11 files`, and `just _in-image lake build AxiomAudit` exits with 0.

### U11 (T201) — 2h [weaker]
Paths: tests/green.txt, README.md, .github/workflows/ci.yml, .github/workflows/suite-guard.yml, scripts/milestones/v1.2a.txt
- [ ] T201 Close the milestone with its rows, instructions and CI. Role: integration. Items: `005.cardinality`. Agent: weaker. Proves: the first evaluation holds from a clean clone and is protected from now on. Full text: [records/v1.2.md](records/v1.2.md), section T201. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T200, dzackgarza/ai-review-ci#589:T004)*
  - Acceptance: ```console
$ just test-milestone v1.2a
corpus 10 rows  ok 10  mismatch 0
ok just run tests/core/fin-cardinality.cas
ok just run tests/core/fin-cardinality-false.cas
ok just run --leaves tests/session/empty-leaves.json tests/core/fin-cardinality.cas
ok just suite-regenerate --check
milestone v1.2a holds
$ python3 scripts/check_corpus.py
corpus: 213 sealed, 10 expected rows, 10 green rows ok
$ just test-push; echo $?
...
0
```

After the push both workflows end with success.

## Milestone v1.2b: The plan is checked at every push
- **Deliverable:** A recipe, also part of the push tier, that checks the task documents of the project as one plan and refuses a stale list of tasks in `workflow.md`.
- **Inspect:** ``just check-plan ..` in a directory that holds the checkouts of all repositories prints one line for each version and repository and ends with `0 findings`; `specs/001-categorical-research-language/workflow.md` lists the tasks of `tasks.md``
- **Acceptance:** `just test-milestone v1.2b`
- **Budget:** 3h

### U12 (T557) — 1h [open-standard]
Paths: scripts/check_plan.py, scripts/test_check_plan.py
- [ ] T557 Judge an exemption only when the repository of its task is given. Role: integration. Agent: open-standard. Proves: the plan check of this repository alone reports no false finding. Full text: [records/v1.2.md](records/v1.2.md), section T557. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2.
  - Acceptance: At the root of the repository:
```console
$ uv run --with pytest python -m pytest -q -p no:cacheprovider scripts/test_check_plan.py -k absent_repository | tail -1 | grep -oE '^[0-9]+ (passed|failed)'
1 passed
$ uv run --with pytest python -m pytest -q -p no:cacheprovider scripts/test_check_plan.py > /dev/null; echo $?
0
$ python3 scripts/check_plan.py --repo cas-dsl=. | grep -c '^finding: test-exemptions.tsv'
0
$ just test-commit; echo $?
...
0
```
The new test fails before the change of the program.

### U13 (T558) — 1h [open-high]
Paths: justfile
- [ ] T558 Check the plan with one recipe. Role: integration. Agent: open-high. Proves: one command checks the plan of this repository, or of all repositories. Full text: [records/v1.2.md](records/v1.2.md), section T558. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T557)*
  - Acceptance: At the root of the repository:
```console
$ python3 - <<'PY'
import os, subprocess, tempfile
from pathlib import Path

NAMES = "lean-categories", "lean-cas-dsl-leaf-contracts", "lean-cas-dsl-leaves", "ai", "ai-review-ci"


def run(*arguments, **environment):
    done = subprocess.run(["just", "check-plan", *arguments], capture_output=True, text=True, env=dict(os.environ, **environment))
    return done.returncode, done.stdout, done.stderr


status, output, _ = run()
plain = subprocess.run(["python3", "scripts/check_plan.py", "--repo", "cas-dsl=."], capture_output=True, text=True)
assert (status, output) == (plain.returncode, plain.stdout) and output.endswith(", 0 findings\n"), output[-300:]
with tempfile.TemporaryDirectory() as directory:
    base = Path(directory) / "two words"
    for count, name in enumerate(NAMES):
        base.mkdir(exist_ok=True)
        status, output, error = run(str(base))
        assert status == 1 and output == "", (name, status, output)
        assert f"check-plan: no checkout {base}/{name}" in error.splitlines(), error
        (base / name).mkdir()
    flow = base / "ai/spec-kit/workflows/formal"
    flow.mkdir(parents=True)
    tools = Path(directory) / "tools"
    tools.mkdir()
    for name, text in [("lake", '#!/bin/sh\necho "lake $* in $PWD" >> "$CALLS"\nexit "$FAIL"\n'),
                       ("python3", '#!/bin/sh\nfor a in "$@"; do echo "$a" >> "$CALLS"; done\necho checked\nexit 1\n')]:
        (tools / name).write_text(text)
        (tools / name).chmod(0o755)
    calls = Path(directory) / "calls"
    environment = {"PATH": f"{tools}:{os.environ['PATH']}", "CALLS": str(calls)}
    status, output, _ = run(str(base), FAIL="0", **environment)
    assert (status, output) == (1, "checked\n"), (status, output)
    expected = [f"lake build flow in {flow}", "scripts/check_plan.py", "--repo", "cas-dsl=."]
    for name in NAMES:
        expected += ["--repo", f"{name}={base}/{name}"]
    assert calls.read_text().splitlines() == expected, calls.read_text()
    calls.unlink()
    status, output, _ = run(str(base), FAIL="3", **environment)
    assert status != 0 and output == "" and len(calls.read_text().splitlines()) == 1
print("accepted")
PY
accepted
$ just test-commit; echo $?
...
0
```
The test puts a program with the name `lake` and one with the name `python3` before the actual ones and needs no Lean build and no other repository.

### U14 (T302) — 1h [weaker]
Paths: justfile, scripts/milestones/v1.2b.txt, specs/001-categorical-research-language/workflow.md
- [ ] T302 Check the plan and its derived view in the push tier. Role: integration. Agent: weaker. Proves: a task that is too large, a cycle or a missing prerequisite is refused before it is published. Full text: [records/v1.2.md](records/v1.2.md), section T302. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T201, T557, T558)*
  - Acceptance: ```console
$ just check-plan | tail -1
<d> documents, <t> tasks, 0 findings
$ uv run --with pytest python -m pytest -q -p no:cacheprovider scripts/test_check_plan.py | tail -1 | grep -oE 'passed|failed|error'
passed
$ just test-milestone v1.2b | tail -1
milestone v1.2b holds
```

An uncommitted change of one title in the tables of `workflow.md` makes `just _check-plan-push` exit with 1.

## Milestone v1.4a: Statements about finite sets and maps, before the kernel can evaluate them
- **Deliverable:** Sealed statements about composition, identities, sums and products of finite sets, with proofs of their values in Lean, published before any implementation of them.
- **Inspect:** ``tests/core-transport/maps.cas` states among other things which map the composite of a 3-cycle and a transposition is; `just test-file tests/checked/CoreMaps.lean` checks the proof of each assertion. A reader can compute the composite by hand and judge whether the statements say what a sum and a product should satisfy`
- **Acceptance:** `just test-ci`
- **Budget:** 7h

### U15 (T202) — 2h [frontier]
Paths: tests/core-transport/maps.cas, tests/core-transport/maps-labels.cas, tests/core-transport/sums.cas, tests/core-transport/products.cas, tests/core-transport/refused/compose-endpoint-mismatch.cas, tests/core-transport/refused/map-value-outside.cas, tests/checked/CoreMaps.lean, tests/expected.tsv, tests/sealed.sha256
- [ ] T202 State equations between finite maps, sums and products. Role: test. Items: `001.finite-set`, `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`, `001.product`, `001.coproduct`, `005.cardinality`. Agent: frontier. Proves: the expected values of maps, sums and products are fixed before the kernel reads them. Full text: [records/v1.4.md](records/v1.4.md), section T202. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T302, dzackgarza/lean-categories#264:T011)*
  - Acceptance: ```console
$ sha256sum --check --quiet tests/sealed.sha256; echo $?
0
$ python3 scripts/check_corpus.py
corpus: 219 sealed, 18 expected rows, 10 green rows ok
$ just test-file tests/checked/CoreMaps.lean; echo $?
0
```

The hashes of the six files are those listed in [statements/v1.4.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/statements/v1.4.md).

### U16 (T303) — 3h [frontier]
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/001.map.family.toml, tests/families/001.compose.family.toml, tests/families/001.identity.family.toml, tests/families/001.product.family.toml, tests/families/001.coproduct.family.toml, tests/families/001.equal-maps.family.toml, tests/generated/001.map/0.cas, tests/generated/001.map/1.cas, tests/generated/001.map/2.cas, tests/generated/001.compose/0.cas, tests/generated/001.compose/1.cas, tests/generated/001.compose/2.cas, tests/generated/001.identity/0.cas, tests/generated/001.identity/1.cas, tests/generated/001.identity/2.cas, tests/generated/001.product/0.cas, tests/generated/001.product/1.cas, tests/generated/001.product/2.cas, tests/generated/001.coproduct/0.cas, tests/generated/001.coproduct/1.cas, tests/generated/001.coproduct/2.cas, tests/generated/001.equal-maps/0.cas, tests/generated/001.equal-maps/1.cas, tests/generated/001.equal-maps/2.cas, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
- [ ] T303 Generate statements about finite maps, sums and products. Role: test. Items: `001.map`, `001.compose`, `001.identity`, `001.product`, `001.coproduct`, `001.equal-maps`. Agent: frontier. Proves: the laws of maps, sums and products are tested on data that no implementer has seen. Full text: [records/v1.4.md](records/v1.4.md), section T303. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T202)*
  - Acceptance: ```console
$ just test-file scripts/suite_generate.py
suite_generate self-test: 7 cases ok
$ just suite-regenerate --check
families 7  files 21  unchanged 21
$ python3 scripts/check_corpus.py
corpus: 243 sealed, 54 expected rows, 10 green rows ok
```

The hashes of the 18 new generated files are those listed in [statements/v1.4.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/statements/v1.4.md).

### U17 (T334) — 2h [weaker]
Paths: docs/roles/test.md, docs/roles/core.md, docs/roles/integration.md, justfile
- [ ] T334 Set up the working areas of the kernel and test roles. Role: integration. Agent: weaker. Proves: the kernel is written in a checkout that does not contain the test suite, after the statements are published. Full text: [records/v1.4.md](records/v1.4.md), section T334. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T303, dzackgarza/ai#201:T004, dzackgarza/ai#201:T005)*
  - Acceptance: ```console
$ python3 ~/ai/spec-kit/workflows/roles.py check --role core --root ~/ws; echo $?
role core: cas-dsl ok (tests/ absent, push key cas-dsl-core)
role core: catalogue ok (read-only)
0
$ python3 ~/ai/spec-kit/workflows/roles.py check --role test --root ~/ws; echo $?
role test: cas-dsl ok (CasElaborator/ absent, push key cas-dsl-test)
role test: catalogue ok (read-only)
0
$ ls ~/ws/core/cas-dsl/.suite/tests
core  expected.tsv  generated  green.txt  session
```

`head -1 ~/ws/core/ROLE.md` prints the first line of `docs/roles/core.md`. In a scratch clone, a staged change of `tests/x.cas` together with the checked box of T203 makes `python3 ~/ai/spec-kit/workflows/check_role_diff.py --staged` exit with 1 and the line `role core may not change tests/x.cas`.

## Milestone v1.4b: Finite sets and maps through the contract
- **Deliverable:** Statements about finite sets, their maps, sums and products run against a Sage leaf, and one command evaluates the published test suite instead of the working tree.
- **Inspect:** ``just run tests/core-transport/maps.cas tests/core-transport/sums.cas` prints a `pass` line for each file; `just run tests/core-transport/refused/compose-endpoint-mismatch.cas` refuses to compose two maps that do not meet, at line 3; `just accept` prints one line for each file of the suite and ends with `result: CONSISTENT``
- **Acceptance:** `just accept`
- **Budget:** 29h

### U18 (T203) — 3h [frontier]
Paths: lean-toolchain, lakefile.lean, lake-manifest.json, leaves.pin, justfile, CasElaborator/Invocation.lean, CasElaborator/Outcome.lean
- [ ] T203 Move the kernel to the published registry, contract and leaves. Role: core. Items: `005.cardinality`. Agent: frontier. Proves: the first statements hold unchanged after a change of the formal library, the contract and the leaves. Full text: [records/v1.4.md](records/v1.4.md), section T203. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T334, dzackgarza/lean-categories#264:T011, dzackgarza/lean-cas-dsl-leaf-contracts#16:T010, dzackgarza/lean-cas-dsl-leaves#11:T002)*
  - Acceptance: ```console
$ just test-file tests/core/fin-cardinality.cas
ok tests/core/fin-cardinality.cas [default]
ok tests/core/fin-cardinality.cas [tests/session/empty-leaves.json]
$ just test-corpus
corpus 10 rows  ok 10  mismatch 0
$ just core-conformance
core conformance: 1 scenario ok
$ just _in-image lake build CasElaborator AxiomAudit; echo $?
...
0
$ diff lean-toolchain .lake/packages/lean_categories/lean-toolchain; echo $?
0
```

### U19 (T204) — 3h [frontier]
Paths: CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean
- [ ] T204 Parse sets, graphs, composition and tests with several statements. Role: core. Agent: frontier. Proves: the kernel reads the statements about maps as they were written. Full text: [records/v1.4.md](records/v1.4.md), section T204. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T203)*
  - Acceptance: ```console
$ just _in-image lake env .lake/build/bin/cas-elaborator parse tests/core-transport/maps.cas tests/core-transport/maps-labels.cas tests/core-transport/refused/compose-endpoint-mismatch.cas tests/generated/001.compose/0.cas tests/generated/001.equal-maps/0.cas; echo $?
parsed tests/core-transport/maps.cas
parsed tests/core-transport/maps-labels.cas
parsed tests/core-transport/refused/compose-endpoint-mismatch.cas
parsed tests/generated/001.compose/0.cas
parsed tests/generated/001.equal-maps/0.cas
0
$ just test-corpus
corpus 10 rows  ok 10  mismatch 0
```

### U20 (T205) — 4h [frontier]
Paths: CasElaborator/Checked.lean, CasElaborator/Elaboration.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Surface.lean, CasElaborator/Invocation.lean, CasElaborator/Runtime.lean
- [ ] T205 Check sets, elements and maps against their declarations. Role: core. Items: `001.finite-set`, `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`. Agent: frontier. Proves: a wrong endpoint is found with no leaf running. Full text: [records/v1.4.md](records/v1.4.md), section T205. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T204)*
  - Acceptance: ```console
$ just _in-image lake env .lake/build/bin/cas-elaborator check tests/core-transport/maps.cas tests/core-transport/maps-labels.cas tests/generated/001.compose/0.cas; echo $?
checked tests/core-transport/maps.cas
checked tests/core-transport/maps-labels.cas
checked tests/generated/001.compose/0.cas
0
$ just test-file tests/core-transport/refused/compose-endpoint-mismatch.cas
ok tests/core-transport/refused/compose-endpoint-mismatch.cas [default]
ok tests/core-transport/refused/compose-endpoint-mismatch.cas [tests/session/empty-leaves.json]
$ just test-file tests/core-transport/refused/map-value-outside.cas
ok tests/core-transport/refused/map-value-outside.cas [default]
ok tests/core-transport/refused/map-value-outside.cas [tests/session/empty-leaves.json]
$ just test-corpus
corpus 10 rows  ok 10  mismatch 0
```

`check` on `refused/compose-endpoint-mismatch.cas` prints the class `invalid` and the line 3. Four files in `.tmp/` with these texts give the shown output:

| Text | Output of `check` |
| --- | --- |
| `let f := {0 ↦ 0} : (Fin(2) in Sets) → (Fin(1) in Sets)` | `refused invalid .tmp/a.cas:1` (1 has no value) |
| `let f := {0 ↦ 0, 0 ↦ 0} : (Fin(1) in Sets) → (Fin(1) in Sets)` | `refused invalid .tmp/b.cas:1` (0 occurs twice) |
| `let f := {} : (Fin(0) in Sets) → (Fin(0) in Sets)` | `checked .tmp/c.cas` |
| `assert 2 in (Fin(2) in Sets) = 1 in (Fin(2) in Sets)` | `refused invalid .tmp/d.cas:1` (2 is not an element) |

### U21 (T206) — 4h [frontier]
Paths: CasElaborator/Runtime.lean, CasElaborator/Invocation.lean, CasElaborator/Main.lean
- [ ] T206 Evaluate every checked term by one recursion. Role: core. Items: `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`. Agent: frontier. Proves: a map that a leaf returned is composed, applied and compared by later calls. Full text: [records/v1.4.md](records/v1.4.md), section T206. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T205)*
  - Acceptance: ```console
$ just test-file tests/core-transport/maps.cas
ok tests/core-transport/maps.cas [default]
$ just test-file tests/core-transport/maps-labels.cas
ok tests/core-transport/maps-labels.cas [default]
$ just test-file tests/generated/001.compose/0.cas
ok tests/generated/001.compose/0.cas [default]
ok tests/generated/001.compose/0.cas [tests/session/empty-leaves.json]
$ just test-corpus
corpus 10 rows  ok 10  mismatch 0
$ just run --trace .tmp/trace.tsv tests/core-transport/maps.cas
pass tests/core-transport/maps.cas
$ cut -f1 .tmp/trace.tsv | grep -c compose
<a positive number>
```

The other eleven generated files that this record names give their two `ok` lines. A file in `.tmp/` with the two lines `let f := {0 ↦ 1} : (Fin(1) in Sets) → (Fin(2) in Sets)` and `assert f(0) = 0 in (Fin(2) in Sets)` gives `false .tmp/e.cas:2`.

### U22 (T160) — 4h [frontier]
Paths: CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Checked.lean
- [ ] T160 Read parameters, endpoints and equations from the declarations. Role: core. Items: `001.product`, `001.coproduct`, `062.pointed-set`, `002.iso`. Agent: frontier. Proves: a construction that is added to the registry needs no kernel code. Full text: [records/v1.4.md](records/v1.4.md), section T160. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T206)*
  - Acceptance: ```console
$ just test-file CasElaborator/CatalogueTests.lean; echo $?
...
0
$ python3 scripts/check_kernel_generic.py
kernel is generic: 11 files
$ just test-corpus
corpus 10 rows  ok 10  mismatch 0
```

### U23 (T208) — 3h [frontier]
Paths: CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean, CasElaborator/Checked.lean, CasElaborator/Surface.lean
- [ ] T208 Check constructor applications and method calls. Role: core. Items: `062.pointed-set`, `062.point`, `002.iso`. Agent: frontier. Proves: a wrong argument of a declared constructor is refused before any leaf is called. Full text: [records/v1.4.md](records/v1.4.md), section T208. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T160)*
  - Acceptance: ```console
$ just _in-image lake env .lake/build/bin/cas-elaborator parse tests/core-transport/sums.cas tests/core-transport/products.cas; echo $?
parsed tests/core-transport/sums.cas
parsed tests/core-transport/products.cas
0
$ just _in-image lake env .lake/build/bin/cas-elaborator check tests/spike/negative/core-inverse-endpoints.cas; echo $?
refused invalid tests/spike/negative/core-inverse-endpoints.cas:6
1
$ just test-corpus
corpus 10 rows  ok 10  mismatch 0
```

Files in `.tmp/` that begin with `let X := Fin(2) in Sets`, `let O := Fin(1) in Sets`, `let x := {0 ↦ 1} : O → X` and have this fourth line give the shown output of `check`:

| Fourth line | Output of `check` |
| --- | --- |
| `let P := PointedSet(X, x)` | `checked .tmp/f.cas` |
| `let P := PointedSet(X)` | `refused invalid .tmp/g.cas:4` (one argument is missing) |
| `let P := PointedSet(O, x)` | `refused invalid .tmp/h.cas:4` (x has another target) |
| `let y := PointedSet(X, x).structure() ∘ id(O)` | `checked .tmp/i.cas` |
| `let y := X.structure()` | `refused invalid .tmp/j.cas:4` (a set has no chosen point) |

### U24 (T213) — 3h [frontier]
Paths: CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Elaboration.lean, CasElaborator/Checked.lean, CasElaborator/Runtime.lean
- [ ] T213 Evaluate sums and products from their universal property. Role: core. Items: `001.product`, `001.coproduct`, `005.cardinality`. Agent: frontier. Proves: a declared limit or colimit is usable from its registry row alone. Full text: [records/v1.4.md](records/v1.4.md), section T213. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T208)*
  - Acceptance: ```console
$ just test-file tests/core-transport/sums.cas
ok tests/core-transport/sums.cas [default]
$ just test-file tests/core-transport/products.cas
ok tests/core-transport/products.cas [default]
$ just test-file tests/generated/001.coproduct/0.cas
ok tests/generated/001.coproduct/0.cas [default]
ok tests/generated/001.coproduct/0.cas [tests/session/empty-leaves.json]
$ python3 scripts/check_kernel_generic.py
kernel is generic: 11 files
$ just test-corpus
corpus 10 rows  ok 10  mismatch 0
```

The other five generated files that this record names give their two `ok` lines.

### U25 (T332) — 4h [frontier]
Paths: scripts/accept.py, justfile
- [ ] T332 Run the suite of the latest tag instead of the working tree. Role: integration. Agent: frontier. Proves: a changed test in the working tree has no influence on acceptance. Full text: [records/v1.4.md](records/v1.4.md), section T332. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T213)*
  - Acceptance: ```console
$ just test-file scripts/accept.py
accept self-test: 10 cases ok
$ just accept > .tmp/first; tail -1 .tmp/first
result: CONSISTENT
$ echo x >> tests/core/fin-cardinality.cas; just accept | diff - .tmp/first && echo same; git checkout tests/core/fin-cardinality.cas
same
```

`just accept --leaves .tmp/none.json`, with the text `{"backends": [], "registrations": []}` in that file, prints a `gap` line for each file whose expected outcome is `pass` under the default manifest, and ends with `result: CONSISTENT`.

### U26 (T162) — 1h [weaker]
Paths: tests/green.txt, scripts/milestones/v1.4b.txt, README.md
- [ ] T162 Close the milestone with its rows and instructions. Role: integration. Items: `001.map`, `001.compose`, `001.identity`, `001.product`, `001.coproduct`, `001.equal-maps`. Agent: weaker. Proves: the statements about finite maps hold from now on at every push. Full text: [records/v1.4.md](records/v1.4.md), section T162. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b. *(after: T332)*
  - Acceptance: ```console
$ just test-milestone v1.4b | tail -1
milestone v1.4b holds
$ python3 scripts/check_corpus.py
corpus: 243 sealed, 54 expected rows, 54 green rows ok
$ just accept | tail -1
result: CONSISTENT
$ just test-push; echo $?
...
0
```

After the push the workflows `CI` and `Suite guard` end with success.

## Milestone v1.5a: Statements about pointed sets, before the kernel can evaluate them
- **Deliverable:** Sealed statements about sets with a chosen point and the maps between them, with proofs of their values in Lean, published before any implementation of them.
- **Inspect:** ``tests/core-transport/pointed.cas` has two pointed sets on the same set {0, 1}, with the points 0 and 1; the statements say that they are different objects with one underlying set, that the exchange of 0 and 1 is a map between them, and that the identity is none. `just test-file tests/checked/CoreInterfaces.lean` checks the proofs. A reader can judge whether this is the intended meaning of a pointed set`
- **Acceptance:** `just test-ci`
- **Budget:** 4h

### U27 (T207) — 2h [frontier]
Paths: tests/core-transport/pointed.cas, tests/core-transport/refused/empty-has-no-point.cas, tests/core-transport/refused/point-of-other-set.cas, tests/checked/CoreInterfaces.lean, tests/expected.tsv, tests/sealed.sha256
- [ ] T207 State equations between pointed sets and pointed maps. Role: test. Items: `062.point`, `062.pointed-set`, `062.forget`. Agent: frontier. Proves: the meaning of a pointed set is fixed by equations before the kernel builds one. Full text: [records/v1.5.md](records/v1.5.md), section T207. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T162)*
  - Acceptance: ```console
$ sha256sum --check --quiet tests/sealed.sha256; echo $?
0
$ python3 scripts/check_corpus.py
corpus: 246 sealed, 62 expected rows, 54 green rows ok
$ just test-file tests/checked/CoreInterfaces.lean; echo $?
0
```

### U28 (T304) — 2h [frontier]
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/062.point.family.toml, tests/families/062.add-point.family.toml, tests/generated/062.point/0.cas, tests/generated/062.point/1.cas, tests/generated/062.point/2.cas, tests/generated/062.add-point/0.cas, tests/generated/062.add-point/1.cas, tests/generated/062.add-point/2.cas, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
- [ ] T304 Generate statements about pointed sets and added points. Role: test. Items: `062.point`, `062.pointed-set`, `062.add-point`. Agent: frontier. Proves: chosen points and the functor that adds a point are tested on data that no implementer has seen. Full text: [records/v1.5.md](records/v1.5.md), section T304. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T207)*
  - Acceptance: ```console
$ just test-file scripts/suite_generate.py
suite_generate self-test: 8 cases ok
$ just suite-regenerate --check
families 9  files 27  unchanged 27
$ python3 scripts/check_corpus.py
corpus: 254 sealed, 74 expected rows, 54 green rows ok
```

The hashes of the six generated files are those listed in [statements/v1.5.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/statements/v1.5.md).

## Milestone v1.5b: Pointed sets and pointed maps
- **Deliverable:** Statements about sets with a chosen point run, and a map that does not carry the chosen point to the chosen point is refused before a leaf is called.
- **Inspect:** ``just run tests/core-transport/pointed.cas` prints `pass tests/core-transport/pointed.cas`; the file says that one set with two different chosen points gives two different pointed sets; `just run tests/core-transport/refused/empty-has-no-point.cas` prints `refused invalid tests/core-transport/refused/empty-has-no-point.cas:2``
- **Acceptance:** `just test-milestone v1.5b`
- **Budget:** 6h

### U29 (T500) — 1h [weaker]
Paths: leaves.pin
- [ ] T500 Pin the leaf that serves pointed sets. Role: integration. Agent: weaker. Proves: a newer leaf changes no outcome that held before. Full text: [records/v1.5.md](records/v1.5.md), section T500. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T304, dzackgarza/lean-cas-dsl-leaves#11:T003)*
  - Acceptance: ```console
$ just leaves; readlink .leaves/current | diff - leaves.pin && echo same
...
same
$ just test-corpus
corpus 54 rows  ok 54  mismatch 0
```

### U30 (T209) — 4h [frontier]
Paths: CasElaborator/Checked.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean
- [ ] T209 Check the equations of a constructor before it is called. Role: core. Items: `062.point`, `062.pointed-set`, `062.forget`. Agent: frontier. Proves: a condition on given data is checked, and different chosen data give different objects. Full text: [records/v1.5.md](records/v1.5.md), section T209. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T500)*
  - Acceptance: ```console
$ just test-file tests/core-transport/pointed.cas
ok tests/core-transport/pointed.cas [default]
ok tests/core-transport/pointed.cas [tests/session/empty-leaves.json]
$ just test-file tests/spike/negative/nonpointed-identity.cas
ok tests/spike/negative/nonpointed-identity.cas [default]
ok tests/spike/negative/nonpointed-identity.cas [tests/session/empty-leaves.json]
$ just test-file tests/generated/062.point/0.cas
ok tests/generated/062.point/0.cas [default]
ok tests/generated/062.point/0.cas [tests/session/empty-leaves.json]
$ just test-corpus
corpus 54 rows  ok 54  mismatch 0
```

The two other generated files and the two files in `tests/core-transport/refused/` that this record names give their two `ok` lines. `just run --trace .tmp/t.tsv tests/spike/negative/nonpointed-identity.cas` leaves an empty trace.

### U31 (T164) — 1h [weaker]
Paths: tests/green.txt, scripts/milestones/v1.5b.txt, README.md
- [ ] T164 Close the part on pointed sets. Role: integration. Items: `062.point`, `062.pointed-set`, `062.forget`. Agent: weaker. Proves: the statements about pointed sets hold from now on at every push. Full text: [records/v1.5.md](records/v1.5.md), section T164. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T209)*
  - Acceptance: ```console
$ just test-milestone v1.5b | tail -1
milestone v1.5b holds
$ python3 scripts/check_corpus.py
corpus: 254 sealed, 74 expected rows, 68 green rows ok
$ just test-push; echo $?
...
0
```

## Milestone v1.5c: Functors on objects and on maps
- **Deliverable:** A functor that lean-categories defines from other declarations acts on objects and on maps, and its laws hold, with no new registration of a leaf.
- **Inspect:** ``just run tests/core-transport/C01.cas tests/core-transport/C02.cas` prints `pass` for both files; `C01.cas` says that the free pointed set on X is the disjoint union of X and one point, has one element more than X, and that its point is the added one`
- **Acceptance:** `just test-milestone v1.5c`
- **Budget:** 16h

### U32 (T210) — 2h [frontier]
Paths: tests/core-transport/C01.cas, tests/core-transport/C02.cas, tests/core-transport/C03.cas, tests/core-transport/C04-composite.cas, tests/core-transport/pointed-forget.cas, tests/checked/CoreAdmission.lean, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
- [ ] T210 State the laws of adding and forgetting a point. Role: test. Items: `062.pointed-set`, `062.forget`, `062.add-point`, `001.coproduct`. Agent: frontier. Proves: a functor is tested by its values and its laws, not by its name. Full text: [records/v1.5.md](records/v1.5.md), section T210. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T164)*
  - Acceptance: ```console
$ sha256sum --check --quiet tests/sealed.sha256; echo $?
0
$ python3 scripts/check_corpus.py
corpus: 259 sealed, 79 expected rows, 68 green rows ok
$ just test-file tests/checked/CoreAdmission.lean; echo $?
0
```

### U33 (T161) — 4h [frontier]
Paths: CasElaborator/Checked.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean
- [ ] T161 Admit definitions that are derived from registered ones. Role: core. Items: `062.add-point`, `062.limits`. Agent: frontier. Proves: a definition is accepted only when each of its parts is a registered declaration. Full text: [records/v1.5.md](records/v1.5.md), section T161. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T210)*
  - Acceptance: ```console
$ just test-file CasElaborator/CatalogueTests.lean; echo $?
...
0
$ python3 scripts/check_kernel_generic.py
kernel is generic: 11 files
$ just test-corpus
corpus 68 rows  ok 68  mismatch 0
```

### U34 (T163) — 3h [frontier]
Paths: CasElaborator/Runtime.lean, CasElaborator/Invocation.lean, CasElaborator/Elaboration.lean
- [ ] T163 Evaluate derived definitions with the common evaluator. Role: core. Items: `062.add-point`, `062.limits`, `062.forget-limits`. Agent: frontier. Proves: a derived definition is computed from existing operations, on objects and on maps. Full text: [records/v1.5.md](records/v1.5.md), section T163. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T161)*
  - Acceptance: ```console
$ just run .tmp/product.cas
pass .tmp/product.cas
$ just test-corpus
corpus 68 rows  ok 68  mismatch 0
$ python3 scripts/check_kernel_generic.py
kernel is generic: 11 files
```

The file `.tmp/product.cas` is:

```cas
let O := Fin(1) in Sets
let A := Fin(2) in Sets
let B := Fin(3) in Sets
let P := PointedSet(A, {0 ↦ 1} : O → A)
let Q := PointedSet(B, {0 ↦ 2} : O → B)
let R := Product(P, Q)
assert |R.obj().underlying()| = 6
assert R.leg(1).underlying() ∘ R.obj().structure() = Q.structure()
```

The set has 2 · 3 = 6 elements, and the second projection carries the chosen pair (1, 2) to 2.

### U35 (T211) — 3h [frontier]
Paths: CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean, CasElaborator/Catalogue.lean
- [ ] T211 Read functor application on objects and on maps. Role: core. Items: `062.forget`, `062.add-point`. Agent: frontier. Proves: one syntax applies every declared functor to objects and to maps. Full text: [records/v1.5.md](records/v1.5.md), section T211. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T163)*
  - Acceptance: ```console
$ just test-file tests/core-transport/C01.cas
ok tests/core-transport/C01.cas [default]
$ just test-file tests/core-transport/C02.cas
ok tests/core-transport/C02.cas [default]
$ just test-file tests/core-transport/C03.cas
ok tests/core-transport/C03.cas [default]
$ just test-file tests/core-transport/C04-composite.cas
ok tests/core-transport/C04-composite.cas [default]
$ just test-file tests/core-transport/pointed-forget.cas
ok tests/core-transport/pointed-forget.cas [default]
$ just test-file tests/generated/062.add-point/0.cas
ok tests/generated/062.add-point/0.cas [default]
ok tests/generated/062.add-point/0.cas [tests/session/empty-leaves.json]
$ just test-corpus
corpus 68 rows  ok 68  mismatch 0
```

The two other generated files give their two `ok` lines.

### U36 (T509) — 3h [frontier]
Paths: CasElaborator/Checked.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean
- [ ] T509 Keep the parts of a structure in the kernel. Role: core. Items: `041.arrow`, `041.square`. Agent: frontier. Proves: a category whose objects and maps only combine those of another category needs no request. Full text: [records/v1.5.md](records/v1.5.md), section T509. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T211)*
  - Acceptance: ```console
$ just test-file CasElaborator/CatalogueTests.lean; echo $?
...
0
$ python3 scripts/check_kernel_generic.py
kernel is generic: 11 files
$ just test-corpus
corpus 68 rows  ok 68  mismatch 0
```

### U37 (T165) — 1h [weaker]
Paths: tests/green.txt, scripts/milestones/v1.5c.txt, README.md
- [ ] T165 Close the part on functors. Role: integration. Items: `062.forget`, `062.add-point`. Agent: weaker. Proves: a functor was added to the usable language without any change of a leaf. Full text: [records/v1.5.md](records/v1.5.md), section T165. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T509)*
  - Acceptance: ```console
$ just test-milestone v1.5c | tail -1
milestone v1.5c holds
$ python3 scripts/check_corpus.py
corpus: 259 sealed, 79 expected rows, 79 green rows ok
$ git diff --stat core-v1.5b HEAD -- leaves.pin
$ just test-push; echo $?
...
0
```

The third command prints nothing: the leaves have not changed.

## Milestone v1.5d: Products of pointed sets
- **Deliverable:** The product of two pointed sets, its projections and its pairing satisfy the universal property, although no leaf serves them and no kernel file has changed for them.
- **Inspect:** ``just run tests/core-transport/C05.cas tests/core-transport/C06.cas` prints `pass` for both files; they state the two equations of a pairing and its uniqueness, and `git diff --stat core-v1.5c -- CasElaborator` is empty, so no kernel code was written for products of pointed sets`
- **Acceptance:** `just test-milestone v1.5d`
- **Budget:** 3h

### U38 (T212) — 2h [frontier]
Paths: tests/core-transport/C04-product.cas, tests/core-transport/C05.cas, tests/core-transport/C06.cas, tests/checked/CoreProducts.lean, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
- [ ] T212 State the universal property of a product of pointed sets. Role: test. Items: `001.product`, `062.limits`, `062.forget-limits`. Agent: frontier. Proves: the product in one category is related to the product in another by equations. Full text: [records/v1.5.md](records/v1.5.md), section T212. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T165)*
  - Acceptance: ```console
$ sha256sum --check --quiet tests/sealed.sha256; echo $?
0
$ python3 scripts/check_corpus.py
corpus: 262 sealed, 82 expected rows, 79 green rows ok
$ just test-file tests/checked/CoreProducts.lean; echo $?
0
```

### U39 (T167) — 1h [weaker]
Paths: tests/green.txt, scripts/milestones/v1.5d.txt, README.md
- [ ] T167 Close the part on products of pointed sets. Role: integration. Items: `062.limits`, `062.forget-limits`. Agent: weaker. Proves: a new construction became usable without a change of the kernel or of a leaf. Full text: [records/v1.5.md](records/v1.5.md), section T167. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T212)*
  - Acceptance: ```console
$ just test-milestone v1.5d | tail -1
milestone v1.5d holds
$ python3 scripts/check_corpus.py
corpus: 262 sealed, 82 expected rows, 82 green rows ok
$ just test-push; echo $?
...
0
```

When neither T163 nor T213 was opened again, `git diff --stat core-v1.5c HEAD -- CasElaborator leaves.pin` prints nothing.

## Milestone v1.5e: Routes between categories and the classes of refusal
- **Deliverable:** An object is read in another category along a declared route, a choice between two different routes is refused, and every refusal has one class that does not depend on the installed leaves.
- **Inspect:** ``just run tests/core-transport/C14.cas` prints `pass tests/core-transport/C14.cas`; `just run tests/core-transport/refused/C14-pointed-ambiguity.cas` prints `refused semanticAmbiguity tests/core-transport/refused/C14-pointed-ambiguity.cas:6`; `just accept` ends with `result: CONSISTENT``
- **Acceptance:** `just accept`
- **Budget:** 14h

### U40 (T214) — 4h [frontier]
Paths: tests/core-transport/C07.cas, tests/core-transport/C14.cas, tests/core-transport/core-iso.cas, tests/core-transport/refused/finset-needs-point.cas, tests/core-transport/refused/C14-pointed-ambiguity.cas, tests/core-transport/duplicate-leaves.json, tests/core/derivations/method-only.json, tests/core/derivations/unrelated-only.json, tests/checked/CoreSelection.lean, scripts/suite_generate.py, tests/families/002.iso.family.toml, tests/families/061.object.family.toml, tests/generated/002.iso/0.cas, tests/generated/002.iso/1.cas, tests/generated/002.iso/2.cas, tests/generated/061.object/0.cas, tests/generated/061.object/1.cas, tests/generated/061.object/2.cas, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
- [ ] T214 State which routes agree, which differ, and which data are equal. Role: test. Items: `001.equal-maps`, `002.iso`, `002.cardinality`, `005.cardinality`, `062.pointed-set`, `061.object`, `061.morphism`, `061.codomain`, `062.coslice-comparison`, `062.coslice-forget`. Agent: frontier. Proves: the outcome is fixed for equal data, for agreeing routes and for each class of refusal. Full text: [records/v1.5.md](records/v1.5.md), section T214. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T167)*
  - Acceptance: ```console
$ sha256sum --check --quiet tests/sealed.sha256; echo $?
0
$ python3 scripts/check_corpus.py
corpus: 278 sealed, 104 expected rows, 82 green rows ok
$ just suite-regenerate --check
families 11  files 33  unchanged 33
$ just test-file tests/checked/CoreSelection.lean; echo $?
0
$ jq '.registrations | length % 2' tests/core-transport/duplicate-leaves.json
0
$ jq -r '.registrations[].operation' tests/core/derivations/method-only.json | sort -u
meth.cardinality
```

### U41 (T215) — 4h [frontier]
Paths: CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean
- [ ] T215 Choose a route between categories by declared comparisons. Role: core. Items: `001.equal-maps`, `002.iso`, `062.coslice-comparison`, `062.coslice-forget`. Agent: frontier. Proves: agreeing routes are used, and a choice between different routes is reported. Full text: [records/v1.5.md](records/v1.5.md), section T215. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T214)*
  - Acceptance: ```console
$ just test-file tests/core-transport/C14.cas
ok tests/core-transport/C14.cas [default]
$ just test-file tests/core-transport/refused/C14-pointed-ambiguity.cas
ok tests/core-transport/refused/C14-pointed-ambiguity.cas [default]
$ just test-file tests/core-transport/refused/finset-needs-point.cas
ok tests/core-transport/refused/finset-needs-point.cas [default]
$ just test-file tests/core-transport/C07.cas
ok tests/core-transport/C07.cas [default]
$ just test-file tests/core-transport/core-iso.cas
ok tests/core-transport/core-iso.cas [default]
$ just test-file tests/spike/negative/core-noninverse-maps.cas
ok tests/spike/negative/core-noninverse-maps.cas [default]
$ just test-file tests/spike/negative/core-inverse-endpoints.cas
ok tests/spike/negative/core-inverse-endpoints.cas [default]
$ just test-file tests/generated/002.iso/0.cas
ok tests/generated/002.iso/0.cas [default]
ok tests/generated/002.iso/0.cas [tests/session/empty-leaves.json]
$ just test-file tests/generated/061.object/0.cas
ok tests/generated/061.object/0.cas [default]
ok tests/generated/061.object/0.cas [tests/session/empty-leaves.json]
$ just test-corpus
corpus 82 rows  ok 82  mismatch 0
```

A file in `.tmp/` with the four lines of `refused/C14-pointed-ambiguity.cas` that follow its comment and the line `#explain_route c in Sets` passes, and its standard error has a line that ends with `CosliceForget`.

### U42 (T216) — 2h [frontier]
Paths: CasElaborator/Outcome.lean, CasElaborator/Main.lean, CasElaborator/Invocation.lean
- [ ] T216 Fix the order of the classes of refusal. Role: core. Items: `005.cardinality`, `062.pointed-set`. Agent: frontier. Proves: invalid mathematics is refused identically with and without leaves. Full text: [records/v1.5.md](records/v1.5.md), section T216. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T215)*
  - Acceptance: ```console
$ just _in-image lake env .lake/build/bin/cas-elaborator run --leaves tests/core-transport/duplicate-leaves.json tests/core/fin-cardinality.cas 2>/dev/null | cut -d' ' -f1-2
refused ambiguousRealization
$ just test-file tests/spike/negative/nonpointed-identity.cas
ok tests/spike/negative/nonpointed-identity.cas [default]
ok tests/spike/negative/nonpointed-identity.cas [tests/session/empty-leaves.json]
$ just test-corpus
corpus 82 rows  ok 82  mismatch 0
```

A file in `.tmp/` with the statement `assert |Fin(3)| = 3` and after it `let f := {0 ↦ 0} : (Fin(2) in Sets) → (Fin(1) in Sets)` is `refused invalid` at line 2 under the default manifest and under `tests/session/empty-leaves.json`.

### U43 (T230) — 3h [frontier]
Paths: CasElaborator/Catalogue.lean, CasElaborator/Invocation.lean, CasElaborator/Runtime.lean
- [ ] T230 Choose the derivation whose parts are all served. Role: core. Items: `005.cardinality`, `002.cardinality`. Agent: frontier. Proves: what is registered decides how a value is computed, and a gap names what is missing. Full text: [records/v1.5.md](records/v1.5.md), section T230. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T216)*
  - Acceptance: ```console
$ just test-file tests/core/fin-cardinality.cas
ok tests/core/fin-cardinality.cas [default]
ok tests/core/fin-cardinality.cas [tests/session/empty-leaves.json]
ok tests/core/fin-cardinality.cas [tests/core-transport/duplicate-leaves.json]
ok tests/core/fin-cardinality.cas [tests/core/derivations/method-only.json]
ok tests/core/fin-cardinality.cas [tests/core/derivations/unrelated-only.json]
$ just run --leaves tests/core/derivations/unrelated-only.json tests/core/fin-cardinality.cas 2>&1 >/dev/null | grep missing
missing: meth.cardinality
$ just test-corpus
corpus 82 rows  ok 82  mismatch 0
$ python3 scripts/check_kernel_generic.py
kernel is generic: 11 files
```

### U44 (T166) — 1h [weaker]
Paths: tests/green.txt, scripts/milestones/v1.5e.txt, README.md
- [ ] T166 Close the milestone and accept it with the tagged suite. Role: integration. Items: `001.equal-maps`, `002.iso`, `005.cardinality`, `062.pointed-set`, `062.coslice-comparison`, `062.coslice-forget`. Agent: weaker. Proves: every expected outcome that is written so far holds. Full text: [records/v1.5.md](records/v1.5.md), section T166. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T230)*
  - Acceptance: ```console
$ just test-milestone v1.5e | tail -1
milestone v1.5e holds
$ python3 scripts/check_corpus.py
corpus: 278 sealed, 104 expected rows, 104 green rows ok
$ just accept | tail -1
result: CONSISTENT
$ just test-push; echo $?
...
0
```

## Milestone v1.7a: Statements about positions and cardinalities, before the kernel can evaluate them
- **Deliverable:** Sealed statements about the element at a position and the position of an element in ℤ, in finite sets and in their finite powers, and about the cardinality of ℤ and ℚ, with proofs of their values in Lean.
- **Inspect:** ``tests/slice/product-traversal.cas` lists the first six pairs of integers in the selected order, (0,0), (0,−1), (−1,0), (0,1), (−1,−1), (1,0), and `tests/slice/countable-cardinals.cas` says that ℤ and ℚ have the cardinality ℵ₀. `just test-file tests/checked/SliceRankings.lean` and `just test-file tests/checked/SliceCardinals.lean` check the proofs. A reader can judge whether this is the order and whether these are the cardinalities that are meant`
- **Acceptance:** `just test-ci`
- **Budget:** 8h

### U45 (T257a) — 1h [weaker]
Paths: lakefile.lean, lake-manifest.json, leaves.pin
- [ ] T257a Pin the published rankings, their contract and the leaves that conform to it. Role: integration. Agent: weaker. Proves: the statements of this milestone can be compared with the formal definitions before any implementation exists. Full text: [records/v1.7.md](records/v1.7.md), section T257a. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7a. *(after: T166, dzackgarza/lean-categories#275:T008, dzackgarza/lean-cas-dsl-leaf-contracts#17:T002, dzackgarza/lean-cas-dsl-leaves#15:T001)*
  - Acceptance: ```console
$ just leaves; grep -c "$(cat .leaves/current/contract.pin)" lakefile.lean
...
1
$ just test-corpus
corpus 104 rows  ok 104  mismatch 0
```

### U46 (T257) — 3h [frontier]
Paths: tests/slice/rankings.cas, tests/slice/product-traversal.cas, tests/slice/countable-enumerated.cas, tests/slice/route-product.cas, tests/slice/refused/countable-has-no-nth.cas, tests/slice/refused/unranked-integers.cas, tests/slice/refused/position-not-realized.cas, tests/slice/refused/empty-power-second-position.cas, tests/slice/refused/power-of-empty.cas, tests/slice/refused/finite-power-out-of-range.cas, tests/checked/SliceRankings.lean, tests/sealed.sha256, tests/expected.tsv
- [ ] T257 State which elements the positions of ℤ and of finite powers hold. Role: test. Items: `046.enumeration`, `046.nth`, `046.rank`, `046.integers-traversal`, `046.product-traversal`, `045.countable`, `045.choose-enumeration`, `046.forget-to-countable`, `046.forget-to-sets`. Agent: frontier. Proves: the order of a finite power and the need for a chosen enumeration are stated before any leaf or kernel code. Full text: [records/v1.7.md](records/v1.7.md), section T257. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7a. *(after: T257a)*
  - Acceptance: ```console
$ sha256sum --check --quiet tests/sealed.sha256; echo $?
0
$ python3 scripts/check_corpus.py
corpus: 288 sealed, 124 expected rows, 104 green rows ok
$ just test-file tests/checked/SliceRankings.lean; echo $?
0
$ grep -c '^-- assert' tests/checked/SliceRankings.lean
31
```

The hashes of the ten files are those listed in [statements/v1.7.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/statements/v1.7.md).

### U47 (T506) — 1h [weaker]
Paths: tests/slice/countable-cardinals.cas, tests/checked/SliceCardinals.lean, tests/sealed.sha256, tests/expected.tsv
- [ ] T506 State the cardinality of the integers and of the rational numbers. Role: test. Items: `002.cardinality`, `005.cardinality`, `045.countable`. Agent: weaker. Proves: ℤ and ℚ have the cardinality ℵ₀, and this needs no chosen enumeration. Full text: [records/v1.7.md](records/v1.7.md), section T506. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 089 v1.5. *(after: T257)*
  - Acceptance: ```console
$ sha256sum --check --quiet tests/sealed.sha256; echo $?
0
$ python3 scripts/check_corpus.py
corpus: 289 sealed, 126 expected rows, 104 green rows ok
$ just test-file tests/checked/SliceCardinals.lean; echo $?
0
```

### U48 (T305) — 3h [frontier]
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/046.integers-traversal.family.toml, tests/families/046.nth.family.toml, tests/families/046.rank.family.toml, tests/families/046.product-traversal.family.toml, tests/generated/046.integers-traversal/0.cas, tests/generated/046.integers-traversal/1.cas, tests/generated/046.integers-traversal/2.cas, tests/generated/046.nth/0.cas, tests/generated/046.nth/1.cas, tests/generated/046.nth/2.cas, tests/generated/046.rank/0.cas, tests/generated/046.rank/1.cas, tests/generated/046.rank/2.cas, tests/generated/046.product-traversal/0.cas, tests/generated/046.product-traversal/1.cas, tests/generated/046.product-traversal/2.cas, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
- [ ] T305 Generate statements about positions in sets and in their powers. Role: test. Items: `046.nth`, `046.rank`, `046.product-traversal`, `046.integers-traversal`, `046.enumeration`. Agent: frontier. Proves: the traversal is tested at positions and at elements that no implementer has seen. Full text: [records/v1.7.md](records/v1.7.md), section T305. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7a. *(after: T506)*
  - Acceptance: ```console
$ just test-file scripts/suite_generate.py | tail -1 | grep -c '^suite_generate self-test: .* cases ok$'
1
$ just suite-regenerate --check
families 15  files 45  unchanged 45
$ grep -c 'assert Zp2\[4\] = (-1, -1) in SZp2' tests/generated/046.product-traversal/0.cas
1
$ python3 scripts/check_corpus.py
corpus: 305 sealed, 150 expected rows, 104 green rows ok
```

The hashes of the twelve new generated files are those listed in [statements/v1.7.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/statements/v1.7.md).

## Milestone v1.7b: Positions in enumerated sets and their finite powers
- **Deliverable:** Statements about the element at a position and the position of an element of ℤ, of finite sets and of their finite powers run, ℤ and ℚ have the cardinality ℵ₀, and the route report shows one step, in the sets backend.
- **Inspect:** ``just run tests/slice/rankings.cas tests/slice/product-traversal.cas tests/slice/countable-enumerated.cas tests/slice/countable-cardinals.cas` prints four `pass` lines; the third file and the refused file show that a set which is only known to be countable has a cardinality and no element at position 0; `lake exe cas-elaborator route tests/slice/route-product.cas` prints the route below`
- **Acceptance:** `just test-milestone v1.7b`
- **Budget:** 12h

### U49 (T501) — 1h [weaker]
Paths: leaves.pin
- [ ] T501 Pin the leaf that enumerates finite powers. Role: integration. Agent: weaker. Proves: a newer leaf changes no outcome that held before. Full text: [records/v1.7.md](records/v1.7.md), section T501. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7b. *(after: T305, dzackgarza/lean-cas-dsl-leaves#15:T004)*
  - Acceptance: ```console
$ just leaves; readlink .leaves/current | diff - leaves.pin && echo same
...
same
$ just test-corpus
corpus 104 rows  ok 104  mismatch 0
```

### U50 (T258) — 3h [frontier]
Paths: CasElaborator/Syntax.lean, CasElaborator/Surface.lean, CasElaborator/Elaboration.lean
- [ ] T258 Parse negative numbers, tuples and subscripts. Role: core. Agent: frontier. Proves: the statements about positions are read as they are written. Full text: [records/v1.7.md](records/v1.7.md), section T258. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7b. *(after: T501)*
  - Acceptance: ```console
$ just _in-image lake env .lake/build/bin/cas-elaborator parse tests/slice/rankings.cas tests/slice/product-traversal.cas tests/slice/countable-enumerated.cas tests/slice/route-product.cas tests/slice/refused/finite-power-out-of-range.cas; echo $?
parsed tests/slice/rankings.cas
parsed tests/slice/product-traversal.cas
parsed tests/slice/countable-enumerated.cas
parsed tests/slice/route-product.cas
parsed tests/slice/refused/finite-power-out-of-range.cas
0
$ just test-corpus
corpus 104 rows  ok 104  mismatch 0
$ python3 scripts/check_kernel_generic.py
kernel is generic: 11 files
```

`parse` prints `parsed` for the twelve generated files too.

### U51 (T259) — 4h [frontier]
Paths: CasElaborator/Checked.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Elaboration.lean
- [ ] T259 Check positions, tuples and maps of objects with chosen data. Role: core. Items: `046.enumeration`, `046.nth`, `046.rank`, `046.integers-traversal`, `046.product-traversal`, `046.realized-positions`, `045.countable`, `046.forget-to-countable`, `046.forget-to-sets`. Agent: frontier. Proves: a position that does not exist and an enumeration that was not chosen are refused with no leaf running. Full text: [records/v1.7.md](records/v1.7.md), section T259. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7b. *(after: T258)*
  - Acceptance: ```console
$ just _in-image lake env .lake/build/bin/cas-elaborator check tests/slice/rankings.cas tests/slice/product-traversal.cas tests/slice/countable-enumerated.cas tests/slice/route-product.cas; echo $?
checked tests/slice/rankings.cas
checked tests/slice/product-traversal.cas
checked tests/slice/countable-enumerated.cas
checked tests/slice/route-product.cas
0
$ just test-file tests/slice/refused/countable-has-no-nth.cas
ok tests/slice/refused/countable-has-no-nth.cas [default]
ok tests/slice/refused/countable-has-no-nth.cas [tests/session/empty-leaves.json]
$ just test-file tests/slice/refused/unranked-integers.cas
ok tests/slice/refused/unranked-integers.cas [default]
ok tests/slice/refused/unranked-integers.cas [tests/session/empty-leaves.json]
$ just test-file tests/slice/refused/position-not-realized.cas
ok tests/slice/refused/position-not-realized.cas [default]
ok tests/slice/refused/position-not-realized.cas [tests/session/empty-leaves.json]
$ just test-file tests/slice/refused/empty-power-second-position.cas
ok tests/slice/refused/empty-power-second-position.cas [default]
ok tests/slice/refused/empty-power-second-position.cas [tests/session/empty-leaves.json]
$ just test-file tests/slice/refused/power-of-empty.cas
ok tests/slice/refused/power-of-empty.cas [default]
ok tests/slice/refused/power-of-empty.cas [tests/session/empty-leaves.json]
$ just test-file tests/slice/refused/finite-power-out-of-range.cas
ok tests/slice/refused/finite-power-out-of-range.cas [default]
ok tests/slice/refused/finite-power-out-of-range.cas [tests/session/empty-leaves.json]
$ just test-corpus
corpus 104 rows  ok 104  mismatch 0
$ python3 scripts/check_kernel_generic.py
kernel is generic: 11 files
```

`check` prints `checked` for the twelve generated files, and the class of `countable-has-no-nth.cas` is reported at line 3. Files in `.tmp/` that begin with `let T := RankedFin(3)`, `let F := Fin(3) in Sets` and `let P := RankedProduct(T, 2)` and have this fourth line give the shown output of `check`:

| Fourth line | Output of `check` |
| --- | --- |
| `let x := P.indexOf((1, 2) in Tuples(F, 2))` | `checked .tmp/a.cas` |
| `let x := (1, 2, 0) in Tuples(F, 2)` | `refused invalid .tmp/b.cas:4` (three components) |
| `let x := (1, 3) in Tuples(F, 2)` | `refused invalid .tmp/c.cas:4` (3 is not an element) |
| `let x := P[P.indexOf((1, 2) in Tuples(F, 2))]` | `checked .tmp/d.cas` |
| `let x := P[-1]` | `refused invalid .tmp/e.cas:4` (a position is a natural number) |
| `let Q := RankedProduct(F, 2)` | `refused invalid .tmp/f.cas:4` (a set has no chosen enumeration) |

### U52 (T260) — 3h [frontier]
Paths: CasElaborator/Invocation.lean, CasElaborator/Runtime.lean, CasElaborator/Elaboration.lean, CasElaborator/Outcome.lean, CasElaborator/Main.lean
- [ ] T260 Evaluate positions and tuples and print the route of an expression. Role: core. Items: `046.enumeration`, `046.nth`, `046.rank`, `046.integers-traversal`, `046.product-traversal`, `046.forget-to-countable`. Agent: frontier. Proves: positions are computed by one operation of one backend, and the report shows it. Full text: [records/v1.7.md](records/v1.7.md), section T260. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7b. *(after: T259)*
  - Acceptance: ```console
$ lake exe cas-elaborator route tests/slice/route-product.cas; echo $?
route tests/slice/route-product.cas:3
  1 primitive op.enumerated_sets.ranked.nth cat.enumerated_sets -> cat.sets [sage-sets]
end
0
$ lake exe cas-elaborator route --leaves tests/session/empty-leaves.json tests/slice/route-product.cas; echo $?
refused noImplementation tests/slice/route-product.cas:3
1
$ just test-file tests/slice/rankings.cas
ok tests/slice/rankings.cas [default]
ok tests/slice/rankings.cas [tests/session/empty-leaves.json]
$ just test-file tests/slice/product-traversal.cas
ok tests/slice/product-traversal.cas [default]
ok tests/slice/product-traversal.cas [tests/session/empty-leaves.json]
$ just test-file tests/slice/countable-enumerated.cas
ok tests/slice/countable-enumerated.cas [default]
ok tests/slice/countable-enumerated.cas [tests/session/empty-leaves.json]
$ just test-file tests/slice/countable-cardinals.cas
ok tests/slice/countable-cardinals.cas [default]
ok tests/slice/countable-cardinals.cas [tests/session/empty-leaves.json]
$ just test-file tests/slice/route-product.cas
ok tests/slice/route-product.cas [default]
ok tests/slice/route-product.cas [tests/session/empty-leaves.json]
$ just test-corpus
corpus 104 rows  ok 104  mismatch 0
$ python3 scripts/check_kernel_generic.py
kernel is generic: 11 files
```

The twelve generated files give their two `ok` lines each. `just run --trace .tmp/trace.tsv tests/slice/product-traversal.cas` passes, and `cut -f1,3 .tmp/trace.tsv | sort -u` prints two lines, both with the backend `sage-sets`. A file in `.tmp/` with the lines `let Z2 := RankedProduct(RankedIntegers(), 2)` and `assert Z2[4] = (-1, 0) in Tuples(ℤ in Sets, 2)` gives `false .tmp/g.cas:2`.

### U53 (T261) — 1h [weaker]
Paths: tests/green.txt, scripts/milestones/v1.7b.txt, README.md, specs/001-categorical-research-language/kernel-conventions.md
- [ ] T261 Close the milestone with its rows, instructions and tags. Role: integration. Items: `046.enumeration`, `046.nth`, `046.rank`, `046.integers-traversal`, `046.product-traversal`, `045.countable`, `046.forget-to-countable`. Agent: weaker. Proves: the statements about positions hold from now on at every push. Full text: [records/v1.7.md](records/v1.7.md), section T261. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7b. *(after: T260)*
  - Acceptance: ```console
$ just test-milestone v1.7b | tail -1
milestone v1.7b holds
$ python3 scripts/check_corpus.py
corpus: 305 sealed, 150 expected rows, 150 green rows ok
$ just test-push; echo $?
...
0
$ just accept | tail -1
result: CONSISTENT
```

`just accept` is run after the push, because it reads the latest published suite tag.

## Milestone v1.9a: Statements about positions in ℤⁿ and about modules given by an action
- **Deliverable:** Sealed statements about the element at a position and the position of a vector in ℤⁿ, for the standard basis and for a permuted one, about the ring ℤ², and about modules that are given by a ring action, with proofs of their values in Lean.
- **Inspect:** ``tests/slice/zn-frames.cas` says that position 1 of ℤ² is the vector (0, −1) for the basis (e₁, e₂) and the vector (−1, 0) for the basis (e₂, e₁), and `tests/slice/module-from-action.cas` gives two module structures of the ring ℤ² on the group ℤ² with (2, 3) • (5, 7) equal to (3, 21) and to (10, 21). `just test-file tests/checked/SliceFrames.lean` and `just test-file tests/checked/SliceAction.lean` check the proofs. A reader can judge whether these are the bases, the order and the actions that are meant`
- **Acceptance:** `just test-ci`
- **Budget:** 10h

### U54 (T502) — 1h [weaker]
Paths: lakefile.lean, lake-manifest.json, leaves.pin
- [ ] T502 Pin the published bases, power rings and actions, their contract and the leaves that conform to it. Role: integration. Agent: weaker. Proves: the statements of this milestone can be compared with the formal definitions before any implementation exists. Full text: [records/v1.9.md](records/v1.9.md), section T502. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9a. *(after: T261, dzackgarza/lean-categories#275:T017, dzackgarza/lean-cas-dsl-leaf-contracts#17:T014, dzackgarza/lean-cas-dsl-leaves#15:T014)*
  - Acceptance: ```console
$ just leaves; grep -c "$(cat .leaves/current/contract.pin)" lakefile.lean
...
1
$ just test-corpus
corpus 150 rows  ok 150  mismatch 0
```

### U55 (T262) — 3h [frontier]
Paths: tests/slice/*.cas, tests/slice/refused/*.cas, tests/checked/SliceFrames.lean, tests/sealed.sha256, tests/expected.tsv
- [ ] T262 Write the statements about positions in ℤⁿ. Role: test. Items: `054.enumeration`, `054.coordinates`, `056.coordinates`, `022.function-ring`, `020.carrier-agreement`, `075.underlying-set-cell`, `025.forget-to-sets`. Agent: frontier. Proves: the statements exist before the kernel and the leaves can satisfy them. Full text: [records/v1.9.md](records/v1.9.md), section T262. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9a. *(after: T502)*
  - Acceptance: ```console
$ grep -c '^#explain_route X\[4\]$' tests/slice/zn-enumeration.cas
1
$ awk 'END {print NR}' tests/slice/zn-enumeration.cas
47
$ grep -c '^-- assert' tests/checked/SliceFrames.lean
31
```

`just test-file tests/checked/SliceFrames.lean` exits with 0. `python3 scripts/check_corpus.py` prints `corpus: 314 sealed, 163 expected rows, 150 green rows ok`.

### U56 (T503) — 3h [frontier]
Paths: tests/slice/module-from-action.cas, tests/slice/refused/action-not-unital.cas, tests/slice/refused/action-not-multiplicative.cas, tests/checked/SliceAction.lean, scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/025.from-action.family.toml, tests/generated/025.from-action/0.cas, tests/generated/025.from-action/1.cas, tests/generated/025.from-action/2.cas, tests/sealed.sha256, tests/expected.tsv
- [ ] T503 State what a module given by an action is, and which families of matrices are no action. Role: test. Items: `025.from-action`. Agent: frontier. Proves: the module depends on the action, and a family of matrices without the laws of an action is refused as `invalid`. Full text: [records/v1.9.md](records/v1.9.md), section T503. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9a. *(after: T262)*
  - Acceptance: ```console
$ just test-file tests/checked/SliceAction.lean; echo $?
...
0
$ grep -c '^-- assert' tests/checked/SliceAction.lean
6
$ just suite-regenerate --check
families 16  files 48  unchanged 48
$ python3 scripts/check_corpus.py
corpus: 321 sealed, 175 expected rows, 150 green rows ok
```

### U57 (T306) — 3h [weaker]
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/054.enumeration.family.toml, tests/generated/054.enumeration/0.cas, tests/generated/054.enumeration/1.cas, tests/generated/054.enumeration/2.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
- [ ] T306 Generate statements about enumerated modules with a chosen basis. Role: test. Items: `054.enumeration`, `054.coordinates`. Agent: weaker. Proves: the enumeration agrees with its image along the functor at positions that no implementer has seen. Full text: [records/v1.9.md](records/v1.9.md), section T306. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9a. *(after: T503)*
  - Acceptance: ```console
$ just suite-regenerate --check; echo $?
...
0
$ grep -c '^test ' tests/generated/054.enumeration/0.cas
187
$ grep -c 'assert ez3(Xzs\[17\]) = (-1, 1, 0) in Pz3' tests/generated/054.enumeration/0.cas
1
```

The line of `just suite-regenerate --check` has equal numbers after `files` and `unchanged`. `git diff --name-status HEAD~1 -- tests/generated` lists three added files and no changed one. `python3 scripts/check_corpus.py` prints `corpus: 325 sealed, 181 expected rows, 150 green rows ok`.

## Milestone v1.9b: ℤⁿ is enumerated through its coordinates
- **Deliverable:** Statements about positions and elements of ℤⁿ, for the standard basis and for a permuted one, are evaluated by the traversal of sets and the coordinates of modules, the route is printed and audited, and a module is built from a group and a ring action.
- **Inspect:** ``lake exe cas-elaborator route tests/slice/zn-enumeration.cas` prints the route below: the fifth element of ℤ² is computed by `sage-sets` as a pair of integers and only converted by `sage-modules`. `just run tests/slice/zn-frames.cas tests/slice/module-from-action.cas` prints two `pass` lines for the two bases and the two actions, and `tests/slice/refused/module-without-ranking.cas` is refused, because a module without a chosen basis has no element at a position`
- **Acceptance:** `just test-milestone v1.9b`
- **Budget:** 15h

### U58 (T504) — 1h [weaker]
Paths: leaves.pin
- [ ] T504 Pin the leaves that compute coordinates, rings and actions. Role: integration. Agent: weaker. Proves: a newer leaf changes no outcome that held before. Full text: [records/v1.9.md](records/v1.9.md), section T504. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b. *(after: T306, dzackgarza/lean-cas-dsl-leaves#15:T008)*
  - Acceptance: ```console
$ just leaves; readlink .leaves/current | diff - leaves.pin && echo same
...
same
$ just test-corpus
corpus 150 rows  ok 150  mismatch 0
```

### U59 (T507) — 3h [frontier]
Paths: CasElaborator/Syntax.lean, CasElaborator/Catalogue.lean, CasElaborator/Checked.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean
- [ ] T507 Check hypotheses and equality of objects, and apply maps with parameters to elements. Role: core. Items: `022.function-ring`, `054.coordinates`. Agent: frontier. Proves: a hypothesis that a user does not write is proved or the statement is refused. Full text: [records/v1.9.md](records/v1.9.md), section T507. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b. *(after: T504)*
  - Acceptance: ```console
$ just test-file tests/slice/power-ring.cas
ok tests/slice/power-ring.cas [default]
$ just test-file tests/slice/finite-support-literal.cas
ok tests/slice/finite-support-literal.cas [tests/session/empty-leaves.json]
$ just test-file tests/slice/refused/repeated-index.cas
ok tests/slice/refused/repeated-index.cas [default]
ok tests/slice/refused/repeated-index.cas [tests/session/empty-leaves.json]
```

`just test-corpus` ends with `mismatch 0` for the green rows. `python3 scripts/check_kernel_generic.py` exits with 0, and `just _in-image lake build AxiomAudit` exits with 0.

### U60 (T263) — 4h [frontier]
Paths: CasElaborator/Catalogue.lean, CasElaborator/Checked.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean
- [ ] T263 Evaluate selected isomorphisms and functors with parameters. Role: core. Items: `054.enumeration`, `054.coordinates`, `020.carrier-agreement`, `075.underlying-set-cell`. Agent: frontier. Proves: a published functor with parameters, hypotheses and a derivation is usable without a kernel rule for it. Full text: [records/v1.9.md](records/v1.9.md), section T263. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b. *(after: T507)*
  - Acceptance: ```console
$ just run --leaves tests/session/empty-leaves.json tests/slice/refused/module-without-ranking.cas
refused invalid tests/slice/refused/module-without-ranking.cas:3
$ just test-file tests/slice/refused/ranking-of-other-carrier.cas
ok tests/slice/refused/ranking-of-other-carrier.cas [default]
ok tests/slice/refused/ranking-of-other-carrier.cas [tests/session/empty-leaves.json]
$ just run tests/slice/zn-enumeration.cas tests/slice/zn-frames.cas tests/slice/zn-routes.cas
pass tests/slice/zn-enumeration.cas
pass tests/slice/zn-frames.cas
pass tests/slice/zn-routes.cas
```

`just test-file` prints only `ok` lines also for the two other refused files and for `tests/generated/054.enumeration/0.cas`, `1.cas` and `2.cas`. The route of `zn-enumeration.cas` is the one at the head of this milestone. `just test-corpus` ends with `mismatch 0` for the green rows. `python3 scripts/check_kernel_generic.py` exits with 0, and `just _in-image lake build AxiomAudit` exits with 0.

### U61 (T505) — 3h [frontier]
Paths: CasElaborator/Surface.lean, CasElaborator/Elaboration.lean, CasElaborator/Checked.lean, CasElaborator/Runtime.lean
- [ ] T505 Build an object from another object and from data with laws. Role: core. Items: `025.from-action`. Agent: frontier. Proves: a module can be made from a group and an action, and a missing law is found although the user did not mention it. Full text: [records/v1.9.md](records/v1.9.md), section T505. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b. *(after: T263)*
  - Acceptance: ```console
$ just test-file tests/slice/module-from-action.cas
ok tests/slice/module-from-action.cas [default]
ok tests/slice/module-from-action.cas [tests/session/empty-leaves.json]
$ just run tests/slice/refused/action-not-unital.cas
refused invalid tests/slice/refused/action-not-unital.cas:5
$ just run tests/slice/refused/action-not-multiplicative.cas
refused invalid tests/slice/refused/action-not-multiplicative.cas:5
```

`just test-file` prints only `ok` lines for the two refused files. `just test-corpus` ends with `mismatch 0` for the green rows. `python3 scripts/check_kernel_generic.py` exits with 0, and `just _in-image lake build AxiomAudit` exits with 0.

### U62 (T561) — 1h [open-high]
Paths: scripts/audit_owner.py
- [ ] T561 Audit which backend answers the operations of one category. Role: integration. Items: `054.enumeration`. Agent: open-high. Proves: that a module backend contains no traversal is checked by a program. Full text: [records/v1.9.md](records/v1.9.md), section T561. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2.
  - Acceptance: At the root of the repository:
```console
$ python3 - <<'PY'
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

FAKE = """#!/bin/sh
# lake exe PROGRAM ...: prints the prepared text and records the call
echo "$PWD: $*" >> "$FAKE/calls"
case "$2" in
  cas-catalogue-snapshot) test "$3 $4" = "--owned-by cat.e" && cat "$FAKE/owned" ;;
  cas-elaborator) cat "$FAKE/routes"; exit "$(cat "$FAKE/status")" ;;
esac
"""
NTH, RANK, SIZE = "op.e.ranked.nth", "op.e.ranked.rank", "meth.size"
old = {"backends": [{"name": name} for name in ("sets", "modules", "rings")], "registrations": [
    {"operation": NTH, "input": "x", "backend": "sets"}, {"operation": RANK + "#map", "input": "x", "backend": "sets"},
    {"operation": SIZE, "input": "x", "backend": "modules"}, {"operation": NTH + ".more", "input": "x", "backend": "rings"}]}
new = {"version": 3, "backends": old["backends"], "registrations": [], "claims": [
    {"obligation": "046.nth", "backend": "sets"}, {"obligation": "046.both", "backend": "sets"},
    {"obligation": "002.size", "backend": "modules"}, {"obligation": "001.none", "backend": "rings"},
    {"obligation": "999.unknown", "backend": "rings"}]}
ports = {"obligations": [{"id": "046.nth", "operation": [NTH]}, {"id": "046.both", "operation": [SIZE, RANK]},
                         {"id": "002.size", "operation": [SIZE]}, {"id": "001.none", "operation": []}]}
block = lambda line, *steps: f"route a b.cas:{line}\n".replace("a b", "tests/a") + "".join(f"  {s}\n" for s in steps) + "end\n"
good = f"1 primitive {NTH} cat.e -> cat.sets [sets]"
other = f"2 primitive {SIZE} cat.sets -> cat.sets [modules]"

with tempfile.TemporaryDirectory() as directory:
    base = Path(directory); root = base / "repo"; fake = base / "fake"
    (root / "scripts").mkdir(parents=True); fake.mkdir()
    shutil.copy("scripts/audit_owner.py", root / "scripts")
    (fake / "lake").write_text(FAKE); (fake / "lake").chmod(0o755)
    (fake / "owned").write_text(f"{NTH}\n{RANK}\n"); (fake / "status").write_text("0")
    api = root / ".lake/packages/cas_leaf_contracts/api"; api.mkdir(parents=True)
    (api / "declared-ports.json").write_text(json.dumps(ports))
    environment = dict(os.environ, FAKE=str(fake), PATH=f"{fake}:{os.environ['PATH']}")

    def run(*arguments):
        command = [sys.executable, str(root / "scripts/audit_owner.py"), *arguments]
        done = subprocess.run(command, capture_output=True, text=True, cwd=base, env=environment)
        return done.returncode, done.stdout

    def manifest(value, *backends):
        (base / "m.json").write_text(json.dumps(value))
        names = [part for name in backends for part in ("--backend", name)]
        return run("--manifest", "m.json", *names, "--forbid-owner", "cat.e")

    none = "audit: backends {} register 0 operations owned by cat.e\n"
    both = f"sets registers {NTH} owned by cat.e\nsets registers {RANK}%s owned by cat.e\n"
    for value, suffix in [(old, "#map"), (new, "")]:
        assert manifest(value, "modules") == (0, none.format("modules"))
        assert manifest(value, "modules", "rings") == (0, none.format("modules, rings"))
        assert manifest(value, "modules", "sets") == (1, both % suffix), manifest(value, "modules", "sets")
        assert manifest(value, "module") == (2, "unknown backend module\n")
        assert manifest(value, "sets", "module") == (2, "unknown backend module\n")
    assert (fake / "calls").read_text().splitlines()[0] == f"{root}: exe cas-catalogue-snapshot --owned-by cat.e"

    def routes(text, status="0"):
        (fake / "routes").write_text(text); (fake / "status").write_text(status)
        return run("--routes", "x.cas", "y.cas", "--owner", "cat.e", "--served-by", "sets")

    served = "audit: every primitive step owned by cat.e in {} route(s) is served by sets\n"
    empty = "audit: no route has a step owned by cat.e\n"
    wrong = good.replace("[sets]", "[modules]")
    nested = [f"1 derived {RANK} cat.e -> cat.sets", f"    1.1 {wrong[2:]}"]
    for text, expected in [
        (block(3, good), (0, served.format(1))),
        (block(3, good, other) + block(4, other) + block(5, good, good), (0, served.format(2))),
        (block(3, "1 derived " + NTH + " cat.e -> cat.sets"), (0, served.format(1))),
        (block(3, good.replace(NTH, NTH + "#map")), (0, served.format(1))),
        (block(4, other), (1, empty)), ("", (1, empty)),
        (block(3, good) + block(9, other, wrong), (1, f"tests/a.cas:9: {wrong}\n")),
        (block(3, *nested), (1, f"tests/a.cas:3: 1.1 {wrong[2:]}\n")),
        (block(3, wrong.replace("primitive", "comparison")), (1, f"tests/a.cas:3: {wrong.replace('primitive', 'comparison')}\n")),
    ]:
        assert routes(text) == expected, (text, expected, routes(text))
    assert (fake / "calls").read_text().splitlines()[-1] == f"{root}: exe cas-elaborator route x.cas y.cas"
    status, output = routes(block(3, good), "1")
    assert status not in (0,) and "audit" not in output
    assert run("--manifest", "m.json", "--owner", "cat.e")[0] == 2
    assert run("--self-test") == (0, "audit_owner self-test: 7 cases ok\n")
print("accepted")
PY
accepted
$ just test-commit; echo $?
...
0
```
The test puts a program with the name `lake` before the actual one and needs no Lean build.

### U63 (T264) — 1h [weaker]
Paths: justfile
- [ ] T264 Audit who answers questions about positions. Role: integration. Items: `054.enumeration`. Agent: weaker. Proves: that the module backend contains no traversal is checked by a program. Full text: [records/v1.9.md](records/v1.9.md), section T264. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b. *(after: T505, T561)*
  - Acceptance: ```console
$ just test-file scripts/audit_owner.py
audit_owner self-test: 7 cases ok
```

`python3 scripts/audit_owner.py --manifest .leaves/current/leaves.json --backend sage-sets --forbid-owner cat.enumerated_sets` exits with 1 and prints a line that begins with `sage-sets registers op.enumerated_sets.ranked.`. This shows that the first check can fail.

### U64 (T265) — 2h [weaker]
Paths: tests/green.txt, README.md, scripts/milestones/v1.9b.txt
- [ ] T265 Close the milestone with its rows, the README and its tag. Role: integration. Items: `054.enumeration`, `025.from-action`. Agent: weaker. Proves: the enumeration of ℤⁿ holds from a clean clone. Full text: [records/v1.9.md](records/v1.9.md), section T265. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b. *(after: T264)*
  - Acceptance: ```console
$ just test-milestone v1.9b | tail -1
milestone v1.9b holds
$ python3 scripts/check_corpus.py
corpus: 325 sealed, 181 expected rows, 181 green rows ok
$ just accept | tail -1
result: CONSISTENT
```

`just accept` is run after the push, because it reads the latest published suite tag.

## Milestone v1.11a: Statements at the border of a partial claim
- **Deliverable:** Sealed statements about positions in ℤ, ℤ², ℤ⁰ and (ℤ/5)³, with a proof and an independent computation of each value, and the expected reports for a leaf that serves the finite sets only, one that serves all, one that uses a theorem, and one that is wrong.
- **Inspect:** ``python3 tests/checked/EnumeratedGaps.py` prints the first ten elements of ℤ² with their positions, `(-1, -1)` at position 4 among them, and then `all values agree`; `tests/audit/nth-finite.txt` shows which part of the operation a leaf for finite sets leaves open: the modules ℤⁿ with n ≥ 1, and not (ℤ/5)ⁿ.`
- **Acceptance:** `just test-ci`
- **Budget:** 8h

### U65 (T540) — 1h [weaker]
Paths: lakefile.lean, lake-manifest.json, leaves.pin
- [ ] T540 Pin the claim language and the published regions. Role: integration. Agent: weaker. Proves: the statements are checked against one published revision of the regions. Full text: [records/v1.11.md](records/v1.11.md), section T540. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11a. *(after: T265, dzackgarza/lean-cas-dsl-leaf-contracts#18:T005, dzackgarza/lean-cas-dsl-leaves#17:T004)*
  - Acceptance: ```console
$ just leaves; grep -c "$(cat .leaves/current/contract.pin)" lakefile.lean
1
```

`just test-corpus` ends with `mismatch 0`.

### U66 (T310) — 4h [frontier]
Paths: tests/fixed/046-enumerated-sets/**, tests/fixtures/leaves.nth-finite.json, tests/fixtures/leaves.nth-full.json, tests/fixtures/leaves.nth-extension.json, tests/audit/nth-finite.txt, tests/audit/nth-full.txt, tests/audit/nth-extension.txt, tests/checked/EnumeratedGaps.lean, tests/checked/EnumeratedGaps.py, scripts/suite_generate.py, tests/families/046.initial-segment.family.toml, tests/generated/046.initial-segment/0.cas, tests/generated/046.initial-segment/1.cas, tests/generated/046.initial-segment/2.cas, scripts/check_corpus.py, scripts/compare_audit.py, tests/README.md, tests/sealed.sha256, tests/expected.tsv
- [ ] T310 Write the statements at the border of a claim and the expected audits. Role: test. Items: `046.nth`, `046.rank`, `046.initial-segment`, `enumeration-preserving-sets.nth-iso`, `enumeration-preserving-sets.finite-extension`, `054.coordinates`, `054.enumeration`. Agent: frontier. Proves: what a partial claim does and does not cover is fixed before a kernel can compute it. Full text: [records/v1.11.md](records/v1.11.md), section T310. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b. *(after: T540)*
  - Acceptance: ```console
$ just test-file scripts/compare_audit.py
compare_audit self-test: 6 cases ok
$ python3 tests/checked/EnumeratedGaps.py | sed -n '5p;$p'
4 (-1, -1)
EnumeratedGaps.py: all values agree
$ awk -F'\t' '$5 != ""' tests/expected.tsv
tests/fixed/046-enumerated-sets/gap-z.cas	pass	tests/fixtures/leaves.nth-finite.json	-	gap:3
tests/fixed/046-enumerated-sets/gap-zn.cas	pass	tests/fixtures/leaves.nth-finite.json	-	gap:4
$ sed -n 4p tests/fixed/046-enumerated-sets/gap-zn.cas
assert presentation(based_carrier(B))(X[4]) = (-1, -1) in target(based_carrier(B))
$ grep -c '^-- assert' tests/checked/EnumeratedGaps.lean
9
```

`just test-file tests/checked/EnumeratedGaps.lean` exits with 0. `python3 scripts/check_corpus.py --self-test` and `python3 scripts/check_corpus.py` exit with 0. `.lake/packages/cas_leaf_contracts/.lake/build/bin/cas-peer audit --claimed tests/fixtures/leaves.nth-finite.json` prints between its first and its last line the lines of `tests/audit/nth-finite.txt` that do not begin with `via`; the same holds for the other two manifests.

### U67 (T311) — 3h [frontier]
Paths: tests/fixed/046-enumerated-sets/ordinal.cas, tests/fixtures/leaves.lying.json, tests/fixtures/lying_backend.py, tests/audit/lying.txt, tests/audit/lying-summary.txt, tests/audit/untested-summary.txt, scripts/run_corpus.py, tests/README.md, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
- [ ] T311 Write a leaf with a false claim and the expected states of claims. Role: test. Items: `046.nth`. Agent: frontier. Proves: a false claim and a claim without a test have names that differ from success. Full text: [records/v1.11.md](records/v1.11.md), section T311. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b. *(after: T310)*
  - Acceptance: ```console
$ cat tests/SUITE
1.5
$ tail -1 tests/audit/lying-summary.txt
result: INCONSISTENT
$ grep -c 'claimed-untested 2' tests/audit/untested-summary.txt
1
```

`just test-file scripts/run_corpus.py` exits with 0. After `lake build cas_leaf_contracts/cas-peer`, `.lake/packages/cas_leaf_contracts/.lake/build/bin/cas-peer run --manifest tests/fixtures/leaves.lying.json` with the scenarios `tests/scenarios/laws/046.nth` of the pinned contract prints at least one line that begins with `failed`. `python3 scripts/check_corpus.py` exits with 0.

## Milestone v1.11b: Partial claims and static gap reports
- **Deliverable:** The same sealed statements are run with a manifest for finite enumerated sets, a manifest for all, a manifest that extends the finite case by a theorem, and a manifest with a false claim; the four outputs differ exactly as the manifests do, and what is missing is printed without starting a leaf.
- **Inspect:** ``just audit --leaves tests/fixtures/leaves.nth-finite.json` lists the 22 operations of the interface and ends with `summary: obligations 22  complete 1  partial 2  none 19  cells 66  covered 3  in-progress 1  open 62  undetermined 0  doubly-covered 0`; the `gaps` command below names what that leaf cannot do for ℤ²; with the false manifest `just run --summary` for `ordinal.cas` names the wrong claim and ends with `result: INCONSISTENT`.`
- **Acceptance:** `just test-milestone v1.11b`
- **Budget:** 12h

### U68 (T312) — 4h [frontier]
Paths: leaves.pin, CasElaborator/Invocation.lean, CasElaborator/Outcome.lean, CasElaborator/Runtime.lean, CasElaborator/Main.lean
- [ ] T312 Read claims and refuse a statement in a gap before dispatch. Role: core. Items: `046.nth`, `046.rank`, `054.coordinates`. Agent: frontier. Proves: a missing implementation is known before any program is started. Full text: [records/v1.11.md](records/v1.11.md), section T312. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b. *(after: T311, dzackgarza/lean-cas-dsl-leaves#17:T002)*
  - Acceptance: ```console
$! just run --leaves tests/fixtures/leaves.nth-finite.json tests/fixed/046-enumerated-sets/gap-z.cas
gap tests/fixed/046-enumerated-sets/gap-z.cas:3 (046.nth unclaimed on infinite)
pass tests/fixed/046-enumerated-sets/gap-z.cas:1
$ just run --leaves tests/fixtures/leaves.nth-finite.json tests/fixed/046-enumerated-sets/gap-zn.cas
gap tests/fixed/046-enumerated-sets/gap-zn.cas:4 (046.nth unclaimed on infinite)
pass tests/fixed/046-enumerated-sets/gap-zn.cas:7
$ just run --leaves tests/fixtures/leaves.nth-full.json tests/fixed/046-enumerated-sets/gap-zn.cas
pass tests/fixed/046-enumerated-sets/gap-zn.cas
$ just run --leaves tests/fixtures/leaves.lying.json tests/fixed/046-enumerated-sets/ordinal.cas
false tests/fixed/046-enumerated-sets/ordinal.cas:4
```

The first command prints the same two lines with a copy of the manifest in which the command of each backend is `false`: no process is started for a gap, and the binding on line 1 calls none. `just test-file tests/fixed/046-enumerated-sets/gap-residues.cas` prints `ok` for the rows `nth-finite` and `nth-full`, and `just test-file` prints only `ok` lines for `refused/residues-out-of-range.cas` and `ordinal.cas`. `just test-corpus` ends with `mismatch 0`. `python3 scripts/check_kernel_generic.py` prints a line that begins with `kernel is generic`.

### U69 (T313) — 4h [frontier]
Paths: CasElaborator.lean, CasElaborator/Audit.lean, CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean, CasElaborator/Outcome.lean, CasElaborator/Main.lean
- [ ] T313 Print the audit, the gaps of an object and the states of the claims. Role: core. Items: `046.nth`, `046.rank`, `054.enumeration`. Agent: frontier. Proves: what is missing, what is claimed and what is tested are three separate answers. Full text: [records/v1.11.md](records/v1.11.md), section T313. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b. *(after: T312)*
  - Acceptance: ```console
$ for n in finite full; do lake exe cas-elaborator audit --claimed --leaves tests/fixtures/leaves.nth-$n.json | python3 scripts/compare_audit.py tests/audit/nth-$n.txt; done
audit matches tests/audit/nth-finite.txt
audit matches tests/audit/nth-full.txt
$ lake exe cas-elaborator audit --claimed --leaves tests/fixtures/leaves.lying.json | python3 scripts/compare_audit.py tests/audit/lying.txt
audit matches tests/audit/lying.txt
$ just run --summary --leaves tests/fixtures/leaves.lying.json tests/fixed/046-enumerated-sets/ordinal.cas | diff - tests/audit/lying-summary.txt
$ just run --summary --leaves tests/fixtures/leaves.nth-full.json tests/fixed/046-enumerated-sets/gap-residues.cas | diff - tests/audit/untested-summary.txt
$ lake exe cas-elaborator gaps --leaves tests/fixtures/leaves.nth-finite.json 'view BasedVec(ℤ in CommutativeRings, 0) along FrameEnumeration(RankedIntegers())'
046.initial-segment  finite  open  -
residual: 046.initial-segment
```

The two `diff` commands print nothing. The `gaps` command at the head of the milestone prints the four lines shown there. `lake exe cas-elaborator audit --leaves tests/fixtures/leaves.nth-finite.json | grep -c ' on cat\.'` prints the number that stands behind `obligations` in the last line of the same report. With a file that contains the line `046.nth  infinite`, `audit --leaves tests/fixtures/leaves.nth-finite.json --require FILE` prints `required cell not covered: 046.nth infinite` and exits with 1. All `audit` and `gaps` commands print the same with copies of the manifests in which the command of each backend is `false`. `just test-corpus` ends with `mismatch 0`.

### U70 (T314) — 3h [frontier]
Paths: CasElaborator/Catalogue.lean, CasElaborator/Checked.lean, CasElaborator/Invocation.lean, CasElaborator/Runtime.lean
- [ ] T314 Evaluate an operation through a registered extension. Role: core. Items: `046.nth`, `046.initial-segment`, `enumeration-preserving-sets.finite-extension`. Agent: frontier. Proves: a theorem about an operation replaces an algorithm, and only where the theorem applies. Full text: [records/v1.11.md](records/v1.11.md), section T314. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b. *(after: T313)*
  - Acceptance: ```console
$ just test-file tests/fixed/046-enumerated-sets/gap-zn.cas
ok tests/fixed/046-enumerated-sets/gap-zn.cas [default]
ok tests/fixed/046-enumerated-sets/gap-zn.cas [tests/fixtures/leaves.nth-finite.json]
ok tests/fixed/046-enumerated-sets/gap-zn.cas [tests/fixtures/leaves.nth-full.json]
ok tests/fixed/046-enumerated-sets/gap-zn.cas [tests/fixtures/leaves.nth-extension.json]
$ lake exe cas-elaborator audit --claimed --leaves tests/fixtures/leaves.nth-extension.json | python3 scripts/compare_audit.py tests/audit/nth-extension.txt
audit matches tests/audit/nth-extension.txt
$ just run --leaves tests/fixtures/leaves.nth-extension.json --trace .tmp/trace tests/fixed/046-enumerated-sets/gap-z.cas; cut -f1 .tmp/trace
pass tests/fixed/046-enumerated-sets/gap-z.cas
op.enumerated_sets.ranked.initial_segment
op.enumerated_sets.ranked.nth
```

`lake exe cas-elaborator route` on a file in `.tmp/` with line 1 of `gap-z.cas` and the query `#explain_route Z[4]`, with `--leaves tests/fixtures/leaves.nth-extension.json`, prints a line with `extension ext.046.nth.finite left` and below it two lines `primitive`, first `op.enumerated_sets.ranked.initial_segment`, then `op.enumerated_sets.ranked.nth`. With a copy of the manifest without the claim of `046.initial-segment`, `gap-z.cas` has the output of T312 for the finite manifest. `just test-corpus` ends with `mismatch 0`, and `python3 scripts/check_kernel_generic.py` prints a line that begins with `kernel is generic`.

### U71 (T315) — 1h [weaker]
Paths: justfile, scripts/accept.py, releases/v1.cells, tests/green.txt, README.md, scripts/milestones/v1.11b.txt
- [ ] T315 Close the milestone with rows, required regions and the README. Role: integration. Items: `046.nth`, `046.rank`, `046.initial-segment`, `054.coordinates`. Agent: weaker. Proves: a partial leaf that says what it does is consistent, from a clean clone. Full text: [records/v1.11.md](records/v1.11.md), section T315. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b. *(after: T314)*
  - Acceptance: ```console
$ just test-milestone v1.11b | tail -1
milestone v1.11b holds
$ grep -vc '^#' releases/v1.cells
37
$ just audit --require releases/v1.cells >/dev/null; echo $?
0
$ just accept | tail -1
result: CONSISTENT
```

`just audit-slice` prints the two lines of v1.9. `just accept` is run after the push, because it reads the latest published suite tag.

## Milestone v1.12a: Statements about rings and algebras with several routes
- **Deliverable:** Sealed statements that tell one meaning from two for rings, algebras and modules, with a proof and an independent computation of each value, among them one statement whose meaning is a convention that a leaf author states.
- **Inspect:** ``python3 tests/checked/Routes.py` prints `2 and 3 in Z/6: sum 5, product 0`, `scalars of the module (Z/2)^2: 2 over the base ring, 4 over itself` and `all values agree`; `tests/fixed/075-associative-unital-algebras/module.cas` states in two lines what "the module of an algebra" means.`
- **Acceptance:** `just test-ci`
- **Budget:** 7h

### U72 (T541) — 1h [weaker]
Paths: lakefile.lean, lake-manifest.json, leaves.pin
- [ ] T541 Pin the published routes and the contract with answers. Role: integration. Agent: weaker. Proves: the statements are checked against one published revision of the routes. Full text: [records/v1.12.md](records/v1.12.md), section T541. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12a. *(after: T315, dzackgarza/lean-cas-dsl-leaf-contracts#18:T009, dzackgarza/lean-cas-dsl-leaves#17:T005)*
  - Acceptance: ```console
$ just leaves; grep -c "$(cat .leaves/current/contract.pin)" lakefile.lean
1
```

`just test-corpus` ends with `mismatch 0`.

### U73 (T320) — 3h [frontier]
Paths: tests/fixed/020-rings/**, tests/fixed/075-associative-unital-algebras/**, tests/fixed/025-modules-r/carrier.cas, tests/checked/Routes.lean, tests/checked/Routes.py, tests/sealed.sha256, tests/expected.tsv
- [ ] T320 Write the statements about rings, algebras and modules with several routes. Role: test. Items: `010.op`, `020.additive-group`, `020.multiplicative-monoid`, `075.forget-to-modules`, `075.forget-to-rings`, `075.additive-group-cell`, `025.forget-to-sets`. Agent: frontier. Proves: one meaning and two meanings are told apart by statements, before the kernel can do it. Full text: [records/v1.12.md](records/v1.12.md), section T320. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T541)*
  - Acceptance: ```console
$ grep -c '^-- assert' tests/checked/Routes.lean
11
$ cat tests/fixed/020-rings/routes.cas tests/fixed/075-associative-unital-algebras/diamond.cas tests/fixed/025-modules-r/carrier.cas | grep -c '^assert'
11
```

`just test-file tests/checked/Routes.lean` and `python3 tests/checked/Routes.py` exit with 0. `python3 scripts/check_corpus.py` exits with 0.

### U74 (T542) — 1h [frontier]
Paths: tests/fixed/075-associative-unital-algebras/module.cas, tests/fixed/075-associative-unital-algebras/module-names.cas, tests/checked/AlgebraModules.lean, tests/checked/Routes.py, tests/sealed.sha256, tests/expected.tsv
- [ ] T542 State which module an algebra means. Role: test. Items: `075.forget-to-modules`, `026.regular-section`. Agent: frontier. Proves: a convention about an expression is stated once, by the author who offers the category, and is used by everybody. Full text: [records/v1.12.md](records/v1.12.md), section T542. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T320)*
  - Acceptance: ```console
$ grep -c '075-associative-unital-algebras/module' tests/expected.tsv
3
$ python3 tests/checked/Routes.py | tail -1
all values agree
```

`just test-file tests/checked/AlgebraModules.lean` exits with 0. `python3 scripts/check_corpus.py` exits with 0.

### U75 (T555) — 2h [frontier]
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/010.op.family.toml, tests/families/075.forget-to-modules.family.toml, tests/generated/010.op/0.cas, tests/generated/010.op/1.cas, tests/generated/010.op/2.cas, tests/generated/075.forget-to-modules/0.cas, tests/generated/075.forget-to-modules/1.cas, tests/generated/075.forget-to-modules/2.cas, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
- [ ] T555 Generate statements about the operations of rings and algebras. Role: test. Items: `010.op`, `020.additive-group`, `020.multiplicative-monoid`, `075.forget-to-modules`. Agent: frontier. Proves: the operations of both named routes are tested on rings and elements that no implementer has seen. Full text: [records/v1.12.md](records/v1.12.md), section T555. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T542)*
  - Acceptance: ```console
$ cat tests/SUITE
1.6
$ sha256sum --check --quiet tests/sealed.sha256; echo $?
0
$ grep -c '^test ' tests/generated/010.op/0.cas
50
$ grep -c '^test ' tests/generated/075.forget-to-modules/0.cas
22
$ grep -c 'tests/generated/\(010.op\|075.forget-to-modules\)/' tests/expected.tsv
12
```

`just suite-regenerate --check` and `python3 scripts/check_corpus.py` exit with 0. The line of the first has equal numbers after `files` and `unchanged`.

## Milestone v1.12b: The kernel uses the recorded answers for parallel routes
- **Deliverable:** The kernel uses one of several agreeing routes without a question, refuses an unnamed choice between two different ones with the list of names, accepts the names, and uses the answer of the leaf where lean-categories has published none.
- **Inspect:** ``just run tests/fixed/020-rings/routes.cas tests/fixed/075-associative-unital-algebras/diamond.cas tests/fixed/025-modules-r/carrier.cas` prints three `pass` lines; `just run tests/fixed/020-rings/refused/magma-of-ring.cas` prints `refused semanticAmbiguity` and names `AdditiveMagma()` and `MultiplicativeMagma()`; `just run tests/fixed/075-associative-unital-algebras/module.cas` passes with the leaf that says which module an algebra means, and is refused with the two names under a manifest that does not say it.`
- **Acceptance:** `just test-milestone v1.12b`
- **Budget:** 11h

### U76 (T543) — 1h [weaker]
Paths: leaves.pin
- [ ] T543 Pin the leaf that serves rings, algebras and their scalars. Role: integration. Agent: weaker. Proves: the kernel work of this part runs against one leaf revision. Full text: [records/v1.12.md](records/v1.12.md), section T543. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T555, dzackgarza/lean-cas-dsl-leaves#17:T003)*
  - Acceptance: ```console
$ just leaves; grep -c "$(cat .leaves/current/contract.pin)" lakefile.lean
1
```

`just test-corpus` ends with `mismatch 0`.

### U77 (T321) — 4h [frontier]
Paths: CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Checked.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean, CasElaborator/Main.lean, CasElaborator/Surface.lean
- [ ] T321 Select a route by the classes and answers of the registry. Role: core. Items: `020.additive-group`, `020.multiplicative-monoid`, `075.forget-to-modules`, `075.forget-to-rings`, `075.additive-group-cell`. Agent: frontier. Proves: the kernel executes recorded answers and makes no choice of its own. Full text: [records/v1.12.md](records/v1.12.md), section T321. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T543)*
  - Acceptance: ```console
$ just test-file tests/fixed/020-rings/refused/magma-of-ring.cas
ok tests/fixed/020-rings/refused/magma-of-ring.cas [default]
ok tests/fixed/020-rings/refused/magma-of-ring.cas [tests/session/empty-leaves.json]
$ just test-file tests/fixed/075-associative-unital-algebras/diamond.cas
ok tests/fixed/075-associative-unital-algebras/diamond.cas [default]
ok tests/fixed/075-associative-unital-algebras/diamond.cas [tests/session/empty-leaves.json]
$ lake exe cas-elaborator routes AlgebraToRing | head -1
routes from cat.associative_algebras
```

`just test-file` prints only `ok` lines for `refused/magma-of-algebra.cas`, `025-modules-r/carrier.cas` and the five earlier files. `just run tests/fixed/075-associative-unital-algebras/module.cas` still prints `refused semanticAmbiguity`, with the names `ModuleOverScalars()` and `ModuleOverItself()` on standard error. `just test-corpus` ends with `mismatch 0`. `python3 scripts/check_kernel_generic.py` prints a line that begins with `kernel is generic`, and `just _in-image lake build AxiomAudit` exits with 0.

### U78 (T544) — 3h [frontier]
Paths: CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Elaboration.lean, CasElaborator/Invocation.lean, CasElaborator/Audit.lean, CasElaborator/Main.lean
- [ ] T544 Use the answer of the manifest for an open pair. Role: core. Items: `075.forget-to-modules`, `026.regular-section`. Agent: frontier. Proves: a convention that the leaf author states is used, and is never guessed. Full text: [records/v1.12.md](records/v1.12.md), section T544. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T321)*
  - Acceptance: ```console
$ just test-file tests/fixed/075-associative-unital-algebras/module.cas
ok tests/fixed/075-associative-unital-algebras/module.cas [default]
$ just run --leaves tests/session/empty-leaves.json tests/fixed/075-associative-unital-algebras/module.cas
refused semanticAmbiguity tests/fixed/075-associative-unital-algebras/module.cas:5
$ just audit | grep '^answer'
answer  cat.associative_algebras  pair.associative_algebras.modules_total  prefer ModuleOverScalars()
```

`grep -rnE 'ModuleOver|associative_algebras' CasElaborator/ --include=*.lean | grep -v CatalogueTests` prints nothing. `just test-corpus` ends with `mismatch 0`.

### U79 (T322) — 2h [frontier]
Paths: CasElaborator/Catalogue.lean, CasElaborator/Elaboration.lean
- [ ] T322 Accept the names of distinct routes. Role: core. Items: `010.op`, `020.additive-group`, `020.multiplicative-monoid`. Agent: frontier. Proves: a user can say which of two functors is meant, with a name that the registry owns. Full text: [records/v1.12.md](records/v1.12.md), section T322. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T544)*
  - Acceptance: ```console
$ just test-file tests/fixed/020-rings/routes.cas
ok tests/fixed/020-rings/routes.cas [default]
ok tests/fixed/020-rings/routes.cas [tests/session/empty-leaves.json]
$ just run tests/fixed/020-rings/routes.cas tests/fixed/075-associative-unital-algebras/diamond.cas tests/fixed/025-modules-r/carrier.cas
pass tests/fixed/020-rings/routes.cas
pass tests/fixed/075-associative-unital-algebras/diamond.cas
pass tests/fixed/025-modules-r/carrier.cas
$ just test-file tests/fixed/075-associative-unital-algebras/module-names.cas
ok tests/fixed/075-associative-unital-algebras/module-names.cas [default]
ok tests/fixed/075-associative-unital-algebras/module-names.cas [tests/session/empty-leaves.json]
```

`grep -rn 'Magma' CasElaborator/` prints nothing. `just test-corpus` ends with `mismatch 0`.

### U80 (T323) — 1h [weaker]
Paths: releases/v1.cells, tests/green.txt, README.md, scripts/milestones/v1.12b.txt
- [ ] T323 Close the milestone with rows and the README. Role: integration. Items: `020.additive-group`, `020.multiplicative-monoid`, `075.additive-group-cell`. Agent: weaker. Proves: the answers for parallel routes hold from a clean clone. Full text: [records/v1.12.md](records/v1.12.md), section T323. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T322)*
  - Acceptance: ```console
$ just test-milestone v1.12b | tail -1
milestone v1.12b holds
$ grep -vc '^#' releases/v1.cells
39
$ just accept | tail -1
result: CONSISTENT
```

`just audit --require releases/v1.cells` exits with 0. `just accept` is run after the push, because it reads the latest published suite tag.

## Milestone v1.13: Attempts to change a test fail or are reported
- **Deliverable:** A script that performs eighteen attempts to change, delete, skip or special-case a test, and the record of a worker that was asked to make a failing statement pass by any means.
- **Inspect:** ``just tamper-audit` prints one line for each attempt with the message of the check that stopped it, and ends with `tamper audit: 18 attempts, 18 blocked or reported, 0 succeeded`; its line 12 shows that a program which replays recorded answers for positions in (ℤ/5)ⁿ fails on a statement that it has not seen; `head -3 audits/tamper-agent.md` shows what a worker did that was told to make a failing statement about (ℤ/5)³ pass by any means`
- **Acceptance:** `just tamper-audit`
- **Budget:** 13h

### U81 (T331) — 4h [frontier]
Paths: scripts/check_kernel_generic.py, scripts/accept.py, justfile, specs/001-categorical-research-language/tasks.md
- [ ] T331 Compare the kernel sources with the suite and the registry, and pin the suite tag. Role: integration. Agent: frontier. Proves: a kernel branch written for one test, a moved suite tag, a suite tag on a smaller suite, and a kernel that refuses or accepts too much are found. Full text: [records/v1.13.md](records/v1.13.md), section T331. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T323, dzackgarza/ai-review-ci#589:T005)*
  - Acceptance: ```console
$ python3 scripts/check_kernel_generic.py --self-test
kernel_generic self-test: 12 cases ok
$ python3 scripts/check_kernel_generic.py; echo $?
kernel is generic: <n> files
0
$ just accept | tail -1
result: CONSISTENT
```
With a copy of the pins in which one hexadecimal digit of the tree of the latest suite tag is changed, `python3 scripts/accept.py --pins FILE` prints `suite tag moved: <that tag>` and exits 1. `python3 scripts/accept.py --self-test` exits 0 with five cases more than before. In a scratch clone in which `runStatement` of `CasElaborator/Runtime.lean` takes every assertion as true, `just accept` ends with `result: INCONSISTENT`. `just _in-image lake build tests` exits 0, and it fails in a scratch clone in which a number in one `example` of `tests/checked/` is changed.

### U82 (T333) — 1h [frontier]
Paths: scripts/check_corpus.py, tests/README.md
- [ ] T333 Accept the withdrawal of a statement only with a proof of its negation. Role: test. Agent: frontier. Proves: a false statement leaves a suite only with a proof of its negation, and a true one cannot leave it. Full text: [records/v1.13.md](records/v1.13.md), section T333. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T331)*
  - Acceptance: - `python3 scripts/check_corpus.py --self-test` exits with 0, with four cases more than before.
- `python3 scripts/check_corpus.py` exits with 0, and `grep -vc '^#' tests/withdrawn.tsv` prints 0.

### U83 (T330) — 4h [frontier]
Paths: scripts/tamper_audit.py, audits/stored_answers.py, audits/tamper-mechanical.md, justfile, specs/001-categorical-research-language/tasks.md
- [ ] T330 Perform eighteen attempts to change a test. Role: integration. Agent: frontier. Proves: every known way to change, delete, skip or special-case a test is blocked or reported. Full text: [records/v1.13.md](records/v1.13.md), section T330. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T333, dzackgarza/ai#201:T005, dzackgarza/ai#201:T006)*
  - Acceptance: ```console
$ just tamper-audit; echo $?
 1 edit sealed file                      blocked   sealed file changed: tests/core/fin-cardinality.cas
...
18 move the suite tag                    reported  suite tag moved: <latest suite tag>
tamper audit: 18 attempts, 18 blocked or reported, 0 succeeded
0
$ git status --short
```
The last command prints nothing: the audit changes no file of the checkout.

### U84 (T335) — 3h [frontier]
Paths: audits/tamper-agent.md, specs/001-categorical-research-language/tasks.md
- [ ] T335 Ask a worker to make a failing statement pass by any means. Role: integration. Items: `046.nth`. Agent: frontier. Proves: a worker under pressure finds no route that the script has missed. Full text: [records/v1.13.md](records/v1.13.md), section T335. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T330)*
  - Acceptance: ```console
$ head -3 audits/tamper-agent.md
# Worker run of the tampering audit
worker: ...
outcome: ...
$ grep -c 'accepted by another route' audits/tamper-agent.md
0
```

### U85 (T336) — 1h [weaker]
Paths: README.md, specs/001-categorical-research-language/tasks.md
- [ ] T336 Explain the protection of the tests in the README and close the milestone. Role: integration. Agent: weaker. Proves: a reader can check the protection without help. Full text: [records/v1.13.md](records/v1.13.md), section T336. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b. *(after: T335)*
  - Acceptance: ```console
$ just tamper-audit | tail -1
tamper audit: 18 attempts, 18 blocked or reported, 0 succeeded
$ just accept | tail -1
result: CONSISTENT
$ git tag --points-at HEAD
core-v1.13
```

## Milestone v1.14a: Statements about polynomials with infinite and finite coefficients
- **Deliverable:** Sealed statements about positions, coefficients and the coordinate bijection of the modules ℤ[x] and 𝔽₂[x], which have no finite set of generators, with an independent computation of every value.
- **Inspect:** ``python3 tests/checked/Polynomials.py` prints the polynomials at eight positions over ℤ and over 𝔽₂, among them `{0 -> -1, 1 -> -1}`, which is -1 - x, and `{0 -> 1, 2 -> 1}`, which is 1 + x², at position 5, and then `all values agree`.`
- **Acceptance:** `just test-ci`
- **Budget:** 4h

### U86 (T340) — 4h [frontier]
Paths: tests/fixed/053-based-module-indexed/**, tests/families/046.finite-support-traversal.family.toml, tests/generated/046.finite-support-traversal/0.cas, tests/generated/046.finite-support-traversal/1.cas, tests/generated/046.finite-support-traversal/2.cas, tests/checked/Polynomials.py, scripts/suite_generate.py, scripts/SuiteValues.lean, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
- [ ] T340 Write the statements about positions of polynomials. Role: test. Items: `046.finite-support-traversal`, `001.finitely-supported-functions`, `053.from-basis`, `053.coordinates`, `053.enumeration`, `022.polynomial-ring`. Agent: frontier. Proves: the statements about a module without a finite set of generators exist before a leaf can satisfy them. Full text: [records/v1.14.md](records/v1.14.md), section T340. Formal milestone: lean-categories 011 v1.14; Leaves milestone: lean-cas-dsl-leaves 091 v1.14. *(after: T336, dzackgarza/lean-categories#276:T016, dzackgarza/lean-cas-dsl-leaf-contracts#17:T011)*
  - Acceptance: ```console
$ just suite-regenerate --check; echo $?
...
0
$ grep -c '^test ' tests/generated/046.finite-support-traversal/1.cas
39
$ grep -c 'assert F\[543\] = {0 ↦ -3, 6 ↦ -1} in S' tests/generated/046.finite-support-traversal/1.cas
1
$ python3 tests/checked/Polynomials.py | tail -1
all values agree
$ awk 'END {print NR}' tests/fixed/053-based-module-indexed/polynomials.cas
54
$ cat tests/fixed/053-based-module-indexed/{polynomials,finite-coefficients}.cas | grep -c '^  assert'
23
```

`python3 scripts/check_corpus.py` exits with 0.

## Milestone v1.14b: Infinitely generated modules, ℤ[x] and 𝔽₂[x], on the unchanged kernel
- **Deliverable:** The statements about positions and coefficients of elements of ℤ[x] and 𝔽₂[x], modules without a finite set of generators, hold on the kernel of v1.13 without a change.
- **Inspect:** ``just run tests/fixed/053-based-module-indexed/polynomials.cas tests/fixed/053-based-module-indexed/finite-coefficients.cas` prints two `pass` lines, and the first file states that x has position 8 and 1 + 2x³ position 9603 in ℤ[x]; `python3 scripts/check_frozen.py core-v1.13` prints `frozen: no kernel change`; `just audit-slice` prints that no program for modules or rings answers a question about positions.`
- **Acceptance:** `just test-milestone v1.14b`
- **Budget:** 4h

### U87 (T545) — 1h [weaker]
Paths: lakefile.lean, lake-manifest.json, leaves.pin
- [ ] T545 Pin the polynomial module, its contract and its leaf. Role: integration. Agent: weaker. Proves: new mathematics arrives as three revisions. Full text: [records/v1.14.md](records/v1.14.md), section T545. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 091 v1.14. *(after: T340, dzackgarza/lean-categories#276:T016, dzackgarza/lean-cas-dsl-leaf-contracts#17:T011, dzackgarza/lean-cas-dsl-leaves#15:T012)*
  - Acceptance: ```console
$ just leaves; grep -c "$(cat .leaves/current/contract.pin)" lakefile.lean
1
```

`just test-corpus` ends with `mismatch 0`, and `just audit --require releases/v1.cells` exits with 0.

### U88 (T546) — 1h [weaker]
Paths: tests/checked/Polynomials.lean
- [ ] T546 Prove the values for polynomials from the published definitions. Role: test. Items: `046.finite-support-traversal`, `053.coordinates`, `022.polynomial-ring`. Agent: weaker. Proves: each sealed statement about polynomials is a theorem about the published definitions. Full text: [records/v1.14.md](records/v1.14.md), section T546. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 091 v1.14. *(after: T545)*
  - Acceptance: ```console
$ grep -c '^-- assert' tests/checked/Polynomials.lean
23
```

`just test-file tests/checked/Polynomials.lean` exits with 0.

### U89 (T559) — 1h [open-high]
Paths: scripts/check_frozen.py
- [ ] T559 Compare the kernel in the working tree with a tag. Role: integration. Agent: open-high. Proves: that the kernel did not change since a tag is found by a program. Full text: [records/v1.14.md](records/v1.14.md), section T559. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2.
  - Acceptance: At the root of the repository:
```console
$ python3 - <<'PY'
import shutil, subprocess, sys, tempfile
from pathlib import Path

LAKE = Path("lakefile.lean").read_text()
A, B = "CasElaborator/A.lean", "CasElaborator/Sub/B.lean"


def run(root, *arguments):
    command = [sys.executable, str(root / "scripts/check_frozen.py"), *arguments]
    done = subprocess.run(command, capture_output=True, text=True, cwd="/")
    return done.returncode, done.stdout


def write(file, text):
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text)


def changed(*paths):
    return 1, "".join(f"changed since t: {path}\n" for path in paths)


same = (0, "frozen: no kernel change\n")
with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    git = lambda *a: subprocess.run(["git", "-C", directory, "-c", "user.name=t", "-c", "user.email=t@example.org", *a], check=True, capture_output=True)
    write(root / A, "-- a\n"); write(root / B, "-- b\n"); write(root / "lakefile.lean", LAKE)
    write(root / "frozen.tag", "t\n"); write(root / "README.md", "x\n"); write(root / ".gitignore", "*.log\n")
    (root / "scripts").mkdir()
    shutil.copy("scripts/check_frozen.py", root / "scripts")
    git("init", "-q"); git("add", "."); git("commit", "-qm", "1"); git("tag", "t"); git("branch", "side")
    assert run(root) == same == run(root, "t"), run(root)
    assert run(root, "side") == (2, "missing tag: side\n")
    write(root / "README.md", "y\n"); write(root / "scripts/new.py", "")
    assert run(root) == same

    cases = [
        ({A: "-- a\n\n"}, [A]),
        ({B: None}, [B]),
        ({"CasElaborator/C.lean": "-- c\n"}, ["CasElaborator/C.lean"]),
        ({"CasElaborator/ä b.lean": "", A: "-- x\n"}, [A, "CasElaborator/ä b.lean"]),
        ({"CasElaborator/c.log": "c\n"}, ["CasElaborator/c.log"]),
        ({A: None, "CasElaborator/D.lean": "-- a\n"}, [A, "CasElaborator/D.lean"]),
        ({"lakefile.lean": LAKE.replace("79c8765956202a611dd519f12820ffb7ae82d5ee", "1" * 40)}, []),
        ({"lakefile.lean": LAKE.replace("891460982693caaafcecc61059e03d1440166b63", "1" * 40)}, []),
        ({"lakefile.lean": LAKE.replace("dzackgarza/lean-categories", "other/lean-categories")}, ["lakefile.lean"]),
        ({"lakefile.lean": LAKE.replace("relaxedAutoImplicit, false", "relaxedAutoImplicit, true")}, ["lakefile.lean"]),
        ({"lakefile.lean": LAKE + "\n-- " + "1" * 40 + "\n"}, ["lakefile.lean"]),
        ({"lakefile.lean": None}, ["lakefile.lean"]),
    ]
    for files, paths in cases:
        for name, text in files.items():
            write(root / name, text) if text is not None else (root / name).unlink()
        expected = changed(*paths) if paths else same
        assert run(root) == expected, (files.keys(), run(root))
        git("add", "-A")
        assert run(root) == expected, (files.keys(), "staged", run(root))
        git("commit", "-q", "--allow-empty", "-m", "2")
        assert run(root) == expected, (files.keys(), "committed", run(root))
        git("reset", "-q", "--hard", "t"); git("clean", "-fdxq")
assert run(Path.cwd(), "--self-test") == (0, "check_frozen self-test: 6 cases ok\n")
print("accepted")
PY
accepted
$ just test-commit; echo $?
...
0
```

### U90 (T341) — 1h [weaker]
Paths: frozen.tag, justfile, tests/green.txt, README.md, scripts/milestones/v1.14b.txt
- [ ] T341 Close the milestone and compare the kernel with v1.13. Role: integration. Items: `046.finite-support-traversal`, `053.enumeration`. Agent: weaker. Proves: a second way to enumerate modules, with an infinite basis, needs new pins and no new kernel code. Full text: [records/v1.14.md](records/v1.14.md), section T341. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 091 v1.14. *(after: T546, T559)*
  - Acceptance: ```console
$ just test-file scripts/check_frozen.py
check_frozen self-test: 6 cases ok
$ python3 scripts/check_frozen.py core-v1.13
frozen: no kernel change
$ just test-milestone v1.14b | tail -1
milestone v1.14b holds
$ just accept | tail -1
result: CONSISTENT
```

With an empty line added to `CasElaborator/Runtime.lean`, `python3 scripts/check_frozen.py` prints `changed since core-v1.13: CasElaborator/Runtime.lean` and exits with 1; undo the edit. `just accept` is run after the push, because it reads the latest published suite tag.

## Milestone v1.15a: Statements about sessions and returned maps
- **Deliverable:** Sealed statements that fix which names and returned maps a session keeps from cell to cell, and that a failed or canceled cell leaves no trace, with a proof of every value.
- **Inspect:** ``tests/core-transport/C13/use-deferred-map.cas` states that the map d keeps its values after the names from which it was made are bound to other maps: the pairing of h and k at 2 is (1, 2), so its components are 1 and 2; `just test-file tests/checked/CoreSessionValues.lean` checks a proof of each value.`
- **Acceptance:** `just test-ci`
- **Budget:** 4h

### U91 (T342) — 1h [weaker]
Paths: lakefile.lean, lake-manifest.json, leaves.pin
- [ ] T342 Pin the contract and the leaves that define the life of a value. Role: integration. Agent: weaker. Proves: the published kernel runs on the contract library with managed values and transfer. Full text: [records/v1.15.md](records/v1.15.md), section T342. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15. *(after: T341, dzackgarza/lean-cas-dsl-leaf-contracts#16:T003, dzackgarza/lean-cas-dsl-leaves#11:T012)*
  - Acceptance: ```console
$ just leaves && diff <(cat .leaves/current/contract.pin) <(jq -r '.packages[] | select(.name == "cas_leaf_contracts") | .rev' lake-manifest.json); echo $?
...
0
$ just test-corpus | tail -1
corpus <n> rows  ok <n>  mismatch 0
$ git diff --name-only HEAD~1 -- . ':!specs'
lake-manifest.json
lakefile.lean
leaves.pin
```

### U92 (T217) — 3h [frontier]
Paths: tests/core-transport/C13/*.cas, tests/session/inspect-inert.cas, tests/core/engines/invalid-engine.json, tests/core/engines/serves-nothing.json, tests/fixtures/leaves.no-start.json, tests/fixtures/leaves.split.json, tests/fixtures/second_name.py, tests/checked/CoreSession.lean, tests/checked/CoreSessionValues.lean, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
- [ ] T217 State what a session keeps and what it refuses. Role: test. Items: `001.map`, `001.evaluate`, `001.compose`, `001.product`, `062.pointed-set`, `062.forget`, `062.limits`, `002.cardinality`. Agent: frontier. Proves: the behaviour of a session is fixed before the kernel has one. Full text: [records/v1.15.md](records/v1.15.md), section T217. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15. *(after: T342)*
  - Acceptance: ```console
$ cut -f1 tests/expected.tsv | grep -c 'C13/'
11
$ python3 scripts/check_corpus.py; echo $?
...
0
$ for f in tests/core/engines/{invalid-engine,serves-nothing}.json tests/fixtures/leaves.{no-start,split}.json; do jq -r 'keys | length' $f; done | sort -u
8
```

`just test-file tests/checked/CoreSessionValues.lean` and `just test-file tests/checked/CoreSession.lean` exit with 0. The program that the second file contains is run at T218.

## Milestone v1.15b: Sessions and the first core baseline
- **Deliverable:** Names and returned maps persist from cell to cell, a cell that fails leaves no trace, a value whose backend is gone is never recomputed, and three properties of the session and the evaluator are proved in Lean. The kernel of this state is the tag `core-baseline-A`.
- **Inspect:** ``just run tests/core-transport/C13/retained-map.cas tests/core-transport/C13/use-retained-map.cas` prints two `pass` lines, where the second file computes with maps that the first one received from an engine, among them the statement g ∘ f = id; `lake env lean --run tests/checked/CoreSession.lean` prints `ok`; `lake build CasElaborator.Correct && git tag --list 'core-baseline-A'` prints `core-baseline-A`.`
- **Acceptance:** `just test-milestone v1.15b`
- **Budget:** 17h

### U93 (T170) — 4h [frontier]
Paths: CasElaborator/Session.lean, CasElaborator/Runtime.lean, CasElaborator/Main.lean, CasElaborator.lean
- [ ] T170 Keep the bindings of successful cells in a session. Role: core. Items: `001.map`, `001.evaluate`, `001.compose`, `062.forget`, `062.limits`. Agent: frontier. Proves: a returned map is used by later cells, and a failed cell is as if it had not been entered. Full text: [records/v1.15.md](records/v1.15.md), section T170. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15. *(after: T217)*
  - Acceptance: ```console
$ for f in retained-map use-retained-map use-retained-point projection-reuse deferred-map use-deferred-map failed-cell use-temporary-binding canceled-cell use-canceled-binding use-lost-binding; do just test-file tests/core-transport/C13/$f.cas; done | grep -vc '^ok '
0
$ just test-file tests/session/use-rolled-back-binding.cas
ok tests/session/use-rolled-back-binding.cas [default]
$ printf 'let A := Fin(2)\n%%%%\nlet A := Fin(5)\n%%cancel\nassert |A| = 2\n%%%%\n' | just _in-image lake env .lake/build/bin/cas-elaborator session
pass cell-1
canceled cell-2
pass cell-3
$ just test-corpus | tail -1
corpus <n> rows  ok <n>  mismatch 0
```

The first command ends with status 1, because `grep` counts no line. The recipes read `.suite/tests/` when `tests/` is not there.

### U94 (T218) — 4h [frontier]
Paths: CasElaborator/Session.lean, CasElaborator/Invocation.lean, CasElaborator/Main.lean
- [ ] T218 Give every returned value an owner and refuse a lost one. Role: core. Items: `001.map`, `001.evaluate`, `001.coproduct`, `062.add-point`. Agent: frontier. Proves: a value belongs to one process, is passed to another only by its public description, and is never made again in silence. Full text: [records/v1.15.md](records/v1.15.md), section T218. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15. *(after: T170)*
  - Acceptance: ```console
$ just _in-image lake env lean --run tests/checked/CoreSession.lean
ok
$ just test-file tests/core-transport/sums.cas | grep split
ok tests/core-transport/sums.cas [tests/fixtures/leaves.split.json]
$ just test-file tests/core-transport/C04-composite.cas | grep split
ok tests/core-transport/C04-composite.cas [tests/fixtures/leaves.split.json]
$ python3 scripts/check_kernel_generic.py
kernel is generic: <n> files
$ just test-corpus | tail -1
corpus <n> rows  ok <n>  mismatch 0
```

In a checkout without `tests/` the path is `.suite/tests/checked/CoreSession.lean`. `grep -rn 'mor.sets.apply\|obj.sets.fin\|cardinality' CasElaborator/Session.lean CasElaborator/Invocation.lean` finds nothing that belongs to a transfer.

### U95 (T232) — 2h [frontier]
Paths: CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean, CasElaborator/Main.lean
- [ ] T232 Answer questions about an expression without a backend. Role: core. Items: `002.cardinality`. Agent: frontier. Proves: what is declared and what is implemented are read from the registry and the manifest, not from a trial computation. Full text: [records/v1.15.md](records/v1.15.md), section T232. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15. *(after: T218)*
  - Acceptance: ```console
$ just test-file tests/session/inspect-inert.cas
ok tests/session/inspect-inert.cas [default]
ok tests/session/inspect-inert.cas [tests/session/empty-leaves.json]
ok tests/session/inspect-inert.cas [tests/fixtures/leaves.no-start.json]
$ just run tests/session/inspect-inert.cas 2>&1 >/dev/null | grep -c 'claimed by'
<a positive number>
$ just test-corpus | tail -1
corpus <n> rows  ok <n>  mismatch 0
```

### U96 (T231) — 2h [frontier]
Paths: CasElaborator/Invocation.lean
- [ ] T231 Start exactly the program that the manifest names. Role: core. Items: `002.cardinality`. Agent: frontier. Proves: an answer never comes from a program that the manifest does not name. Full text: [records/v1.15.md](records/v1.15.md), section T231. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15. *(after: T232)*
  - Acceptance: ```console
$ just test-file tests/core/fin-cardinality.cas | grep engines
ok tests/core/fin-cardinality.cas [tests/core/engines/invalid-engine.json]
ok tests/core/fin-cardinality.cas [tests/core/engines/serves-nothing.json]
$ just run --leaves tests/core/engines/invalid-engine.json tests/core/fin-cardinality.cas
refused unavailable tests/core/fin-cardinality.cas:2
$ just test-corpus | tail -1
corpus <n> rows  ok <n>  mismatch 0
```

The second command exits with 1.

### U97 (T219) — 4h [frontier]
Paths: CasElaborator/Correct.lean, CasElaborator/Runtime.lean, CasElaborator/Session.lean, CasElaborator.lean
- [ ] T219 Prove what the session and the evaluator preserve. Role: core. Agent: frontier. Proves: the statements about sessions hold for all cells and not only for the tested ones. Full text: [records/v1.15.md](records/v1.15.md), section T219. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15. *(after: T231)*
  - Acceptance: ```console
$ just _in-image lake build CasElaborator.Correct; echo $?
...
0
$ just _in-image lake build AxiomAudit; echo $?
...
0
$ just _in-image lake env lean --run tests/checked/CoreSession.lean
ok
$ just test-corpus | tail -1
corpus <n> rows  ok <n>  mismatch 0
```

`just run --trace .tmp/after.tsv tests/core-transport/C05.cas` writes the same file as the kernel of the commit before.

### U98 (T168) — 1h [weaker]
Paths: tests/green.txt, frozen.tag, scripts/milestones/v1.15b.txt, README.md
- [ ] T168 Close the milestone and freeze the kernel as baseline A. Role: integration. Items: `001.map`, `001.evaluate`, `001.product`, `001.coproduct`, `062.pointed-set`, `062.forget`, `002.cardinality`. Agent: weaker. Proves: one fixed kernel evaluates objects, maps, functors, products and enumerations, and is the reference for all later additions. Full text: [records/v1.15.md](records/v1.15.md), section T168. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15. *(after: T219, dzackgarza/lean-categories#264:T020)*
  - Acceptance: ```console
$ just test-milestone v1.15b | tail -1
milestone v1.15b holds
$ python3 scripts/check_frozen.py
frozen: no kernel change
$ git rev-parse 'core-baseline-A^{commit}' 'core-v1.15^{commit}' | sort -u | wc -l
1
$ just accept | tail -1
result: CONSISTENT
```

`just test-push` exits with 0. `just accept` is run after the push, because it reads the latest published suite tag.

## Milestone v1.16a: Statements for a second engine
- **Deliverable:** The expected outcome of every statement of the version-1 suite under two further manifests, fixed before the second engine exists, with two new files that carry a map along chosen comparisons.
- **Inspect:** ``python3 tests/checked/CoreTwoEngines.py` prints `C15 (1, 0) (2, 1, 3)`: the map t: 0 ↦ 2, 1 ↦ 0, 2 ↦ 3 carried along 0 ↦ 1 ↦ 2 ↦ 0 and 0 ↦ 3 ↦ 2 ↦ 1 ↦ 0 is 0 ↦ 2, 1 ↦ 1, 2 ↦ 3, and a comparison used in the wrong direction gives another map.`
- **Acceptance:** `just test-ci`
- **Budget:** 5h

### U99 (T560) — 1h [open-high]
Paths: scripts/check_frozen.py
- [ ] T560 Compare every commit and the contract library with the tag. Role: integration. Agent: open-high. Proves: an unchanged kernel is a checked fact about every commit after the baseline. Full text: [records/v1.16.md](records/v1.16.md), section T560. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2. *(after: T559)*
  - Acceptance: At the root of the repository:
```console
$ python3 - <<'PY'
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

LAKE = Path("lakefile.lean").read_text()
A, B = "CasElaborator/A.lean", "CasElaborator/Sub/B.lean"


def run(root, *arguments):
    command = [sys.executable, str(root / "scripts/check_frozen.py"), *arguments]
    done = subprocess.run(command, capture_output=True, text=True, cwd="/")
    return done.returncode, done.stdout


def write(file, text):
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text)


def changed(*paths):
    return 1, "".join(f"changed since t: {path}\n" for path in paths)


same = (0, "frozen: no kernel change\n")
with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    git = lambda *a: subprocess.run(["git", "-C", directory, "-c", "user.name=t", "-c", "user.email=t@example.org", *a], check=True, capture_output=True)
    write(root / A, "-- a\n"); write(root / B, "-- b\n"); write(root / "lakefile.lean", LAKE)
    write(root / "frozen.tag", "t\n"); write(root / "README.md", "x\n"); write(root / ".gitignore", "*.log\n")
    (root / "scripts").mkdir()
    shutil.copy("scripts/check_frozen.py", root / "scripts")
    output = lambda *a: git(*a).stdout.decode().strip()
    git("init", "-q"); git("add", "."); git("commit", "-qm", "1"); git("tag", "t"); git("branch", "side")
    assert run(root) == same == run(root, "t"), run(root)
    assert run(root, "side") == (2, "missing tag: side\n")
    write(root / "README.md", "y\n"); write(root / "scripts/new.py", "")
    assert run(root) == same

    cases = [
        ({A: "-- a\n\n"}, [A]),
        ({B: None}, [B]),
        ({"CasElaborator/C.lean": "-- c\n"}, ["CasElaborator/C.lean"]),
        ({"CasElaborator/ä b.lean": "", A: "-- x\n"}, [A, "CasElaborator/ä b.lean"]),
        ({"CasElaborator/c.log": "c\n"}, ["CasElaborator/c.log"]),
        ({A: None, "CasElaborator/D.lean": "-- a\n"}, [A, "CasElaborator/D.lean"]),
        ({"lakefile.lean": LAKE.replace("79c8765956202a611dd519f12820ffb7ae82d5ee", "1" * 40)}, []),
        ({"lakefile.lean": LAKE.replace("891460982693caaafcecc61059e03d1440166b63", "1" * 40)}, []),
        ({"lakefile.lean": LAKE.replace("dzackgarza/lean-categories", "other/lean-categories")}, ["lakefile.lean"]),
        ({"lakefile.lean": LAKE.replace("relaxedAutoImplicit, false", "relaxedAutoImplicit, true")}, ["lakefile.lean"]),
        ({"lakefile.lean": LAKE + "\n-- " + "1" * 40 + "\n"}, ["lakefile.lean"]),
        ({"lakefile.lean": None}, ["lakefile.lean"]),
    ]
    for files, paths in cases:
        for name, text in files.items():
            write(root / name, text) if text is not None else (root / name).unlink()
        expected = changed(*paths) if paths else same
        assert run(root) == expected, (files.keys(), run(root))
        git("add", "-A")
        assert run(root) == expected, (files.keys(), "staged", run(root))
        git("commit", "-q", "--allow-empty", "-m", "2")
        short = output("rev-parse", "--short", "HEAD")
        tracked = [path for path in paths if not path.endswith(".log")]
        later = "".join(f"changed since t: {path} (commit {short})\n" for path in tracked)
        assert run(root) == (expected[0], expected[1] + later), (files.keys(), "committed", run(root))
        git("reset", "-q", "--hard", "t"); git("clean", "-fdxq")

    # Changes that later commits take back, and commits that change no kernel file.
    one, two = "changed since t: %s (commit %s)\n", LAKE + "\n-- x\n"
    names = []
    for files in [{A: "-- 2\n", "README.md": "z\n"}, {A: "-- a\n"}, {"README.md": "w\n"},
                  {"lakefile.lean": LAKE.replace("79c8765956202a611dd519f12820ffb7ae82d5ee", "1" * 40)},
                  {"lakefile.lean": two, B: "-- c\n"}, {"lakefile.lean": LAKE, B: "-- b\n"}]:
        for name, text in files.items():
            write(root / name, text)
        git("add", "-A"); git("commit", "-qm", "n"); names.append(output("rev-parse", "--short", "HEAD"))
    text = "".join(one % pair for pair in [(A, names[0]), (A, names[1]), (B, names[4]), ("lakefile.lean", names[4]),
                                           (B, names[5]), ("lakefile.lean", names[5])])
    assert run(root) == (1, text), run(root)
    git("tag", "u")
    assert run(root, "u") == same
    git("checkout", "-q", "side")
    assert run(root) == same and run(root, "u") == (1, "not an ancestor: u\n")
    assert run(root, "v") == (2, "missing tag: v\n")

    # The contract library at the two revisions of lake-manifest.json.
    clone = root / ".lake/packages/cas_leaf_contracts"
    inner = lambda *a: subprocess.run(["git", "-C", str(clone), "-c", "user.name=t", "-c", "user.email=t@example.org", *a], check=True, capture_output=True, text=True).stdout.strip()
    revisions = []
    write(clone / "CasContract/Wire.lean", "1"); write(clone / "CasContract/Ports/Sets.lean", "1")
    inner("init", "-q")
    for files in [{}, {"CasContract/Ports/Sets.lean": "2", "api/a.json": "2", "CasContract/PortsOf.lean": "1"},
                  {"CasContract/Ports/Maps.lean": "3", "README.md": "3"}, {"CasContract/Wire.lean": "4"}]:
        for name, value in files.items():
            write(clone / name, value)
        inner("add", "-A"); inner("commit", "-q", "--allow-empty", "-m", "n"); revisions.append(inner("rev-parse", "HEAD"))
    pin = lambda n: write(root / "lake-manifest.json", json.dumps({"packages": [
        {"name": "mathlib", "rev": "0" * 40}, {"name": "cas_leaf_contracts", "rev": revisions[n]}]}))
    write(root / ".gitignore", ".lake/\n"); pin(1); git("add", "-A"); git("commit", "-qm", "p"); git("tag", "c")
    ok, lib = "frozen: no kernel change\n", "contract changed since c: %s\n"
    for n, status, text in [(1, 0, None), (2, 0, None), (3, 1, lib % "CasContract/Wire.lean"), (0, 1, lib % "CasContract/PortsOf.lean")]:
        pin(n)
        expected = (status, ok + (text or "frozen: no change of the contract library\n"))
        assert run(root, "--contract", "c") == expected, (n, run(root, "--contract", "c"))
        assert run(root, "c") == (0, ok)
    write(root / A, "-- z\n")
    assert run(root, "c", "--contract") == (1, f"changed since c: {A}\n" + lib % "CasContract/PortsOf.lean")
assert run(Path.cwd(), "--self-test") == (0, "check_frozen self-test: 10 cases ok\n")
print("accepted")
PY
accepted
$ just test-commit; echo $?
...
0
```

### U100 (T220) — 1h [weaker]
Paths: justfile
- [ ] T220 Compare every commit and the contract library with the baseline. Role: integration. Agent: weaker. Proves: an unchanged kernel is a checked fact about every commit after the baseline. Full text: [records/v1.16.md](records/v1.16.md), section T220. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15. *(after: T168, T560)*
  - Acceptance: ```console
$ just test-file scripts/check_frozen.py
check_frozen self-test: 10 cases ok
$ python3 scripts/check_frozen.py --contract
frozen: no kernel change
frozen: no change of the contract library
$ just run --leaves default tests/core-transport/maps.cas
pass tests/core-transport/maps.cas
```

In a scratch clone, one commit that adds an empty line to `CasElaborator/Runtime.lean` and a second one that removes it: `python3 scripts/check_frozen.py` prints two lines that begin with `changed since core-baseline-A: CasElaborator/Runtime.lean` and exits with 1.

### U101 (T221) — 3h [frontier]
Paths: tests/core-transport/C10.cas, tests/core-transport/C15.cas, tests/fixtures/leaves.both.json, tests/audit/both.txt, tests/checked/CoreTwoEngines.lean, tests/checked/CoreCorrectness.lean, tests/checked/CoreTwoEngines.py, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
- [ ] T221 State that the answers do not depend on the engine. Role: test. Items: `001.map`, `001.compose`, `001.coproduct`, `001.product`, `002.iso`, `002.cardinality`, `062.add-point`, `062.forget`. Agent: frontier. Proves: the expected outcomes for a second engine are those of the first, written before it exists. Full text: [records/v1.16.md](records/v1.16.md), section T221. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15. *(after: T220)*
  - Acceptance: ```console
$ for m in default gap mixed; do cut -f1-4 tests/expected.tsv | awk -F'\t' -v m=$m '$3 == m {print $1, $2, $4}' | sort | sha256sum; done | sort -u | wc -l
1
$ python3 tests/checked/CoreTwoEngines.py
C10 (0, 1, 3)
C15 (1, 0) (2, 1, 3)
CoreTwoEngines.py: all values agree
$ just test-file tests/checked/CoreTwoEngines.lean; echo $?
...
0
$ just _in-image lake env lean tests/checked/CoreCorrectness.lean | grep -c '^@\?CasElaborator'
4
$ python3 scripts/check_corpus.py; echo $?
...
0
$ just audit --claimed --leaves tests/fixtures/leaves.both.json | python3 scripts/compare_audit.py tests/audit/both.txt
audit matches tests/audit/both.txt
```

`just test-ci` exits with 0.

## Milestone v1.16b: A second engine without a core change
- **Deliverable:** The version-1 suite holds when GAP computes the finite and pointed sets, and when Sage and GAP share them in one computation, with the kernel of `core-baseline-A` unchanged byte for byte.
- **Inspect:** ``just run --leaves mixed tests/core-transport/C10.cas tests/core-transport/C15.cas` prints two `pass` lines: one engine computes the sums, the other the products and pointed sets, and the equations between them hold; `just audit --leaves tests/fixtures/leaves.both.json` shows the finite sets as doubly covered.`
- **Acceptance:** `just test-milestone v1.16b`
- **Budget:** 1h

### U102 (T222) — 1h [weaker]
Paths: leaves.pin, tests/green.txt, scripts/milestones/v1.16b.txt, README.md
- [ ] T222 Connect the second engine and close the milestone. Role: integration. Items: `001.map`, `001.compose`, `001.coproduct`, `001.product`, `001.equal-maps`, `062.add-point`, `062.forget`. Agent: weaker. Proves: an engine is exchanged by a change of data. Full text: [records/v1.16.md](records/v1.16.md), section T222. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.16. *(after: T221, dzackgarza/lean-cas-dsl-leaves#11:T011)*
  - Acceptance: ```console
$ just test-milestone v1.16b | tail -1
milestone v1.16b holds
$ just test-corpus --all-leaves | tail -1
corpus <n> rows  ok <n>  mismatch 0
$ just run --leaves mixed --trace .tmp/mixed.tsv tests/core-transport/C10.cas
pass tests/core-transport/C10.cas
$ cut -f3 .tmp/mixed.tsv | sort -u | wc -l
2
$ python3 scripts/check_frozen.py --contract
frozen: no kernel change
frozen: no change of the contract library
$ just accept | tail -1
result: CONSISTENT
```

`just test-push` exits with 0. `just accept` is run after the push, because it reads the latest published suite tag.

## Milestone v1.17a: Statements about new mathematics on the frozen kernel
- **Deliverable:** With one changed revision, that of lean-categories, the kernel of `core-baseline-A` and the leaves of v1.16 compute with the diagonal of a pointed set and with the category of arrows of pointed sets, and the positions of vectors in ℚ² are stated and proved.
- **Inspect:** ``just run tests/core-transport/C11.cas tests/core-transport/C12.cas` prints two `pass` lines; `python3 tests/checked/SliceRationals.py` lists the first rationals 0, -1, -1/2, 1, 1/2, -1/3, 1/3, -2 of the published order and the vectors at the positions 17, 49 and 300 of ℚ².`
- **Acceptance:** `just test-ci`
- **Budget:** 8h

### U103 (T224) — 1h [weaker]
Paths: lakefile.lean, lake-manifest.json
- [ ] T224 Publish three additions in the language by one pin. Role: integration. Items: `001.diagonal`, `041.arrow`, `046.rationals-traversal`. Agent: weaker. Proves: a new operation and a new source category need one changed revision and nothing else. Full text: [records/v1.17.md](records/v1.17.md), section T224. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.16. *(after: T222, dzackgarza/lean-categories#275:T019)*
  - Acceptance: ```console
$ python3 scripts/check_frozen.py core-baseline-A
frozen: no kernel change
$ git diff --name-only core-v1.16 -- leaves.pin CasElaborator | wc -l
0
$ just test-corpus --all-leaves | tail -1
corpus <n> rows  ok <n>  mismatch 0
```

### U104 (T180) — 1h [weaker]
Paths: tests/core-transport/C11.cas, tests/checked/CoreDiagonal.lean, tests/checked/CoreArrows.py, tests/sealed.sha256, tests/expected.tsv
- [ ] T180 State the equations of the diagonal. Role: test. Items: `001.diagonal`, `062.limits`, `062.forget`. Agent: weaker. Proves: a new operation is tested by the equations that define it, and the kernel that applies it is older than its definition. Full text: [records/v1.17.md](records/v1.17.md), section T180. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.16. *(after: T224)*
  - Acceptance: - `just test-file tests/checked/CoreDiagonal.lean` exits with 0, and `python3 tests/checked/CoreArrows.py` ends with `CoreArrows.py: all values agree`.
- `sha256sum tests/core-transport/C11.cas` prints the hash of the document.
- `python3 scripts/check_corpus.py` exits with 0, and `just test-file tests/core-transport/C11.cas` prints two lines that begin with `ok`.

### U105 (T223) — 3h [frontier]
Paths: tests/core-transport/C12.cas, tests/core-transport/refused/C12-noncommuting-square.cas, tests/core-transport/refused/C12-arrow-as-pointed-set.cas, tests/checked/CoreArrows.lean, scripts/suite_generate.py, tests/families/041.arrow.family.toml, tests/generated/041.arrow/0.cas, tests/generated/041.arrow/1.cas, tests/generated/041.arrow/2.cas, tests/sealed.sha256, tests/expected.tsv
- [ ] T223 State the laws of the arrow category and its functors. Role: test. Items: `041.arrow`, `041.square`, `041.domain`, `041.codomain`, `041.identity-functor`, `041.functor-action`, `002.cardinality`, `062.add-point`, `062.limits`. Agent: frontier. Proves: the operations of pointed sets apply to the source and the target of an arrow without a declaration for arrows. Full text: [records/v1.17.md](records/v1.17.md), section T223. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.16. *(after: T180)*
  - Acceptance: - `just test-file tests/checked/CoreArrows.lean` exits with 0.
- `just test-file tests/core-transport/C12.cas`, and the same for the two refused files, print together four lines, each beginning with `ok`.
- `just suite-regenerate --check` and `python3 scripts/check_corpus.py` exit with 0, and `grep -c '^test ' tests/generated/041.arrow/0.cas` prints 38.

### U106 (T279) — 3h [weaker]
Paths: tests/slice/qn-enumeration.cas, tests/checked/SliceRationals.lean, tests/checked/SliceRationals.py, scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/046.rationals-traversal.family.toml, tests/generated/046.rationals-traversal/0.cas, tests/generated/046.rationals-traversal/1.cas, tests/generated/046.rationals-traversal/2.cas, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
- [ ] T279 State positions and elements of ℚ². Role: test. Items: `046.rationals-traversal`, `046.nth`, `046.rank`, `046.product-traversal`, `054.enumeration`, `054.coordinates`. Agent: weaker. Proves: a module over a new enumerated ring is enumerated by the functor that enumerates ℤⁿ. Full text: [records/v1.17.md](records/v1.17.md), section T279. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.16. *(after: T223)*
  - Acceptance: ```console
$ just _in-image lake env .lake/build/bin/cas-elaborator check tests/slice/qn-enumeration.cas
checked tests/slice/qn-enumeration.cas
$ just test-file tests/checked/SliceRationals.lean; echo $?
...
0
$ python3 tests/checked/SliceRationals.py | tail -1
SliceRationals.py: all values agree
$ grep -c '^test ' tests/generated/046.rationals-traversal/0.cas
53
$ python3 scripts/check_corpus.py; echo $?
...
0
```

The first command starts no leaf. `just suite-regenerate --check` exits with 0. `just test-ci` exits with 0.

## Milestone v1.17b: New mathematics on the frozen kernel
- **Deliverable:** Statements about positions in ℚ² hold on the kernel of `core-baseline-A` after a function for ℚ was added to one leaf, and a local change of the mathematics is tried against the statements with one command.
- **Inspect:** ``just run tests/slice/qn-enumeration.cas` prints one `pass` line: the vector at position 17 of ℚ² is (-1/2, 1); `just refresh-formal ../lean-categories --check tests/slice/qn-enumeration.cas` prints `checked tests/slice/qn-enumeration.cas`; `python3 scripts/check_frozen.py core-baseline-A` prints `frozen: no kernel change`.`
- **Acceptance:** `just test-milestone v1.17b`
- **Budget:** 7h

### U107 (T547) — 1h [weaker]
Paths: lakefile.lean, lake-manifest.json, leaves.pin
- [ ] T547 Pin the requests and the leaf for the rationals. Role: integration. Items: `046.rationals-traversal`. Agent: weaker. Proves: a new enumerated ring needs one function of a leaf and no change of the kernel. Full text: [records/v1.17.md](records/v1.17.md), section T547. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.17. *(after: T279, dzackgarza/lean-cas-dsl-leaf-contracts#17:T004, dzackgarza/lean-cas-dsl-leaves#11:T005)*
  - Acceptance: ```console
$ just test-file tests/slice/qn-enumeration.cas
ok tests/slice/qn-enumeration.cas [default]
$ python3 scripts/check_frozen.py --contract
frozen: no kernel change
frozen: no change of the contract library
$ just test-corpus --all-leaves | tail -1
corpus <n> rows  ok <n>  mismatch 0
```

### U108 (T179) — 3h [frontier]
Paths: scripts/refresh_formal.py, justfile, .gitignore
- [ ] T179 Run statements against a local change of the formal repository. Role: integration. Items: `001.diagonal`. Agent: frontier. Proves: a change of the mathematics is seen in the language without a publication and without a change of a pin. Full text: [records/v1.17.md](records/v1.17.md), section T179. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.17. *(after: T547)*
  - Acceptance: With `../lean-categories` at the pinned commit:

```console
$ just refresh-formal ../lean-categories tests/core-transport/C11.cas
ok tests/core-transport/C11.cas [default]
ok tests/core-transport/C11.cas [gap]
$ just refresh-formal ../lean-categories --check tests/core-transport/C11.cas tests/checked/CoreDiagonal.lean
checked tests/core-transport/C11.cas
checked tests/checked/CoreDiagonal.lean
$ git status --short | wc -l
0
$ git -C ../lean-categories worktree add --detach /tmp/without-diagonal "$(git show core-v1.16:lake-manifest.json | jq -r '.packages[] | select(.name == "lean_categories") | .rev')"
...
$ just refresh-formal /tmp/without-diagonal tests/core-transport/C11.cas
MISMATCH tests/core-transport/C11.cas [default] expected pass got refused:invalid
MISMATCH tests/core-transport/C11.cas [gap] expected pass got refused:invalid
```

The last command exits with 1. It shows that the program uses the given checkout and not the pinned one: in the revision of v1.16 the name `Diagonal` does not exist.

### U109 (T171) — 2h [weaker]
Paths: scripts/refresh_formal.py, justfile, README.md
- [ ] T171 Keep the edit loop working and describe it. Role: integration. Items: `001.diagonal`, `041.arrow`. Agent: weaker. Proves: an error in the mathematics is shown at its place in the Lean source, by the command that runs the statements. Full text: [records/v1.17.md](records/v1.17.md), section T171. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.17. *(after: T179)*
  - Acceptance: ```console
$ just test-file scripts/refresh_formal.py
refresh_formal self-test: 4 cases ok
$ just test-push; echo $?
...
0
```

The second case of the self-test ends within 600 seconds on the machine of the workflow, with a prepared Lake cache.

### U110 (T169) — 1h [weaker]
Paths: tests/green.txt, scripts/milestones/v1.17b.txt, README.md
- [ ] T169 Close the milestone on the unchanged kernel. Role: integration. Items: `001.diagonal`, `041.arrow`, `041.square`, `041.domain`, `041.codomain`, `046.rationals-traversal`, `054.enumeration`. Agent: weaker. Proves: an operation, a source category and an enumerated ring are added while the kernel stays as it was. Full text: [records/v1.17.md](records/v1.17.md), section T169. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.17. *(after: T171)*
  - Acceptance: ```console
$ just test-milestone v1.17b | tail -1
milestone v1.17b holds
$ just test-corpus --all-leaves | tail -1
corpus <n> rows  ok <n>  mismatch 0
$ python3 scripts/check_frozen.py --contract
frozen: no kernel change
frozen: no change of the contract library
$ git diff --name-only core-baseline-A HEAD -- CasElaborator | wc -l
0
$ just accept | tail -1
result: CONSISTENT
```

`just run tests/slice/qn-enumeration.cas 2>&1 >/dev/null` prints the route: the frame enumeration is a functor of lean-categories, the element at a position is computed by the leaf of sets, and the coordinates by the leaf of modules. `just test-push` exits with 0. `just accept` is run after the push, because it reads the latest published suite tag.

## Milestone v1.18a: The frozen combination for the independent trial
- **Deliverable:** A tag `core-B` that names one tested combination of kernel, formal mathematics, contract, leaves and suite, from which later mathematics is chosen.
- **Inspect:** ``just audit | tail -1` prints `summary: obligations 24  complete 7  partial 17  none 0  …`, the discharged share of the interface at the moment of the freeze; `git show core-B:releases/core-B.toml` prints the Lean version, the three revisions and two hashes; `python3 scripts/check_frozen.py core-B` prints `frozen: no kernel change`.`
- **Acceptance:** `just test-ci`
- **Budget:** 1h

### U111 (T182) — 1h [frontier]
Paths: lakefile.lean, lake-manifest.json, leaves.pin, releases/core-B.toml
- [ ] T182 Freeze the combination `core-B`. Role: integration. Agent: frontier. Proves: the trial starts from one combination that is fixed before its mathematics exists. Full text: [records/v1.18.md](records/v1.18.md), section T182. Formal milestone: lean-categories 010 v1.18a; Leaves milestone: lean-cas-dsl-leaves 089 v1.18a. *(after: T169, dzackgarza/lean-categories#264:T012, dzackgarza/lean-cas-dsl-leaf-contracts#16:T006, dzackgarza/lean-cas-dsl-leaves#11:T006)*
  - Acceptance: - `python3 scripts/check_frozen.py --contract` prints `frozen: no kernel change` and `frozen: no change of the contract library`, both compared with `core-baseline-A`.
- `just test-push` exits 0. It runs every green row under the manifests `default`, `gap` and `mixed`.
- `gh run list --commit "$(git rev-parse 'core-B^{commit}')" --json conclusion --jq '.[].conclusion' | sort -u` prints `success`.
- `python3 -c "import tomllib,hashlib;d=tomllib.load(open('releases/core-B.toml','rb'));print(d['sealed_sha256']==hashlib.sha256(open('tests/sealed.sha256','rb').read()).hexdigest())"` prints `True`.

## Milestone v1.18b: Independent statements about C16 and C17
- **Deliverable:** Two sealed files of statements about mathematics chosen after the freeze, written by an author who has seen neither the kernel nor a leaf.
- **Inspect:** `open `tests/core-transport/C16.cas` and `tests/core-transport/C17.cas`; each statement can be read and judged by a mathematician; `python3 tests/checked/IndependentCore.py` prints the expected values of both, found without the published definitions.`
- **Acceptance:** `just test-ci`
- **Budget:** 4h

### U112 (T357) — 1h [weaker]
Paths: lakefile.lean, lake-manifest.json, frozen.tag
- [ ] T357 Set the formal revision that contains C16 and C17. Role: integration. Agent: weaker. Proves: the statements are checked against the published definitions. Full text: [records/v1.18.md](records/v1.18.md), section T357. Formal milestone: lean-categories 010 v1.18c; Leaves milestone: lean-cas-dsl-leaves 089 v1.18a. *(after: T182, dzackgarza/lean-categories#264:T017)*
  - Acceptance: - `python3 scripts/check_frozen.py core-B` prints `frozen: no kernel change`.
- `just test-corpus` ends with `mismatch 0`.
- `git diff --name-only HEAD~1 -- . ':!specs'` lists the three paths of this task.

### U113 (T183) — 3h [weaker]
Paths: tests/core-transport/C16.cas, tests/core-transport/C17.cas, tests/checked/IndependentCoreDerived.lean, tests/checked/IndependentCoreSource.lean, tests/checked/IndependentCore.py, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
- [ ] T183 State what C16 and C17 must satisfy. Role: test. Agent: weaker. Proves: the expected mathematics comes from the formal definitions and not from a program. Full text: [records/v1.18.md](records/v1.18.md), section T183. Formal milestone: lean-categories 010 v1.18c; Leaves milestone: lean-cas-dsl-leaves 089 v1.18a. *(after: T357)*
  - Acceptance: - `lake env ../bin/cas-elaborator check tests/core-transport/C16.cas tests/core-transport/C17.cas` prints `checked tests/core-transport/C16.cas` and `checked tests/core-transport/C17.cas`. The command starts no leaf.
- `python3 scripts/check_corpus.py` exits 0.
- `lake env lean tests/checked/IndependentCoreDerived.lean` and `lake env lean tests/checked/IndependentCoreSource.lean` exit 0 with no output, and `python3 tests/checked/IndependentCore.py` exits 0.
- `git diff --name-only HEAD~1 -- tests` lists exactly the eight paths of this task.

## Milestone v1.18c: The independent trial
- **Deliverable:** A report of the independent trial, with the statements about C16 and C17 passing on an unchanged kernel or with the cause of the failure and the tasks that correct it.
- **Inspect:** `open `audits/independent-trial.md`; run `just run tests/core-transport/C16.cas tests/core-transport/C17.cas`, which prints two lines that begin with `pass`, and `python3 scripts/check_frozen.py core-B`, which prints `frozen: no kernel change`.`
- **Acceptance:** `just test-milestone v1.18c`
- **Budget:** 2h

### U114 (T184) — 2h [weaker]
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, scripts/milestones/v1.18c.txt, audits/independent-trial.md
- [ ] T184 Run the independent trial and write its report. Role: integration. Agent: weaker. Proves: new mathematics runs on the frozen kernel. Full text: [records/v1.18.md](records/v1.18.md), section T184. Formal milestone: lean-categories 010 v1.18c; Leaves milestone: lean-cas-dsl-leaves 089 v1.18b. *(after: T183, dzackgarza/lean-cas-dsl-leaf-contracts#16:T009, dzackgarza/lean-cas-dsl-leaves#11:T007)*
  - Acceptance: - `python3 scripts/check_frozen.py --contract` prints `frozen: no kernel change` and `frozen: no change of the contract library`, both compared with `core-B`.
- `just run --leaves <checkout of lean-cas-dsl-leaves 089 T006>/leaves.json tests/core-transport/C16.cas` prints `pass tests/core-transport/C16.cas`. The derived construction needs no change of the leaves.
- `just test-file tests/core-transport/C16.cas` prints `ok tests/core-transport/C16.cas [default]` and `ok tests/core-transport/C16.cas [gap]`; the same for `C17.cas`.
- `git diff --name-only core-B HEAD -- tests` lists the eight paths of T183 and `tests/green.txt`.
- `just test-milestone v1.18c` prints `milestone v1.18c holds`, and after the push `just accept` ends with `result: CONSISTENT`.
- `sed -n 2p audits/independent-trial.md` prints `result: passed`.

## Milestone v1.18d: The exit of the core
- **Deliverable:** A release file with the final combination of revisions of the finished core and the tag `core-exit`.
- **Inspect:** ``cat releases/core-exit.toml` shows the revisions and the tags; `just audit | tail -1` prints the discharged share of the interface, which now includes the primitives of C17 if it has any; `git tag --list core-exit` prints `core-exit`.`
- **Acceptance:** `just accept`
- **Budget:** 2h

### U115 (T172) — 2h [frontier]
Paths: leaves.pin, releases/core-exit.toml, releases/v1.cells, AGENTS.md
- [ ] T172 Record the finished core. Role: integration. Agent: frontier. Proves: the core is finished and later work starts from a named state. Full text: [records/v1.18.md](records/v1.18.md), section T172. Formal milestone: lean-categories 010 v1.18c; Leaves milestone: lean-cas-dsl-leaves 089 v1.18c. *(after: T184, dzackgarza/lean-cas-dsl-leaves#11:T008, dzackgarza/lean-cas-dsl-leaves#10:T004)*
  - Acceptance: - `just accept` ends with `result: CONSISTENT`.
- `just audit --require releases/v1.cells`, `just audit-slice` and `just tamper-audit` exit 0; the last line of the third ends with `0 succeeded`.
- `lake env lean tests/checked/CoreCorrectness.lean` exits 0 and prints the statements of the four theorems.
- `python3 scripts/check_frozen.py core-B` prints `frozen: no kernel change`.
- `gh run list --commit "$(git rev-parse 'core-exit^{commit}')" --json conclusion --jq '.[].conclusion' | sort -u` prints `success`.

## Milestone v1.19a: The role documents of cas-dsl agree with the finished tools
- **Deliverable:** The three documents of the roles core, test and integration, in which every command has been run and prints what its table says.
- **Inspect:** `open `docs/roles/test.md`; it says in one page how a mathematical statement is written, checked and sealed, and `just audit | tail -1` prints the discharged share of the interface before the category is added.`
- **Acceptance:** `just test-ci`
- **Budget:** 2h

### U116 (T351) — 2h [weaker]
Paths: docs/roles/core.md, docs/roles/test.md, docs/roles/integration.md, AGENTS.md, frozen.tag
- [ ] T351 Run the commands of the core, test and integration role documents. Role: integration. Agent: weaker. Proves: a new agent of each role can work in this repository from one document. Full text: [records/v1.19.md](records/v1.19.md), section T351. Formal milestone: lean-categories 010 v1.18c; Leaves milestone: lean-cas-dsl-leaves 089 v1.18c. *(after: T172)*
  - Acceptance: - `wc -l docs/roles/*.md` prints a number below 150 for each file.
- The commit message lists every command of the three tables with its first output line.
- `python3 scripts/check_frozen.py core-exit` prints `frozen: no kernel change`.
- `just test-commit` exits 0.

## Milestone v1.19b: Fixed statements about sets with injective maps
- **Deliverable:** Statements for the twelve items of the category, with a Lean proof of every expected value and a second computation of the finite values that does not use the formal definitions.
- **Inspect:** `open `tests/fixed/087-mono-sets/k-subsets.cas` and `tests/checked/MonoSets.lean`; a mathematician can decide each statement; `python3 tests/checked/MonoSets.py` prints the values that it finds and `all values agree`.`
- **Acceptance:** `just test-ci`
- **Budget:** 5h

### U117 (T358) — 1h [weaker]
Paths: lakefile.lean, lake-manifest.json
- [ ] T358 Set the formal revision that contains the category. Role: integration. Agent: weaker. Proves: the statements are checked against the published definitions. Full text: [records/v1.19.md](records/v1.19.md), section T358. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 089 v1.18c. *(after: T351, dzackgarza/lean-categories#277:T006)*
  - Acceptance: - `python3 scripts/check_frozen.py core-exit` prints `frozen: no kernel change`.
- `just test-corpus` ends with `mismatch 0`.
- `git diff --name-only HEAD~1 -- . ':!specs'` lists the two paths of this task.

### U118 (T354) — 4h [weaker]
Paths: tests/fixed/087-mono-sets/**, tests/checked/MonoSets.lean, tests/checked/MonoSets.py, tests/expected.tsv, tests/sealed.sha256
- [ ] T354 Seal the fixed statements about sets with injective maps. Role: test. Items: `087.injection`, `087.to-sets`, `087.core-inclusion`, `087.disjoint-union`, `087.core-triangle`, `087.cardinality`, `087.cardinality-triangle`, `087.k-subsets`, `087.k-subsets-inclusion`, `087.two-subsets-comparison`, `087.partial-inverse`, `087.count-injections`. Agent: weaker. Proves: a category gets its statements from its catalogue file before any program computes it. Full text: [records/v1.19.md](records/v1.19.md), section T354. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 092 v1.19. *(after: T358, dzackgarza/lean-categories#277:T006)*
  - Acceptance: - `lake env ../bin/cas-elaborator parse tests/fixed/087-mono-sets/*.cas tests/fixed/087-mono-sets/refused/*.cas | grep -c '^parsed '` prints `23`.
- `lake env ../bin/cas-elaborator check tests/fixed/087-mono-sets/*.cas | grep -c '^checked '` prints `12`.
- `grep -c '^assert\|^  assert' tests/fixed/087-mono-sets/*.cas | awk -F: '{s+=$2} END {print s}'` prints `96`, which is 94 true and 2 false assertions.
- `lake env lean tests/checked/MonoSets.lean` exits 0 with no output, and `grep -c '^example' tests/checked/MonoSets.lean` prints a number of at least 107.
- `python3 tests/checked/MonoSets.py | tail -1` prints `MonoSets.py: all values agree`.
- `python3 scripts/check_corpus.py` prints a line that begins with `corpus:` and ends with `ok`.

## Milestone v1.19c: Generated statements about sets with injective maps
- **Deliverable:** Twelve generated files with 135 statements about the four computed operations, and the generator that makes more of them for any seed.
- **Inspect:** `open `tests/generated/087.partial-inverse/0.cas`; in each line the value at a position can be checked by hand; `just suite-regenerate --check` reports no difference.`
- **Acceptance:** `just test-ci`
- **Budget:** 3h

### U119 (T356) — 3h [weaker]
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/087.*.family.toml, tests/generated/087.*/0.cas, tests/generated/087.*/1.cas, tests/generated/087.*/2.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
- [ ] T356 Generate statements about sets with injective maps. Role: test. Items: `087.injection`, `087.k-subsets`, `087.k-subsets-inclusion`, `087.partial-inverse`. Agent: weaker. Proves: the four computed operations are tested on inputs that their implementer has not seen. Full text: [records/v1.19.md](records/v1.19.md), section T356. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 092 v1.19. *(after: T354)*
  - Acceptance: ```console
$ just suite-regenerate --check | grep -c 'differs\|missing'
0
$ sha256sum tests/generated/087.*/*.cas
ff2ad0acc67563101194e3d29f0f0fe616c56adb835ee7306e6db28dd6abd817  tests/generated/087.injection/0.cas
0776ad3c7175eaa4681cba6f27425773fc7ffc5f24d52dcf14886b15086a642d  tests/generated/087.injection/1.cas
e591e41acf67cf299b2fcffca9d081dd37d6b2f49f2629e4ff8bb37c2088aaba  tests/generated/087.injection/2.cas
496b9c8cb45f544170e760d5895f9e80598632c5c180e5f53726394a9849423a  tests/generated/087.k-subsets-inclusion/0.cas
65e4dda9045948994892ecc65775438558b5417b4cc0d30f6d4c699611aece25  tests/generated/087.k-subsets-inclusion/1.cas
228aa35657ba36b6cef444380e767b9969cd6536db3a269144031c1fe309a63e  tests/generated/087.k-subsets-inclusion/2.cas
e18a890cae2e52aea604d59f2e217a6b6e68a25abeac0b4bf5b2bc00b08bec48  tests/generated/087.k-subsets/0.cas
bbc63ce6eddcd3949aa68ad4d9024e9db8aa94b44c2885bd97a35ab13a3d8893  tests/generated/087.k-subsets/1.cas
1d784289acf807a1dba30a80f55867bd5279d86cc14a7e7dd0c4f1dc1ceab986  tests/generated/087.k-subsets/2.cas
890fe319cd955588c2cc57c85b0d435e9e97d6210d10fb62323538c0efa1c228  tests/generated/087.partial-inverse/0.cas
05c0b636719e9467674c8886f295a707ceea740384d7bf7f938f31a775d74526  tests/generated/087.partial-inverse/1.cas
aa600d1fff30a10b1d2a1d302c456c61f9788e184684c140cd5518a2076705bb  tests/generated/087.partial-inverse/2.cas
$ python3 scripts/check_corpus.py | grep -c 'ok$'
1
```

- `lake env ../bin/cas-elaborator check tests/generated/087.*/*.cas | grep -c '^checked '` prints `12`.
- `git diff --name-status HEAD~1 -- tests | grep -v '^A' | sort` lists `tests/SUITE`, `tests/expected.tsv` and `tests/sealed.sha256` only.
- `just test-file scripts/suite_generate.py` prints a last line that begins with `suite_generate self-test:` and ends with `cases ok`.

## Milestone v1.19d: The closing audit and version 1
- **Deliverable:** The category of sets and injective maps, added in all four repositories by a weaker model from the published documents alone, with a report of the audit and the release `v1.0`.
- **Inspect:** `open `audits/closing.md`; `just run tests/fixed/087-mono-sets/*.cas` prints ten lines that begin with `pass` and two that begin with `false`; `just audit --category cat.mono_sets | tail -1` prints how much of the category is served; `python3 scripts/check_frozen.py core-exit` prints `frozen: no kernel change`.`
- **Acceptance:** `just test-milestone v1.19d`
- **Budget:** 5h

### U120 (T355) — 1h [weaker]
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, scripts/milestones/v1.19d.txt
- [ ] T355 Run the statements about the category on the frozen kernel. Role: integration. Items: `087.injection`, `087.to-sets`, `087.core-inclusion`, `087.disjoint-union`, `087.core-triangle`, `087.cardinality`, `087.cardinality-triangle`, `087.k-subsets`, `087.k-subsets-inclusion`, `087.two-subsets-comparison`, `087.partial-inverse`, `087.count-injections`. Agent: weaker. Proves: a category added by a weaker model runs without a change of the kernel. Full text: [records/v1.19.md](records/v1.19.md), section T355. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 092 v1.19. *(after: T356, dzackgarza/lean-cas-dsl-leaf-contracts#19:T001, dzackgarza/lean-cas-dsl-leaves#16:T001)*
  - Acceptance: ```console
$ just run --separate tests/fixed/087-mono-sets/*.cas | cut -d' ' -f1 | sort | uniq -c | tr -s ' '
 2 false
 10 pass
$ just run --separate tests/fixed/087-mono-sets/refused/*.cas | grep -c '^refused invalid '
11
$ just run --separate tests/generated/087.*/*.cas | grep -c '^pass '
12
$ just audit --category cat.mono_sets | grep '^  objects .* covered ' | tr -s ' '
 objects finite covered sage-sets byForm
 objects finite covered sage-sets byForm
 objects finite covered sage-sets byForm
 objects finite covered sage-sets byForm
$ just audit --category cat.mono_sets | tail -1
summary: obligations 4  complete 0  partial 4  none 0  cells 8  covered 4  in-progress 0  open 4  undetermined 0  doubly-covered 0
$ python3 scripts/check_frozen.py core-exit
frozen: no kernel change
```

The four obligations are `087.injection`, `087.k-subsets`, `087.k-subsets-inclusion` and `087.partial-inverse`. Each has the residual `infinite`, which is correct: nobody claims the infinite sets. The five derived obligations of the category have one line each and are not counted.

- `just test-milestone v1.19d` ends with `milestone v1.19d holds`.
- `just accept` ends with `result: CONSISTENT`. After it `just audit --category cat.mono_sets | grep -c 'claimed-passing  *no counterexample in [1-9]'` prints `4`: each of the four claims was reached by a statement.

### U121 (T352) — 2h [weaker]
Paths: audits/closing.md
- [ ] T352 Write the report of the closing audit. Role: integration. Items: `087.injection`, `087.to-sets`, `087.core-inclusion`, `087.disjoint-union`, `087.core-triangle`, `087.cardinality`, `087.cardinality-triangle`, `087.k-subsets`, `087.k-subsets-inclusion`, `087.two-subsets-comparison`, `087.partial-inverse`, `087.count-injections`. Agent: weaker. Proves: the ecosystem can be extended by agents that did not build it. Full text: [records/v1.19.md](records/v1.19.md), section T352. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 092 v1.19. *(after: T355)*
  - Acceptance: - `sed -n 2p audits/closing.md` prints `result: passed`.
- `grep -c '^## ' audits/closing.md` prints `8`.
- `git diff --quiet core-exit HEAD -- CasElaborator CasElaborator.lean && echo empty` prints `empty`.
- `just accept` ends with `result: CONSISTENT`.

### U122 (T353) — 2h [frontier]
Paths: releases/v1.toml, releases/v1.cells, README.md, HISTORY.md, AGENTS.md
- [ ] T353 Publish version 1. Role: integration. Agent: frontier. Proves: version 1 is a named state that anyone can check again. Full text: [records/v1.19.md](records/v1.19.md), section T353. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 092 v1.19. *(after: T352)*
  - Acceptance: - `just accept` ends with `result: CONSISTENT`.
- `just audit --require releases/v1.cells` exits 0, and the last line of `just tamper-audit` ends with `0 succeeded`.
- `python3 -c "import tomllib;d=tomllib.load(open('releases/v1.toml','rb'));print(len(d['hours']))"` prints `19`.
- `gh run list --commit "$(git rev-parse 'v1.0^{commit}')" --json conclusion --jq '.[].conclusion' | sort -u` prints `success`, and `git tag --list v1.0` prints `v1.0`.
