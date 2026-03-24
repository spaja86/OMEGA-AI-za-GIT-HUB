"""Security analyzer."""

from __future__ import annotations

from omega_ai.analyzers.base import BaseAnalyzer
from omega_ai.models import Finding, ImprovementCategory, Severity

_SENSITIVE_PATTERNS = [
    "password",
    "passwd",
    "secret",
    "api_key",
    "apikey",
    "access_token",
    "private_key",
]

_SECURITY_FILES = {".github/dependabot.yml", ".github/dependabot.yaml"}
_CODEQL_WORKFLOW = ".github/workflows/codeql.yml"


class SecurityAnalyzer(BaseAnalyzer):
    """Checks for common security issues in the repository."""

    name = "security"

    def analyze(self) -> list[Finding]:
        findings: list[Finding] = []
        findings.extend(self._check_dependabot())
        findings.extend(self._check_codeql())
        findings.extend(self._check_security_policy())
        return findings

    def _check_dependabot(self) -> list[Finding]:
        for path in _SECURITY_FILES:
            try:
                self.repo.get_contents(path)
                return []
            except Exception:
                continue
        return [
            Finding(
                category=ImprovementCategory.SECURITY,
                severity=Severity.MEDIUM,
                title="Dependabot not configured",
                description=(
                    "No Dependabot configuration found. Dependabot automatically "
                    "opens pull requests to keep dependencies up to date."
                ),
                suggested_fix=(
                    "Create .github/dependabot.yml with appropriate update schedules."
                ),
            )
        ]

    def _check_codeql(self) -> list[Finding]:
        try:
            self.repo.get_contents(_CODEQL_WORKFLOW)
            return []
        except Exception:
            pass
        return [
            Finding(
                category=ImprovementCategory.SECURITY,
                severity=Severity.MEDIUM,
                title="CodeQL analysis not configured",
                description="CodeQL can automatically detect security vulnerabilities in code.",
                suggested_fix="Add a CodeQL workflow via GitHub Security → Code scanning.",
            )
        ]

    def _check_security_policy(self) -> list[Finding]:
        try:
            self.repo.get_contents("SECURITY.md")
            return []
        except Exception:
            pass
        return [
            Finding(
                category=ImprovementCategory.SECURITY,
                severity=Severity.MEDIUM,
                title="Missing SECURITY.md",
                description="No security policy found. A SECURITY.md tells users how to report "
                "vulnerabilities responsibly.",
                suggested_fix="Create a SECURITY.md with a responsible disclosure policy.",
            )
        ]
