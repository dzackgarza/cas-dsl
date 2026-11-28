"""Slice 1 end-to-end TDD suite: Sets, Cardinals, Rings, C6 ambiguity, and rollback."""

from __future__ import annotations

import time
from pathlib import Path

import pytest

from cas_runtime import CasRuntimeError, CasSession

LEAVES_MANIFEST = Path("/repos/lean-cas-dsl-leaves/leaves.json")


@pytest.fixture(scope="module")
def warm_session() -> CasSession:
    session = CasSession(leaves_manifest=LEAVES_MANIFEST)
    session.run_cell("assert |Fin(1)| = 1\nassert |ℤ/2| = 2")
    yield session
    session.close()


def test_card_z4_cubed_and_warm_latency(warm_session: CasSession) -> None:
    t0 = time.perf_counter()
    result = warm_session.run_cell(
        "let X := (ℤ/4)^3\n"
        "assert |X| = 64\n"
        "assert |(ℤ/7)^1| = 7\n"
        "assert |(ℤ/5)^0| = 1\n"
        "assert |ℤ| = ℵ₀\n"
        "assert |ℕ| = ℵ₀"
    )
    elapsed = time.perf_counter() - t0
    assert result.passed == 5
    assert elapsed < 2.0


def test_ring_arithmetic_integers_and_zmod(warm_session: CasSession) -> None:
    result = warm_session.run_cell(
        "assert 2 · 3 = 6\n"
        "assert 2 + 3 = 5\n"
        "assert 2 + 3 = 0 in ℤ/5\n"
        "assert 2 · 3 = 1 in ℤ/5\n"
        "assert -2 = 3 in ℤ/5\n"
        "assert 2 - 3 = 4 in ℤ/5\n"
        "assert 3 · (4 + 5) = 3 · 4 + 3 · 5 in ℤ/7"
    )
    assert result.passed == 7


def test_constructor_functor_composition_and_persistence(warm_session: CasSession) -> None:
    warm_session.run_cell("let A := Fin(2) × ℤ/3")
    result = warm_session.run_cell(
        "assert |A| = 6\n"
        "assert |A × A| = 36\n"
        "assert A.is_finite()\n"
        "assert ℤ.is_finite() = false"
    )
    assert result.passed == 4


def test_no_implementation_with_empty_manifest(tmp_path: Path, warm_session: CasSession) -> None:
    empty_manifest = tmp_path / "empty_leaves.json"
    empty_manifest.write_text('{"backends": [], "registrations": []}\n')
    with CasSession(
        leaves_manifest=empty_manifest,
        shared_elaborator=warm_session.elaborator,
    ) as empty_session:
        with pytest.raises(CasRuntimeError) as exc_info:
            empty_session.run_cell("assert |(ℤ/4)^3| = 64")
        assert exc_info.value.stratum == "no_implementation"


def test_implemented_query_positive_and_negative(tmp_path: Path, warm_session: CasSession) -> None:
    res = warm_session.run_cell("assert implemented |Fin(3)|")
    assert res.passed == 1

    empty_manifest = tmp_path / "empty_leaves.json"
    empty_manifest.write_text('{"backends": [], "registrations": []}\n')
    with CasSession(
        leaves_manifest=empty_manifest,
        shared_elaborator=warm_session.elaborator,
    ) as empty_session:
        with pytest.raises(CasRuntimeError) as exc_info:
            empty_session.run_cell("assert implemented |Fin(3)|")
        assert exc_info.value.stratum == "assertion_failed"


def test_c6_ambiguous_route_refusal(warm_session: CasSession) -> None:
    with pytest.raises(CasRuntimeError) as exc_info:
        warm_session.check_unagreed_diamond_probe()
    assert exc_info.value.stratum == "ambiguous_route"


def test_cell_rollback_preserves_prior_bindings(warm_session: CasSession) -> None:
    warm_session.run_cell("let KeepMe := Fin(3)")
    with pytest.raises(CasRuntimeError) as exc_info:
        warm_session.run_cell(
            "let RolledBack := Fin(5)\n"
            "assert |KeepMe| = 99"
        )
    assert exc_info.value.stratum == "assertion_failed"

    res = warm_session.run_cell("assert |KeepMe| = 3")
    assert res.passed == 1

    with pytest.raises(CasRuntimeError) as unbound_exc:
        warm_session.run_cell("assert |RolledBack| = 5")
    assert unbound_exc.value.stratum == "elaboration"
