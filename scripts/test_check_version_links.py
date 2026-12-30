"""Read the pinned formal authority from a CAS Git hook."""
import subprocess

import pytest

from check_version_links import FORMAL_PATH, FORMAL_ROWS_PATH, FORMAL_TOOL_PATH, formal_projection


def test_formal_projection_checks_the_owners_index(tmp_path, monkeypatch):
    for name in subprocess.check_output(["git", "rev-parse", "--local-env-vars"], text=True).splitlines():
        monkeypatch.delenv(name, raising=False)
    root = tmp_path / "formal"
    subprocess.run(["git", "init", "-q", root], check=True)
    for path in (FORMAL_PATH, FORMAL_ROWS_PATH, FORMAL_TOOL_PATH):
        source = root / path
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text("Sets\n")
    (root / FORMAL_TOOL_PATH).write_text(
        """print('{"T004":{"rows":["001-sets-A01"],"anchor":"sets","domain":"Sets"}}')\n"""
    )
    subprocess.run(["git", "add", "."], cwd=root, check=True)
    subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                    "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null",
                    "commit", "-qm", "Formal sources"], cwd=root, check=True)
    pin = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    monkeypatch.setenv("GIT_INDEX_FILE", str(tmp_path / "caller.index"))
    assert formal_projection(root)["formal_revision"] == pin
    (root / FORMAL_ROWS_PATH).write_text("Orders\n")
    with pytest.raises(ValueError, match="uncommitted changes"):
        formal_projection(root)
