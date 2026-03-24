"""Tests for OmegaConfig."""

import pytest

from omega_ai.config import OmegaConfig


def test_config_valid() -> None:
    cfg = OmegaConfig(github_token="ghp_test", repo_name="owner/repo")
    assert cfg.github_token == "ghp_test"
    assert cfg.repo_name == "owner/repo"
    assert cfg.max_improvement_cycles == 10
    assert cfg.dry_run is False


def test_config_empty_token_raises() -> None:
    with pytest.raises(Exception, match="github_token"):
        OmegaConfig(github_token="", repo_name="owner/repo")


def test_config_bad_repo_format_raises() -> None:
    with pytest.raises(Exception, match="owner/repo"):
        OmegaConfig(github_token="ghp_test", repo_name="noslash")


def test_config_dry_run() -> None:
    cfg = OmegaConfig(github_token="ghp_test", repo_name="owner/repo", dry_run=True)
    assert cfg.dry_run is True


def test_config_max_cycles_bounds() -> None:
    with pytest.raises(Exception):
        OmegaConfig(github_token="ghp_test", repo_name="owner/repo", max_improvement_cycles=0)
