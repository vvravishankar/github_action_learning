"""Local tests for main.py and validate_json.py.

Run from the repository root:   python -m pytest -v

The scripts open JSON files with relative paths, so every test runs from the
repository root via the `repo_root` fixture.
"""

import json
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import main  # noqa: E402
import validate_json  # noqa: E402


@pytest.fixture
def repo_root(monkeypatch):
    monkeypatch.chdir(ROOT)


def test_config_matches_schema(repo_root):
    assert validate_json.validate_json("config.json", "schema.json") is True


def test_environments_match_schema(repo_root):
    assert validate_json.validate_json("environments.json", "environment_schema.json") is True


def test_invalid_json_fails(repo_root, tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"project_name": "x"}))  # missing version + jobs
    assert validate_json.validate_json(str(bad), "schema.json") is False


@pytest.mark.parametrize("env", ["DEV", "qa", "Prod"])
def test_main_accepts_valid_environments(repo_root, env, capsys):
    main.parse_json(env)
    assert f"Environment: {env.upper()}" in capsys.readouterr().out


def test_main_rejects_unknown_environment(repo_root):
    with pytest.raises(SystemExit) as exc:
        main.parse_json("STAGING")
    assert exc.value.code == 1
