"""Repository health analyzer."""

from __future__ import annotations

from omega_ai.analyzers.base import BaseAnalyzer
from omega_ai.models import Finding, ImprovementCategory, Severity


class RepositoryHealthAnalyzer(BaseAnalyzer):
    """Checks general repository health indicators."""

    name = "repository_health"

    def analyze(self) -> list[Finding]:
        findings: list[Finding] = []
        findings.extend(self._check_description())
        findings.extend(self._check_topics())
        findings.extend(self._check_branch_protection())
        findings.extend(self._check_issues_enabled())
        return findings

    def _check_description(self) -> list[Finding]:
        if not self.repo.description:
            return [
                Finding(
                    category=ImprovementCategory.REPOSITORY_HEALTH,
                    severity=Severity.LOW,
                    title="Missing repository description",
                    description="The repository has no description set.",
                    suggested_fix="Add a short description in the repository settings.",
                )
            ]
        return []

    def _check_topics(self) -> list[Finding]:
        try:
            topics = self.repo.get_topics()
        except Exception:
            topics = []
        if not topics:
            return [
                Finding(
                    category=ImprovementCategory.REPOSITORY_HEALTH,
                    severity=Severity.LOW,
                    title="No repository topics",
                    description="Topics improve discoverability on GitHub.",
                    suggested_fix="Add relevant topics in the repository settings.",
                )
            ]
        return []

    def _check_branch_protection(self) -> list[Finding]:
        try:
            default_branch = self.repo.default_branch
            branch = self.repo.get_branch(default_branch)
            if not branch.protected:
                return [
                    Finding(
                        category=ImprovementCategory.REPOSITORY_HEALTH,
                        severity=Severity.HIGH,
                        title=f"Default branch '{default_branch}' is not protected",
                        description="Branch protection prevents force-pushes and requires reviews.",
                        suggested_fix=(
                            f"Enable branch protection rules for '{default_branch}' "
                            "in Settings → Branches."
                        ),
                    )
                ]
        except Exception:
            pass
        return []

    def _check_issues_enabled(self) -> list[Finding]:
        if not self.repo.has_issues:
            return [
                Finding(
                    category=ImprovementCategory.REPOSITORY_HEALTH,
                    severity=Severity.MEDIUM,
                    title="Issues are disabled",
                    description="GitHub Issues help track bugs and feature requests.",
                    suggested_fix="Enable Issues in the repository settings.",
                )
            ]
        return []
