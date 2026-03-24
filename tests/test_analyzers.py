"""Tests for analyzers using mocked GitHub objects."""

from __future__ import annotations

from unittest.mock import MagicMock

from omega_ai.analyzers.documentation import DocumentationAnalyzer
from omega_ai.analyzers.repository_health import RepositoryHealthAnalyzer
from omega_ai.analyzers.security import SecurityAnalyzer


def _make_repo(**kwargs) -> MagicMock:
    repo = MagicMock()
    repo.name = kwargs.get("name", "test-repo")
    repo.full_name = kwargs.get("full_name", "owner/test-repo")
    repo.description = kwargs.get("description", "A test repository")
    repo.has_issues = kwargs.get("has_issues", True)
    repo.default_branch = kwargs.get("default_branch", "main")
    return repo


class TestDocumentationAnalyzer:
    def test_missing_readme_produces_finding(self) -> None:
        repo = _make_repo()
        # get_contents raises to simulate missing files
        repo.get_contents.side_effect = Exception("404")
        analyzer = DocumentationAnalyzer(repo)
        findings = analyzer.analyze()
        titles = [f.title for f in findings]
        assert "Missing README" in titles

    def test_missing_license_produces_finding(self) -> None:
        repo = _make_repo()
        repo.get_contents.side_effect = Exception("404")
        analyzer = DocumentationAnalyzer(repo)
        findings = analyzer.analyze()
        titles = [f.title for f in findings]
        assert "Missing LICENSE" in titles

    def test_short_readme_produces_finding(self) -> None:
        repo = _make_repo()
        # Simulate root listing returning readme.md
        content_mock = MagicMock()
        content_mock.name = "README.md"
        repo.get_contents.return_value = [content_mock]

        readme_mock = MagicMock()
        readme_mock.decoded_content = b"Short"
        repo.get_readme.return_value = readme_mock

        analyzer = DocumentationAnalyzer(repo)
        findings = analyzer.analyze()
        titles = [f.title for f in findings]
        assert "README is too short" in titles

    def test_no_findings_for_good_readme(self) -> None:
        repo = _make_repo()
        content_mock = MagicMock()
        content_mock.name = "README.md"
        license_mock = MagicMock()
        license_mock.name = "LICENSE"
        contributing_mock = MagicMock()
        contributing_mock.name = "CONTRIBUTING.md"
        repo.get_contents.return_value = [content_mock, license_mock, contributing_mock]

        readme_mock = MagicMock()
        long_content = (
            "# My Project\n\n"
            "## Installation\n\nRun pip install.\n\n"
            "## Usage\n\nImport the module.\n\n"
            "## License\n\nMIT\n"
        ) * 5
        readme_mock.decoded_content = long_content.encode()
        repo.get_readme.return_value = readme_mock

        analyzer = DocumentationAnalyzer(repo)
        findings = analyzer.analyze()
        assert findings == []


class TestRepositoryHealthAnalyzer:
    def test_missing_description_produces_finding(self) -> None:
        repo = _make_repo(description=None)
        repo.get_topics.return_value = ["python", "ai"]
        branch_mock = MagicMock()
        branch_mock.protected = True
        repo.get_branch.return_value = branch_mock

        analyzer = RepositoryHealthAnalyzer(repo)
        findings = analyzer.analyze()
        titles = [f.title for f in findings]
        assert "Missing repository description" in titles

    def test_unprotected_branch_produces_finding(self) -> None:
        repo = _make_repo()
        repo.get_topics.return_value = ["python"]
        branch_mock = MagicMock()
        branch_mock.protected = False
        repo.get_branch.return_value = branch_mock

        analyzer = RepositoryHealthAnalyzer(repo)
        findings = analyzer.analyze()
        titles = [f.title for f in findings]
        assert any("not protected" in t for t in titles)

    def test_healthy_repo_no_findings(self) -> None:
        repo = _make_repo()
        repo.get_topics.return_value = ["python", "ai"]
        branch_mock = MagicMock()
        branch_mock.protected = True
        repo.get_branch.return_value = branch_mock

        analyzer = RepositoryHealthAnalyzer(repo)
        findings = analyzer.analyze()
        assert findings == []


class TestSecurityAnalyzer:
    def test_missing_dependabot_produces_finding(self) -> None:
        repo = _make_repo()
        repo.get_contents.side_effect = Exception("404")
        analyzer = SecurityAnalyzer(repo)
        findings = analyzer.analyze()
        titles = [f.title for f in findings]
        assert "Dependabot not configured" in titles

    def test_missing_security_policy_produces_finding(self) -> None:
        repo = _make_repo()
        repo.get_contents.side_effect = Exception("404")
        analyzer = SecurityAnalyzer(repo)
        findings = analyzer.analyze()
        titles = [f.title for f in findings]
        assert "Missing SECURITY.md" in titles

    def test_all_security_files_present_no_findings(self) -> None:
        repo = _make_repo()
        repo.get_contents.return_value = MagicMock()  # file exists
        analyzer = SecurityAnalyzer(repo)
        findings = analyzer.analyze()
        assert findings == []
