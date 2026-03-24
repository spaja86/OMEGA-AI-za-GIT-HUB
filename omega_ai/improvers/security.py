"""Security improver."""

from __future__ import annotations

from omega_ai.improvers.base import BaseImprover
from omega_ai.models import Finding, ImprovementCategory, ImprovementResult

_DEPENDABOT_TEMPLATE = """\
version: 2
updates:
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"
    open-pull-requests-limit: 10

  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
    open-pull-requests-limit: 10
"""

_SECURITY_POLICY_TEMPLATE = """\
# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| latest  | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability, **please do not open a public issue**.

Instead, please email the maintainers directly or use GitHub's
[private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing/privately-reporting-a-security-vulnerability).

We aim to respond within **48 hours** and release a fix within **7 days** for critical issues.
"""  # noqa: E501


class SecurityImprover(BaseImprover):
    """Creates security configuration files."""

    name = "security"

    def improve(self, findings: list[Finding]) -> list[ImprovementResult]:
        results: list[ImprovementResult] = []
        security_findings = [
            f for f in findings if f.category == ImprovementCategory.SECURITY
        ]

        for finding in security_findings:
            if "Dependabot" in finding.title:
                results.append(self._create_dependabot())
            elif "SECURITY" in finding.title:
                results.append(self._create_security_policy())

        return results

    def _create_dependabot(self) -> ImprovementResult:
        applied = self._commit_file(
            ".github/dependabot.yml",
            _DEPENDABOT_TEMPLATE,
            "security: add Dependabot configuration [OMEGA AI]",
        )
        return ImprovementResult(
            category=ImprovementCategory.SECURITY,
            title="Create Dependabot configuration",
            description="Added .github/dependabot.yml for automated dependency updates.",
            applied=applied,
            dry_run=self.dry_run,
            details=_DEPENDABOT_TEMPLATE if self.dry_run else "",
        )

    def _create_security_policy(self) -> ImprovementResult:
        applied = self._commit_file(
            "SECURITY.md",
            _SECURITY_POLICY_TEMPLATE,
            "security: add SECURITY.md policy [OMEGA AI]",
        )
        return ImprovementResult(
            category=ImprovementCategory.SECURITY,
            title="Create SECURITY.md",
            description="Added SECURITY.md with vulnerability reporting guidelines.",
            applied=applied,
            dry_run=self.dry_run,
            details=_SECURITY_POLICY_TEMPLATE if self.dry_run else "",
        )
