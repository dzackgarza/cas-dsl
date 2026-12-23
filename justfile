set dotenv-load := true

export LEAN_NUM_THREADS := "1"

[doc("List available recipes.")]
[private]
default:
    @just --list

[doc("Enforce anti-bloat caps, Expr.mdata ban, and tracked-log ban.")]
[private]
check-caps: _check-caps

[doc("Validate version links, dependency projection, task records, the derived task view and retained negative controls.")]
[private]
check-projections: _check-projections

[doc("Verify the committed formal projection against the pinned lean-categories checkout.")]
[private]
verify-version-projection FORMAL_CHECKOUT:
    #!/usr/bin/env bash
    set -euo pipefail
    python3 scripts/check_version_links.py --formal-checkout "{{FORMAL_CHECKOUT}}"

[doc("Regenerate the committed formal projection from the pinned lean-categories checkout.")]
[private]
refresh-version-projection FORMAL_CHECKOUT:
    #!/usr/bin/env bash
    set -euo pipefail
    python3 scripts/check_version_links.py --formal-checkout "{{FORMAL_CHECKOUT}}" --write-projection

[doc("Build CasElaborator in sage-research reusing prebuilt LeanCategories oleans.")]
[private]
build: _build-lean

[doc("Check source limits and Lean no-sorry policy; not mathematical acceptance.")]
[private]
test: check-caps check-projections
    @if [ -d CasElaborator ]; then just -f ~/ai-review-ci/justfiles/lean.just -d . lean-no-sorry; fi

[private]
test-commit: check-caps check-projections

[doc("Run source checks.")]
[private]
test-ci: test

[private]
test-push: test-ci

[private]
_check-projections:
    #!/usr/bin/env bash
    set -euo pipefail
    python3 scripts/check_version_links.py
    python3 scripts/check_version_links.py --self-test
    python3 scripts/check_core_dependencies.py --check-svg
    python3 scripts/check_core_dependencies.py --self-test
    python3 scripts/check_task_document.py
    python3 scripts/check_task_document.py --self-test
    uv run --script scripts/sage_inventory_consolidate.py check
    uv run --script scripts/sage_classification_consolidate.py check
    if [ -n "${FORMAL_CATEGORIES_CHECKOUT:-}" ]; then
        python3 scripts/check_version_links.py --formal-checkout "$FORMAL_CATEGORIES_CHECKOUT"
    fi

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
    if git ls-files | grep -E '\.(jsonl|log)$|^timing/|^custodian/'; then
        echo "HYGIENE BREACH: tracked logs/timing/custodian artifacts are banned" >&2
        exit 1
    fi

[private]
_build-lean:
    #!/usr/bin/env bash
    set -euo pipefail
    export DOCKER_HOST="unix:///run/user/$(id -u)/docker.sock"
    "$HOME/bin/docker" exec sage-research bash -c 'cd /repos/cas-dsl && LEAN_NUM_THREADS=1 lake build cas-elaborator'

[doc("Install or refresh the OpenMath OS worker tools.")]
[private]
setup-openmath-os:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -e "$HOME/ai/.git" ]]; then
        git clone --depth 1 --single-branch --branch main https://github.com/dzackgarza/ai.git "$HOME/ai"
    else
        git -C "$HOME/ai" pull --ff-only
    fi
    REPO="$HOME/ai" just -f "$HOME/ai/justfile" setup-openmath-os
