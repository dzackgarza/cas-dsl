"""Public source checks on disposable, unregistered edits."""

import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def project(tmp_path: Path) -> Path:
    shutil.copy(ROOT / "justfile", tmp_path)
    shutil.copytree(ROOT / "scripts", tmp_path / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
    return tmp_path


def check(project: Path, recipe: str, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["just", recipe, *args], cwd=project, text=True, capture_output=True, timeout=5, check=False
    )


def test_one_working_source_with_quoted_delimiters(project: Path) -> None:
    (project / "other.cas").write_text("assert (\n")
    edit = project / "new edit.cas"
    edit.write_text(
        'test sums.card "quote \\" ) -- [":\n'
        'let «set (A» := { "}", "--", "[" } -- ]\n'
        "assert |(\n  «set (A»\n)| = 3\n"
    )
    passed = check(project, "lint-file", edit.name)
    assert passed.returncode == 0, passed.stdout + passed.stderr
    assert "new edit.cas" in passed.stdout
    edit.write_text("assert |(\n  {0, 1]\n)| = 2\n")
    failed = check(project, "lint-file", edit.name)
    assert failed.returncode == 1
    assert "new edit.cas:2:8:" in failed.stderr
    assert "expected }" in failed.stderr


@pytest.mark.parametrize(
    ("source", "message"),
    [
        (b"-- only a comment\n", "no source tokens"),
        (b"assert )", "unexpected )"),
        (b"assert F(\n", "unclosed ("),
        (b'let x := "a\\\"', "unterminated string"),
        ("let «X".encode(), "unterminated quoted identifier"),
        ("let X»".encode(), "unexpected »"),
        (b"\xff", "UTF-8"),
    ],
)
def test_source_error(project: Path, source: bytes, message: str) -> None:
    (project / "bad.cas").write_bytes(source)
    result = check(project, "lint-file", "bad.cas")
    assert result.returncode == 1
    assert "bad.cas:" in result.stderr and message in result.stderr


def test_literal_selection_and_no_parser(project: Path) -> None:
    for name in ("first.cas", "second.cas", "*.cas", "not.cas.txt"):
        (project / name).write_text("assert 1 = 1\n")
    (project / "outside.cas").symlink_to(ROOT / "justfile")
    for recipe in ("check-file", "lint-file"):
        for name in (".", "absent.cas", "*.cas", "outside.cas", "not.cas.txt"):
            result = check(project, recipe, name)
            assert result.returncode == 2, (recipe, name, result)
            assert "not prepared" not in result.stderr
        assert check(project, recipe, "first.cas", "second.cas").returncode != 0
    result = check(project, "check-file", "first.cas")
    assert result.returncode == 2
    assert "cas-elaborator is not prepared" in result.stderr
    assert not (project / ".lake").exists()
