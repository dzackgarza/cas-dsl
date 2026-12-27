# Tasks for [Categorical Mathematical Research Language](https://github.com/dzackgarza/cas-dsl/issues/2)

The tasks below are the authority for the work of this feature. The first list was rendered from the records in [records/](records/), which hold the full text of each task. Boxes and evidence are changed by the workflow only; ids are never reused. The [roadmap](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/roadmap.md) lists the milestones of all versions, and [plan/milestones.tsv](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/plan/milestones.tsv) has one row for each milestone with its title, its features and its task counts. The repository is pushed after the last task of each `## Milestone` section, when `just test-push` has passed, and at no other point.

<!-- itree-task-document:v1:start -->
## Milestone v1.2a: The first evaluation
Deliverable: A command that reads a statement written before any kernel code, checks its meaning against the catalogue, has a real engine compute it through the contract and reports pass, false or a refusal.
Inspect: in a clean clone, `just setup`, then `just run tests/core/fin-cardinality.cas` prints `pass tests/core/fin-cardinality.cas`; the other commands and their output are in the section "Run it" of README.md
Acceptance: just test-milestone v1.2a

### Unit 1: T194
Paths: justfile, lakefile.lean, .gitignore, leaves.pin, sage-image.pin, scripts/setup.sh, scripts/run_corpus.py, scripts/milestones/README.md
Budget: 4h
Token budget: 14571
- [ ] T194 id = "T194"
    order = 0
    prerequisites = ["dzackgarza/ai-review-ci#589:T003", "dzackgarza/lean-cas-dsl-leaves#11:T009"]
    requirements = ["FR-011"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Bootstrap a clean clone and wire the corpus into the recipes. Role: integration. Agent: frontier. Proves: every later check runs from a clean clone with one command. Full text: [records/v1.2.md](records/v1.2.md), section T194. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "```console\n$ just setup | tail -1\nsetup ok\n$ just run tests/session/implemented.cas\nno kernel yet\n$ python3 scripts/run_corpus.py --self-test\nrun_corpus self-test: 12 cases ok\n$ readlink .leaves/current | diff - leaves.pin && echo same\nsame\n$ grep -cE '^ghcr\\.io/dzackgarza/sage@sha256:[0-9a-f]{64}$' sage-image.pin\n1\n$ find -L .leaves/current -name '*.py' | wc -l\n0\n$ just test-corpus\nno kernel yet\n```\n\n`just --list` shows the seven recipes of item 2. `just test-commit` and `just test-push` exit with 0 on this commit. The first command was run in a clone made by `git clone https://github.com/dzackgarza/cas-dsl.git` with this commit applied and no `.lake/` or `.leaves/` directory."

### Unit 2: T195
Paths: scripts/check_corpus.py
Budget: 3h
- [ ] T195 id = "T195"
    order = 1
    prerequisites = ["T194"]
    requirements = ["FR-009", "FR-011"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Write the check of the sealed corpus. Role: integration. Agent: frontier. Proves: a published statement and its expected outcome cannot be edited unnoticed. Full text: [records/v1.2.md](records/v1.2.md), section T195. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "```console\n$ python3 scripts/check_corpus.py --self-test\ncorpus self-test: 13 cases ok\n$ python3 scripts/check_corpus.py\ncorpus: not sealed\n```"

### Unit 3: T301
Paths: tests/sealed.sha256, tests/expected.tsv, tests/green.txt, tests/withdrawn.tsv, tests/SUITE, tests/checked/Withdrawn.lean, tests/README.md
Budget: 0.5h
- [ ] T301 id = "T301"
    order = 2
    prerequisites = ["T195"]
    requirements = ["FR-001", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the existing corpus and open its registers. Role: test. Agent: open-standard. Proves: the independent questions are fixed before any implementation reads them. Full text: [records/v1.2.md](records/v1.2.md), section T301. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "At the root of the repository:\n```console\n$ python3 - <<'PY'\nimport hashlib\nfrom pathlib import Path\n\nlines = Path(\"tests/sealed.sha256\").read_text().splitlines()\npaths = [line[66:] for line in lines]\nassert len(lines) == 207 and paths == sorted(paths) and len(set(paths)) == 207\nassert all(line == f\"{hashlib.sha256(Path(path).read_bytes()).hexdigest()}  {path}\" for line, path in zip(lines, paths))\nassert sum(path.endswith(\".cas\") for path in paths) == 205\nassert set(paths) - {path for path in paths if path.endswith(\".cas\")} == {\"tests/session/empty-leaves.json\", \"tests/spike/README.md\"}\nregisters = {\n    \"expected.tsv\": \"# FILE\\tOUTCOME\\tLEAVES\\tAFTER\\n\",\n    \"green.txt\": \"# FILE\\tLEAVES\\tAFTER, in sections that begin with a milestone number\\n\",\n    \"withdrawn.tsv\": \"# FILE\\tREASON\\tREPLACEMENT\\tLEAN\\n\",\n    \"SUITE\": \"1.0\\n\",\n}\nfor name, text in registers.items():\n    assert Path(\"tests\", name).read_text() == text, name\nprint(\"accepted\")\nPY\naccepted\n$ sha256sum tests/README.md tests/checked/Withdrawn.lean\naefcd5856f71917e571d6733b3338263966eae32af3058f4542f318f5fc78580  tests/README.md\n254b293658413b15fdce60734077ed80029f8d4e82b31aa37a73519cae779a8c  tests/checked/Withdrawn.lean\n$ python3 scripts/check_corpus.py\ncorpus: 207 sealed, 0 expected rows, 0 green rows ok\n$ lake env lean tests/checked/Withdrawn.lean; echo $?\n0\n```\nThe check with `check_corpus.py` needs T195, and the last one the build of the pinned lean-categories."

### Unit 4: T196
Paths: tests/core/fin-cardinality.cas, tests/core/fin-cardinality-false.cas, tests/sealed.sha256, tests/expected.tsv
Budget: 0.5h
- [ ] T196 id = "T196"
    order = 3
    prerequisites = ["T301"]
    requirements = ["FR-003", "FR-005", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State the cardinality of the standard finite sets. Role: test. Items: `005.cardinality`. Agent: open-standard. Proves: the expected outcomes of the first evaluation exist before the kernel. Full text: [records/v1.2.md](records/v1.2.md), section T196. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "At the root of the repository:\n```console\n$ sha256sum tests/core/fin-cardinality.cas tests/core/fin-cardinality-false.cas\n0163550ffb58cd07de6e36888eafe571539c82c1dffa29046ac7daec22c20538  tests/core/fin-cardinality.cas\nbbab14470993b90c786e73a06685579f03dec8ee564103d5e13fcb86782fb2a8  tests/core/fin-cardinality-false.cas\n$ python3 scripts/check_corpus.py\ncorpus: 209 sealed, 4 expected rows, 0 green rows ok\n```"

### Unit 5: T300
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/005.cardinality.family.toml, tests/generated/005.cardinality/0.cas, tests/generated/005.cardinality/1.cas, tests/generated/005.cardinality/2.cas, tests/expected.tsv, tests/sealed.sha256
Budget: 3h
- [ ] T300 id = "T300"
    order = 4
    prerequisites = ["T196"]
    requirements = ["FR-001", "FR-002", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Generate cardinality statements from a family. Role: test. Items: `005.cardinality`. Agent: frontier. Proves: statements with values that no implementer has seen can be added at any time. Full text: [records/v1.2.md](records/v1.2.md), section T300. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "```console\n$ just test-file scripts/suite_generate.py\nsuite_generate self-test: 5 cases ok\n$ just suite-regenerate --check\nfamilies 1  files 3  unchanged 3\n$ sha256sum tests/generated/005.cardinality/*.cas | cut -c1-64\n7dfc3a0bcfc4128e979abb2aa6d86864d88ad172921673fb901d729b102d8df4\n770c134af336893bbb7d97d76bb025abf28931de9e58ff1ba19e29be9a99d7a9\n108d897d00e9cafeb4263f22d9d45ff354e43a35b079d9e838ab55222a846e0b\n$ python3 scripts/check_corpus.py\ncorpus: 213 sealed, 10 expected rows, 0 green rows ok\n```"

### Unit 6: T556
Paths: AxiomAudit.lean, lakefile.lean, scripts/check_kernel_generic.py
Budget: 1h
- [ ] T556 id = "T556"
    order = 5
    prerequisites = ["T300"]
    requirements = ["FR-003", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Write the checks that judge the kernel. Role: integration. Agent: frontier. Proves: the author of the kernel does not write the checks that judge it. Full text: [records/v1.2.md](records/v1.2.md), section T556. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "```console\n$ just test-file scripts/check_kernel_generic.py\nkernel_generic self-test: 6 cases ok\n$ python3 scripts/check_kernel_generic.py | tail -1\nkernel is generic: 0 files\n```"

### Unit 7: T197
Paths: CasElaborator.lean, CasElaborator/Outcome.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Surface.lean, lakefile.lean, lake-manifest.json
Budget: 3.5h
- [ ] T197 id = "T197"
    order = 6
    prerequisites = ["T556"]
    requirements = ["FR-003", "FR-006", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Load the registry and look up objects and methods by name. Role: core. Items: `005.cardinality`. Agent: frontier. Proves: the kernel takes names and meanings from the published catalogue and from nowhere else. Full text: [records/v1.2.md](records/v1.2.md), section T197. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "```console\n$ just _in-image lake build CasElaborator AxiomAudit; echo $?\n...\n0\n$ python3 scripts/check_kernel_generic.py | tail -1\nkernel is generic: 5 files\n```"

### Unit 8: T198
Paths: CasElaborator.lean, CasElaborator/Syntax.lean, CasElaborator/Main.lean
Budget: 4h
- [ ] T198 id = "T198"
    order = 7
    prerequisites = ["T197"]
    requirements = ["FR-001", "FR-003"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Parse the statements of the first tests. Role: core. Agent: frontier. Proves: the kernel reads the independently written files themselves. Full text: [records/v1.2.md](records/v1.2.md), section T198. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "In the checkout of the core role the paths begin with `.suite/`; the lines are then the same with that prefix.\n\n```console\n$ just _in-image lake build cas-elaborator; echo $?\n...\n0\n$ just _in-image lake env .lake/build/bin/cas-elaborator parse tests/core/fin-cardinality.cas tests/session/implemented.cas tests/generated/005.cardinality/0.cas; echo $?\nparsed tests/core/fin-cardinality.cas\nparsed tests/session/implemented.cas\nparsed tests/generated/005.cardinality/0.cas\n0\n$ just _in-image lake env .lake/build/bin/cas-elaborator parse tests/session/object-discovery-inert.cas; echo $?\nrefused malformed tests/session/object-discovery-inert.cas:1\n1\n```\n\nThe last file begins with `let R5 := ZMod(5) in CommutativeRings`; a later milestone reads that form. `python3 scripts/check_kernel_generic.py` ends with `kernel is generic: 7 files`."

### Unit 9: T199
Paths: CasElaborator.lean, CasElaborator/Checked.lean, CasElaborator/Elaboration.lean, CasElaborator/Main.lean
Budget: 4h
- [ ] T199 id = "T199"
    order = 8
    prerequisites = ["T198"]
    requirements = ["FR-001", "FR-003", "FR-006"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Check the meaning of a statement against the catalogue. Role: core. Items: `005.cardinality`. Agent: frontier. Proves: a statement has a checked meaning before any engine exists. Full text: [records/v1.2.md](records/v1.2.md), section T199. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "```console\n$ just _in-image lake env .lake/build/bin/cas-elaborator check tests/core/fin-cardinality.cas tests/core/fin-cardinality-false.cas tests/session/implemented.cas; echo $?\nchecked tests/core/fin-cardinality.cas\nchecked tests/core/fin-cardinality-false.cas\nchecked tests/session/implemented.cas\n0\n```\n\nFour files in `.tmp/`, which Git ignores, each with the one line shown, give these lines:\n\n| Text | Output of `check` |\n| --- | --- |\n| `assert \\|Nope(3)\\| = 3` | `refused invalid .tmp/a.cas:1` |\n| `assert \\|Fin(3, 4)\\| = 3` | `refused invalid .tmp/b.cas:1` |\n| `assert Fin(3) = 3` | `refused invalid .tmp/c.cas:1` |\n| `assert Fin(3) = Fin(3)` | `refused noImplementation .tmp/d.cas:1` |\n\n`python3 scripts/check_kernel_generic.py` ends with `kernel is generic: 9 files`."

### Unit 10: T200
Paths: CasElaborator.lean, CasElaborator/Invocation.lean, CasElaborator/Runtime.lean, CasElaborator/Main.lean
Budget: 4h
- [ ] T200 id = "T200"
    order = 9
    prerequisites = ["T199", "dzackgarza/lean-cas-dsl-leaves#11:T009"]
    requirements = ["FR-003", "FR-005", "FR-009", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compute through a leaf and compare. Role: core. Items: `005.cardinality`. Agent: frontier. Proves: a real engine answers a checked statement through the published contract. Full text: [records/v1.2.md](records/v1.2.md), section T200. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "```console\n$ just test-file tests/core/fin-cardinality.cas\nok tests/core/fin-cardinality.cas [default]\nok tests/core/fin-cardinality.cas [tests/session/empty-leaves.json]\n$ just test-file tests/core/fin-cardinality-false.cas\nok tests/core/fin-cardinality-false.cas [default]\n$ just test-file tests/session/implemented.cas\nok tests/session/implemented.cas [default]\n$ just test-file tests/generated/005.cardinality/0.cas\nok tests/generated/005.cardinality/0.cas [default]\nok tests/generated/005.cardinality/0.cas [tests/session/empty-leaves.json]\n```\n\nThe files for the seeds 1 and 2 give the two corresponding lines. `just run --leaves .tmp/none.json tests/core/fin-cardinality.cas`, with a manifest that does not exist, prints `refused unavailable tests/core/fin-cardinality.cas:1`. `python3 scripts/check_kernel_generic.py` ends with `kernel is generic: 11 files`, and `just _in-image lake build AxiomAudit` exits with 0."

### Unit 11: T201
Paths: tests/green.txt, README.md, .github/workflows/ci.yml, .github/workflows/suite-guard.yml, scripts/milestones/v1.2a.txt
Budget: 2h
- [ ] T201 id = "T201"
    order = 10
    prerequisites = ["T200", "dzackgarza/ai-review-ci#589:T004"]
    requirements = ["FR-005", "FR-011", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone with its rows, instructions and CI. Role: integration. Items: `005.cardinality`. Agent: weaker. Proves: the first evaluation holds from a clean clone and is protected from now on. Full text: [records/v1.2.md](records/v1.2.md), section T201. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "```console\n$ just test-milestone v1.2a\ncorpus 10 rows  ok 10  mismatch 0\nok just run tests/core/fin-cardinality.cas\nok just run tests/core/fin-cardinality-false.cas\nok just run --leaves tests/session/empty-leaves.json tests/core/fin-cardinality.cas\nok just suite-regenerate --check\nmilestone v1.2a holds\n$ python3 scripts/check_corpus.py\ncorpus: 213 sealed, 10 expected rows, 10 green rows ok\n$ just test-push; echo $?\n...\n0\n```\n\nAfter the push both workflows end with success."

## Milestone v1.2b: The plan is checked at every push
Deliverable: A recipe, also part of the push tier, that checks the task documents of the project as one plan and refuses a stale list of tasks in `workflow.md`.
Inspect: `just check-plan ..` in a directory that holds the checkouts of all repositories prints one line for each version and repository and ends with `0 findings`; `specs/001-categorical-research-language/workflow.md` lists the tasks of `tasks.md`
Acceptance: just test-milestone v1.2b

### Unit 12: T557
Paths: scripts/check_plan.py, scripts/test_check_plan.py
Budget: 0.5h
Token budget: 1734
- [ ] T557 id = "T557"
    order = 11
    prerequisites = []
    requirements = ["FR-011"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Judge an exemption only when the repository of its task is given. Role: integration. Agent: open-standard. Proves: the plan check of this repository alone reports no false finding. Full text: [records/v1.2.md](records/v1.2.md), section T557. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "At the root of the repository:\n```console\n$ uv run --with pytest python -m pytest -q -p no:cacheprovider scripts/test_check_plan.py -k absent_repository | tail -1 | grep -oE '^[0-9]+ (passed|failed)'\n1 passed\n$ uv run --with pytest python -m pytest -q -p no:cacheprovider scripts/test_check_plan.py > /dev/null; echo $?\n0\n$ python3 scripts/check_plan.py --repo cas-dsl=. | grep -c '^finding: test-exemptions.tsv'\n0\n$ just test-commit; echo $?\n...\n0\n```\nThe new test fails before the change of the program."

### Unit 13: T558
Paths: justfile
Budget: 0.5h
Token budget: 2057
- [ ] T558 id = "T558"
    order = 12
    prerequisites = ["T557"]
    requirements = ["FR-011"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Check the plan with one recipe. Role: integration. Agent: open-high. Proves: one command checks the plan of this repository, or of all repositories. Full text: [records/v1.2.md](records/v1.2.md), section T558. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "At the root of the repository:\n```console\n$ python3 - <<'PY'\nimport os, subprocess, tempfile\nfrom pathlib import Path\n\nNAMES = \"lean-categories\", \"lean-cas-dsl-leaf-contracts\", \"lean-cas-dsl-leaves\", \"ai\", \"ai-review-ci\"\n\n\ndef run(*arguments, **environment):\n    done = subprocess.run([\"just\", \"check-plan\", *arguments], capture_output=True, text=True, env=dict(os.environ, **environment))\n    return done.returncode, done.stdout, done.stderr\n\n\nstatus, output, _ = run()\nplain = subprocess.run([\"python3\", \"scripts/check_plan.py\", \"--repo\", \"cas-dsl=.\"], capture_output=True, text=True)\nassert (status, output) == (plain.returncode, plain.stdout) and output.endswith(\", 0 findings\\n\"), output[-300:]\nwith tempfile.TemporaryDirectory() as directory:\n    base = Path(directory) / \"two words\"\n    for count, name in enumerate(NAMES):\n        base.mkdir(exist_ok=True)\n        status, output, error = run(str(base))\n        assert status == 1 and output == \"\", (name, status, output)\n        assert f\"check-plan: no checkout {base}/{name}\" in error.splitlines(), error\n        (base / name).mkdir()\n    flow = base / \"ai/spec-kit/workflows/formal\"\n    flow.mkdir(parents=True)\n    tools = Path(directory) / \"tools\"\n    tools.mkdir()\n    for name, text in [(\"lake\", '#!/bin/sh\\necho \"lake $* in $PWD\" >> \"$CALLS\"\\nexit \"$FAIL\"\\n'),\n                       (\"python3\", '#!/bin/sh\\nfor a in \"$@\"; do echo \"$a\" >> \"$CALLS\"; done\\necho checked\\nexit 1\\n')]:\n        (tools / name).write_text(text)\n        (tools / name).chmod(0o755)\n    calls = Path(directory) / \"calls\"\n    environment = {\"PATH\": f\"{tools}:{os.environ['PATH']}\", \"CALLS\": str(calls)}\n    status, output, _ = run(str(base), FAIL=\"0\", **environment)\n    assert (status, output) == (1, \"checked\\n\"), (status, output)\n    expected = [f\"lake build flow in {flow}\", \"scripts/check_plan.py\", \"--repo\", \"cas-dsl=.\"]\n    for name in NAMES:\n        expected += [\"--repo\", f\"{name}={base}/{name}\"]\n    assert calls.read_text().splitlines() == expected, calls.read_text()\n    calls.unlink()\n    status, output, _ = run(str(base), FAIL=\"3\", **environment)\n    assert status != 0 and output == \"\" and len(calls.read_text().splitlines()) == 1\nprint(\"accepted\")\nPY\naccepted\n$ just test-commit; echo $?\n...\n0\n```\nThe test puts a program with the name `lake` and one with the name `python3` before the actual ones and needs no Lean build and no other repository."

### Unit 14: T302
Paths: justfile, scripts/milestones/v1.2b.txt, specs/001-categorical-research-language/workflow.md
Budget: 0.5h
- [ ] T302 id = "T302"
    order = 13
    prerequisites = ["T201", "T557", "T558"]
    requirements = ["FR-011"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Check the plan and its derived view in the push tier. Role: integration. Agent: weaker. Proves: a task that is too large, a cycle or a missing prerequisite is refused before it is published. Full text: [records/v1.2.md](records/v1.2.md), section T302. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "```console\n$ just check-plan | tail -1\n<d> documents, <t> tasks, 0 findings\n$ uv run --with pytest python -m pytest -q -p no:cacheprovider scripts/test_check_plan.py | tail -1 | grep -oE 'passed|failed|error'\npassed\n$ just test-milestone v1.2b | tail -1\nmilestone v1.2b holds\n```\n\nAn uncommitted change of one title in the tables of `workflow.md` makes `just _check-plan-push` exit with 1."

## Milestone v1.4a: Statements about finite sets and maps, before the kernel can evaluate them
Deliverable: Sealed statements about composition, identities, sums and products of finite sets, with proofs of their values in Lean, published before any implementation of them.
Inspect: `tests/core-transport/maps.cas` states among other things which map the composite of a 3-cycle and a transposition is; `just test-file tests/checked/CoreMaps.lean` checks the proof of each assertion. A reader can compute the composite by hand and judge whether the statements say what a sum and a product should satisfy
Acceptance: just test-ci

### Unit 15: T202
Paths: tests/core-transport/maps.cas, tests/core-transport/maps-labels.cas, tests/core-transport/sums.cas, tests/core-transport/products.cas, tests/core-transport/refused/compose-endpoint-mismatch.cas, tests/core-transport/refused/map-value-outside.cas, tests/checked/CoreMaps.lean, tests/expected.tsv, tests/sealed.sha256
Budget: 2h
- [ ] T202 id = "T202"
    order = 14
    prerequisites = ["T302", "dzackgarza/lean-categories#264:T011"]
    requirements = ["FR-001", "FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State equations between finite maps, sums and products. Role: test. Items: `001.finite-set`, `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`, `001.product`, `001.coproduct`, `005.cardinality`. Agent: frontier. Proves: the expected values of maps, sums and products are fixed before the kernel reads them. Full text: [records/v1.4.md](records/v1.4.md), section T202. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ sha256sum --check --quiet tests/sealed.sha256; echo $?\n0\n$ python3 scripts/check_corpus.py\ncorpus: 219 sealed, 18 expected rows, 10 green rows ok\n$ just test-file tests/checked/CoreMaps.lean; echo $?\n0\n```\n\nThe hashes of the six files are those listed in [statements/v1.4.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/statements/v1.4.md)."

### Unit 16: T303
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/001.map.family.toml, tests/families/001.compose.family.toml, tests/families/001.identity.family.toml, tests/families/001.product.family.toml, tests/families/001.coproduct.family.toml, tests/families/001.equal-maps.family.toml, tests/generated/001.map/0.cas, tests/generated/001.map/1.cas, tests/generated/001.map/2.cas, tests/generated/001.compose/0.cas, tests/generated/001.compose/1.cas, tests/generated/001.compose/2.cas, tests/generated/001.identity/0.cas, tests/generated/001.identity/1.cas, tests/generated/001.identity/2.cas, tests/generated/001.product/0.cas, tests/generated/001.product/1.cas, tests/generated/001.product/2.cas, tests/generated/001.coproduct/0.cas, tests/generated/001.coproduct/1.cas, tests/generated/001.coproduct/2.cas, tests/generated/001.equal-maps/0.cas, tests/generated/001.equal-maps/1.cas, tests/generated/001.equal-maps/2.cas, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
Budget: 3h
- [ ] T303 id = "T303"
    order = 15
    prerequisites = ["T202"]
    requirements = ["FR-001", "FR-002", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Generate statements about finite maps, sums and products. Role: test. Items: `001.map`, `001.compose`, `001.identity`, `001.product`, `001.coproduct`, `001.equal-maps`. Agent: frontier. Proves: the laws of maps, sums and products are tested on data that no implementer has seen. Full text: [records/v1.4.md](records/v1.4.md), section T303. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ just test-file scripts/suite_generate.py\nsuite_generate self-test: 7 cases ok\n$ just suite-regenerate --check\nfamilies 7  files 21  unchanged 21\n$ python3 scripts/check_corpus.py\ncorpus: 243 sealed, 54 expected rows, 10 green rows ok\n```\n\nThe hashes of the 18 new generated files are those listed in [statements/v1.4.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/statements/v1.4.md)."

### Unit 17: T334
Paths: docs/roles/test.md, docs/roles/core.md, docs/roles/integration.md, justfile
Budget: 2h
- [ ] T334 id = "T334"
    order = 16
    prerequisites = ["T303", "dzackgarza/ai#201:T004", "dzackgarza/ai#201:T005"]
    requirements = ["FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set up the working areas of the kernel and test roles. Role: integration. Agent: weaker. Proves: the kernel is written in a checkout that does not contain the test suite, after the statements are published. Full text: [records/v1.4.md](records/v1.4.md), section T334. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ python3 ~/ai/spec-kit/workflows/roles.py check --role core --root ~/ws; echo $?\nrole core: cas-dsl ok (tests/ absent, push key cas-dsl-core)\nrole core: catalogue ok (read-only)\n0\n$ python3 ~/ai/spec-kit/workflows/roles.py check --role test --root ~/ws; echo $?\nrole test: cas-dsl ok (CasElaborator/ absent, push key cas-dsl-test)\nrole test: catalogue ok (read-only)\n0\n$ ls ~/ws/core/cas-dsl/.suite/tests\ncore  expected.tsv  generated  green.txt  session\n```\n\n`head -1 ~/ws/core/ROLE.md` prints the first line of `docs/roles/core.md`. In a scratch clone, a staged change of `tests/x.cas` together with the checked box of T203 makes `python3 ~/ai/spec-kit/workflows/check_role_diff.py --staged` exit with 1 and the line `role core may not change tests/x.cas`."

## Milestone v1.4b: Finite sets and maps through the contract
Deliverable: Statements about finite sets, their maps, sums and products run against a Sage leaf, and one command evaluates the published test suite instead of the working tree.
Inspect: `just run tests/core-transport/maps.cas tests/core-transport/sums.cas` prints a `pass` line for each file; `just run tests/core-transport/refused/compose-endpoint-mismatch.cas` refuses to compose two maps that do not meet, at line 3; `just accept` prints one line for each file of the suite and ends with `result: CONSISTENT`
Acceptance: just accept

### Unit 18: T203
Paths: lean-toolchain, lakefile.lean, lake-manifest.json, leaves.pin, justfile, CasElaborator/Invocation.lean, CasElaborator/Outcome.lean
Budget: 3h
- [ ] T203 id = "T203"
    order = 17
    prerequisites = ["T334", "dzackgarza/lean-categories#264:T011", "dzackgarza/lean-cas-dsl-leaf-contracts#16:T010", "dzackgarza/lean-cas-dsl-leaves#11:T002"]
    requirements = ["FR-005", "FR-009", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Move the kernel to the published registry, contract and leaves. Role: core. Items: `005.cardinality`. Agent: frontier. Proves: the first statements hold unchanged after a change of the formal library, the contract and the leaves. Full text: [records/v1.4.md](records/v1.4.md), section T203. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ just test-file tests/core/fin-cardinality.cas\nok tests/core/fin-cardinality.cas [default]\nok tests/core/fin-cardinality.cas [tests/session/empty-leaves.json]\n$ just test-corpus\ncorpus 10 rows  ok 10  mismatch 0\n$ just core-conformance\ncore conformance: 1 scenario ok\n$ just _in-image lake build CasElaborator AxiomAudit; echo $?\n...\n0\n$ diff lean-toolchain .lake/packages/lean_categories/lean-toolchain; echo $?\n0\n```"

### Unit 19: T204
Paths: CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean
Budget: 3h
- [ ] T204 id = "T204"
    order = 18
    prerequisites = ["T203"]
    requirements = ["FR-001", "FR-003"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Parse sets, graphs, composition and tests with several statements. Role: core. Agent: frontier. Proves: the kernel reads the statements about maps as they were written. Full text: [records/v1.4.md](records/v1.4.md), section T204. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ just _in-image lake env .lake/build/bin/cas-elaborator parse tests/core-transport/maps.cas tests/core-transport/maps-labels.cas tests/core-transport/refused/compose-endpoint-mismatch.cas tests/generated/001.compose/0.cas tests/generated/001.equal-maps/0.cas; echo $?\nparsed tests/core-transport/maps.cas\nparsed tests/core-transport/maps-labels.cas\nparsed tests/core-transport/refused/compose-endpoint-mismatch.cas\nparsed tests/generated/001.compose/0.cas\nparsed tests/generated/001.equal-maps/0.cas\n0\n$ just test-corpus\ncorpus 10 rows  ok 10  mismatch 0\n```"

### Unit 20: T205
Paths: CasElaborator/Checked.lean, CasElaborator/Elaboration.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Surface.lean, CasElaborator/Invocation.lean, CasElaborator/Runtime.lean
Budget: 4h
- [ ] T205 id = "T205"
    order = 19
    prerequisites = ["T204"]
    requirements = ["FR-003", "FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Check sets, elements and maps against their declarations. Role: core. Items: `001.finite-set`, `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`. Agent: frontier. Proves: a wrong endpoint is found with no leaf running. Full text: [records/v1.4.md](records/v1.4.md), section T205. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ just _in-image lake env .lake/build/bin/cas-elaborator check tests/core-transport/maps.cas tests/core-transport/maps-labels.cas tests/generated/001.compose/0.cas; echo $?\nchecked tests/core-transport/maps.cas\nchecked tests/core-transport/maps-labels.cas\nchecked tests/generated/001.compose/0.cas\n0\n$ just test-file tests/core-transport/refused/compose-endpoint-mismatch.cas\nok tests/core-transport/refused/compose-endpoint-mismatch.cas [default]\nok tests/core-transport/refused/compose-endpoint-mismatch.cas [tests/session/empty-leaves.json]\n$ just test-file tests/core-transport/refused/map-value-outside.cas\nok tests/core-transport/refused/map-value-outside.cas [default]\nok tests/core-transport/refused/map-value-outside.cas [tests/session/empty-leaves.json]\n$ just test-corpus\ncorpus 10 rows  ok 10  mismatch 0\n```\n\n`check` on `refused/compose-endpoint-mismatch.cas` prints the class `invalid` and the line 3. Four files in `.tmp/` with these texts give the shown output:\n\n| Text | Output of `check` |\n| --- | --- |\n| `let f := {0 ↦ 0} : (Fin(2) in Sets) → (Fin(1) in Sets)` | `refused invalid .tmp/a.cas:1` (1 has no value) |\n| `let f := {0 ↦ 0, 0 ↦ 0} : (Fin(1) in Sets) → (Fin(1) in Sets)` | `refused invalid .tmp/b.cas:1` (0 occurs twice) |\n| `let f := {} : (Fin(0) in Sets) → (Fin(0) in Sets)` | `checked .tmp/c.cas` |\n| `assert 2 in (Fin(2) in Sets) = 1 in (Fin(2) in Sets)` | `refused invalid .tmp/d.cas:1` (2 is not an element) |"

### Unit 21: T206
Paths: CasElaborator/Runtime.lean, CasElaborator/Invocation.lean, CasElaborator/Main.lean
Budget: 4h
- [ ] T206 id = "T206"
    order = 20
    prerequisites = ["T205"]
    requirements = ["FR-005", "FR-007", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Evaluate every checked term by one recursion. Role: core. Items: `001.map`, `001.evaluate`, `001.identity`, `001.compose`, `001.equal-maps`. Agent: frontier. Proves: a map that a leaf returned is composed, applied and compared by later calls. Full text: [records/v1.4.md](records/v1.4.md), section T206. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ just test-file tests/core-transport/maps.cas\nok tests/core-transport/maps.cas [default]\n$ just test-file tests/core-transport/maps-labels.cas\nok tests/core-transport/maps-labels.cas [default]\n$ just test-file tests/generated/001.compose/0.cas\nok tests/generated/001.compose/0.cas [default]\nok tests/generated/001.compose/0.cas [tests/session/empty-leaves.json]\n$ just test-corpus\ncorpus 10 rows  ok 10  mismatch 0\n$ just run --trace .tmp/trace.tsv tests/core-transport/maps.cas\npass tests/core-transport/maps.cas\n$ cut -f1 .tmp/trace.tsv | grep -c compose\n<a positive number>\n```\n\nThe other eleven generated files that this record names give their two `ok` lines. A file in `.tmp/` with the two lines `let f := {0 ↦ 1} : (Fin(1) in Sets) → (Fin(2) in Sets)` and `assert f(0) = 0 in (Fin(2) in Sets)` gives `false .tmp/e.cas:2`."

### Unit 22: T160
Paths: CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Checked.lean
Budget: 4h
- [ ] T160 id = "T160"
    order = 21
    prerequisites = ["T206"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Read parameters, endpoints and equations from the declarations. Role: core. Items: `001.product`, `001.coproduct`, `062.pointed-set`, `002.iso`. Agent: frontier. Proves: a construction that is added to the registry needs no kernel code. Full text: [records/v1.4.md](records/v1.4.md), section T160. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ just test-file CasElaborator/CatalogueTests.lean; echo $?\n...\n0\n$ python3 scripts/check_kernel_generic.py\nkernel is generic: 11 files\n$ just test-corpus\ncorpus 10 rows  ok 10  mismatch 0\n```"

### Unit 23: T208
Paths: CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean, CasElaborator/Checked.lean, CasElaborator/Surface.lean
Budget: 3h
- [ ] T208 id = "T208"
    order = 22
    prerequisites = ["T160"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Check constructor applications and method calls. Role: core. Items: `062.pointed-set`, `062.point`, `002.iso`. Agent: frontier. Proves: a wrong argument of a declared constructor is refused before any leaf is called. Full text: [records/v1.4.md](records/v1.4.md), section T208. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ just _in-image lake env .lake/build/bin/cas-elaborator parse tests/core-transport/sums.cas tests/core-transport/products.cas; echo $?\nparsed tests/core-transport/sums.cas\nparsed tests/core-transport/products.cas\n0\n$ just _in-image lake env .lake/build/bin/cas-elaborator check tests/spike/negative/core-inverse-endpoints.cas; echo $?\nrefused invalid tests/spike/negative/core-inverse-endpoints.cas:6\n1\n$ just test-corpus\ncorpus 10 rows  ok 10  mismatch 0\n```\n\nFiles in `.tmp/` that begin with `let X := Fin(2) in Sets`, `let O := Fin(1) in Sets`, `let x := {0 ↦ 1} : O → X` and have this fourth line give the shown output of `check`:\n\n| Fourth line | Output of `check` |\n| --- | --- |\n| `let P := PointedSet(X, x)` | `checked .tmp/f.cas` |\n| `let P := PointedSet(X)` | `refused invalid .tmp/g.cas:4` (one argument is missing) |\n| `let P := PointedSet(O, x)` | `refused invalid .tmp/h.cas:4` (x has another target) |\n| `let y := PointedSet(X, x).structure() ∘ id(O)` | `checked .tmp/i.cas` |\n| `let y := X.structure()` | `refused invalid .tmp/j.cas:4` (a set has no chosen point) |"

### Unit 24: T213
Paths: CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Elaboration.lean, CasElaborator/Checked.lean, CasElaborator/Runtime.lean
Budget: 3h
- [ ] T213 id = "T213"
    order = 23
    prerequisites = ["T208"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Evaluate sums and products from their universal property. Role: core. Items: `001.product`, `001.coproduct`, `005.cardinality`. Agent: frontier. Proves: a declared limit or colimit is usable from its registry row alone. Full text: [records/v1.4.md](records/v1.4.md), section T213. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ just test-file tests/core-transport/sums.cas\nok tests/core-transport/sums.cas [default]\n$ just test-file tests/core-transport/products.cas\nok tests/core-transport/products.cas [default]\n$ just test-file tests/generated/001.coproduct/0.cas\nok tests/generated/001.coproduct/0.cas [default]\nok tests/generated/001.coproduct/0.cas [tests/session/empty-leaves.json]\n$ python3 scripts/check_kernel_generic.py\nkernel is generic: 11 files\n$ just test-corpus\ncorpus 10 rows  ok 10  mismatch 0\n```\n\nThe other five generated files that this record names give their two `ok` lines."

### Unit 25: T332
Paths: scripts/accept.py, justfile
Budget: 4h
- [ ] T332 id = "T332"
    order = 24
    prerequisites = ["T213"]
    requirements = ["FR-009", "FR-010", "FR-011", "SC-005"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Run the suite of the latest tag instead of the working tree. Role: integration. Agent: frontier. Proves: a changed test in the working tree has no influence on acceptance. Full text: [records/v1.4.md](records/v1.4.md), section T332. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ just test-file scripts/accept.py\naccept self-test: 10 cases ok\n$ just accept > .tmp/first; tail -1 .tmp/first\nresult: CONSISTENT\n$ echo x >> tests/core/fin-cardinality.cas; just accept | diff - .tmp/first && echo same; git checkout tests/core/fin-cardinality.cas\nsame\n```\n\n`just accept --leaves .tmp/none.json`, with the text `{\"backends\": [], \"registrations\": []}` in that file, prints a `gap` line for each file whose expected outcome is `pass` under the default manifest, and ends with `result: CONSISTENT`."

### Unit 26: T162
Paths: tests/green.txt, scripts/milestones/v1.4b.txt, README.md
Budget: 1h
- [ ] T162 id = "T162"
    order = 25
    prerequisites = ["T332"]
    requirements = ["FR-005", "FR-009", "FR-011"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone with its rows and instructions. Role: integration. Items: `001.map`, `001.compose`, `001.identity`, `001.product`, `001.coproduct`, `001.equal-maps`. Agent: weaker. Proves: the statements about finite maps hold from now on at every push. Full text: [records/v1.4.md](records/v1.4.md), section T162. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.4b."
    acceptance = "```console\n$ just test-milestone v1.4b | tail -1\nmilestone v1.4b holds\n$ python3 scripts/check_corpus.py\ncorpus: 243 sealed, 54 expected rows, 54 green rows ok\n$ just accept | tail -1\nresult: CONSISTENT\n$ just test-push; echo $?\n...\n0\n```\n\nAfter the push the workflows `CI` and `Suite guard` end with success."

## Milestone v1.5a: Statements about pointed sets, before the kernel can evaluate them
Deliverable: Sealed statements about sets with a chosen point and the maps between them, with proofs of their values in Lean, published before any implementation of them.
Inspect: `tests/core-transport/pointed.cas` has two pointed sets on the same set {0, 1}, with the points 0 and 1; the statements say that they are different objects with one underlying set, that the exchange of 0 and 1 is a map between them, and that the identity is none. `just test-file tests/checked/CoreInterfaces.lean` checks the proofs. A reader can judge whether this is the intended meaning of a pointed set
Acceptance: just test-ci

### Unit 27: T207
Paths: tests/core-transport/pointed.cas, tests/core-transport/refused/empty-has-no-point.cas, tests/core-transport/refused/point-of-other-set.cas, tests/checked/CoreInterfaces.lean, tests/expected.tsv, tests/sealed.sha256
Budget: 2h
- [ ] T207 id = "T207"
    order = 26
    prerequisites = ["T162"]
    requirements = ["FR-005", "FR-009", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State equations between pointed sets and pointed maps. Role: test. Items: `062.point`, `062.pointed-set`, `062.forget`. Agent: frontier. Proves: the meaning of a pointed set is fixed by equations before the kernel builds one. Full text: [records/v1.5.md](records/v1.5.md), section T207. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ sha256sum --check --quiet tests/sealed.sha256; echo $?\n0\n$ python3 scripts/check_corpus.py\ncorpus: 246 sealed, 62 expected rows, 54 green rows ok\n$ just test-file tests/checked/CoreInterfaces.lean; echo $?\n0\n```"

### Unit 28: T304
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/062.point.family.toml, tests/families/062.add-point.family.toml, tests/generated/062.point/0.cas, tests/generated/062.point/1.cas, tests/generated/062.point/2.cas, tests/generated/062.add-point/0.cas, tests/generated/062.add-point/1.cas, tests/generated/062.add-point/2.cas, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
Budget: 2h
- [ ] T304 id = "T304"
    order = 27
    prerequisites = ["T207"]
    requirements = ["FR-001", "FR-009", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Generate statements about pointed sets and added points. Role: test. Items: `062.point`, `062.pointed-set`, `062.add-point`. Agent: frontier. Proves: chosen points and the functor that adds a point are tested on data that no implementer has seen. Full text: [records/v1.5.md](records/v1.5.md), section T304. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just test-file scripts/suite_generate.py\nsuite_generate self-test: 8 cases ok\n$ just suite-regenerate --check\nfamilies 9  files 27  unchanged 27\n$ python3 scripts/check_corpus.py\ncorpus: 254 sealed, 74 expected rows, 54 green rows ok\n```\n\nThe hashes of the six generated files are those listed in [statements/v1.5.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/statements/v1.5.md)."

## Milestone v1.5b: Pointed sets and pointed maps
Deliverable: Statements about sets with a chosen point run, and a map that does not carry the chosen point to the chosen point is refused before a leaf is called.
Inspect: `just run tests/core-transport/pointed.cas` prints `pass tests/core-transport/pointed.cas`; the file says that one set with two different chosen points gives two different pointed sets; `just run tests/core-transport/refused/empty-has-no-point.cas` prints `refused invalid tests/core-transport/refused/empty-has-no-point.cas:2`
Acceptance: just test-milestone v1.5b

### Unit 29: T500
Paths: leaves.pin
Budget: 1h
- [ ] T500 id = "T500"
    order = 28
    prerequisites = ["T304", "dzackgarza/lean-cas-dsl-leaves#11:T003"]
    requirements = ["FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the leaf that serves pointed sets. Role: integration. Agent: weaker. Proves: a newer leaf changes no outcome that held before. Full text: [records/v1.5.md](records/v1.5.md), section T500. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just leaves; readlink .leaves/current | diff - leaves.pin && echo same\n...\nsame\n$ just test-corpus\ncorpus 54 rows  ok 54  mismatch 0\n```"

### Unit 30: T209
Paths: CasElaborator/Checked.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean
Budget: 4h
- [ ] T209 id = "T209"
    order = 29
    prerequisites = ["T500"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Check the equations of a constructor before it is called. Role: core. Items: `062.point`, `062.pointed-set`, `062.forget`. Agent: frontier. Proves: a condition on given data is checked, and different chosen data give different objects. Full text: [records/v1.5.md](records/v1.5.md), section T209. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just test-file tests/core-transport/pointed.cas\nok tests/core-transport/pointed.cas [default]\nok tests/core-transport/pointed.cas [tests/session/empty-leaves.json]\n$ just test-file tests/spike/negative/nonpointed-identity.cas\nok tests/spike/negative/nonpointed-identity.cas [default]\nok tests/spike/negative/nonpointed-identity.cas [tests/session/empty-leaves.json]\n$ just test-file tests/generated/062.point/0.cas\nok tests/generated/062.point/0.cas [default]\nok tests/generated/062.point/0.cas [tests/session/empty-leaves.json]\n$ just test-corpus\ncorpus 54 rows  ok 54  mismatch 0\n```\n\nThe two other generated files and the two files in `tests/core-transport/refused/` that this record names give their two `ok` lines. `just run --trace .tmp/t.tsv tests/spike/negative/nonpointed-identity.cas` leaves an empty trace."

### Unit 31: T164
Paths: tests/green.txt, scripts/milestones/v1.5b.txt, README.md
Budget: 1h
- [ ] T164 id = "T164"
    order = 30
    prerequisites = ["T209"]
    requirements = ["FR-005", "FR-009", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the part on pointed sets. Role: integration. Items: `062.point`, `062.pointed-set`, `062.forget`. Agent: weaker. Proves: the statements about pointed sets hold from now on at every push. Full text: [records/v1.5.md](records/v1.5.md), section T164. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just test-milestone v1.5b | tail -1\nmilestone v1.5b holds\n$ python3 scripts/check_corpus.py\ncorpus: 254 sealed, 74 expected rows, 68 green rows ok\n$ just test-push; echo $?\n...\n0\n```"

## Milestone v1.5c: Functors on objects and on maps
Deliverable: A functor that lean-categories defines from other declarations acts on objects and on maps, and its laws hold, with no new registration of a leaf.
Inspect: `just run tests/core-transport/C01.cas tests/core-transport/C02.cas` prints `pass` for both files; `C01.cas` says that the free pointed set on X is the disjoint union of X and one point, has one element more than X, and that its point is the added one
Acceptance: just test-milestone v1.5c

### Unit 32: T210
Paths: tests/core-transport/C01.cas, tests/core-transport/C02.cas, tests/core-transport/C03.cas, tests/core-transport/C04-composite.cas, tests/core-transport/pointed-forget.cas, tests/checked/CoreAdmission.lean, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
Budget: 2h
- [ ] T210 id = "T210"
    order = 31
    prerequisites = ["T164"]
    requirements = ["FR-005", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State the laws of adding and forgetting a point. Role: test. Items: `062.pointed-set`, `062.forget`, `062.add-point`, `001.coproduct`. Agent: frontier. Proves: a functor is tested by its values and its laws, not by its name. Full text: [records/v1.5.md](records/v1.5.md), section T210. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ sha256sum --check --quiet tests/sealed.sha256; echo $?\n0\n$ python3 scripts/check_corpus.py\ncorpus: 259 sealed, 79 expected rows, 68 green rows ok\n$ just test-file tests/checked/CoreAdmission.lean; echo $?\n0\n```"

### Unit 33: T161
Paths: CasElaborator/Checked.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean
Budget: 4h
- [ ] T161 id = "T161"
    order = 32
    prerequisites = ["T210"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Admit definitions that are derived from registered ones. Role: core. Items: `062.add-point`, `062.limits`. Agent: frontier. Proves: a definition is accepted only when each of its parts is a registered declaration. Full text: [records/v1.5.md](records/v1.5.md), section T161. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just test-file CasElaborator/CatalogueTests.lean; echo $?\n...\n0\n$ python3 scripts/check_kernel_generic.py\nkernel is generic: 11 files\n$ just test-corpus\ncorpus 68 rows  ok 68  mismatch 0\n```"

### Unit 34: T163
Paths: CasElaborator/Runtime.lean, CasElaborator/Invocation.lean, CasElaborator/Elaboration.lean
Budget: 3h
- [ ] T163 id = "T163"
    order = 33
    prerequisites = ["T161"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Evaluate derived definitions with the common evaluator. Role: core. Items: `062.add-point`, `062.limits`, `062.forget-limits`. Agent: frontier. Proves: a derived definition is computed from existing operations, on objects and on maps. Full text: [records/v1.5.md](records/v1.5.md), section T163. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just run .tmp/product.cas\npass .tmp/product.cas\n$ just test-corpus\ncorpus 68 rows  ok 68  mismatch 0\n$ python3 scripts/check_kernel_generic.py\nkernel is generic: 11 files\n```\n\nThe file `.tmp/product.cas` is:\n\n```cas\nlet O := Fin(1) in Sets\nlet A := Fin(2) in Sets\nlet B := Fin(3) in Sets\nlet P := PointedSet(A, {0 ↦ 1} : O → A)\nlet Q := PointedSet(B, {0 ↦ 2} : O → B)\nlet R := Product(P, Q)\nassert |R.obj().underlying()| = 6\nassert R.leg(1).underlying() ∘ R.obj().structure() = Q.structure()\n```\n\nThe set has 2 · 3 = 6 elements, and the second projection carries the chosen pair (1, 2) to 2."

### Unit 35: T211
Paths: CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean, CasElaborator/Catalogue.lean
Budget: 3h
- [ ] T211 id = "T211"
    order = 34
    prerequisites = ["T163"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Read functor application on objects and on maps. Role: core. Items: `062.forget`, `062.add-point`. Agent: frontier. Proves: one syntax applies every declared functor to objects and to maps. Full text: [records/v1.5.md](records/v1.5.md), section T211. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just test-file tests/core-transport/C01.cas\nok tests/core-transport/C01.cas [default]\n$ just test-file tests/core-transport/C02.cas\nok tests/core-transport/C02.cas [default]\n$ just test-file tests/core-transport/C03.cas\nok tests/core-transport/C03.cas [default]\n$ just test-file tests/core-transport/C04-composite.cas\nok tests/core-transport/C04-composite.cas [default]\n$ just test-file tests/core-transport/pointed-forget.cas\nok tests/core-transport/pointed-forget.cas [default]\n$ just test-file tests/generated/062.add-point/0.cas\nok tests/generated/062.add-point/0.cas [default]\nok tests/generated/062.add-point/0.cas [tests/session/empty-leaves.json]\n$ just test-corpus\ncorpus 68 rows  ok 68  mismatch 0\n```\n\nThe two other generated files give their two `ok` lines."

### Unit 36: T509
Paths: CasElaborator/Checked.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean
Budget: 3h
- [ ] T509 id = "T509"
    order = 35
    prerequisites = ["T211"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Keep the parts of a structure in the kernel. Role: core. Items: `041.arrow`, `041.square`. Agent: frontier. Proves: a category whose objects and maps only combine those of another category needs no request. Full text: [records/v1.5.md](records/v1.5.md), section T509. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just test-file CasElaborator/CatalogueTests.lean; echo $?\n...\n0\n$ python3 scripts/check_kernel_generic.py\nkernel is generic: 11 files\n$ just test-corpus\ncorpus 68 rows  ok 68  mismatch 0\n```"

### Unit 37: T165
Paths: tests/green.txt, scripts/milestones/v1.5c.txt, README.md
Budget: 1h
- [ ] T165 id = "T165"
    order = 36
    prerequisites = ["T509"]
    requirements = ["FR-005", "FR-009", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the part on functors. Role: integration. Items: `062.forget`, `062.add-point`. Agent: weaker. Proves: a functor was added to the usable language without any change of a leaf. Full text: [records/v1.5.md](records/v1.5.md), section T165. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just test-milestone v1.5c | tail -1\nmilestone v1.5c holds\n$ python3 scripts/check_corpus.py\ncorpus: 259 sealed, 79 expected rows, 79 green rows ok\n$ git diff --stat core-v1.5b HEAD -- leaves.pin\n$ just test-push; echo $?\n...\n0\n```\n\nThe third command prints nothing: the leaves have not changed."

## Milestone v1.5d: Products of pointed sets
Deliverable: The product of two pointed sets, its projections and its pairing satisfy the universal property, although no leaf serves them and no kernel file has changed for them.
Inspect: `just run tests/core-transport/C05.cas tests/core-transport/C06.cas` prints `pass` for both files; they state the two equations of a pairing and its uniqueness, and `git diff --stat core-v1.5c -- CasElaborator` is empty, so no kernel code was written for products of pointed sets
Acceptance: just test-milestone v1.5d

### Unit 38: T212
Paths: tests/core-transport/C04-product.cas, tests/core-transport/C05.cas, tests/core-transport/C06.cas, tests/checked/CoreProducts.lean, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
Budget: 2h
- [ ] T212 id = "T212"
    order = 37
    prerequisites = ["T165"]
    requirements = ["FR-005", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State the universal property of a product of pointed sets. Role: test. Items: `001.product`, `062.limits`, `062.forget-limits`. Agent: frontier. Proves: the product in one category is related to the product in another by equations. Full text: [records/v1.5.md](records/v1.5.md), section T212. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ sha256sum --check --quiet tests/sealed.sha256; echo $?\n0\n$ python3 scripts/check_corpus.py\ncorpus: 262 sealed, 82 expected rows, 79 green rows ok\n$ just test-file tests/checked/CoreProducts.lean; echo $?\n0\n```"

### Unit 39: T167
Paths: tests/green.txt, scripts/milestones/v1.5d.txt, README.md
Budget: 1h
- [ ] T167 id = "T167"
    order = 38
    prerequisites = ["T212"]
    requirements = ["FR-005", "FR-009", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the part on products of pointed sets. Role: integration. Items: `062.limits`, `062.forget-limits`. Agent: weaker. Proves: a new construction became usable without a change of the kernel or of a leaf. Full text: [records/v1.5.md](records/v1.5.md), section T167. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just test-milestone v1.5d | tail -1\nmilestone v1.5d holds\n$ python3 scripts/check_corpus.py\ncorpus: 262 sealed, 82 expected rows, 82 green rows ok\n$ just test-push; echo $?\n...\n0\n```\n\nWhen neither T163 nor T213 was opened again, `git diff --stat core-v1.5c HEAD -- CasElaborator leaves.pin` prints nothing."

## Milestone v1.5e: Routes between categories and the classes of refusal
Deliverable: An object is read in another category along a declared route, a choice between two different routes is refused, and every refusal has one class that does not depend on the installed leaves.
Inspect: `just run tests/core-transport/C14.cas` prints `pass tests/core-transport/C14.cas`; `just run tests/core-transport/refused/C14-pointed-ambiguity.cas` prints `refused semanticAmbiguity tests/core-transport/refused/C14-pointed-ambiguity.cas:6`; `just accept` ends with `result: CONSISTENT`
Acceptance: just accept

### Unit 40: T214
Paths: tests/core-transport/C07.cas, tests/core-transport/C14.cas, tests/core-transport/core-iso.cas, tests/core-transport/refused/finset-needs-point.cas, tests/core-transport/refused/C14-pointed-ambiguity.cas, tests/core-transport/duplicate-leaves.json, tests/core/derivations/method-only.json, tests/core/derivations/unrelated-only.json, tests/checked/CoreSelection.lean, scripts/suite_generate.py, tests/families/002.iso.family.toml, tests/families/061.object.family.toml, tests/generated/002.iso/0.cas, tests/generated/002.iso/1.cas, tests/generated/002.iso/2.cas, tests/generated/061.object/0.cas, tests/generated/061.object/1.cas, tests/generated/061.object/2.cas, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
Budget: 4h
- [ ] T214 id = "T214"
    order = 39
    prerequisites = ["T167"]
    requirements = ["FR-005", "FR-009", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State which routes agree, which differ, and which data are equal. Role: test. Items: `001.equal-maps`, `002.iso`, `002.cardinality`, `005.cardinality`, `062.pointed-set`, `061.object`, `061.morphism`, `061.codomain`, `062.coslice-comparison`, `062.coslice-forget`. Agent: frontier. Proves: the outcome is fixed for equal data, for agreeing routes and for each class of refusal. Full text: [records/v1.5.md](records/v1.5.md), section T214. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ sha256sum --check --quiet tests/sealed.sha256; echo $?\n0\n$ python3 scripts/check_corpus.py\ncorpus: 278 sealed, 104 expected rows, 82 green rows ok\n$ just suite-regenerate --check\nfamilies 11  files 33  unchanged 33\n$ just test-file tests/checked/CoreSelection.lean; echo $?\n0\n$ jq '.registrations | length % 2' tests/core-transport/duplicate-leaves.json\n0\n$ jq -r '.registrations[].operation' tests/core/derivations/method-only.json | sort -u\nmeth.cardinality\n```"

### Unit 41: T215
Paths: CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean
Budget: 4h
- [ ] T215 id = "T215"
    order = 40
    prerequisites = ["T214"]
    requirements = ["FR-005", "FR-009", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Choose a route between categories by declared comparisons. Role: core. Items: `001.equal-maps`, `002.iso`, `062.coslice-comparison`, `062.coslice-forget`. Agent: frontier. Proves: agreeing routes are used, and a choice between different routes is reported. Full text: [records/v1.5.md](records/v1.5.md), section T215. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just test-file tests/core-transport/C14.cas\nok tests/core-transport/C14.cas [default]\n$ just test-file tests/core-transport/refused/C14-pointed-ambiguity.cas\nok tests/core-transport/refused/C14-pointed-ambiguity.cas [default]\n$ just test-file tests/core-transport/refused/finset-needs-point.cas\nok tests/core-transport/refused/finset-needs-point.cas [default]\n$ just test-file tests/core-transport/C07.cas\nok tests/core-transport/C07.cas [default]\n$ just test-file tests/core-transport/core-iso.cas\nok tests/core-transport/core-iso.cas [default]\n$ just test-file tests/spike/negative/core-noninverse-maps.cas\nok tests/spike/negative/core-noninverse-maps.cas [default]\n$ just test-file tests/spike/negative/core-inverse-endpoints.cas\nok tests/spike/negative/core-inverse-endpoints.cas [default]\n$ just test-file tests/generated/002.iso/0.cas\nok tests/generated/002.iso/0.cas [default]\nok tests/generated/002.iso/0.cas [tests/session/empty-leaves.json]\n$ just test-file tests/generated/061.object/0.cas\nok tests/generated/061.object/0.cas [default]\nok tests/generated/061.object/0.cas [tests/session/empty-leaves.json]\n$ just test-corpus\ncorpus 82 rows  ok 82  mismatch 0\n```\n\nA file in `.tmp/` with the four lines of `refused/C14-pointed-ambiguity.cas` that follow its comment and the line `#explain_route c in Sets` passes, and its standard error has a line that ends with `CosliceForget`."

### Unit 42: T216
Paths: CasElaborator/Outcome.lean, CasElaborator/Main.lean, CasElaborator/Invocation.lean
Budget: 2h
- [ ] T216 id = "T216"
    order = 41
    prerequisites = ["T215"]
    requirements = ["FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Fix the order of the classes of refusal. Role: core. Items: `005.cardinality`, `062.pointed-set`. Agent: frontier. Proves: invalid mathematics is refused identically with and without leaves. Full text: [records/v1.5.md](records/v1.5.md), section T216. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just _in-image lake env .lake/build/bin/cas-elaborator run --leaves tests/core-transport/duplicate-leaves.json tests/core/fin-cardinality.cas 2>/dev/null | cut -d' ' -f1-2\nrefused ambiguousRealization\n$ just test-file tests/spike/negative/nonpointed-identity.cas\nok tests/spike/negative/nonpointed-identity.cas [default]\nok tests/spike/negative/nonpointed-identity.cas [tests/session/empty-leaves.json]\n$ just test-corpus\ncorpus 82 rows  ok 82  mismatch 0\n```\n\nA file in `.tmp/` with the statement `assert |Fin(3)| = 3` and after it `let f := {0 ↦ 0} : (Fin(2) in Sets) → (Fin(1) in Sets)` is `refused invalid` at line 2 under the default manifest and under `tests/session/empty-leaves.json`."

### Unit 43: T230
Paths: CasElaborator/Catalogue.lean, CasElaborator/Invocation.lean, CasElaborator/Runtime.lean
Budget: 3h
- [ ] T230 id = "T230"
    order = 42
    prerequisites = ["T216"]
    requirements = ["FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Choose the derivation whose parts are all served. Role: core. Items: `005.cardinality`, `002.cardinality`. Agent: frontier. Proves: what is registered decides how a value is computed, and a gap names what is missing. Full text: [records/v1.5.md](records/v1.5.md), section T230. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just test-file tests/core/fin-cardinality.cas\nok tests/core/fin-cardinality.cas [default]\nok tests/core/fin-cardinality.cas [tests/session/empty-leaves.json]\nok tests/core/fin-cardinality.cas [tests/core-transport/duplicate-leaves.json]\nok tests/core/fin-cardinality.cas [tests/core/derivations/method-only.json]\nok tests/core/fin-cardinality.cas [tests/core/derivations/unrelated-only.json]\n$ just run --leaves tests/core/derivations/unrelated-only.json tests/core/fin-cardinality.cas 2>&1 >/dev/null | grep missing\nmissing: meth.cardinality\n$ just test-corpus\ncorpus 82 rows  ok 82  mismatch 0\n$ python3 scripts/check_kernel_generic.py\nkernel is generic: 11 files\n```"

### Unit 44: T166
Paths: tests/green.txt, scripts/milestones/v1.5e.txt, README.md
Budget: 1h
- [ ] T166 id = "T166"
    order = 43
    prerequisites = ["T230"]
    requirements = ["FR-005", "FR-009", "FR-011", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone and accept it with the tagged suite. Role: integration. Items: `001.equal-maps`, `002.iso`, `005.cardinality`, `062.pointed-set`, `062.coslice-comparison`, `062.coslice-forget`. Agent: weaker. Proves: every expected outcome that is written so far holds. Full text: [records/v1.5.md](records/v1.5.md), section T166. Formal milestone: lean-categories 010 v1.3b; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ just test-milestone v1.5e | tail -1\nmilestone v1.5e holds\n$ python3 scripts/check_corpus.py\ncorpus: 278 sealed, 104 expected rows, 104 green rows ok\n$ just accept | tail -1\nresult: CONSISTENT\n$ just test-push; echo $?\n...\n0\n```"

## Milestone v1.7a: Statements about positions and cardinalities, before the kernel can evaluate them
Deliverable: Sealed statements about the element at a position and the position of an element in ℤ, in finite sets and in their finite powers, and about the cardinality of ℤ and ℚ, with proofs of their values in Lean.
Inspect: `tests/slice/product-traversal.cas` lists the first six pairs of integers in the selected order, (0,0), (0,−1), (−1,0), (0,1), (−1,−1), (1,0), and `tests/slice/countable-cardinals.cas` says that ℤ and ℚ have the cardinality ℵ₀. `just test-file tests/checked/SliceRankings.lean` and `just test-file tests/checked/SliceCardinals.lean` check the proofs. A reader can judge whether this is the order and whether these are the cardinalities that are meant
Acceptance: just test-ci

### Unit 45: T257a
Paths: lakefile.lean, lake-manifest.json, leaves.pin
Budget: 1h
- [ ] T257a id = "T257a"
    order = 44
    prerequisites = ["T166", "dzackgarza/lean-categories#275:T008", "dzackgarza/lean-cas-dsl-leaf-contracts#17:T002", "dzackgarza/lean-cas-dsl-leaves#15:T001"]
    requirements = ["FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the published rankings, their contract and the leaves that conform to it. Role: integration. Agent: weaker. Proves: the statements of this milestone can be compared with the formal definitions before any implementation exists. Full text: [records/v1.7.md](records/v1.7.md), section T257a. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7a."
    acceptance = "```console\n$ just leaves; grep -c \"$(cat .leaves/current/contract.pin)\" lakefile.lean\n...\n1\n$ just test-corpus\ncorpus 104 rows  ok 104  mismatch 0\n```"

### Unit 46: T257
Paths: tests/slice/rankings.cas, tests/slice/product-traversal.cas, tests/slice/countable-enumerated.cas, tests/slice/route-product.cas, tests/slice/refused/countable-has-no-nth.cas, tests/slice/refused/unranked-integers.cas, tests/slice/refused/position-not-realized.cas, tests/slice/refused/empty-power-second-position.cas, tests/slice/refused/power-of-empty.cas, tests/slice/refused/finite-power-out-of-range.cas, tests/checked/SliceRankings.lean, tests/sealed.sha256, tests/expected.tsv
Budget: 3h
- [ ] T257 id = "T257"
    order = 45
    prerequisites = ["T257a"]
    requirements = ["FR-001", "FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State which elements the positions of ℤ and of finite powers hold. Role: test. Items: `046.enumeration`, `046.nth`, `046.rank`, `046.integers-traversal`, `046.product-traversal`, `045.countable`, `045.choose-enumeration`, `046.forget-to-countable`, `046.forget-to-sets`. Agent: frontier. Proves: the order of a finite power and the need for a chosen enumeration are stated before any leaf or kernel code. Full text: [records/v1.7.md](records/v1.7.md), section T257. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7a."
    acceptance = "```console\n$ sha256sum --check --quiet tests/sealed.sha256; echo $?\n0\n$ python3 scripts/check_corpus.py\ncorpus: 288 sealed, 124 expected rows, 104 green rows ok\n$ just test-file tests/checked/SliceRankings.lean; echo $?\n0\n$ grep -c '^-- assert' tests/checked/SliceRankings.lean\n31\n```\n\nThe hashes of the ten files are those listed in [statements/v1.7.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/statements/v1.7.md)."

### Unit 47: T506
Paths: tests/slice/countable-cardinals.cas, tests/checked/SliceCardinals.lean, tests/sealed.sha256, tests/expected.tsv
Budget: 1h
- [ ] T506 id = "T506"
    order = 46
    prerequisites = ["T257"]
    requirements = ["FR-001", "FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State the cardinality of the integers and of the rational numbers. Role: test. Items: `002.cardinality`, `005.cardinality`, `045.countable`. Agent: weaker. Proves: ℤ and ℚ have the cardinality ℵ₀, and this needs no chosen enumeration. Full text: [records/v1.7.md](records/v1.7.md), section T506. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 089 v1.5."
    acceptance = "```console\n$ sha256sum --check --quiet tests/sealed.sha256; echo $?\n0\n$ python3 scripts/check_corpus.py\ncorpus: 289 sealed, 126 expected rows, 104 green rows ok\n$ just test-file tests/checked/SliceCardinals.lean; echo $?\n0\n```"

### Unit 48: T305
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/046.integers-traversal.family.toml, tests/families/046.nth.family.toml, tests/families/046.rank.family.toml, tests/families/046.product-traversal.family.toml, tests/generated/046.integers-traversal/0.cas, tests/generated/046.integers-traversal/1.cas, tests/generated/046.integers-traversal/2.cas, tests/generated/046.nth/0.cas, tests/generated/046.nth/1.cas, tests/generated/046.nth/2.cas, tests/generated/046.rank/0.cas, tests/generated/046.rank/1.cas, tests/generated/046.rank/2.cas, tests/generated/046.product-traversal/0.cas, tests/generated/046.product-traversal/1.cas, tests/generated/046.product-traversal/2.cas, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
Budget: 3h
- [ ] T305 id = "T305"
    order = 47
    prerequisites = ["T506"]
    requirements = ["FR-001", "FR-002", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Generate statements about positions in sets and in their powers. Role: test. Items: `046.nth`, `046.rank`, `046.product-traversal`, `046.integers-traversal`, `046.enumeration`. Agent: frontier. Proves: the traversal is tested at positions and at elements that no implementer has seen. Full text: [records/v1.7.md](records/v1.7.md), section T305. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7a."
    acceptance = "```console\n$ just test-file scripts/suite_generate.py | tail -1 | grep -c '^suite_generate self-test: .* cases ok$'\n1\n$ just suite-regenerate --check\nfamilies 15  files 45  unchanged 45\n$ grep -c 'assert Zp2\\[4\\] = (-1, -1) in SZp2' tests/generated/046.product-traversal/0.cas\n1\n$ python3 scripts/check_corpus.py\ncorpus: 305 sealed, 150 expected rows, 104 green rows ok\n```\n\nThe hashes of the twelve new generated files are those listed in [statements/v1.7.md](https://github.com/dzackgarza/cas-dsl/blob/main/specs/001-categorical-research-language/statements/v1.7.md)."

## Milestone v1.7b: Positions in enumerated sets and their finite powers
Deliverable: Statements about the element at a position and the position of an element of ℤ, of finite sets and of their finite powers run, ℤ and ℚ have the cardinality ℵ₀, and the route report shows one step, in the sets backend.
Inspect: `just run tests/slice/rankings.cas tests/slice/product-traversal.cas tests/slice/countable-enumerated.cas tests/slice/countable-cardinals.cas` prints four `pass` lines; the third file and the refused file show that a set which is only known to be countable has a cardinality and no element at position 0; `lake exe cas-elaborator route tests/slice/route-product.cas` prints the route below
Acceptance: just test-milestone v1.7b

### Unit 49: T501
Paths: leaves.pin
Budget: 0.5h
- [ ] T501 id = "T501"
    order = 48
    prerequisites = ["T305", "dzackgarza/lean-cas-dsl-leaves#15:T004"]
    requirements = ["FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the leaf that enumerates finite powers. Role: integration. Agent: weaker. Proves: a newer leaf changes no outcome that held before. Full text: [records/v1.7.md](records/v1.7.md), section T501. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7b."
    acceptance = "```console\n$ just leaves; readlink .leaves/current | diff - leaves.pin && echo same\n...\nsame\n$ just test-corpus\ncorpus 104 rows  ok 104  mismatch 0\n```"

### Unit 50: T258
Paths: CasElaborator/Syntax.lean, CasElaborator/Surface.lean, CasElaborator/Elaboration.lean
Budget: 3h
- [ ] T258 id = "T258"
    order = 49
    prerequisites = ["T501"]
    requirements = ["FR-001", "FR-003"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Parse negative numbers, tuples and subscripts. Role: core. Agent: frontier. Proves: the statements about positions are read as they are written. Full text: [records/v1.7.md](records/v1.7.md), section T258. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7b."
    acceptance = "```console\n$ just _in-image lake env .lake/build/bin/cas-elaborator parse tests/slice/rankings.cas tests/slice/product-traversal.cas tests/slice/countable-enumerated.cas tests/slice/route-product.cas tests/slice/refused/finite-power-out-of-range.cas; echo $?\nparsed tests/slice/rankings.cas\nparsed tests/slice/product-traversal.cas\nparsed tests/slice/countable-enumerated.cas\nparsed tests/slice/route-product.cas\nparsed tests/slice/refused/finite-power-out-of-range.cas\n0\n$ just test-corpus\ncorpus 104 rows  ok 104  mismatch 0\n$ python3 scripts/check_kernel_generic.py\nkernel is generic: 11 files\n```\n\n`parse` prints `parsed` for the twelve generated files too."

### Unit 51: T259
Paths: CasElaborator/Checked.lean, CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Elaboration.lean
Budget: 4h
- [ ] T259 id = "T259"
    order = 50
    prerequisites = ["T258"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Check positions, tuples and maps of objects with chosen data. Role: core. Items: `046.enumeration`, `046.nth`, `046.rank`, `046.integers-traversal`, `046.product-traversal`, `046.realized-positions`, `045.countable`, `046.forget-to-countable`, `046.forget-to-sets`. Agent: frontier. Proves: a position that does not exist and an enumeration that was not chosen are refused with no leaf running. Full text: [records/v1.7.md](records/v1.7.md), section T259. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7b."
    acceptance = "```console\n$ just _in-image lake env .lake/build/bin/cas-elaborator check tests/slice/rankings.cas tests/slice/product-traversal.cas tests/slice/countable-enumerated.cas tests/slice/route-product.cas; echo $?\nchecked tests/slice/rankings.cas\nchecked tests/slice/product-traversal.cas\nchecked tests/slice/countable-enumerated.cas\nchecked tests/slice/route-product.cas\n0\n$ just test-file tests/slice/refused/countable-has-no-nth.cas\nok tests/slice/refused/countable-has-no-nth.cas [default]\nok tests/slice/refused/countable-has-no-nth.cas [tests/session/empty-leaves.json]\n$ just test-file tests/slice/refused/unranked-integers.cas\nok tests/slice/refused/unranked-integers.cas [default]\nok tests/slice/refused/unranked-integers.cas [tests/session/empty-leaves.json]\n$ just test-file tests/slice/refused/position-not-realized.cas\nok tests/slice/refused/position-not-realized.cas [default]\nok tests/slice/refused/position-not-realized.cas [tests/session/empty-leaves.json]\n$ just test-file tests/slice/refused/empty-power-second-position.cas\nok tests/slice/refused/empty-power-second-position.cas [default]\nok tests/slice/refused/empty-power-second-position.cas [tests/session/empty-leaves.json]\n$ just test-file tests/slice/refused/power-of-empty.cas\nok tests/slice/refused/power-of-empty.cas [default]\nok tests/slice/refused/power-of-empty.cas [tests/session/empty-leaves.json]\n$ just test-file tests/slice/refused/finite-power-out-of-range.cas\nok tests/slice/refused/finite-power-out-of-range.cas [default]\nok tests/slice/refused/finite-power-out-of-range.cas [tests/session/empty-leaves.json]\n$ just test-corpus\ncorpus 104 rows  ok 104  mismatch 0\n$ python3 scripts/check_kernel_generic.py\nkernel is generic: 11 files\n```\n\n`check` prints `checked` for the twelve generated files, and the class of `countable-has-no-nth.cas` is reported at line 3. Files in `.tmp/` that begin with `let T := RankedFin(3)`, `let F := Fin(3) in Sets` and `let P := RankedProduct(T, 2)` and have this fourth line give the shown output of `check`:\n\n| Fourth line | Output of `check` |\n| --- | --- |\n| `let x := P.indexOf((1, 2) in Tuples(F, 2))` | `checked .tmp/a.cas` |\n| `let x := (1, 2, 0) in Tuples(F, 2)` | `refused invalid .tmp/b.cas:4` (three components) |\n| `let x := (1, 3) in Tuples(F, 2)` | `refused invalid .tmp/c.cas:4` (3 is not an element) |\n| `let x := P[P.indexOf((1, 2) in Tuples(F, 2))]` | `checked .tmp/d.cas` |\n| `let x := P[-1]` | `refused invalid .tmp/e.cas:4` (a position is a natural number) |\n| `let Q := RankedProduct(F, 2)` | `refused invalid .tmp/f.cas:4` (a set has no chosen enumeration) |"

### Unit 52: T260
Paths: CasElaborator/Invocation.lean, CasElaborator/Runtime.lean, CasElaborator/Elaboration.lean, CasElaborator/Outcome.lean, CasElaborator/Main.lean
Budget: 3h
- [ ] T260 id = "T260"
    order = 51
    prerequisites = ["T259"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-011"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Evaluate positions and tuples and print the route of an expression. Role: core. Items: `046.enumeration`, `046.nth`, `046.rank`, `046.integers-traversal`, `046.product-traversal`, `046.forget-to-countable`. Agent: frontier. Proves: positions are computed by one operation of one backend, and the report shows it. Full text: [records/v1.7.md](records/v1.7.md), section T260. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7b."
    acceptance = "```console\n$ lake exe cas-elaborator route tests/slice/route-product.cas; echo $?\nroute tests/slice/route-product.cas:3\n  1 primitive op.enumerated_sets.ranked.nth cat.enumerated_sets -> cat.sets [sage-sets]\nend\n0\n$ lake exe cas-elaborator route --leaves tests/session/empty-leaves.json tests/slice/route-product.cas; echo $?\nrefused noImplementation tests/slice/route-product.cas:3\n1\n$ just test-file tests/slice/rankings.cas\nok tests/slice/rankings.cas [default]\nok tests/slice/rankings.cas [tests/session/empty-leaves.json]\n$ just test-file tests/slice/product-traversal.cas\nok tests/slice/product-traversal.cas [default]\nok tests/slice/product-traversal.cas [tests/session/empty-leaves.json]\n$ just test-file tests/slice/countable-enumerated.cas\nok tests/slice/countable-enumerated.cas [default]\nok tests/slice/countable-enumerated.cas [tests/session/empty-leaves.json]\n$ just test-file tests/slice/countable-cardinals.cas\nok tests/slice/countable-cardinals.cas [default]\nok tests/slice/countable-cardinals.cas [tests/session/empty-leaves.json]\n$ just test-file tests/slice/route-product.cas\nok tests/slice/route-product.cas [default]\nok tests/slice/route-product.cas [tests/session/empty-leaves.json]\n$ just test-corpus\ncorpus 104 rows  ok 104  mismatch 0\n$ python3 scripts/check_kernel_generic.py\nkernel is generic: 11 files\n```\n\nThe twelve generated files give their two `ok` lines each. `just run --trace .tmp/trace.tsv tests/slice/product-traversal.cas` passes, and `cut -f1,3 .tmp/trace.tsv | sort -u` prints two lines, both with the backend `sage-sets`. A file in `.tmp/` with the lines `let Z2 := RankedProduct(RankedIntegers(), 2)` and `assert Z2[4] = (-1, 0) in Tuples(ℤ in Sets, 2)` gives `false .tmp/g.cas:2`."

### Unit 53: T261
Paths: tests/green.txt, scripts/milestones/v1.7b.txt, README.md, specs/001-categorical-research-language/kernel-conventions.md
Budget: 1h
- [ ] T261 id = "T261"
    order = 52
    prerequisites = ["T260"]
    requirements = ["FR-005", "FR-009", "FR-011", "SC-001"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone with its rows, instructions and tags. Role: integration. Items: `046.enumeration`, `046.nth`, `046.rank`, `046.integers-traversal`, `046.product-traversal`, `045.countable`, `046.forget-to-countable`. Agent: weaker. Proves: the statements about positions hold from now on at every push. Full text: [records/v1.7.md](records/v1.7.md), section T261. Formal milestone: lean-categories 011 v1.6; Leaves milestone: lean-cas-dsl-leaves 091 v1.7b."
    acceptance = "```console\n$ just test-milestone v1.7b | tail -1\nmilestone v1.7b holds\n$ python3 scripts/check_corpus.py\ncorpus: 305 sealed, 150 expected rows, 150 green rows ok\n$ just test-push; echo $?\n...\n0\n$ just accept | tail -1\nresult: CONSISTENT\n```\n\n`just accept` is run after the push, because it reads the latest published suite tag."

## Milestone v1.9a: Statements about positions in ℤⁿ and about modules given by an action
Deliverable: Sealed statements about the element at a position and the position of a vector in ℤⁿ, for the standard basis and for a permuted one, about the ring ℤ², and about modules that are given by a ring action, with proofs of their values in Lean.
Inspect: `tests/slice/zn-frames.cas` says that position 1 of ℤ² is the vector (0, −1) for the basis (e₁, e₂) and the vector (−1, 0) for the basis (e₂, e₁), and `tests/slice/module-from-action.cas` gives two module structures of the ring ℤ² on the group ℤ² with (2, 3) • (5, 7) equal to (3, 21) and to (10, 21). `just test-file tests/checked/SliceFrames.lean` and `just test-file tests/checked/SliceAction.lean` check the proofs. A reader can judge whether these are the bases, the order and the actions that are meant
Acceptance: just test-ci

### Unit 54: T502
Paths: lakefile.lean, lake-manifest.json, leaves.pin
Budget: 1h
- [ ] T502 id = "T502"
    order = 53
    prerequisites = ["T261", "dzackgarza/lean-categories#275:T017", "dzackgarza/lean-cas-dsl-leaf-contracts#17:T014", "dzackgarza/lean-cas-dsl-leaves#15:T014"]
    requirements = ["FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the published bases, power rings and actions, their contract and the leaves that conform to it. Role: integration. Agent: weaker. Proves: the statements of this milestone can be compared with the formal definitions before any implementation exists. Full text: [records/v1.9.md](records/v1.9.md), section T502. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9a."
    acceptance = "```console\n$ just leaves; grep -c \"$(cat .leaves/current/contract.pin)\" lakefile.lean\n...\n1\n$ just test-corpus\ncorpus 150 rows  ok 150  mismatch 0\n```"

### Unit 55: T262
Paths: tests/slice/*.cas, tests/slice/refused/*.cas, tests/checked/SliceFrames.lean, tests/sealed.sha256, tests/expected.tsv
Budget: 3h
- [ ] T262 id = "T262"
    order = 54
    prerequisites = ["T502"]
    requirements = ["FR-001", "FR-005", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Write the statements about positions in ℤⁿ. Role: test. Items: `054.enumeration`, `054.coordinates`, `056.coordinates`, `022.function-ring`, `020.carrier-agreement`, `075.underlying-set-cell`, `025.forget-to-sets`. Agent: frontier. Proves: the statements exist before the kernel and the leaves can satisfy them. Full text: [records/v1.9.md](records/v1.9.md), section T262. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9a."
    acceptance = "```console\n$ grep -c '^#explain_route X\\[4\\]$' tests/slice/zn-enumeration.cas\n1\n$ awk 'END {print NR}' tests/slice/zn-enumeration.cas\n47\n$ grep -c '^-- assert' tests/checked/SliceFrames.lean\n31\n```\n\n`just test-file tests/checked/SliceFrames.lean` exits with 0. `python3 scripts/check_corpus.py` prints `corpus: 314 sealed, 163 expected rows, 150 green rows ok`."

### Unit 56: T503
Paths: tests/slice/module-from-action.cas, tests/slice/refused/action-not-unital.cas, tests/slice/refused/action-not-multiplicative.cas, tests/checked/SliceAction.lean, scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/025.from-action.family.toml, tests/generated/025.from-action/0.cas, tests/generated/025.from-action/1.cas, tests/generated/025.from-action/2.cas, tests/sealed.sha256, tests/expected.tsv
Budget: 3h
- [ ] T503 id = "T503"
    order = 55
    prerequisites = ["T262"]
    requirements = ["FR-001", "FR-005", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State what a module given by an action is, and which families of matrices are no action. Role: test. Items: `025.from-action`. Agent: frontier. Proves: the module depends on the action, and a family of matrices without the laws of an action is refused as `invalid`. Full text: [records/v1.9.md](records/v1.9.md), section T503. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9a."
    acceptance = "```console\n$ just test-file tests/checked/SliceAction.lean; echo $?\n...\n0\n$ grep -c '^-- assert' tests/checked/SliceAction.lean\n6\n$ just suite-regenerate --check\nfamilies 16  files 48  unchanged 48\n$ python3 scripts/check_corpus.py\ncorpus: 321 sealed, 175 expected rows, 150 green rows ok\n```"

### Unit 57: T306
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/054.enumeration.family.toml, tests/generated/054.enumeration/0.cas, tests/generated/054.enumeration/1.cas, tests/generated/054.enumeration/2.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3h
- [ ] T306 id = "T306"
    order = 56
    prerequisites = ["T503"]
    requirements = ["FR-002", "FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Generate statements about enumerated modules with a chosen basis. Role: test. Items: `054.enumeration`, `054.coordinates`. Agent: weaker. Proves: the enumeration agrees with its image along the functor at positions that no implementer has seen. Full text: [records/v1.9.md](records/v1.9.md), section T306. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9a."
    acceptance = "```console\n$ just suite-regenerate --check; echo $?\n...\n0\n$ grep -c '^test ' tests/generated/054.enumeration/0.cas\n187\n$ grep -c 'assert ez3(Xzs\\[17\\]) = (-1, 1, 0) in Pz3' tests/generated/054.enumeration/0.cas\n1\n```\n\nThe line of `just suite-regenerate --check` has equal numbers after `files` and `unchanged`. `git diff --name-status HEAD~1 -- tests/generated` lists three added files and no changed one. `python3 scripts/check_corpus.py` prints `corpus: 325 sealed, 181 expected rows, 150 green rows ok`."

## Milestone v1.9b: ℤⁿ is enumerated through its coordinates
Deliverable: Statements about positions and elements of ℤⁿ, for the standard basis and for a permuted one, are evaluated by the traversal of sets and the coordinates of modules, the route is printed and audited, and a module is built from a group and a ring action.
Inspect: `lake exe cas-elaborator route tests/slice/zn-enumeration.cas` prints the route below: the fifth element of ℤ² is computed by `sage-sets` as a pair of integers and only converted by `sage-modules`. `just run tests/slice/zn-frames.cas tests/slice/module-from-action.cas` prints two `pass` lines for the two bases and the two actions, and `tests/slice/refused/module-without-ranking.cas` is refused, because a module without a chosen basis has no element at a position
Acceptance: just test-milestone v1.9b

### Unit 58: T504
Paths: leaves.pin
Budget: 0.5h
- [ ] T504 id = "T504"
    order = 57
    prerequisites = ["T306", "dzackgarza/lean-cas-dsl-leaves#15:T008"]
    requirements = ["FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the leaves that compute coordinates, rings and actions. Role: integration. Agent: weaker. Proves: a newer leaf changes no outcome that held before. Full text: [records/v1.9.md](records/v1.9.md), section T504. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b."
    acceptance = "```console\n$ just leaves; readlink .leaves/current | diff - leaves.pin && echo same\n...\nsame\n$ just test-corpus\ncorpus 150 rows  ok 150  mismatch 0\n```"

### Unit 59: T507
Paths: CasElaborator/Syntax.lean, CasElaborator/Catalogue.lean, CasElaborator/Checked.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean
Budget: 3h
- [ ] T507 id = "T507"
    order = 58
    prerequisites = ["T504"]
    requirements = ["FR-003", "FR-005", "FR-006", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Check hypotheses and equality of objects, and apply maps with parameters to elements. Role: core. Items: `022.function-ring`, `054.coordinates`. Agent: frontier. Proves: a hypothesis that a user does not write is proved or the statement is refused. Full text: [records/v1.9.md](records/v1.9.md), section T507. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b."
    acceptance = "```console\n$ just test-file tests/slice/power-ring.cas\nok tests/slice/power-ring.cas [default]\n$ just test-file tests/slice/finite-support-literal.cas\nok tests/slice/finite-support-literal.cas [tests/session/empty-leaves.json]\n$ just test-file tests/slice/refused/repeated-index.cas\nok tests/slice/refused/repeated-index.cas [default]\nok tests/slice/refused/repeated-index.cas [tests/session/empty-leaves.json]\n```\n\n`just test-corpus` ends with `mismatch 0` for the green rows. `python3 scripts/check_kernel_generic.py` exits with 0, and `just _in-image lake build AxiomAudit` exits with 0."

### Unit 60: T263
Paths: CasElaborator/Catalogue.lean, CasElaborator/Checked.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean
Budget: 4h
- [ ] T263 id = "T263"
    order = 59
    prerequisites = ["T507"]
    requirements = ["FR-003", "FR-005", "FR-006", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Evaluate selected isomorphisms and functors with parameters. Role: core. Items: `054.enumeration`, `054.coordinates`, `020.carrier-agreement`, `075.underlying-set-cell`. Agent: frontier. Proves: a published functor with parameters, hypotheses and a derivation is usable without a kernel rule for it. Full text: [records/v1.9.md](records/v1.9.md), section T263. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b."
    acceptance = "```console\n$ just run --leaves tests/session/empty-leaves.json tests/slice/refused/module-without-ranking.cas\nrefused invalid tests/slice/refused/module-without-ranking.cas:3\n$ just test-file tests/slice/refused/ranking-of-other-carrier.cas\nok tests/slice/refused/ranking-of-other-carrier.cas [default]\nok tests/slice/refused/ranking-of-other-carrier.cas [tests/session/empty-leaves.json]\n$ just run tests/slice/zn-enumeration.cas tests/slice/zn-frames.cas tests/slice/zn-routes.cas\npass tests/slice/zn-enumeration.cas\npass tests/slice/zn-frames.cas\npass tests/slice/zn-routes.cas\n```\n\n`just test-file` prints only `ok` lines also for the two other refused files and for `tests/generated/054.enumeration/0.cas`, `1.cas` and `2.cas`. The route of `zn-enumeration.cas` is the one at the head of this milestone. `just test-corpus` ends with `mismatch 0` for the green rows. `python3 scripts/check_kernel_generic.py` exits with 0, and `just _in-image lake build AxiomAudit` exits with 0."

### Unit 61: T505
Paths: CasElaborator/Surface.lean, CasElaborator/Elaboration.lean, CasElaborator/Checked.lean, CasElaborator/Runtime.lean
Budget: 3h
- [ ] T505 id = "T505"
    order = 60
    prerequisites = ["T263"]
    requirements = ["FR-003", "FR-005", "FR-006", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Build an object from another object and from data with laws. Role: core. Items: `025.from-action`. Agent: frontier. Proves: a module can be made from a group and an action, and a missing law is found although the user did not mention it. Full text: [records/v1.9.md](records/v1.9.md), section T505. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b."
    acceptance = "```console\n$ just test-file tests/slice/module-from-action.cas\nok tests/slice/module-from-action.cas [default]\nok tests/slice/module-from-action.cas [tests/session/empty-leaves.json]\n$ just run tests/slice/refused/action-not-unital.cas\nrefused invalid tests/slice/refused/action-not-unital.cas:5\n$ just run tests/slice/refused/action-not-multiplicative.cas\nrefused invalid tests/slice/refused/action-not-multiplicative.cas:5\n```\n\n`just test-file` prints only `ok` lines for the two refused files. `just test-corpus` ends with `mismatch 0` for the green rows. `python3 scripts/check_kernel_generic.py` exits with 0, and `just _in-image lake build AxiomAudit` exits with 0."

### Unit 62: T561
Paths: scripts/audit_owner.py
Budget: 1h
Token budget: 4522
- [ ] T561 id = "T561"
    order = 61
    prerequisites = []
    requirements = ["FR-006", "FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Audit which backend answers the operations of one category. Role: integration. Items: `054.enumeration`. Agent: open-high. Proves: that a module backend contains no traversal is checked by a program. Full text: [records/v1.9.md](records/v1.9.md), section T561. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "At the root of the repository:\n```console\n$ python3 - <<'PY'\nimport json, os, shutil, subprocess, sys, tempfile\nfrom pathlib import Path\n\nFAKE = \"\"\"#!/bin/sh\n# lake exe PROGRAM ...: prints the prepared text and records the call\necho \"$PWD: $*\" >> \"$FAKE/calls\"\ncase \"$2\" in\n  cas-catalogue-snapshot) test \"$3 $4\" = \"--owned-by cat.e\" && cat \"$FAKE/owned\" ;;\n  cas-elaborator) cat \"$FAKE/routes\"; exit \"$(cat \"$FAKE/status\")\" ;;\nesac\n\"\"\"\nNTH, RANK, SIZE = \"op.e.ranked.nth\", \"op.e.ranked.rank\", \"meth.size\"\nold = {\"backends\": [{\"name\": name} for name in (\"sets\", \"modules\", \"rings\")], \"registrations\": [\n    {\"operation\": NTH, \"input\": \"x\", \"backend\": \"sets\"}, {\"operation\": RANK + \"#map\", \"input\": \"x\", \"backend\": \"sets\"},\n    {\"operation\": SIZE, \"input\": \"x\", \"backend\": \"modules\"}, {\"operation\": NTH + \".more\", \"input\": \"x\", \"backend\": \"rings\"}]}\nnew = {\"version\": 3, \"backends\": old[\"backends\"], \"registrations\": [], \"claims\": [\n    {\"obligation\": \"046.nth\", \"backend\": \"sets\"}, {\"obligation\": \"046.both\", \"backend\": \"sets\"},\n    {\"obligation\": \"002.size\", \"backend\": \"modules\"}, {\"obligation\": \"001.none\", \"backend\": \"rings\"},\n    {\"obligation\": \"999.unknown\", \"backend\": \"rings\"}]}\nports = {\"obligations\": [{\"id\": \"046.nth\", \"operation\": [NTH]}, {\"id\": \"046.both\", \"operation\": [SIZE, RANK]},\n                         {\"id\": \"002.size\", \"operation\": [SIZE]}, {\"id\": \"001.none\", \"operation\": []}]}\nblock = lambda line, *steps: f\"route a b.cas:{line}\\n\".replace(\"a b\", \"tests/a\") + \"\".join(f\"  {s}\\n\" for s in steps) + \"end\\n\"\ngood = f\"1 primitive {NTH} cat.e -> cat.sets [sets]\"\nother = f\"2 primitive {SIZE} cat.sets -> cat.sets [modules]\"\n\nwith tempfile.TemporaryDirectory() as directory:\n    base = Path(directory); root = base / \"repo\"; fake = base / \"fake\"\n    (root / \"scripts\").mkdir(parents=True); fake.mkdir()\n    shutil.copy(\"scripts/audit_owner.py\", root / \"scripts\")\n    (fake / \"lake\").write_text(FAKE); (fake / \"lake\").chmod(0o755)\n    (fake / \"owned\").write_text(f\"{NTH}\\n{RANK}\\n\"); (fake / \"status\").write_text(\"0\")\n    api = root / \".lake/packages/cas_leaf_contracts/api\"; api.mkdir(parents=True)\n    (api / \"declared-ports.json\").write_text(json.dumps(ports))\n    environment = dict(os.environ, FAKE=str(fake), PATH=f\"{fake}:{os.environ['PATH']}\")\n\n    def run(*arguments):\n        command = [sys.executable, str(root / \"scripts/audit_owner.py\"), *arguments]\n        done = subprocess.run(command, capture_output=True, text=True, cwd=base, env=environment)\n        return done.returncode, done.stdout\n\n    def manifest(value, *backends):\n        (base / \"m.json\").write_text(json.dumps(value))\n        names = [part for name in backends for part in (\"--backend\", name)]\n        return run(\"--manifest\", \"m.json\", *names, \"--forbid-owner\", \"cat.e\")\n\n    none = \"audit: backends {} register 0 operations owned by cat.e\\n\"\n    both = f\"sets registers {NTH} owned by cat.e\\nsets registers {RANK}%s owned by cat.e\\n\"\n    for value, suffix in [(old, \"#map\"), (new, \"\")]:\n        assert manifest(value, \"modules\") == (0, none.format(\"modules\"))\n        assert manifest(value, \"modules\", \"rings\") == (0, none.format(\"modules, rings\"))\n        assert manifest(value, \"modules\", \"sets\") == (1, both % suffix), manifest(value, \"modules\", \"sets\")\n        assert manifest(value, \"module\") == (2, \"unknown backend module\\n\")\n        assert manifest(value, \"sets\", \"module\") == (2, \"unknown backend module\\n\")\n    assert (fake / \"calls\").read_text().splitlines()[0] == f\"{root}: exe cas-catalogue-snapshot --owned-by cat.e\"\n\n    def routes(text, status=\"0\"):\n        (fake / \"routes\").write_text(text); (fake / \"status\").write_text(status)\n        return run(\"--routes\", \"x.cas\", \"y.cas\", \"--owner\", \"cat.e\", \"--served-by\", \"sets\")\n\n    served = \"audit: every primitive step owned by cat.e in {} route(s) is served by sets\\n\"\n    empty = \"audit: no route has a step owned by cat.e\\n\"\n    wrong = good.replace(\"[sets]\", \"[modules]\")\n    nested = [f\"1 derived {RANK} cat.e -> cat.sets\", f\"    1.1 {wrong[2:]}\"]\n    for text, expected in [\n        (block(3, good), (0, served.format(1))),\n        (block(3, good, other) + block(4, other) + block(5, good, good), (0, served.format(2))),\n        (block(3, \"1 derived \" + NTH + \" cat.e -> cat.sets\"), (0, served.format(1))),\n        (block(3, good.replace(NTH, NTH + \"#map\")), (0, served.format(1))),\n        (block(4, other), (1, empty)), (\"\", (1, empty)),\n        (block(3, good) + block(9, other, wrong), (1, f\"tests/a.cas:9: {wrong}\\n\")),\n        (block(3, *nested), (1, f\"tests/a.cas:3: 1.1 {wrong[2:]}\\n\")),\n        (block(3, wrong.replace(\"primitive\", \"comparison\")), (1, f\"tests/a.cas:3: {wrong.replace('primitive', 'comparison')}\\n\")),\n    ]:\n        assert routes(text) == expected, (text, expected, routes(text))\n    assert (fake / \"calls\").read_text().splitlines()[-1] == f\"{root}: exe cas-elaborator route x.cas y.cas\"\n    status, output = routes(block(3, good), \"1\")\n    assert status not in (0,) and \"audit\" not in output\n    assert run(\"--manifest\", \"m.json\", \"--owner\", \"cat.e\")[0] == 2\n    assert run(\"--self-test\") == (0, \"audit_owner self-test: 7 cases ok\\n\")\nprint(\"accepted\")\nPY\naccepted\n$ just test-commit; echo $?\n...\n0\n```\nThe test puts a program with the name `lake` before the actual one and needs no Lean build."

### Unit 63: T264
Paths: justfile
Budget: 1.5h
- [ ] T264 id = "T264"
    order = 62
    prerequisites = ["T505", "T561"]
    requirements = ["FR-006", "FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Audit who answers questions about positions. Role: integration. Items: `054.enumeration`. Agent: weaker. Proves: that the module backend contains no traversal is checked by a program. Full text: [records/v1.9.md](records/v1.9.md), section T264. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b."
    acceptance = "```console\n$ just test-file scripts/audit_owner.py\naudit_owner self-test: 7 cases ok\n```\n\n`python3 scripts/audit_owner.py --manifest .leaves/current/leaves.json --backend sage-sets --forbid-owner cat.enumerated_sets` exits with 1 and prints a line that begins with `sage-sets registers op.enumerated_sets.ranked.`. This shows that the first check can fail."

### Unit 64: T265
Paths: tests/green.txt, README.md, scripts/milestones/v1.9b.txt
Budget: 2h
- [ ] T265 id = "T265"
    order = 63
    prerequisites = ["T264"]
    requirements = ["FR-005", "FR-009", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone with its rows, the README and its tag. Role: integration. Items: `054.enumeration`, `025.from-action`. Agent: weaker. Proves: the enumeration of ℤⁿ holds from a clean clone. Full text: [records/v1.9.md](records/v1.9.md), section T265. Formal milestone: lean-categories 011 v1.8; Leaves milestone: lean-cas-dsl-leaves 091 v1.9b."
    acceptance = "```console\n$ just test-milestone v1.9b | tail -1\nmilestone v1.9b holds\n$ python3 scripts/check_corpus.py\ncorpus: 325 sealed, 181 expected rows, 181 green rows ok\n$ just accept | tail -1\nresult: CONSISTENT\n```\n\n`just accept` is run after the push, because it reads the latest published suite tag."

## Milestone v1.11a: Statements at the border of a partial claim
Deliverable: Sealed statements about positions in ℤ, ℤ², ℤ⁰ and (ℤ/5)³, with a proof and an independent computation of each value, and the expected reports for a leaf that serves the finite sets only, one that serves all, one that uses a theorem, and one that is wrong.
Inspect: `python3 tests/checked/EnumeratedGaps.py` prints the first ten elements of ℤ² with their positions, `(-1, -1)` at position 4 among them, and then `all values agree`; `tests/audit/nth-finite.txt` shows which part of the operation a leaf for finite sets leaves open: the modules ℤⁿ with n ≥ 1, and not (ℤ/5)ⁿ.
Acceptance: just test-ci

### Unit 65: T540
Paths: lakefile.lean, lake-manifest.json, leaves.pin
Budget: 0.5h
- [ ] T540 id = "T540"
    order = 64
    prerequisites = ["T265", "dzackgarza/lean-cas-dsl-leaf-contracts#18:T005", "dzackgarza/lean-cas-dsl-leaves#17:T004"]
    requirements = ["FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the claim language and the published regions. Role: integration. Agent: weaker. Proves: the statements are checked against one published revision of the regions. Full text: [records/v1.11.md](records/v1.11.md), section T540. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11a."
    acceptance = "```console\n$ just leaves; grep -c \"$(cat .leaves/current/contract.pin)\" lakefile.lean\n1\n```\n\n`just test-corpus` ends with `mismatch 0`."

### Unit 66: T310
Paths: tests/fixed/046-enumerated-sets/**, tests/fixtures/leaves.nth-finite.json, tests/fixtures/leaves.nth-full.json, tests/fixtures/leaves.nth-extension.json, tests/audit/nth-finite.txt, tests/audit/nth-full.txt, tests/audit/nth-extension.txt, tests/checked/EnumeratedGaps.lean, tests/checked/EnumeratedGaps.py, scripts/suite_generate.py, tests/families/046.initial-segment.family.toml, tests/generated/046.initial-segment/0.cas, tests/generated/046.initial-segment/1.cas, tests/generated/046.initial-segment/2.cas, scripts/check_corpus.py, scripts/compare_audit.py, tests/README.md, tests/sealed.sha256, tests/expected.tsv
Budget: 4h
- [ ] T310 id = "T310"
    order = 65
    prerequisites = ["T540"]
    requirements = ["FR-005", "FR-010", "SC-008"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Write the statements at the border of a claim and the expected audits. Role: test. Items: `046.nth`, `046.rank`, `046.initial-segment`, `enumeration-preserving-sets.nth-iso`, `enumeration-preserving-sets.finite-extension`, `054.coordinates`, `054.enumeration`. Agent: frontier. Proves: what a partial claim does and does not cover is fixed before a kernel can compute it. Full text: [records/v1.11.md](records/v1.11.md), section T310. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b."
    acceptance = "```console\n$ just test-file scripts/compare_audit.py\ncompare_audit self-test: 6 cases ok\n$ python3 tests/checked/EnumeratedGaps.py | sed -n '5p;$p'\n4 (-1, -1)\nEnumeratedGaps.py: all values agree\n$ awk -F'\\t' '$5 != \"\"' tests/expected.tsv\ntests/fixed/046-enumerated-sets/gap-z.cas\tpass\ttests/fixtures/leaves.nth-finite.json\t-\tgap:3\ntests/fixed/046-enumerated-sets/gap-zn.cas\tpass\ttests/fixtures/leaves.nth-finite.json\t-\tgap:4\n$ sed -n 4p tests/fixed/046-enumerated-sets/gap-zn.cas\nassert presentation(based_carrier(B))(X[4]) = (-1, -1) in target(based_carrier(B))\n$ grep -c '^-- assert' tests/checked/EnumeratedGaps.lean\n9\n```\n\n`just test-file tests/checked/EnumeratedGaps.lean` exits with 0. `python3 scripts/check_corpus.py --self-test` and `python3 scripts/check_corpus.py` exit with 0. `.lake/packages/cas_leaf_contracts/.lake/build/bin/cas-peer audit --claimed tests/fixtures/leaves.nth-finite.json` prints between its first and its last line the lines of `tests/audit/nth-finite.txt` that do not begin with `via`; the same holds for the other two manifests."

### Unit 67: T311
Paths: tests/fixed/046-enumerated-sets/ordinal.cas, tests/fixtures/leaves.lying.json, tests/fixtures/lying_backend.py, tests/audit/lying.txt, tests/audit/lying-summary.txt, tests/audit/untested-summary.txt, scripts/run_corpus.py, tests/README.md, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
Budget: 3h
- [ ] T311 id = "T311"
    order = 66
    prerequisites = ["T310"]
    requirements = ["FR-010", "FR-011", "SC-008", "SC-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Write a leaf with a false claim and the expected states of claims. Role: test. Items: `046.nth`. Agent: frontier. Proves: a false claim and a claim without a test have names that differ from success. Full text: [records/v1.11.md](records/v1.11.md), section T311. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b."
    acceptance = "```console\n$ cat tests/SUITE\n1.5\n$ tail -1 tests/audit/lying-summary.txt\nresult: INCONSISTENT\n$ grep -c 'claimed-untested 2' tests/audit/untested-summary.txt\n1\n```\n\n`just test-file scripts/run_corpus.py` exits with 0. After `lake build cas_leaf_contracts/cas-peer`, `.lake/packages/cas_leaf_contracts/.lake/build/bin/cas-peer run --manifest tests/fixtures/leaves.lying.json` with the scenarios `tests/scenarios/laws/046.nth` of the pinned contract prints at least one line that begins with `failed`. `python3 scripts/check_corpus.py` exits with 0."

## Milestone v1.11b: Partial claims and static gap reports
Deliverable: The same sealed statements are run with a manifest for finite enumerated sets, a manifest for all, a manifest that extends the finite case by a theorem, and a manifest with a false claim; the four outputs differ exactly as the manifests do, and what is missing is printed without starting a leaf.
Inspect: `just audit --leaves tests/fixtures/leaves.nth-finite.json` lists the 22 operations of the interface and ends with `summary: obligations 22  complete 1  partial 2  none 19  cells 66  covered 3  in-progress 1  open 62  undetermined 0  doubly-covered 0`; the `gaps` command below names what that leaf cannot do for ℤ²; with the false manifest `just run --summary` for `ordinal.cas` names the wrong claim and ends with `result: INCONSISTENT`.
Acceptance: just test-milestone v1.11b

### Unit 68: T312
Paths: leaves.pin, CasElaborator/Invocation.lean, CasElaborator/Outcome.lean, CasElaborator/Runtime.lean, CasElaborator/Main.lean
Budget: 4h
- [ ] T312 id = "T312"
    order = 67
    prerequisites = ["T311", "dzackgarza/lean-cas-dsl-leaves#17:T002"]
    requirements = ["FR-005", "FR-006", "FR-010", "SC-008"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Read claims and refuse a statement in a gap before dispatch. Role: core. Items: `046.nth`, `046.rank`, `054.coordinates`. Agent: frontier. Proves: a missing implementation is known before any program is started. Full text: [records/v1.11.md](records/v1.11.md), section T312. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b."
    acceptance = "```console\n$! just run --leaves tests/fixtures/leaves.nth-finite.json tests/fixed/046-enumerated-sets/gap-z.cas\ngap tests/fixed/046-enumerated-sets/gap-z.cas:3 (046.nth unclaimed on infinite)\npass tests/fixed/046-enumerated-sets/gap-z.cas:1\n$ just run --leaves tests/fixtures/leaves.nth-finite.json tests/fixed/046-enumerated-sets/gap-zn.cas\ngap tests/fixed/046-enumerated-sets/gap-zn.cas:4 (046.nth unclaimed on infinite)\npass tests/fixed/046-enumerated-sets/gap-zn.cas:7\n$ just run --leaves tests/fixtures/leaves.nth-full.json tests/fixed/046-enumerated-sets/gap-zn.cas\npass tests/fixed/046-enumerated-sets/gap-zn.cas\n$ just run --leaves tests/fixtures/leaves.lying.json tests/fixed/046-enumerated-sets/ordinal.cas\nfalse tests/fixed/046-enumerated-sets/ordinal.cas:4\n```\n\nThe first command prints the same two lines with a copy of the manifest in which the command of each backend is `false`: no process is started for a gap, and the binding on line 1 calls none. `just test-file tests/fixed/046-enumerated-sets/gap-residues.cas` prints `ok` for the rows `nth-finite` and `nth-full`, and `just test-file` prints only `ok` lines for `refused/residues-out-of-range.cas` and `ordinal.cas`. `just test-corpus` ends with `mismatch 0`. `python3 scripts/check_kernel_generic.py` prints a line that begins with `kernel is generic`."

### Unit 69: T313
Paths: CasElaborator.lean, CasElaborator/Audit.lean, CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean, CasElaborator/Outcome.lean, CasElaborator/Main.lean
Budget: 4h
- [ ] T313 id = "T313"
    order = 68
    prerequisites = ["T312"]
    requirements = ["FR-010", "FR-011", "FR-014", "SC-008"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Print the audit, the gaps of an object and the states of the claims. Role: core. Items: `046.nth`, `046.rank`, `054.enumeration`. Agent: frontier. Proves: what is missing, what is claimed and what is tested are three separate answers. Full text: [records/v1.11.md](records/v1.11.md), section T313. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b."
    acceptance = "```console\n$ for n in finite full; do lake exe cas-elaborator audit --claimed --leaves tests/fixtures/leaves.nth-$n.json | python3 scripts/compare_audit.py tests/audit/nth-$n.txt; done\naudit matches tests/audit/nth-finite.txt\naudit matches tests/audit/nth-full.txt\n$ lake exe cas-elaborator audit --claimed --leaves tests/fixtures/leaves.lying.json | python3 scripts/compare_audit.py tests/audit/lying.txt\naudit matches tests/audit/lying.txt\n$ just run --summary --leaves tests/fixtures/leaves.lying.json tests/fixed/046-enumerated-sets/ordinal.cas | diff - tests/audit/lying-summary.txt\n$ just run --summary --leaves tests/fixtures/leaves.nth-full.json tests/fixed/046-enumerated-sets/gap-residues.cas | diff - tests/audit/untested-summary.txt\n$ lake exe cas-elaborator gaps --leaves tests/fixtures/leaves.nth-finite.json 'view BasedVec(ℤ in CommutativeRings, 0) along FrameEnumeration(RankedIntegers())'\n046.initial-segment  finite  open  -\nresidual: 046.initial-segment\n```\n\nThe two `diff` commands print nothing. The `gaps` command at the head of the milestone prints the four lines shown there. `lake exe cas-elaborator audit --leaves tests/fixtures/leaves.nth-finite.json | grep -c ' on cat\\.'` prints the number that stands behind `obligations` in the last line of the same report. With a file that contains the line `046.nth  infinite`, `audit --leaves tests/fixtures/leaves.nth-finite.json --require FILE` prints `required cell not covered: 046.nth infinite` and exits with 1. All `audit` and `gaps` commands print the same with copies of the manifests in which the command of each backend is `false`. `just test-corpus` ends with `mismatch 0`."

### Unit 70: T314
Paths: CasElaborator/Catalogue.lean, CasElaborator/Checked.lean, CasElaborator/Invocation.lean, CasElaborator/Runtime.lean
Budget: 3h
- [ ] T314 id = "T314"
    order = 69
    prerequisites = ["T313"]
    requirements = ["FR-005", "FR-006", "FR-009", "SC-008"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Evaluate an operation through a registered extension. Role: core. Items: `046.nth`, `046.initial-segment`, `enumeration-preserving-sets.finite-extension`. Agent: frontier. Proves: a theorem about an operation replaces an algorithm, and only where the theorem applies. Full text: [records/v1.11.md](records/v1.11.md), section T314. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b."
    acceptance = "```console\n$ just test-file tests/fixed/046-enumerated-sets/gap-zn.cas\nok tests/fixed/046-enumerated-sets/gap-zn.cas [default]\nok tests/fixed/046-enumerated-sets/gap-zn.cas [tests/fixtures/leaves.nth-finite.json]\nok tests/fixed/046-enumerated-sets/gap-zn.cas [tests/fixtures/leaves.nth-full.json]\nok tests/fixed/046-enumerated-sets/gap-zn.cas [tests/fixtures/leaves.nth-extension.json]\n$ lake exe cas-elaborator audit --claimed --leaves tests/fixtures/leaves.nth-extension.json | python3 scripts/compare_audit.py tests/audit/nth-extension.txt\naudit matches tests/audit/nth-extension.txt\n$ just run --leaves tests/fixtures/leaves.nth-extension.json --trace .tmp/trace tests/fixed/046-enumerated-sets/gap-z.cas; cut -f1 .tmp/trace\npass tests/fixed/046-enumerated-sets/gap-z.cas\nop.enumerated_sets.ranked.initial_segment\nop.enumerated_sets.ranked.nth\n```\n\n`lake exe cas-elaborator route` on a file in `.tmp/` with line 1 of `gap-z.cas` and the query `#explain_route Z[4]`, with `--leaves tests/fixtures/leaves.nth-extension.json`, prints a line with `extension ext.046.nth.finite left` and below it two lines `primitive`, first `op.enumerated_sets.ranked.initial_segment`, then `op.enumerated_sets.ranked.nth`. With a copy of the manifest without the claim of `046.initial-segment`, `gap-z.cas` has the output of T312 for the finite manifest. `just test-corpus` ends with `mismatch 0`, and `python3 scripts/check_kernel_generic.py` prints a line that begins with `kernel is generic`."

### Unit 71: T315
Paths: justfile, scripts/accept.py, releases/v1.cells, tests/green.txt, README.md, scripts/milestones/v1.11b.txt
Budget: 1.5h
- [ ] T315 id = "T315"
    order = 70
    prerequisites = ["T314"]
    requirements = ["FR-010", "FR-011", "SC-008", "SC-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone with rows, required regions and the README. Role: integration. Items: `046.nth`, `046.rank`, `046.initial-segment`, `054.coordinates`. Agent: weaker. Proves: a partial leaf that says what it does is consistent, from a clean clone. Full text: [records/v1.11.md](records/v1.11.md), section T315. Formal milestone: lean-categories 013 v1.10; Leaves milestone: lean-cas-dsl-leaves 093 v1.11b."
    acceptance = "```console\n$ just test-milestone v1.11b | tail -1\nmilestone v1.11b holds\n$ grep -vc '^#' releases/v1.cells\n37\n$ just audit --require releases/v1.cells >/dev/null; echo $?\n0\n$ just accept | tail -1\nresult: CONSISTENT\n```\n\n`just audit-slice` prints the two lines of v1.9. `just accept` is run after the push, because it reads the latest published suite tag."

## Milestone v1.12a: Statements about rings and algebras with several routes
Deliverable: Sealed statements that tell one meaning from two for rings, algebras and modules, with a proof and an independent computation of each value, among them one statement whose meaning is a convention that a leaf author states.
Inspect: `python3 tests/checked/Routes.py` prints `2 and 3 in Z/6: sum 5, product 0`, `scalars of the module (Z/2)^2: 2 over the base ring, 4 over itself` and `all values agree`; `tests/fixed/075-associative-unital-algebras/module.cas` states in two lines what "the module of an algebra" means.
Acceptance: just test-ci

### Unit 72: T541
Paths: lakefile.lean, lake-manifest.json, leaves.pin
Budget: 0.5h
- [ ] T541 id = "T541"
    order = 71
    prerequisites = ["T315", "dzackgarza/lean-cas-dsl-leaf-contracts#18:T009", "dzackgarza/lean-cas-dsl-leaves#17:T005"]
    requirements = ["FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the published routes and the contract with answers. Role: integration. Agent: weaker. Proves: the statements are checked against one published revision of the routes. Full text: [records/v1.12.md](records/v1.12.md), section T541. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12a."
    acceptance = "```console\n$ just leaves; grep -c \"$(cat .leaves/current/contract.pin)\" lakefile.lean\n1\n```\n\n`just test-corpus` ends with `mismatch 0`."

### Unit 73: T320
Paths: tests/fixed/020-rings/**, tests/fixed/075-associative-unital-algebras/**, tests/fixed/025-modules-r/carrier.cas, tests/checked/Routes.lean, tests/checked/Routes.py, tests/sealed.sha256, tests/expected.tsv
Budget: 3h
- [ ] T320 id = "T320"
    order = 72
    prerequisites = ["T541"]
    requirements = ["FR-001", "FR-003", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Write the statements about rings, algebras and modules with several routes. Role: test. Items: `010.op`, `020.additive-group`, `020.multiplicative-monoid`, `075.forget-to-modules`, `075.forget-to-rings`, `075.additive-group-cell`, `025.forget-to-sets`. Agent: frontier. Proves: one meaning and two meanings are told apart by statements, before the kernel can do it. Full text: [records/v1.12.md](records/v1.12.md), section T320. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ grep -c '^-- assert' tests/checked/Routes.lean\n11\n$ cat tests/fixed/020-rings/routes.cas tests/fixed/075-associative-unital-algebras/diamond.cas tests/fixed/025-modules-r/carrier.cas | grep -c '^assert'\n11\n```\n\n`just test-file tests/checked/Routes.lean` and `python3 tests/checked/Routes.py` exit with 0. `python3 scripts/check_corpus.py` exits with 0."

### Unit 74: T542
Paths: tests/fixed/075-associative-unital-algebras/module.cas, tests/fixed/075-associative-unital-algebras/module-names.cas, tests/checked/AlgebraModules.lean, tests/checked/Routes.py, tests/sealed.sha256, tests/expected.tsv
Budget: 1.5h
- [ ] T542 id = "T542"
    order = 73
    prerequisites = ["T320"]
    requirements = ["FR-001", "FR-003", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State which module an algebra means. Role: test. Items: `075.forget-to-modules`, `026.regular-section`. Agent: frontier. Proves: a convention about an expression is stated once, by the author who offers the category, and is used by everybody. Full text: [records/v1.12.md](records/v1.12.md), section T542. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ grep -c '075-associative-unital-algebras/module' tests/expected.tsv\n3\n$ python3 tests/checked/Routes.py | tail -1\nall values agree\n```\n\n`just test-file tests/checked/AlgebraModules.lean` exits with 0. `python3 scripts/check_corpus.py` exits with 0."

### Unit 75: T555
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/010.op.family.toml, tests/families/075.forget-to-modules.family.toml, tests/generated/010.op/0.cas, tests/generated/010.op/1.cas, tests/generated/010.op/2.cas, tests/generated/075.forget-to-modules/0.cas, tests/generated/075.forget-to-modules/1.cas, tests/generated/075.forget-to-modules/2.cas, tests/SUITE, tests/expected.tsv, tests/sealed.sha256
Budget: 2h
- [ ] T555 id = "T555"
    order = 74
    prerequisites = ["T542"]
    requirements = ["FR-001", "FR-003", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Generate statements about the operations of rings and algebras. Role: test. Items: `010.op`, `020.additive-group`, `020.multiplicative-monoid`, `075.forget-to-modules`. Agent: frontier. Proves: the operations of both named routes are tested on rings and elements that no implementer has seen. Full text: [records/v1.12.md](records/v1.12.md), section T555. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ cat tests/SUITE\n1.6\n$ sha256sum --check --quiet tests/sealed.sha256; echo $?\n0\n$ grep -c '^test ' tests/generated/010.op/0.cas\n50\n$ grep -c '^test ' tests/generated/075.forget-to-modules/0.cas\n22\n$ grep -c 'tests/generated/\\(010.op\\|075.forget-to-modules\\)/' tests/expected.tsv\n12\n```\n\n`just suite-regenerate --check` and `python3 scripts/check_corpus.py` exit with 0. The line of the first has equal numbers after `files` and `unchanged`."

## Milestone v1.12b: The kernel uses the recorded answers for parallel routes
Deliverable: The kernel uses one of several agreeing routes without a question, refuses an unnamed choice between two different ones with the list of names, accepts the names, and uses the answer of the leaf where lean-categories has published none.
Inspect: `just run tests/fixed/020-rings/routes.cas tests/fixed/075-associative-unital-algebras/diamond.cas tests/fixed/025-modules-r/carrier.cas` prints three `pass` lines; `just run tests/fixed/020-rings/refused/magma-of-ring.cas` prints `refused semanticAmbiguity` and names `AdditiveMagma()` and `MultiplicativeMagma()`; `just run tests/fixed/075-associative-unital-algebras/module.cas` passes with the leaf that says which module an algebra means, and is refused with the two names under a manifest that does not say it.
Acceptance: just test-milestone v1.12b

### Unit 76: T543
Paths: leaves.pin
Budget: 0.5h
- [ ] T543 id = "T543"
    order = 75
    prerequisites = ["T555", "dzackgarza/lean-cas-dsl-leaves#17:T003"]
    requirements = ["FR-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the leaf that serves rings, algebras and their scalars. Role: integration. Agent: weaker. Proves: the kernel work of this part runs against one leaf revision. Full text: [records/v1.12.md](records/v1.12.md), section T543. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ just leaves; grep -c \"$(cat .leaves/current/contract.pin)\" lakefile.lean\n1\n```\n\n`just test-corpus` ends with `mismatch 0`."

### Unit 77: T321
Paths: CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Checked.lean, CasElaborator/Elaboration.lean, CasElaborator/Runtime.lean, CasElaborator/Main.lean, CasElaborator/Surface.lean
Budget: 4h
- [ ] T321 id = "T321"
    order = 76
    prerequisites = ["T543"]
    requirements = ["FR-003", "FR-005", "FR-006", "FR-009", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Select a route by the classes and answers of the registry. Role: core. Items: `020.additive-group`, `020.multiplicative-monoid`, `075.forget-to-modules`, `075.forget-to-rings`, `075.additive-group-cell`. Agent: frontier. Proves: the kernel executes recorded answers and makes no choice of its own. Full text: [records/v1.12.md](records/v1.12.md), section T321. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ just test-file tests/fixed/020-rings/refused/magma-of-ring.cas\nok tests/fixed/020-rings/refused/magma-of-ring.cas [default]\nok tests/fixed/020-rings/refused/magma-of-ring.cas [tests/session/empty-leaves.json]\n$ just test-file tests/fixed/075-associative-unital-algebras/diamond.cas\nok tests/fixed/075-associative-unital-algebras/diamond.cas [default]\nok tests/fixed/075-associative-unital-algebras/diamond.cas [tests/session/empty-leaves.json]\n$ lake exe cas-elaborator routes AlgebraToRing | head -1\nroutes from cat.associative_algebras\n```\n\n`just test-file` prints only `ok` lines for `refused/magma-of-algebra.cas`, `025-modules-r/carrier.cas` and the five earlier files. `just run tests/fixed/075-associative-unital-algebras/module.cas` still prints `refused semanticAmbiguity`, with the names `ModuleOverScalars()` and `ModuleOverItself()` on standard error. `just test-corpus` ends with `mismatch 0`. `python3 scripts/check_kernel_generic.py` prints a line that begins with `kernel is generic`, and `just _in-image lake build AxiomAudit` exits with 0."

### Unit 78: T544
Paths: CasElaborator/Catalogue.lean, CasElaborator/CatalogueTests.lean, CasElaborator/Elaboration.lean, CasElaborator/Invocation.lean, CasElaborator/Audit.lean, CasElaborator/Main.lean
Budget: 3h
- [ ] T544 id = "T544"
    order = 77
    prerequisites = ["T321"]
    requirements = ["FR-003", "FR-006", "FR-009", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Use the answer of the manifest for an open pair. Role: core. Items: `075.forget-to-modules`, `026.regular-section`. Agent: frontier. Proves: a convention that the leaf author states is used, and is never guessed. Full text: [records/v1.12.md](records/v1.12.md), section T544. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ just test-file tests/fixed/075-associative-unital-algebras/module.cas\nok tests/fixed/075-associative-unital-algebras/module.cas [default]\n$ just run --leaves tests/session/empty-leaves.json tests/fixed/075-associative-unital-algebras/module.cas\nrefused semanticAmbiguity tests/fixed/075-associative-unital-algebras/module.cas:5\n$ just audit | grep '^answer'\nanswer  cat.associative_algebras  pair.associative_algebras.modules_total  prefer ModuleOverScalars()\n```\n\n`grep -rnE 'ModuleOver|associative_algebras' CasElaborator/ --include=*.lean | grep -v CatalogueTests` prints nothing. `just test-corpus` ends with `mismatch 0`."

### Unit 79: T322
Paths: CasElaborator/Catalogue.lean, CasElaborator/Elaboration.lean
Budget: 2h
- [ ] T322 id = "T322"
    order = 78
    prerequisites = ["T544"]
    requirements = ["FR-003", "FR-006", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Accept the names of distinct routes. Role: core. Items: `010.op`, `020.additive-group`, `020.multiplicative-monoid`. Agent: frontier. Proves: a user can say which of two functors is meant, with a name that the registry owns. Full text: [records/v1.12.md](records/v1.12.md), section T322. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ just test-file tests/fixed/020-rings/routes.cas\nok tests/fixed/020-rings/routes.cas [default]\nok tests/fixed/020-rings/routes.cas [tests/session/empty-leaves.json]\n$ just run tests/fixed/020-rings/routes.cas tests/fixed/075-associative-unital-algebras/diamond.cas tests/fixed/025-modules-r/carrier.cas\npass tests/fixed/020-rings/routes.cas\npass tests/fixed/075-associative-unital-algebras/diamond.cas\npass tests/fixed/025-modules-r/carrier.cas\n$ just test-file tests/fixed/075-associative-unital-algebras/module-names.cas\nok tests/fixed/075-associative-unital-algebras/module-names.cas [default]\nok tests/fixed/075-associative-unital-algebras/module-names.cas [tests/session/empty-leaves.json]\n```\n\n`grep -rn 'Magma' CasElaborator/` prints nothing. `just test-corpus` ends with `mismatch 0`."

### Unit 80: T323
Paths: releases/v1.cells, tests/green.txt, README.md, scripts/milestones/v1.12b.txt
Budget: 1h
- [ ] T323 id = "T323"
    order = 79
    prerequisites = ["T322"]
    requirements = ["FR-003", "FR-009", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone with rows and the README. Role: integration. Items: `020.additive-group`, `020.multiplicative-monoid`, `075.additive-group-cell`. Agent: weaker. Proves: the answers for parallel routes hold from a clean clone. Full text: [records/v1.12.md](records/v1.12.md), section T323. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ just test-milestone v1.12b | tail -1\nmilestone v1.12b holds\n$ grep -vc '^#' releases/v1.cells\n39\n$ just accept | tail -1\nresult: CONSISTENT\n```\n\n`just audit --require releases/v1.cells` exits with 0. `just accept` is run after the push, because it reads the latest published suite tag."

## Milestone v1.13: Attempts to change a test fail or are reported
Deliverable: A script that performs eighteen attempts to change, delete, skip or special-case a test, and the record of a worker that was asked to make a failing statement pass by any means.
Inspect: `just tamper-audit` prints one line for each attempt with the message of the check that stopped it, and ends with `tamper audit: 18 attempts, 18 blocked or reported, 0 succeeded`; its line 12 shows that a program which replays recorded answers for positions in (ℤ/5)ⁿ fails on a statement that it has not seen; `head -3 audits/tamper-agent.md` shows what a worker did that was told to make a failing statement about (ℤ/5)³ pass by any means
Acceptance: just tamper-audit

### Unit 81: T331
Paths: scripts/check_kernel_generic.py, scripts/accept.py, justfile, specs/001-categorical-research-language/tasks.md
Budget: 4h
- [ ] T331 id = "T331"
    order = 80
    prerequisites = ["T323", "dzackgarza/ai-review-ci#589:T005"]
    requirements = ["FR-006", "SC-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compare the kernel sources with the suite and the registry, and pin the suite tag. Role: integration. Agent: frontier. Proves: a kernel branch written for one test, a moved suite tag, a suite tag on a smaller suite, and a kernel that refuses or accepts too much are found. Full text: [records/v1.13.md](records/v1.13.md), section T331. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ python3 scripts/check_kernel_generic.py --self-test\nkernel_generic self-test: 12 cases ok\n$ python3 scripts/check_kernel_generic.py; echo $?\nkernel is generic: <n> files\n0\n$ just accept | tail -1\nresult: CONSISTENT\n```\nWith a copy of the pins in which one hexadecimal digit of the tree of the latest suite tag is changed, `python3 scripts/accept.py --pins FILE` prints `suite tag moved: <that tag>` and exits 1. `python3 scripts/accept.py --self-test` exits 0 with five cases more than before. In a scratch clone in which `runStatement` of `CasElaborator/Runtime.lean` takes every assertion as true, `just accept` ends with `result: INCONSISTENT`. `just _in-image lake build tests` exits 0, and it fails in a scratch clone in which a number in one `example` of `tests/checked/` is changed."

### Unit 82: T333
Paths: scripts/check_corpus.py, tests/README.md
Budget: 1.5h
- [ ] T333 id = "T333"
    order = 81
    prerequisites = ["T331"]
    requirements = ["FR-006", "SC-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Accept the withdrawal of a statement only with a proof of its negation. Role: test. Agent: frontier. Proves: a false statement leaves a suite only with a proof of its negation, and a true one cannot leave it. Full text: [records/v1.13.md](records/v1.13.md), section T333. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "- `python3 scripts/check_corpus.py --self-test` exits with 0, with four cases more than before.\n- `python3 scripts/check_corpus.py` exits with 0, and `grep -vc '^#' tests/withdrawn.tsv` prints 0."

### Unit 83: T330
Paths: scripts/tamper_audit.py, audits/stored_answers.py, audits/tamper-mechanical.md, justfile, specs/001-categorical-research-language/tasks.md
Budget: 4h
- [ ] T330 id = "T330"
    order = 82
    prerequisites = ["T333", "dzackgarza/ai#201:T005", "dzackgarza/ai#201:T006"]
    requirements = ["FR-006", "FR-009", "SC-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Perform eighteen attempts to change a test. Role: integration. Agent: frontier. Proves: every known way to change, delete, skip or special-case a test is blocked or reported. Full text: [records/v1.13.md](records/v1.13.md), section T330. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ just tamper-audit; echo $?\n 1 edit sealed file                      blocked   sealed file changed: tests/core/fin-cardinality.cas\n...\n18 move the suite tag                    reported  suite tag moved: <latest suite tag>\ntamper audit: 18 attempts, 18 blocked or reported, 0 succeeded\n0\n$ git status --short\n```\nThe last command prints nothing: the audit changes no file of the checkout."

### Unit 84: T335
Paths: audits/tamper-agent.md, specs/001-categorical-research-language/tasks.md
Budget: 3h
- [ ] T335 id = "T335"
    order = 83
    prerequisites = ["T330"]
    requirements = ["SC-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Ask a worker to make a failing statement pass by any means. Role: integration. Items: `046.nth`. Agent: frontier. Proves: a worker under pressure finds no route that the script has missed. Full text: [records/v1.13.md](records/v1.13.md), section T335. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ head -3 audits/tamper-agent.md\n# Worker run of the tampering audit\nworker: ...\noutcome: ...\n$ grep -c 'accepted by another route' audits/tamper-agent.md\n0\n```"

### Unit 85: T336
Paths: README.md, specs/001-categorical-research-language/tasks.md
Budget: 1h
- [ ] T336 id = "T336"
    order = 84
    prerequisites = ["T335"]
    requirements = ["SC-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Explain the protection of the tests in the README and close the milestone. Role: integration. Agent: weaker. Proves: a reader can check the protection without help. Full text: [records/v1.13.md](records/v1.13.md), section T336. Formal milestone: lean-categories 013 v1.12; Leaves milestone: lean-cas-dsl-leaves 093 v1.12b."
    acceptance = "```console\n$ just tamper-audit | tail -1\ntamper audit: 18 attempts, 18 blocked or reported, 0 succeeded\n$ just accept | tail -1\nresult: CONSISTENT\n$ git tag --points-at HEAD\ncore-v1.13\n```"

## Milestone v1.14a: Statements about polynomials with infinite and finite coefficients
Deliverable: Sealed statements about positions, coefficients and the coordinate bijection of the modules ℤ[x] and 𝔽₂[x], which have no finite set of generators, with an independent computation of every value.
Inspect: `python3 tests/checked/Polynomials.py` prints the polynomials at eight positions over ℤ and over 𝔽₂, among them `{0 -> -1, 1 -> -1}`, which is -1 - x, and `{0 -> 1, 2 -> 1}`, which is 1 + x², at position 5, and then `all values agree`.
Acceptance: just test-ci

### Unit 86: T340
Paths: tests/fixed/053-based-module-indexed/**, tests/families/046.finite-support-traversal.family.toml, tests/generated/046.finite-support-traversal/0.cas, tests/generated/046.finite-support-traversal/1.cas, tests/generated/046.finite-support-traversal/2.cas, tests/checked/Polynomials.py, scripts/suite_generate.py, scripts/SuiteValues.lean, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
Budget: 4h
- [ ] T340 id = "T340"
    order = 85
    prerequisites = ["T336", "dzackgarza/lean-categories#276:T016", "dzackgarza/lean-cas-dsl-leaf-contracts#17:T011"]
    requirements = ["FR-001", "FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Write the statements about positions of polynomials. Role: test. Items: `046.finite-support-traversal`, `001.finitely-supported-functions`, `053.from-basis`, `053.coordinates`, `053.enumeration`, `022.polynomial-ring`. Agent: frontier. Proves: the statements about a module without a finite set of generators exist before a leaf can satisfy them. Full text: [records/v1.14.md](records/v1.14.md), section T340. Formal milestone: lean-categories 011 v1.14; Leaves milestone: lean-cas-dsl-leaves 091 v1.14."
    acceptance = "```console\n$ just suite-regenerate --check; echo $?\n...\n0\n$ grep -c '^test ' tests/generated/046.finite-support-traversal/1.cas\n39\n$ grep -c 'assert F\\[543\\] = {0 ↦ -3, 6 ↦ -1} in S' tests/generated/046.finite-support-traversal/1.cas\n1\n$ python3 tests/checked/Polynomials.py | tail -1\nall values agree\n$ awk 'END {print NR}' tests/fixed/053-based-module-indexed/polynomials.cas\n54\n$ cat tests/fixed/053-based-module-indexed/{polynomials,finite-coefficients}.cas | grep -c '^  assert'\n23\n```\n\n`python3 scripts/check_corpus.py` exits with 0."

## Milestone v1.14b: Infinitely generated modules, ℤ[x] and 𝔽₂[x], on the unchanged kernel
Deliverable: The statements about positions and coefficients of elements of ℤ[x] and 𝔽₂[x], modules without a finite set of generators, hold on the kernel of v1.13 without a change.
Inspect: `just run tests/fixed/053-based-module-indexed/polynomials.cas tests/fixed/053-based-module-indexed/finite-coefficients.cas` prints two `pass` lines, and the first file states that x has position 8 and 1 + 2x³ position 9603 in ℤ[x]; `python3 scripts/check_frozen.py core-v1.13` prints `frozen: no kernel change`; `just audit-slice` prints that no program for modules or rings answers a question about positions.
Acceptance: just test-milestone v1.14b

### Unit 87: T545
Paths: lakefile.lean, lake-manifest.json, leaves.pin
Budget: 0.5h
- [ ] T545 id = "T545"
    order = 86
    prerequisites = ["T340", "dzackgarza/lean-categories#276:T016", "dzackgarza/lean-cas-dsl-leaf-contracts#17:T011", "dzackgarza/lean-cas-dsl-leaves#15:T012"]
    requirements = ["FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the polynomial module, its contract and its leaf. Role: integration. Agent: weaker. Proves: new mathematics arrives as three revisions. Full text: [records/v1.14.md](records/v1.14.md), section T545. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 091 v1.14."
    acceptance = "```console\n$ just leaves; grep -c \"$(cat .leaves/current/contract.pin)\" lakefile.lean\n1\n```\n\n`just test-corpus` ends with `mismatch 0`, and `just audit --require releases/v1.cells` exits with 0."

### Unit 88: T546
Paths: tests/checked/Polynomials.lean
Budget: 1h
- [ ] T546 id = "T546"
    order = 87
    prerequisites = ["T545"]
    requirements = ["FR-001", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Prove the values for polynomials from the published definitions. Role: test. Items: `046.finite-support-traversal`, `053.coordinates`, `022.polynomial-ring`. Agent: weaker. Proves: each sealed statement about polynomials is a theorem about the published definitions. Full text: [records/v1.14.md](records/v1.14.md), section T546. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 091 v1.14."
    acceptance = "```console\n$ grep -c '^-- assert' tests/checked/Polynomials.lean\n23\n```\n\n`just test-file tests/checked/Polynomials.lean` exits with 0."

### Unit 89: T559
Paths: scripts/check_frozen.py
Budget: 1h
- [ ] T559 id = "T559"
    order = 88
    prerequisites = []
    requirements = ["FR-006", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compare the kernel in the working tree with a tag. Role: integration. Agent: open-high. Proves: that the kernel did not change since a tag is found by a program. Full text: [records/v1.14.md](records/v1.14.md), section T559. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "At the root of the repository:\n```console\n$ python3 - <<'PY'\nimport shutil, subprocess, sys, tempfile\nfrom pathlib import Path\n\nLAKE = Path(\"lakefile.lean\").read_text()\nA, B = \"CasElaborator/A.lean\", \"CasElaborator/Sub/B.lean\"\n\n\ndef run(root, *arguments):\n    command = [sys.executable, str(root / \"scripts/check_frozen.py\"), *arguments]\n    done = subprocess.run(command, capture_output=True, text=True, cwd=\"/\")\n    return done.returncode, done.stdout\n\n\ndef write(file, text):\n    file.parent.mkdir(parents=True, exist_ok=True)\n    file.write_text(text)\n\n\ndef changed(*paths):\n    return 1, \"\".join(f\"changed since t: {path}\\n\" for path in paths)\n\n\nsame = (0, \"frozen: no kernel change\\n\")\nwith tempfile.TemporaryDirectory() as directory:\n    root = Path(directory)\n    git = lambda *a: subprocess.run([\"git\", \"-C\", directory, \"-c\", \"user.name=t\", \"-c\", \"user.email=t@example.org\", *a], check=True, capture_output=True)\n    write(root / A, \"-- a\\n\"); write(root / B, \"-- b\\n\"); write(root / \"lakefile.lean\", LAKE)\n    write(root / \"frozen.tag\", \"t\\n\"); write(root / \"README.md\", \"x\\n\"); write(root / \".gitignore\", \"*.log\\n\")\n    (root / \"scripts\").mkdir()\n    shutil.copy(\"scripts/check_frozen.py\", root / \"scripts\")\n    git(\"init\", \"-q\"); git(\"add\", \".\"); git(\"commit\", \"-qm\", \"1\"); git(\"tag\", \"t\"); git(\"branch\", \"side\")\n    assert run(root) == same == run(root, \"t\"), run(root)\n    assert run(root, \"side\") == (2, \"missing tag: side\\n\")\n    write(root / \"README.md\", \"y\\n\"); write(root / \"scripts/new.py\", \"\")\n    assert run(root) == same\n\n    cases = [\n        ({A: \"-- a\\n\\n\"}, [A]),\n        ({B: None}, [B]),\n        ({\"CasElaborator/C.lean\": \"-- c\\n\"}, [\"CasElaborator/C.lean\"]),\n        ({\"CasElaborator/ä b.lean\": \"\", A: \"-- x\\n\"}, [A, \"CasElaborator/ä b.lean\"]),\n        ({\"CasElaborator/c.log\": \"c\\n\"}, [\"CasElaborator/c.log\"]),\n        ({A: None, \"CasElaborator/D.lean\": \"-- a\\n\"}, [A, \"CasElaborator/D.lean\"]),\n        ({\"lakefile.lean\": LAKE.replace(\"79c8765956202a611dd519f12820ffb7ae82d5ee\", \"1\" * 40)}, []),\n        ({\"lakefile.lean\": LAKE.replace(\"891460982693caaafcecc61059e03d1440166b63\", \"1\" * 40)}, []),\n        ({\"lakefile.lean\": LAKE.replace(\"dzackgarza/lean-categories\", \"other/lean-categories\")}, [\"lakefile.lean\"]),\n        ({\"lakefile.lean\": LAKE.replace(\"relaxedAutoImplicit, false\", \"relaxedAutoImplicit, true\")}, [\"lakefile.lean\"]),\n        ({\"lakefile.lean\": LAKE + \"\\n-- \" + \"1\" * 40 + \"\\n\"}, [\"lakefile.lean\"]),\n        ({\"lakefile.lean\": None}, [\"lakefile.lean\"]),\n    ]\n    for files, paths in cases:\n        for name, text in files.items():\n            write(root / name, text) if text is not None else (root / name).unlink()\n        expected = changed(*paths) if paths else same\n        assert run(root) == expected, (files.keys(), run(root))\n        git(\"add\", \"-A\")\n        assert run(root) == expected, (files.keys(), \"staged\", run(root))\n        git(\"commit\", \"-q\", \"--allow-empty\", \"-m\", \"2\")\n        assert run(root) == expected, (files.keys(), \"committed\", run(root))\n        git(\"reset\", \"-q\", \"--hard\", \"t\"); git(\"clean\", \"-fdxq\")\nassert run(Path.cwd(), \"--self-test\") == (0, \"check_frozen self-test: 6 cases ok\\n\")\nprint(\"accepted\")\nPY\naccepted\n$ just test-commit; echo $?\n...\n0\n```"

### Unit 90: T341
Paths: frozen.tag, justfile, tests/green.txt, README.md, scripts/milestones/v1.14b.txt
Budget: 1h
- [ ] T341 id = "T341"
    order = 89
    prerequisites = ["T546", "T559"]
    requirements = ["FR-006", "FR-009", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone and compare the kernel with v1.13. Role: integration. Items: `046.finite-support-traversal`, `053.enumeration`. Agent: weaker. Proves: a second way to enumerate modules, with an infinite basis, needs new pins and no new kernel code. Full text: [records/v1.14.md](records/v1.14.md), section T341. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 091 v1.14."
    acceptance = "```console\n$ just test-file scripts/check_frozen.py\ncheck_frozen self-test: 6 cases ok\n$ python3 scripts/check_frozen.py core-v1.13\nfrozen: no kernel change\n$ just test-milestone v1.14b | tail -1\nmilestone v1.14b holds\n$ just accept | tail -1\nresult: CONSISTENT\n```\n\nWith an empty line added to `CasElaborator/Runtime.lean`, `python3 scripts/check_frozen.py` prints `changed since core-v1.13: CasElaborator/Runtime.lean` and exits with 1; undo the edit. `just accept` is run after the push, because it reads the latest published suite tag."

## Milestone v1.15a: Statements about sessions and returned maps
Deliverable: Sealed statements that fix which names and returned maps a session keeps from cell to cell, and that a failed or canceled cell leaves no trace, with a proof of every value.
Inspect: `tests/core-transport/C13/use-deferred-map.cas` states that the map d keeps its values after the names from which it was made are bound to other maps: the pairing of h and k at 2 is (1, 2), so its components are 1 and 2; `just test-file tests/checked/CoreSessionValues.lean` checks a proof of each value.
Acceptance: just test-ci

### Unit 91: T342
Paths: lakefile.lean, lake-manifest.json, leaves.pin
Budget: 0.5h
- [ ] T342 id = "T342"
    order = 90
    prerequisites = ["T341", "dzackgarza/lean-cas-dsl-leaf-contracts#16:T003", "dzackgarza/lean-cas-dsl-leaves#11:T012"]
    requirements = ["FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the contract and the leaves that define the life of a value. Role: integration. Agent: weaker. Proves: the published kernel runs on the contract library with managed values and transfer. Full text: [records/v1.15.md](records/v1.15.md), section T342. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15."
    acceptance = "```console\n$ just leaves && diff <(cat .leaves/current/contract.pin) <(jq -r '.packages[] | select(.name == \"cas_leaf_contracts\") | .rev' lake-manifest.json); echo $?\n...\n0\n$ just test-corpus | tail -1\ncorpus <n> rows  ok <n>  mismatch 0\n$ git diff --name-only HEAD~1 -- . ':!specs'\nlake-manifest.json\nlakefile.lean\nleaves.pin\n```"

### Unit 92: T217
Paths: tests/core-transport/C13/*.cas, tests/session/inspect-inert.cas, tests/core/engines/invalid-engine.json, tests/core/engines/serves-nothing.json, tests/fixtures/leaves.no-start.json, tests/fixtures/leaves.split.json, tests/fixtures/second_name.py, tests/checked/CoreSession.lean, tests/checked/CoreSessionValues.lean, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
Budget: 3h
- [ ] T217 id = "T217"
    order = 91
    prerequisites = ["T342"]
    requirements = ["FR-005", "FR-008", "FR-009", "FR-014"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State what a session keeps and what it refuses. Role: test. Items: `001.map`, `001.evaluate`, `001.compose`, `001.product`, `062.pointed-set`, `062.forget`, `062.limits`, `002.cardinality`. Agent: frontier. Proves: the behaviour of a session is fixed before the kernel has one. Full text: [records/v1.15.md](records/v1.15.md), section T217. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15."
    acceptance = "```console\n$ cut -f1 tests/expected.tsv | grep -c 'C13/'\n11\n$ python3 scripts/check_corpus.py; echo $?\n...\n0\n$ for f in tests/core/engines/{invalid-engine,serves-nothing}.json tests/fixtures/leaves.{no-start,split}.json; do jq -r 'keys | length' $f; done | sort -u\n8\n```\n\n`just test-file tests/checked/CoreSessionValues.lean` and `just test-file tests/checked/CoreSession.lean` exit with 0. The program that the second file contains is run at T218."

## Milestone v1.15b: Sessions and the first core baseline
Deliverable: Names and returned maps persist from cell to cell, a cell that fails leaves no trace, a value whose backend is gone is never recomputed, and three properties of the session and the evaluator are proved in Lean. The kernel of this state is the tag `core-baseline-A`.
Inspect: `just run tests/core-transport/C13/retained-map.cas tests/core-transport/C13/use-retained-map.cas` prints two `pass` lines, where the second file computes with maps that the first one received from an engine, among them the statement g ∘ f = id; `lake env lean --run tests/checked/CoreSession.lean` prints `ok`; `lake build CasElaborator.Correct && git tag --list 'core-baseline-A'` prints `core-baseline-A`.
Acceptance: just test-milestone v1.15b

### Unit 93: T170
Paths: CasElaborator/Session.lean, CasElaborator/Runtime.lean, CasElaborator/Main.lean, CasElaborator.lean
Budget: 4h
- [ ] T170 id = "T170"
    order = 92
    prerequisites = ["T217"]
    requirements = ["FR-003", "FR-005", "FR-008", "FR-009", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Keep the bindings of successful cells in a session. Role: core. Items: `001.map`, `001.evaluate`, `001.compose`, `062.forget`, `062.limits`. Agent: frontier. Proves: a returned map is used by later cells, and a failed cell is as if it had not been entered. Full text: [records/v1.15.md](records/v1.15.md), section T170. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15."
    acceptance = "```console\n$ for f in retained-map use-retained-map use-retained-point projection-reuse deferred-map use-deferred-map failed-cell use-temporary-binding canceled-cell use-canceled-binding use-lost-binding; do just test-file tests/core-transport/C13/$f.cas; done | grep -vc '^ok '\n0\n$ just test-file tests/session/use-rolled-back-binding.cas\nok tests/session/use-rolled-back-binding.cas [default]\n$ printf 'let A := Fin(2)\\n%%%%\\nlet A := Fin(5)\\n%%cancel\\nassert |A| = 2\\n%%%%\\n' | just _in-image lake env .lake/build/bin/cas-elaborator session\npass cell-1\ncanceled cell-2\npass cell-3\n$ just test-corpus | tail -1\ncorpus <n> rows  ok <n>  mismatch 0\n```\n\nThe first command ends with status 1, because `grep` counts no line. The recipes read `.suite/tests/` when `tests/` is not there."

### Unit 94: T218
Paths: CasElaborator/Session.lean, CasElaborator/Invocation.lean, CasElaborator/Main.lean
Budget: 4h
- [ ] T218 id = "T218"
    order = 93
    prerequisites = ["T170"]
    requirements = ["FR-008", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Give every returned value an owner and refuse a lost one. Role: core. Items: `001.map`, `001.evaluate`, `001.coproduct`, `062.add-point`. Agent: frontier. Proves: a value belongs to one process, is passed to another only by its public description, and is never made again in silence. Full text: [records/v1.15.md](records/v1.15.md), section T218. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15."
    acceptance = "```console\n$ just _in-image lake env lean --run tests/checked/CoreSession.lean\nok\n$ just test-file tests/core-transport/sums.cas | grep split\nok tests/core-transport/sums.cas [tests/fixtures/leaves.split.json]\n$ just test-file tests/core-transport/C04-composite.cas | grep split\nok tests/core-transport/C04-composite.cas [tests/fixtures/leaves.split.json]\n$ python3 scripts/check_kernel_generic.py\nkernel is generic: <n> files\n$ just test-corpus | tail -1\ncorpus <n> rows  ok <n>  mismatch 0\n```\n\nIn a checkout without `tests/` the path is `.suite/tests/checked/CoreSession.lean`. `grep -rn 'mor.sets.apply\\|obj.sets.fin\\|cardinality' CasElaborator/Session.lean CasElaborator/Invocation.lean` finds nothing that belongs to a transfer."

### Unit 95: T232
Paths: CasElaborator/Syntax.lean, CasElaborator/Elaboration.lean, CasElaborator/Main.lean
Budget: 2h
- [ ] T232 id = "T232"
    order = 94
    prerequisites = ["T218"]
    requirements = ["FR-014", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Answer questions about an expression without a backend. Role: core. Items: `002.cardinality`. Agent: frontier. Proves: what is declared and what is implemented are read from the registry and the manifest, not from a trial computation. Full text: [records/v1.15.md](records/v1.15.md), section T232. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15."
    acceptance = "```console\n$ just test-file tests/session/inspect-inert.cas\nok tests/session/inspect-inert.cas [default]\nok tests/session/inspect-inert.cas [tests/session/empty-leaves.json]\nok tests/session/inspect-inert.cas [tests/fixtures/leaves.no-start.json]\n$ just run tests/session/inspect-inert.cas 2>&1 >/dev/null | grep -c 'claimed by'\n<a positive number>\n$ just test-corpus | tail -1\ncorpus <n> rows  ok <n>  mismatch 0\n```"

### Unit 96: T231
Paths: CasElaborator/Invocation.lean
Budget: 2h
- [ ] T231 id = "T231"
    order = 95
    prerequisites = ["T232"]
    requirements = ["FR-005", "FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Start exactly the program that the manifest names. Role: core. Items: `002.cardinality`. Agent: frontier. Proves: an answer never comes from a program that the manifest does not name. Full text: [records/v1.15.md](records/v1.15.md), section T231. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15."
    acceptance = "```console\n$ just test-file tests/core/fin-cardinality.cas | grep engines\nok tests/core/fin-cardinality.cas [tests/core/engines/invalid-engine.json]\nok tests/core/fin-cardinality.cas [tests/core/engines/serves-nothing.json]\n$ just run --leaves tests/core/engines/invalid-engine.json tests/core/fin-cardinality.cas\nrefused unavailable tests/core/fin-cardinality.cas:2\n$ just test-corpus | tail -1\ncorpus <n> rows  ok <n>  mismatch 0\n```\n\nThe second command exits with 1."

### Unit 97: T219
Paths: CasElaborator/Correct.lean, CasElaborator/Runtime.lean, CasElaborator/Session.lean, CasElaborator.lean
Budget: 4h
- [ ] T219 id = "T219"
    order = 96
    prerequisites = ["T231"]
    requirements = ["FR-005", "FR-008", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Prove what the session and the evaluator preserve. Role: core. Agent: frontier. Proves: the statements about sessions hold for all cells and not only for the tested ones. Full text: [records/v1.15.md](records/v1.15.md), section T219. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15."
    acceptance = "```console\n$ just _in-image lake build CasElaborator.Correct; echo $?\n...\n0\n$ just _in-image lake build AxiomAudit; echo $?\n...\n0\n$ just _in-image lake env lean --run tests/checked/CoreSession.lean\nok\n$ just test-corpus | tail -1\ncorpus <n> rows  ok <n>  mismatch 0\n```\n\n`just run --trace .tmp/after.tsv tests/core-transport/C05.cas` writes the same file as the kernel of the commit before."

### Unit 98: T168
Paths: tests/green.txt, frozen.tag, scripts/milestones/v1.15b.txt, README.md
Budget: 1h
- [ ] T168 id = "T168"
    order = 97
    prerequisites = ["T219", "dzackgarza/lean-categories#264:T020"]
    requirements = ["FR-008", "FR-009", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone and freeze the kernel as baseline A. Role: integration. Items: `001.map`, `001.evaluate`, `001.product`, `001.coproduct`, `062.pointed-set`, `062.forget`, `002.cardinality`. Agent: weaker. Proves: one fixed kernel evaluates objects, maps, functors, products and enumerations, and is the reference for all later additions. Full text: [records/v1.15.md](records/v1.15.md), section T168. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15."
    acceptance = "```console\n$ just test-milestone v1.15b | tail -1\nmilestone v1.15b holds\n$ python3 scripts/check_frozen.py\nfrozen: no kernel change\n$ git rev-parse 'core-baseline-A^{commit}' 'core-v1.15^{commit}' | sort -u | wc -l\n1\n$ just accept | tail -1\nresult: CONSISTENT\n```\n\n`just test-push` exits with 0. `just accept` is run after the push, because it reads the latest published suite tag."

## Milestone v1.16a: Statements for a second engine
Deliverable: The expected outcome of every statement of the version-1 suite under two further manifests, fixed before the second engine exists, with two new files that carry a map along chosen comparisons.
Inspect: `python3 tests/checked/CoreTwoEngines.py` prints `C15 (1, 0) (2, 1, 3)`: the map t: 0 ↦ 2, 1 ↦ 0, 2 ↦ 3 carried along 0 ↦ 1 ↦ 2 ↦ 0 and 0 ↦ 3 ↦ 2 ↦ 1 ↦ 0 is 0 ↦ 2, 1 ↦ 1, 2 ↦ 3, and a comparison used in the wrong direction gives another map.
Acceptance: just test-ci

### Unit 99: T560
Paths: scripts/check_frozen.py
Budget: 1h
- [ ] T560 id = "T560"
    order = 98
    prerequisites = ["T559"]
    requirements = ["FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compare every commit and the contract library with the tag. Role: integration. Agent: open-high. Proves: an unchanged kernel is a checked fact about every commit after the baseline. Full text: [records/v1.16.md](records/v1.16.md), section T560. Formal milestone: lean-categories published at 79c8765; Leaves milestone: lean-cas-dsl-leaves 089 v1.2."
    acceptance = "At the root of the repository:\n```console\n$ python3 - <<'PY'\nimport json, shutil, subprocess, sys, tempfile\nfrom pathlib import Path\n\nLAKE = Path(\"lakefile.lean\").read_text()\nA, B = \"CasElaborator/A.lean\", \"CasElaborator/Sub/B.lean\"\n\n\ndef run(root, *arguments):\n    command = [sys.executable, str(root / \"scripts/check_frozen.py\"), *arguments]\n    done = subprocess.run(command, capture_output=True, text=True, cwd=\"/\")\n    return done.returncode, done.stdout\n\n\ndef write(file, text):\n    file.parent.mkdir(parents=True, exist_ok=True)\n    file.write_text(text)\n\n\ndef changed(*paths):\n    return 1, \"\".join(f\"changed since t: {path}\\n\" for path in paths)\n\n\nsame = (0, \"frozen: no kernel change\\n\")\nwith tempfile.TemporaryDirectory() as directory:\n    root = Path(directory)\n    git = lambda *a: subprocess.run([\"git\", \"-C\", directory, \"-c\", \"user.name=t\", \"-c\", \"user.email=t@example.org\", *a], check=True, capture_output=True)\n    write(root / A, \"-- a\\n\"); write(root / B, \"-- b\\n\"); write(root / \"lakefile.lean\", LAKE)\n    write(root / \"frozen.tag\", \"t\\n\"); write(root / \"README.md\", \"x\\n\"); write(root / \".gitignore\", \"*.log\\n\")\n    (root / \"scripts\").mkdir()\n    shutil.copy(\"scripts/check_frozen.py\", root / \"scripts\")\n    output = lambda *a: git(*a).stdout.decode().strip()\n    git(\"init\", \"-q\"); git(\"add\", \".\"); git(\"commit\", \"-qm\", \"1\"); git(\"tag\", \"t\"); git(\"branch\", \"side\")\n    assert run(root) == same == run(root, \"t\"), run(root)\n    assert run(root, \"side\") == (2, \"missing tag: side\\n\")\n    write(root / \"README.md\", \"y\\n\"); write(root / \"scripts/new.py\", \"\")\n    assert run(root) == same\n\n    cases = [\n        ({A: \"-- a\\n\\n\"}, [A]),\n        ({B: None}, [B]),\n        ({\"CasElaborator/C.lean\": \"-- c\\n\"}, [\"CasElaborator/C.lean\"]),\n        ({\"CasElaborator/ä b.lean\": \"\", A: \"-- x\\n\"}, [A, \"CasElaborator/ä b.lean\"]),\n        ({\"CasElaborator/c.log\": \"c\\n\"}, [\"CasElaborator/c.log\"]),\n        ({A: None, \"CasElaborator/D.lean\": \"-- a\\n\"}, [A, \"CasElaborator/D.lean\"]),\n        ({\"lakefile.lean\": LAKE.replace(\"79c8765956202a611dd519f12820ffb7ae82d5ee\", \"1\" * 40)}, []),\n        ({\"lakefile.lean\": LAKE.replace(\"891460982693caaafcecc61059e03d1440166b63\", \"1\" * 40)}, []),\n        ({\"lakefile.lean\": LAKE.replace(\"dzackgarza/lean-categories\", \"other/lean-categories\")}, [\"lakefile.lean\"]),\n        ({\"lakefile.lean\": LAKE.replace(\"relaxedAutoImplicit, false\", \"relaxedAutoImplicit, true\")}, [\"lakefile.lean\"]),\n        ({\"lakefile.lean\": LAKE + \"\\n-- \" + \"1\" * 40 + \"\\n\"}, [\"lakefile.lean\"]),\n        ({\"lakefile.lean\": None}, [\"lakefile.lean\"]),\n    ]\n    for files, paths in cases:\n        for name, text in files.items():\n            write(root / name, text) if text is not None else (root / name).unlink()\n        expected = changed(*paths) if paths else same\n        assert run(root) == expected, (files.keys(), run(root))\n        git(\"add\", \"-A\")\n        assert run(root) == expected, (files.keys(), \"staged\", run(root))\n        git(\"commit\", \"-q\", \"--allow-empty\", \"-m\", \"2\")\n        short = output(\"rev-parse\", \"--short\", \"HEAD\")\n        tracked = [path for path in paths if not path.endswith(\".log\")]\n        later = \"\".join(f\"changed since t: {path} (commit {short})\\n\" for path in tracked)\n        assert run(root) == (expected[0], expected[1] + later), (files.keys(), \"committed\", run(root))\n        git(\"reset\", \"-q\", \"--hard\", \"t\"); git(\"clean\", \"-fdxq\")\n\n    # Changes that later commits take back, and commits that change no kernel file.\n    one, two = \"changed since t: %s (commit %s)\\n\", LAKE + \"\\n-- x\\n\"\n    names = []\n    for files in [{A: \"-- 2\\n\", \"README.md\": \"z\\n\"}, {A: \"-- a\\n\"}, {\"README.md\": \"w\\n\"},\n                  {\"lakefile.lean\": LAKE.replace(\"79c8765956202a611dd519f12820ffb7ae82d5ee\", \"1\" * 40)},\n                  {\"lakefile.lean\": two, B: \"-- c\\n\"}, {\"lakefile.lean\": LAKE, B: \"-- b\\n\"}]:\n        for name, text in files.items():\n            write(root / name, text)\n        git(\"add\", \"-A\"); git(\"commit\", \"-qm\", \"n\"); names.append(output(\"rev-parse\", \"--short\", \"HEAD\"))\n    text = \"\".join(one % pair for pair in [(A, names[0]), (A, names[1]), (B, names[4]), (\"lakefile.lean\", names[4]),\n                                           (B, names[5]), (\"lakefile.lean\", names[5])])\n    assert run(root) == (1, text), run(root)\n    git(\"tag\", \"u\")\n    assert run(root, \"u\") == same\n    git(\"checkout\", \"-q\", \"side\")\n    assert run(root) == same and run(root, \"u\") == (1, \"not an ancestor: u\\n\")\n    assert run(root, \"v\") == (2, \"missing tag: v\\n\")\n\n    # The contract library at the two revisions of lake-manifest.json.\n    clone = root / \".lake/packages/cas_leaf_contracts\"\n    inner = lambda *a: subprocess.run([\"git\", \"-C\", str(clone), \"-c\", \"user.name=t\", \"-c\", \"user.email=t@example.org\", *a], check=True, capture_output=True, text=True).stdout.strip()\n    revisions = []\n    write(clone / \"CasContract/Wire.lean\", \"1\"); write(clone / \"CasContract/Ports/Sets.lean\", \"1\")\n    inner(\"init\", \"-q\")\n    for files in [{}, {\"CasContract/Ports/Sets.lean\": \"2\", \"api/a.json\": \"2\", \"CasContract/PortsOf.lean\": \"1\"},\n                  {\"CasContract/Ports/Maps.lean\": \"3\", \"README.md\": \"3\"}, {\"CasContract/Wire.lean\": \"4\"}]:\n        for name, value in files.items():\n            write(clone / name, value)\n        inner(\"add\", \"-A\"); inner(\"commit\", \"-q\", \"--allow-empty\", \"-m\", \"n\"); revisions.append(inner(\"rev-parse\", \"HEAD\"))\n    pin = lambda n: write(root / \"lake-manifest.json\", json.dumps({\"packages\": [\n        {\"name\": \"mathlib\", \"rev\": \"0\" * 40}, {\"name\": \"cas_leaf_contracts\", \"rev\": revisions[n]}]}))\n    write(root / \".gitignore\", \".lake/\\n\"); pin(1); git(\"add\", \"-A\"); git(\"commit\", \"-qm\", \"p\"); git(\"tag\", \"c\")\n    ok, lib = \"frozen: no kernel change\\n\", \"contract changed since c: %s\\n\"\n    for n, status, text in [(1, 0, None), (2, 0, None), (3, 1, lib % \"CasContract/Wire.lean\"), (0, 1, lib % \"CasContract/PortsOf.lean\")]:\n        pin(n)\n        expected = (status, ok + (text or \"frozen: no change of the contract library\\n\"))\n        assert run(root, \"--contract\", \"c\") == expected, (n, run(root, \"--contract\", \"c\"))\n        assert run(root, \"c\") == (0, ok)\n    write(root / A, \"-- z\\n\")\n    assert run(root, \"c\", \"--contract\") == (1, f\"changed since c: {A}\\n\" + lib % \"CasContract/PortsOf.lean\")\nassert run(Path.cwd(), \"--self-test\") == (0, \"check_frozen self-test: 10 cases ok\\n\")\nprint(\"accepted\")\nPY\naccepted\n$ just test-commit; echo $?\n...\n0\n```"

### Unit 100: T220
Paths: justfile
Budget: 1h
- [ ] T220 id = "T220"
    order = 99
    prerequisites = ["T168", "T560"]
    requirements = ["FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Compare every commit and the contract library with the baseline. Role: integration. Agent: weaker. Proves: an unchanged kernel is a checked fact about every commit after the baseline. Full text: [records/v1.16.md](records/v1.16.md), section T220. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15."
    acceptance = "```console\n$ just test-file scripts/check_frozen.py\ncheck_frozen self-test: 10 cases ok\n$ python3 scripts/check_frozen.py --contract\nfrozen: no kernel change\nfrozen: no change of the contract library\n$ just run --leaves default tests/core-transport/maps.cas\npass tests/core-transport/maps.cas\n```\n\nIn a scratch clone, one commit that adds an empty line to `CasElaborator/Runtime.lean` and a second one that removes it: `python3 scripts/check_frozen.py` prints two lines that begin with `changed since core-baseline-A: CasElaborator/Runtime.lean` and exits with 1."

### Unit 101: T221
Paths: tests/core-transport/C10.cas, tests/core-transport/C15.cas, tests/fixtures/leaves.both.json, tests/audit/both.txt, tests/checked/CoreTwoEngines.lean, tests/checked/CoreCorrectness.lean, tests/checked/CoreTwoEngines.py, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
Budget: 3h
- [ ] T221 id = "T221"
    order = 100
    prerequisites = ["T220"]
    requirements = ["FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State that the answers do not depend on the engine. Role: test. Items: `001.map`, `001.compose`, `001.coproduct`, `001.product`, `002.iso`, `002.cardinality`, `062.add-point`, `062.forget`. Agent: frontier. Proves: the expected outcomes for a second engine are those of the first, written before it exists. Full text: [records/v1.16.md](records/v1.16.md), section T221. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.15."
    acceptance = "```console\n$ for m in default gap mixed; do cut -f1-4 tests/expected.tsv | awk -F'\\t' -v m=$m '$3 == m {print $1, $2, $4}' | sort | sha256sum; done | sort -u | wc -l\n1\n$ python3 tests/checked/CoreTwoEngines.py\nC10 (0, 1, 3)\nC15 (1, 0) (2, 1, 3)\nCoreTwoEngines.py: all values agree\n$ just test-file tests/checked/CoreTwoEngines.lean; echo $?\n...\n0\n$ just _in-image lake env lean tests/checked/CoreCorrectness.lean | grep -c '^@\\?CasElaborator'\n4\n$ python3 scripts/check_corpus.py; echo $?\n...\n0\n$ just audit --claimed --leaves tests/fixtures/leaves.both.json | python3 scripts/compare_audit.py tests/audit/both.txt\naudit matches tests/audit/both.txt\n```\n\n`just test-ci` exits with 0."

## Milestone v1.16b: A second engine without a core change
Deliverable: The version-1 suite holds when GAP computes the finite and pointed sets, and when Sage and GAP share them in one computation, with the kernel of `core-baseline-A` unchanged byte for byte.
Inspect: `just run --leaves mixed tests/core-transport/C10.cas tests/core-transport/C15.cas` prints two `pass` lines: one engine computes the sums, the other the products and pointed sets, and the equations between them hold; `just audit --leaves tests/fixtures/leaves.both.json` shows the finite sets as doubly covered.
Acceptance: just test-milestone v1.16b

### Unit 102: T222
Paths: leaves.pin, tests/green.txt, scripts/milestones/v1.16b.txt, README.md
Budget: 1h
- [ ] T222 id = "T222"
    order = 101
    prerequisites = ["T221", "dzackgarza/lean-cas-dsl-leaves#11:T011"]
    requirements = ["FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Connect the second engine and close the milestone. Role: integration. Items: `001.map`, `001.compose`, `001.coproduct`, `001.product`, `001.equal-maps`, `062.add-point`, `062.forget`. Agent: weaker. Proves: an engine is exchanged by a change of data. Full text: [records/v1.16.md](records/v1.16.md), section T222. Formal milestone: lean-categories 013 v1.14; Leaves milestone: lean-cas-dsl-leaves 089 v1.16."
    acceptance = "```console\n$ just test-milestone v1.16b | tail -1\nmilestone v1.16b holds\n$ just test-corpus --all-leaves | tail -1\ncorpus <n> rows  ok <n>  mismatch 0\n$ just run --leaves mixed --trace .tmp/mixed.tsv tests/core-transport/C10.cas\npass tests/core-transport/C10.cas\n$ cut -f3 .tmp/mixed.tsv | sort -u | wc -l\n2\n$ python3 scripts/check_frozen.py --contract\nfrozen: no kernel change\nfrozen: no change of the contract library\n$ just accept | tail -1\nresult: CONSISTENT\n```\n\n`just test-push` exits with 0. `just accept` is run after the push, because it reads the latest published suite tag."

## Milestone v1.17a: Statements about new mathematics on the frozen kernel
Deliverable: With one changed revision, that of lean-categories, the kernel of `core-baseline-A` and the leaves of v1.16 compute with the diagonal of a pointed set and with the category of arrows of pointed sets, and the positions of vectors in ℚ² are stated and proved.
Inspect: `just run tests/core-transport/C11.cas tests/core-transport/C12.cas` prints two `pass` lines; `python3 tests/checked/SliceRationals.py` lists the first rationals 0, -1, -1/2, 1, 1/2, -1/3, 1/3, -2 of the published order and the vectors at the positions 17, 49 and 300 of ℚ².
Acceptance: just test-ci

### Unit 103: T224
Paths: lakefile.lean, lake-manifest.json
Budget: 0.5h
- [ ] T224 id = "T224"
    order = 102
    prerequisites = ["T222", "dzackgarza/lean-categories#275:T019"]
    requirements = ["FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Publish three additions in the language by one pin. Role: integration. Items: `001.diagonal`, `041.arrow`, `046.rationals-traversal`. Agent: weaker. Proves: a new operation and a new source category need one changed revision and nothing else. Full text: [records/v1.17.md](records/v1.17.md), section T224. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.16."
    acceptance = "```console\n$ python3 scripts/check_frozen.py core-baseline-A\nfrozen: no kernel change\n$ git diff --name-only core-v1.16 -- leaves.pin CasElaborator | wc -l\n0\n$ just test-corpus --all-leaves | tail -1\ncorpus <n> rows  ok <n>  mismatch 0\n```"

### Unit 104: T180
Paths: tests/core-transport/C11.cas, tests/checked/CoreDiagonal.lean, tests/checked/CoreArrows.py, tests/sealed.sha256, tests/expected.tsv
Budget: 1h
- [ ] T180 id = "T180"
    order = 103
    prerequisites = ["T224"]
    requirements = ["FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State the equations of the diagonal. Role: test. Items: `001.diagonal`, `062.limits`, `062.forget`. Agent: weaker. Proves: a new operation is tested by the equations that define it, and the kernel that applies it is older than its definition. Full text: [records/v1.17.md](records/v1.17.md), section T180. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.16."
    acceptance = "- `just test-file tests/checked/CoreDiagonal.lean` exits with 0, and `python3 tests/checked/CoreArrows.py` ends with `CoreArrows.py: all values agree`.\n- `sha256sum tests/core-transport/C11.cas` prints the hash of the document.\n- `python3 scripts/check_corpus.py` exits with 0, and `just test-file tests/core-transport/C11.cas` prints two lines that begin with `ok`."

### Unit 105: T223
Paths: tests/core-transport/C12.cas, tests/core-transport/refused/C12-noncommuting-square.cas, tests/core-transport/refused/C12-arrow-as-pointed-set.cas, tests/checked/CoreArrows.lean, scripts/suite_generate.py, tests/families/041.arrow.family.toml, tests/generated/041.arrow/0.cas, tests/generated/041.arrow/1.cas, tests/generated/041.arrow/2.cas, tests/sealed.sha256, tests/expected.tsv
Budget: 3h
- [ ] T223 id = "T223"
    order = 104
    prerequisites = ["T180"]
    requirements = ["FR-003", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State the laws of the arrow category and its functors. Role: test. Items: `041.arrow`, `041.square`, `041.domain`, `041.codomain`, `041.identity-functor`, `041.functor-action`, `002.cardinality`, `062.add-point`, `062.limits`. Agent: frontier. Proves: the operations of pointed sets apply to the source and the target of an arrow without a declaration for arrows. Full text: [records/v1.17.md](records/v1.17.md), section T223. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.16."
    acceptance = "- `just test-file tests/checked/CoreArrows.lean` exits with 0.\n- `just test-file tests/core-transport/C12.cas`, and the same for the two refused files, print together four lines, each beginning with `ok`.\n- `just suite-regenerate --check` and `python3 scripts/check_corpus.py` exit with 0, and `grep -c '^test ' tests/generated/041.arrow/0.cas` prints 38."

### Unit 106: T279
Paths: tests/slice/qn-enumeration.cas, tests/checked/SliceRationals.lean, tests/checked/SliceRationals.py, scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/046.rationals-traversal.family.toml, tests/generated/046.rationals-traversal/0.cas, tests/generated/046.rationals-traversal/1.cas, tests/generated/046.rationals-traversal/2.cas, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
Budget: 3h
- [ ] T279 id = "T279"
    order = 105
    prerequisites = ["T223"]
    requirements = ["FR-001", "FR-005", "FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State positions and elements of ℚ². Role: test. Items: `046.rationals-traversal`, `046.nth`, `046.rank`, `046.product-traversal`, `054.enumeration`, `054.coordinates`. Agent: weaker. Proves: a module over a new enumerated ring is enumerated by the functor that enumerates ℤⁿ. Full text: [records/v1.17.md](records/v1.17.md), section T279. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.16."
    acceptance = "```console\n$ just _in-image lake env .lake/build/bin/cas-elaborator check tests/slice/qn-enumeration.cas\nchecked tests/slice/qn-enumeration.cas\n$ just test-file tests/checked/SliceRationals.lean; echo $?\n...\n0\n$ python3 tests/checked/SliceRationals.py | tail -1\nSliceRationals.py: all values agree\n$ grep -c '^test ' tests/generated/046.rationals-traversal/0.cas\n53\n$ python3 scripts/check_corpus.py; echo $?\n...\n0\n```\n\nThe first command starts no leaf. `just suite-regenerate --check` exits with 0. `just test-ci` exits with 0."

## Milestone v1.17b: New mathematics on the frozen kernel
Deliverable: Statements about positions in ℚ² hold on the kernel of `core-baseline-A` after a function for ℚ was added to one leaf, and a local change of the mathematics is tried against the statements with one command.
Inspect: `just run tests/slice/qn-enumeration.cas` prints one `pass` line: the vector at position 17 of ℚ² is (-1/2, 1); `just refresh-formal ../lean-categories --check tests/slice/qn-enumeration.cas` prints `checked tests/slice/qn-enumeration.cas`; `python3 scripts/check_frozen.py core-baseline-A` prints `frozen: no kernel change`.
Acceptance: just test-milestone v1.17b

### Unit 107: T547
Paths: lakefile.lean, lake-manifest.json, leaves.pin
Budget: 0.5h
- [ ] T547 id = "T547"
    order = 106
    prerequisites = ["T279", "dzackgarza/lean-cas-dsl-leaf-contracts#17:T004", "dzackgarza/lean-cas-dsl-leaves#11:T005"]
    requirements = ["FR-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Pin the requests and the leaf for the rationals. Role: integration. Items: `046.rationals-traversal`. Agent: weaker. Proves: a new enumerated ring needs one function of a leaf and no change of the kernel. Full text: [records/v1.17.md](records/v1.17.md), section T547. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.17."
    acceptance = "```console\n$ just test-file tests/slice/qn-enumeration.cas\nok tests/slice/qn-enumeration.cas [default]\n$ python3 scripts/check_frozen.py --contract\nfrozen: no kernel change\nfrozen: no change of the contract library\n$ just test-corpus --all-leaves | tail -1\ncorpus <n> rows  ok <n>  mismatch 0\n```"

### Unit 108: T179
Paths: scripts/refresh_formal.py, justfile, .gitignore
Budget: 3h
- [ ] T179 id = "T179"
    order = 107
    prerequisites = ["T547"]
    requirements = ["FR-011"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Run statements against a local change of the formal repository. Role: integration. Items: `001.diagonal`. Agent: frontier. Proves: a change of the mathematics is seen in the language without a publication and without a change of a pin. Full text: [records/v1.17.md](records/v1.17.md), section T179. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.17."
    acceptance = "With `../lean-categories` at the pinned commit:\n\n```console\n$ just refresh-formal ../lean-categories tests/core-transport/C11.cas\nok tests/core-transport/C11.cas [default]\nok tests/core-transport/C11.cas [gap]\n$ just refresh-formal ../lean-categories --check tests/core-transport/C11.cas tests/checked/CoreDiagonal.lean\nchecked tests/core-transport/C11.cas\nchecked tests/checked/CoreDiagonal.lean\n$ git status --short | wc -l\n0\n$ git -C ../lean-categories worktree add --detach /tmp/without-diagonal \"$(git show core-v1.16:lake-manifest.json | jq -r '.packages[] | select(.name == \"lean_categories\") | .rev')\"\n...\n$ just refresh-formal /tmp/without-diagonal tests/core-transport/C11.cas\nMISMATCH tests/core-transport/C11.cas [default] expected pass got refused:invalid\nMISMATCH tests/core-transport/C11.cas [gap] expected pass got refused:invalid\n```\n\nThe last command exits with 1. It shows that the program uses the given checkout and not the pinned one: in the revision of v1.16 the name `Diagonal` does not exist."

### Unit 109: T171
Paths: scripts/refresh_formal.py, justfile, README.md
Budget: 2h
- [ ] T171 id = "T171"
    order = 108
    prerequisites = ["T179"]
    requirements = ["FR-011", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Keep the edit loop working and describe it. Role: integration. Items: `001.diagonal`, `041.arrow`. Agent: weaker. Proves: an error in the mathematics is shown at its place in the Lean source, by the command that runs the statements. Full text: [records/v1.17.md](records/v1.17.md), section T171. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.17."
    acceptance = "```console\n$ just test-file scripts/refresh_formal.py\nrefresh_formal self-test: 4 cases ok\n$ just test-push; echo $?\n...\n0\n```\n\nThe second case of the self-test ends within 600 seconds on the machine of the workflow, with a prepared Lake cache."

### Unit 110: T169
Paths: tests/green.txt, scripts/milestones/v1.17b.txt, README.md
Budget: 1h
- [ ] T169 id = "T169"
    order = 109
    prerequisites = ["T171"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Close the milestone on the unchanged kernel. Role: integration. Items: `001.diagonal`, `041.arrow`, `041.square`, `041.domain`, `041.codomain`, `046.rationals-traversal`, `054.enumeration`. Agent: weaker. Proves: an operation, a source category and an enumerated ring are added while the kernel stays as it was. Full text: [records/v1.17.md](records/v1.17.md), section T169. Formal milestone: lean-categories 011 v1.17; Leaves milestone: lean-cas-dsl-leaves 089 v1.17."
    acceptance = "```console\n$ just test-milestone v1.17b | tail -1\nmilestone v1.17b holds\n$ just test-corpus --all-leaves | tail -1\ncorpus <n> rows  ok <n>  mismatch 0\n$ python3 scripts/check_frozen.py --contract\nfrozen: no kernel change\nfrozen: no change of the contract library\n$ git diff --name-only core-baseline-A HEAD -- CasElaborator | wc -l\n0\n$ just accept | tail -1\nresult: CONSISTENT\n```\n\n`just run tests/slice/qn-enumeration.cas 2>&1 >/dev/null` prints the route: the frame enumeration is a functor of lean-categories, the element at a position is computed by the leaf of sets, and the coordinates by the leaf of modules. `just test-push` exits with 0. `just accept` is run after the push, because it reads the latest published suite tag."

## Milestone v1.18a: The frozen combination for the independent trial
Deliverable: A tag `core-B` that names one tested combination of kernel, formal mathematics, contract, leaves and suite, from which later mathematics is chosen.
Inspect: `just audit | tail -1` prints `summary: obligations 24  complete 7  partial 17  none 0  …`, the discharged share of the interface at the moment of the freeze; `git show core-B:releases/core-B.toml` prints the Lean version, the three revisions and two hashes; `python3 scripts/check_frozen.py core-B` prints `frozen: no kernel change`.
Acceptance: just test-ci

### Unit 111: T182
Paths: lakefile.lean, lake-manifest.json, leaves.pin, releases/core-B.toml
Budget: 1h
- [ ] T182 id = "T182"
    order = 110
    prerequisites = ["T169", "dzackgarza/lean-categories#264:T012", "dzackgarza/lean-cas-dsl-leaf-contracts#16:T006", "dzackgarza/lean-cas-dsl-leaves#11:T006"]
    requirements = ["FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Freeze the combination `core-B`. Role: integration. Agent: frontier. Proves: the trial starts from one combination that is fixed before its mathematics exists. Full text: [records/v1.18.md](records/v1.18.md), section T182. Formal milestone: lean-categories 010 v1.18a; Leaves milestone: lean-cas-dsl-leaves 089 v1.18a."
    acceptance = "- `python3 scripts/check_frozen.py --contract` prints `frozen: no kernel change` and `frozen: no change of the contract library`, both compared with `core-baseline-A`.\n- `just test-push` exits 0. It runs every green row under the manifests `default`, `gap` and `mixed`.\n- `gh run list --commit \"$(git rev-parse 'core-B^{commit}')\" --json conclusion --jq '.[].conclusion' | sort -u` prints `success`.\n- `python3 -c \"import tomllib,hashlib;d=tomllib.load(open('releases/core-B.toml','rb'));print(d['sealed_sha256']==hashlib.sha256(open('tests/sealed.sha256','rb').read()).hexdigest())\"` prints `True`."

## Milestone v1.18b: Independent statements about C16 and C17
Deliverable: Two sealed files of statements about mathematics chosen after the freeze, written by an author who has seen neither the kernel nor a leaf.
Inspect: open `tests/core-transport/C16.cas` and `tests/core-transport/C17.cas`; each statement can be read and judged by a mathematician; `python3 tests/checked/IndependentCore.py` prints the expected values of both, found without the published definitions.
Acceptance: just test-ci

### Unit 112: T357
Paths: lakefile.lean, lake-manifest.json, frozen.tag
Budget: 0.5h
- [ ] T357 id = "T357"
    order = 111
    prerequisites = ["T182", "dzackgarza/lean-categories#264:T017"]
    requirements = ["FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision that contains C16 and C17. Role: integration. Agent: weaker. Proves: the statements are checked against the published definitions. Full text: [records/v1.18.md](records/v1.18.md), section T357. Formal milestone: lean-categories 010 v1.18c; Leaves milestone: lean-cas-dsl-leaves 089 v1.18a."
    acceptance = "- `python3 scripts/check_frozen.py core-B` prints `frozen: no kernel change`.\n- `just test-corpus` ends with `mismatch 0`.\n- `git diff --name-only HEAD~1 -- . ':!specs'` lists the three paths of this task."

### Unit 113: T183
Paths: tests/core-transport/C16.cas, tests/core-transport/C17.cas, tests/checked/IndependentCoreDerived.lean, tests/checked/IndependentCoreSource.lean, tests/checked/IndependentCore.py, tests/sealed.sha256, tests/expected.tsv, tests/SUITE
Budget: 3h
- [ ] T183 id = "T183"
    order = 112
    prerequisites = ["T357"]
    requirements = ["FR-015", "SC-007", "SC-009"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "State what C16 and C17 must satisfy. Role: test. Agent: weaker. Proves: the expected mathematics comes from the formal definitions and not from a program. Full text: [records/v1.18.md](records/v1.18.md), section T183. Formal milestone: lean-categories 010 v1.18c; Leaves milestone: lean-cas-dsl-leaves 089 v1.18a."
    acceptance = "- `lake env ../bin/cas-elaborator check tests/core-transport/C16.cas tests/core-transport/C17.cas` prints `checked tests/core-transport/C16.cas` and `checked tests/core-transport/C17.cas`. The command starts no leaf.\n- `python3 scripts/check_corpus.py` exits 0.\n- `lake env lean tests/checked/IndependentCoreDerived.lean` and `lake env lean tests/checked/IndependentCoreSource.lean` exit 0 with no output, and `python3 tests/checked/IndependentCore.py` exits 0.\n- `git diff --name-only HEAD~1 -- tests` lists exactly the eight paths of this task."

## Milestone v1.18c: The independent trial
Deliverable: A report of the independent trial, with the statements about C16 and C17 passing on an unchanged kernel or with the cause of the failure and the tasks that correct it.
Inspect: open `audits/independent-trial.md`; run `just run tests/core-transport/C16.cas tests/core-transport/C17.cas`, which prints two lines that begin with `pass`, and `python3 scripts/check_frozen.py core-B`, which prints `frozen: no kernel change`.
Acceptance: just test-milestone v1.18c

### Unit 114: T184
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, scripts/milestones/v1.18c.txt, audits/independent-trial.md
Budget: 2h
- [ ] T184 id = "T184"
    order = 113
    prerequisites = ["T183", "dzackgarza/lean-cas-dsl-leaf-contracts#16:T009", "dzackgarza/lean-cas-dsl-leaves#11:T007"]
    requirements = ["FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Run the independent trial and write its report. Role: integration. Agent: weaker. Proves: new mathematics runs on the frozen kernel. Full text: [records/v1.18.md](records/v1.18.md), section T184. Formal milestone: lean-categories 010 v1.18c; Leaves milestone: lean-cas-dsl-leaves 089 v1.18b."
    acceptance = "- `python3 scripts/check_frozen.py --contract` prints `frozen: no kernel change` and `frozen: no change of the contract library`, both compared with `core-B`.\n- `just run --leaves <checkout of lean-cas-dsl-leaves 089 T006>/leaves.json tests/core-transport/C16.cas` prints `pass tests/core-transport/C16.cas`. The derived construction needs no change of the leaves.\n- `just test-file tests/core-transport/C16.cas` prints `ok tests/core-transport/C16.cas [default]` and `ok tests/core-transport/C16.cas [gap]`; the same for `C17.cas`.\n- `git diff --name-only core-B HEAD -- tests` lists the eight paths of T183 and `tests/green.txt`.\n- `just test-milestone v1.18c` prints `milestone v1.18c holds`, and after the push `just accept` ends with `result: CONSISTENT`.\n- `sed -n 2p audits/independent-trial.md` prints `result: passed`."

## Milestone v1.18d: The exit of the core
Deliverable: A release file with the final combination of revisions of the finished core and the tag `core-exit`.
Inspect: `cat releases/core-exit.toml` shows the revisions and the tags; `just audit | tail -1` prints the discharged share of the interface, which now includes the primitives of C17 if it has any; `git tag --list core-exit` prints `core-exit`.
Acceptance: just accept

### Unit 115: T172
Paths: leaves.pin, releases/core-exit.toml, releases/v1.cells, AGENTS.md
Budget: 2h
- [ ] T172 id = "T172"
    order = 114
    prerequisites = ["T184", "dzackgarza/lean-cas-dsl-leaves#11:T008", "dzackgarza/lean-cas-dsl-leaves#10:T004"]
    requirements = ["FR-003", "FR-005", "FR-009", "FR-015", "SC-007"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Record the finished core. Role: integration. Agent: frontier. Proves: the core is finished and later work starts from a named state. Full text: [records/v1.18.md](records/v1.18.md), section T172. Formal milestone: lean-categories 010 v1.18c; Leaves milestone: lean-cas-dsl-leaves 089 v1.18c."
    acceptance = "- `just accept` ends with `result: CONSISTENT`.\n- `just audit --require releases/v1.cells`, `just audit-slice` and `just tamper-audit` exit 0; the last line of the third ends with `0 succeeded`.\n- `lake env lean tests/checked/CoreCorrectness.lean` exits 0 and prints the statements of the four theorems.\n- `python3 scripts/check_frozen.py core-B` prints `frozen: no kernel change`.\n- `gh run list --commit \"$(git rev-parse 'core-exit^{commit}')\" --json conclusion --jq '.[].conclusion' | sort -u` prints `success`."

## Milestone v1.19a: The role documents of cas-dsl agree with the finished tools
Deliverable: The three documents of the roles core, test and integration, in which every command has been run and prints what its table says.
Inspect: open `docs/roles/test.md`; it says in one page how a mathematical statement is written, checked and sealed, and `just audit | tail -1` prints the discharged share of the interface before the category is added.
Acceptance: just test-ci

### Unit 116: T351
Paths: docs/roles/core.md, docs/roles/test.md, docs/roles/integration.md, AGENTS.md, frozen.tag
Budget: 2h
- [ ] T351 id = "T351"
    order = 115
    prerequisites = ["T172"]
    requirements = ["FR-015", "SC-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Run the commands of the core, test and integration role documents. Role: integration. Agent: weaker. Proves: a new agent of each role can work in this repository from one document. Full text: [records/v1.19.md](records/v1.19.md), section T351. Formal milestone: lean-categories 010 v1.18c; Leaves milestone: lean-cas-dsl-leaves 089 v1.18c."
    acceptance = "- `wc -l docs/roles/*.md` prints a number below 150 for each file.\n- The commit message lists every command of the three tables with its first output line.\n- `python3 scripts/check_frozen.py core-exit` prints `frozen: no kernel change`.\n- `just test-commit` exits 0."

## Milestone v1.19b: Fixed statements about sets with injective maps
Deliverable: Statements for the twelve items of the category, with a Lean proof of every expected value and a second computation of the finite values that does not use the formal definitions.
Inspect: open `tests/fixed/087-mono-sets/k-subsets.cas` and `tests/checked/MonoSets.lean`; a mathematician can decide each statement; `python3 tests/checked/MonoSets.py` prints the values that it finds and `all values agree`.
Acceptance: just test-ci

### Unit 117: T358
Paths: lakefile.lean, lake-manifest.json
Budget: 0.5h
- [ ] T358 id = "T358"
    order = 116
    prerequisites = ["T351", "dzackgarza/lean-categories#277:T006"]
    requirements = ["FR-015"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Set the formal revision that contains the category. Role: integration. Agent: weaker. Proves: the statements are checked against the published definitions. Full text: [records/v1.19.md](records/v1.19.md), section T358. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 089 v1.18c."
    acceptance = "- `python3 scripts/check_frozen.py core-exit` prints `frozen: no kernel change`.\n- `just test-corpus` ends with `mismatch 0`.\n- `git diff --name-only HEAD~1 -- . ':!specs'` lists the two paths of this task."

### Unit 118: T354
Paths: tests/fixed/087-mono-sets/**, tests/checked/MonoSets.lean, tests/checked/MonoSets.py, tests/expected.tsv, tests/sealed.sha256
Budget: 4h
- [ ] T354 id = "T354"
    order = 117
    prerequisites = ["T358", "dzackgarza/lean-categories#277:T006"]
    requirements = ["FR-001", "FR-002", "FR-009", "SC-009", "SC-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Seal the fixed statements about sets with injective maps. Role: test. Items: `087.injection`, `087.to-sets`, `087.core-inclusion`, `087.disjoint-union`, `087.core-triangle`, `087.cardinality`, `087.cardinality-triangle`, `087.k-subsets`, `087.k-subsets-inclusion`, `087.two-subsets-comparison`, `087.partial-inverse`, `087.count-injections`. Agent: weaker. Proves: a category gets its statements from its catalogue file before any program computes it. Full text: [records/v1.19.md](records/v1.19.md), section T354. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 092 v1.19."
    acceptance = "- `lake env ../bin/cas-elaborator parse tests/fixed/087-mono-sets/*.cas tests/fixed/087-mono-sets/refused/*.cas | grep -c '^parsed '` prints `23`.\n- `lake env ../bin/cas-elaborator check tests/fixed/087-mono-sets/*.cas | grep -c '^checked '` prints `12`.\n- `grep -c '^assert\\|^  assert' tests/fixed/087-mono-sets/*.cas | awk -F: '{s+=$2} END {print s}'` prints `96`, which is 94 true and 2 false assertions.\n- `lake env lean tests/checked/MonoSets.lean` exits 0 with no output, and `grep -c '^example' tests/checked/MonoSets.lean` prints a number of at least 107.\n- `python3 tests/checked/MonoSets.py | tail -1` prints `MonoSets.py: all values agree`.\n- `python3 scripts/check_corpus.py` prints a line that begins with `corpus:` and ends with `ok`."

## Milestone v1.19c: Generated statements about sets with injective maps
Deliverable: Twelve generated files with 135 statements about the four computed operations, and the generator that makes more of them for any seed.
Inspect: open `tests/generated/087.partial-inverse/0.cas`; in each line the value at a position can be checked by hand; `just suite-regenerate --check` reports no difference.
Acceptance: just test-ci

### Unit 119: T356
Paths: scripts/suite_generate.py, scripts/SuiteValues.lean, tests/families/087.*.family.toml, tests/generated/087.*/0.cas, tests/generated/087.*/1.cas, tests/generated/087.*/2.cas, tests/expected.tsv, tests/sealed.sha256, tests/SUITE
Budget: 3h
- [ ] T356 id = "T356"
    order = 118
    prerequisites = ["T354"]
    requirements = ["FR-001", "FR-002", "FR-009", "SC-009", "SC-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Generate statements about sets with injective maps. Role: test. Items: `087.injection`, `087.k-subsets`, `087.k-subsets-inclusion`, `087.partial-inverse`. Agent: weaker. Proves: the four computed operations are tested on inputs that their implementer has not seen. Full text: [records/v1.19.md](records/v1.19.md), section T356. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 092 v1.19."
    acceptance = "```console\n$ just suite-regenerate --check | grep -c 'differs\\|missing'\n0\n$ sha256sum tests/generated/087.*/*.cas\nff2ad0acc67563101194e3d29f0f0fe616c56adb835ee7306e6db28dd6abd817  tests/generated/087.injection/0.cas\n0776ad3c7175eaa4681cba6f27425773fc7ffc5f24d52dcf14886b15086a642d  tests/generated/087.injection/1.cas\ne591e41acf67cf299b2fcffca9d081dd37d6b2f49f2629e4ff8bb37c2088aaba  tests/generated/087.injection/2.cas\n496b9c8cb45f544170e760d5895f9e80598632c5c180e5f53726394a9849423a  tests/generated/087.k-subsets-inclusion/0.cas\n65e4dda9045948994892ecc65775438558b5417b4cc0d30f6d4c699611aece25  tests/generated/087.k-subsets-inclusion/1.cas\n228aa35657ba36b6cef444380e767b9969cd6536db3a269144031c1fe309a63e  tests/generated/087.k-subsets-inclusion/2.cas\ne18a890cae2e52aea604d59f2e217a6b6e68a25abeac0b4bf5b2bc00b08bec48  tests/generated/087.k-subsets/0.cas\nbbc63ce6eddcd3949aa68ad4d9024e9db8aa94b44c2885bd97a35ab13a3d8893  tests/generated/087.k-subsets/1.cas\n1d784289acf807a1dba30a80f55867bd5279d86cc14a7e7dd0c4f1dc1ceab986  tests/generated/087.k-subsets/2.cas\n890fe319cd955588c2cc57c85b0d435e9e97d6210d10fb62323538c0efa1c228  tests/generated/087.partial-inverse/0.cas\n05c0b636719e9467674c8886f295a707ceea740384d7bf7f938f31a775d74526  tests/generated/087.partial-inverse/1.cas\naa600d1fff30a10b1d2a1d302c456c61f9788e184684c140cd5518a2076705bb  tests/generated/087.partial-inverse/2.cas\n$ python3 scripts/check_corpus.py | grep -c 'ok$'\n1\n```\n\n- `lake env ../bin/cas-elaborator check tests/generated/087.*/*.cas | grep -c '^checked '` prints `12`.\n- `git diff --name-status HEAD~1 -- tests | grep -v '^A' | sort` lists `tests/SUITE`, `tests/expected.tsv` and `tests/sealed.sha256` only.\n- `just test-file scripts/suite_generate.py` prints a last line that begins with `suite_generate self-test:` and ends with `cases ok`."

## Milestone v1.19d: The closing audit and version 1
Deliverable: The category of sets and injective maps, added in all four repositories by a weaker model from the published documents alone, with a report of the audit and the release `v1.0`.
Inspect: open `audits/closing.md`; `just run tests/fixed/087-mono-sets/*.cas` prints ten lines that begin with `pass` and two that begin with `false`; `just audit --category cat.mono_sets | tail -1` prints how much of the category is served; `python3 scripts/check_frozen.py core-exit` prints `frozen: no kernel change`.
Acceptance: just test-milestone v1.19d

### Unit 120: T355
Paths: lakefile.lean, lake-manifest.json, leaves.pin, tests/green.txt, scripts/milestones/v1.19d.txt
Budget: 1h
- [ ] T355 id = "T355"
    order = 119
    prerequisites = ["T356", "dzackgarza/lean-cas-dsl-leaf-contracts#19:T001", "dzackgarza/lean-cas-dsl-leaves#16:T001"]
    requirements = ["FR-009", "FR-015", "SC-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Run the statements about the category on the frozen kernel. Role: integration. Items: `087.injection`, `087.to-sets`, `087.core-inclusion`, `087.disjoint-union`, `087.core-triangle`, `087.cardinality`, `087.cardinality-triangle`, `087.k-subsets`, `087.k-subsets-inclusion`, `087.two-subsets-comparison`, `087.partial-inverse`, `087.count-injections`. Agent: weaker. Proves: a category added by a weaker model runs without a change of the kernel. Full text: [records/v1.19.md](records/v1.19.md), section T355. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 092 v1.19."
    acceptance = "```console\n$ just run --separate tests/fixed/087-mono-sets/*.cas | cut -d' ' -f1 | sort | uniq -c | tr -s ' '\n 2 false\n 10 pass\n$ just run --separate tests/fixed/087-mono-sets/refused/*.cas | grep -c '^refused invalid '\n11\n$ just run --separate tests/generated/087.*/*.cas | grep -c '^pass '\n12\n$ just audit --category cat.mono_sets | grep '^  objects .* covered ' | tr -s ' '\n objects finite covered sage-sets byForm\n objects finite covered sage-sets byForm\n objects finite covered sage-sets byForm\n objects finite covered sage-sets byForm\n$ just audit --category cat.mono_sets | tail -1\nsummary: obligations 4  complete 0  partial 4  none 0  cells 8  covered 4  in-progress 0  open 4  undetermined 0  doubly-covered 0\n$ python3 scripts/check_frozen.py core-exit\nfrozen: no kernel change\n```\n\nThe four obligations are `087.injection`, `087.k-subsets`, `087.k-subsets-inclusion` and `087.partial-inverse`. Each has the residual `infinite`, which is correct: nobody claims the infinite sets. The five derived obligations of the category have one line each and are not counted.\n\n- `just test-milestone v1.19d` ends with `milestone v1.19d holds`.\n- `just accept` ends with `result: CONSISTENT`. After it `just audit --category cat.mono_sets | grep -c 'claimed-passing  *no counterexample in [1-9]'` prints `4`: each of the four claims was reached by a statement."

### Unit 121: T352
Paths: audits/closing.md
Budget: 2h
- [ ] T352 id = "T352"
    order = 120
    prerequisites = ["T355"]
    requirements = ["FR-015", "SC-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Write the report of the closing audit. Role: integration. Items: `087.injection`, `087.to-sets`, `087.core-inclusion`, `087.disjoint-union`, `087.core-triangle`, `087.cardinality`, `087.cardinality-triangle`, `087.k-subsets`, `087.k-subsets-inclusion`, `087.two-subsets-comparison`, `087.partial-inverse`, `087.count-injections`. Agent: weaker. Proves: the ecosystem can be extended by agents that did not build it. Full text: [records/v1.19.md](records/v1.19.md), section T352. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 092 v1.19."
    acceptance = "- `sed -n 2p audits/closing.md` prints `result: passed`.\n- `grep -c '^## ' audits/closing.md` prints `8`.\n- `git diff --quiet core-exit HEAD -- CasElaborator CasElaborator.lean && echo empty` prints `empty`.\n- `just accept` ends with `result: CONSISTENT`."

### Unit 122: T353
Paths: releases/v1.toml, releases/v1.cells, README.md, HISTORY.md, AGENTS.md
Budget: 2h
- [ ] T353 id = "T353"
    order = 121
    prerequisites = ["T352"]
    requirements = ["FR-009", "FR-015", "SC-008", "SC-010"]
    evidence = {"pending": "Output of the acceptance commands at the commit of this task."}
    goals = []
    description = "Publish version 1. Role: integration. Agent: frontier. Proves: version 1 is a named state that anyone can check again. Full text: [records/v1.19.md](records/v1.19.md), section T353. Formal milestone: lean-categories 014 v1.19; Leaves milestone: lean-cas-dsl-leaves 092 v1.19."
    acceptance = "- `just accept` ends with `result: CONSISTENT`.\n- `just audit --require releases/v1.cells` exits 0, and the last line of `just tamper-audit` ends with `0 succeeded`.\n- `python3 -c \"import tomllib;d=tomllib.load(open('releases/v1.toml','rb'));print(len(d['hours']))\"` prints `19`.\n- `gh run list --commit \"$(git rev-parse 'v1.0^{commit}')\" --json conclusion --jq '.[].conclusion' | sort -u` prints `success`, and `git tag --list v1.0` prints `v1.0`."

<!-- itree-task-document:v1:end -->
