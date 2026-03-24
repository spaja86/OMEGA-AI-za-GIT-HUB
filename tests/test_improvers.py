"""Tests for improvers using mocked GitHub objects."""

from __future__ import annotations

from unittest.mock import MagicMock

from omega_ai.improvers.documentation import DocumentationImprover
from omega_ai.improvers.security import SecurityImprover
from omega_ai.models import Finding, ImprovementCategory, Severity


def _make_finding(category: ImprovementCategory, title: str) -> Finding:
    return Finding(
        category=category,
        severity=Severity.MEDIUM,
        title=title,
        description="Test finding",
    )


def _make_repo() -> MagicMock:
    repo = MagicMock()
    repo.name = "test-repo"
    repo.full_name = "owner/test-repo"
    repo.description = "A test repo"
    repo.get_contents.side_effect = Exception("404")
    repo.create_file.return_value = MagicMock()
    return repo


class TestDocumentationImprover:
    def test_creates_readme_on_dry_run(self) -> None:
        repo = _make_repo()
        findings = [_make_finding(ImprovementCategory.DOCUMENTATION, "Missing README")]
        improver = DocumentationImprover(repo, dry_run=True)
        results = improver.improve(findings)
        assert any(r.title == "Create README.md" for r in results)
        # Dry run: file should not be committed
        repo.create_file.assert_not_called()

    def test_creates_contributing_on_dry_run(self) -> None:
        repo = _make_repo()
        findings = [_make_finding(ImprovementCategory.DOCUMENTATION, "Missing CONTRIBUTING guide")]
        improver = DocumentationImprover(repo, dry_run=True)
        results = improver.improve(findings)
        assert any("CONTRIBUTING" in r.title for r in results)
        repo.create_file.assert_not_called()

    def test_commits_readme_when_not_dry_run(self) -> None:
        repo = _make_repo()
        findings = [_make_finding(ImprovementCategory.DOCUMENTATION, "Missing README")]
        improver = DocumentationImprover(repo, dry_run=False)
        results = improver.improve(findings)
        assert any(r.applied for r in results)
        repo.create_file.assert_called_once()


class TestSecurityImprover:
    def test_creates_dependabot_dry_run(self) -> None:
        repo = _make_repo()
        findings = [_make_finding(ImprovementCategory.SECURITY, "Dependabot not configured")]
        improver = SecurityImprover(repo, dry_run=True)
        results = improver.improve(findings)
        assert any("Dependabot" in r.title for r in results)
        repo.create_file.assert_not_called()

    def test_creates_security_policy_dry_run(self) -> None:
        repo = _make_repo()
        findings = [_make_finding(ImprovementCategory.SECURITY, "Missing SECURITY.md")]
        improver = SecurityImprover(repo, dry_run=True)
        results = improver.improve(findings)
        assert any("SECURITY" in r.title for r in results)
        repo.create_file.assert_not_called()

    def test_commits_security_policy_when_not_dry_run(self) -> None:
        repo = _make_repo()
        findings = [_make_finding(ImprovementCategory.SECURITY, "Missing SECURITY.md")]
        improver = SecurityImprover(repo, dry_run=False)
        results = improver.improve(findings)
        assert any(r.applied for r in results)
        repo.create_file.assert_called_once()
