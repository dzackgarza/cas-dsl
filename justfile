set dotenv-load := true

export LEAN_NUM_THREADS := "1"

[doc("List available recipes.")]
default:
    @just --list

[doc("Enforce anti-bloat caps, Expr.mdata ban, and tracked-log ban.")]
check-caps: _check-caps

[doc("Build CasElaborator in sage-research reusing prebuilt LeanCategories oleans.")]
build: _build-lean

[doc("Run fast commit-tier checks (caps, Lean no-sorry, mypy, unit tests).")]
test: check-caps _test-python
    @if [ -d CasElaborator ]; then just -f ~/ai-review-ci/justfiles/lean.just -d . lean-no-sorry; fi

[doc("Run full acceptance corpus against lean-cas-dsl-leaves inside sage-research.")]
acceptance *args: (_acceptance args)

[private]
test-commit: check-caps _test-python

[doc("Run CI quality gate.")]
test-ci: test

[private]
test-push: test-ci

[private]
_check-caps:
    #!/usr/bin/env bash
    set -euo pipefail
    feature=$(jq -er '.feature_directory' .specify/feature.json)
    doc_lines=$(( $(wc -l < "$feature/spec.md") + $(wc -l < "$feature/plan.md") ))
    if [ "$doc_lines" -gt 400 ]; then
        echo "CAP BREACH: active spec.md + plan.md = ${doc_lines} lines (limit 400)" >&2
        exit 1
    fi
    if [ -d CasElaborator ] && find CasElaborator -name '*.lean' | grep -q .; then
        lean_lines=$(find CasElaborator -name '*.lean' -exec cat {} + | wc -l)
        if [ "$lean_lines" -gt 6000 ]; then
            echo "CAP BREACH: CasElaborator = ${lean_lines} lines (limit 6000)" >&2
            exit 1
        fi
        if grep -rn 'Expr\.mdata\|\.mdata\b' CasElaborator --include='*.lean'; then
            echo "HYGIENE BREACH: Expr.mdata is banned in CasElaborator" >&2
            exit 1
        fi
    fi
    if [ -d src/cas_runtime ] && find src/cas_runtime -name '*.py' | grep -q .; then
        py_lines=$(find src/cas_runtime -name '*.py' -exec cat {} + | wc -l)
        if [ "$py_lines" -gt 2000 ]; then
            echo "CAP BREACH: cas_runtime = ${py_lines} lines (limit 2000)" >&2
            exit 1
        fi
    fi
    if git ls-files | grep -E '\.(jsonl|log)$|^timing/|^custodian/'; then
        echo "HYGIENE BREACH: tracked logs/timing/custodian artifacts are banned" >&2
        exit 1
    fi

[private]
_ensure-lake-packages:
    #!/usr/bin/env bash
    set -euo pipefail
    mkdir -p .lake
    if [ ! -L .lake/packages ] && [ ! -e .lake/packages ] && [ -d /home/dzack/.local/share/docker/volumes/sage-repos/_data/v1-integration-20261106/lean-cas-dsl/.lake/packages ]; then
        ln -s /repos/v1-integration-20261106/lean-cas-dsl/.lake/packages .lake/packages
    fi

[private]
_build-lean: _ensure-lake-packages
    #!/usr/bin/env bash
    set -euo pipefail
    export DOCKER_HOST="unix:///run/user/$(id -u)/docker.sock"
    "$HOME/bin/docker" exec sage-research bash -c 'cd /repos/cas-dsl && LEAN_NUM_THREADS=1 lake build cas-elaborator'

[private]
_test-python:
    #!/usr/bin/env bash
    set -euo pipefail
    if [ -d src/cas_runtime ] && find src/cas_runtime -name '*.py' | grep -q .; then
        uvx --from mypy --with pydantic mypy --strict src/cas_runtime
        uvx --from ruff ruff check src/cas_runtime tests/python
    fi
    if [ -d tests/python ] && find tests/python -name 'test_*.py' | grep -q .; then
        PYTHONPATH=src uvx --from pytest --with pydantic pytest -q tests/python
    fi

[private]
_acceptance *args:
    #!/usr/bin/env bash
    set -euo pipefail
    export DOCKER_HOST="unix:///run/user/$(id -u)/docker.sock"
    "$HOME/bin/docker" exec sage-research bash -c "cd /repos/cas-dsl && PYTHONPATH=/repos/cas-dsl/src /sage/.venv/bin/python3 -m pytest -q tests/python {{args}}"
