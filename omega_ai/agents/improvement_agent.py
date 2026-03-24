"""Improvement agent – orchestrates analysis and improvement cycles."""

from __future__ import annotations

from omega_ai.agents.base import BaseAgent
from omega_ai.analyzers import DocumentationAnalyzer, RepositoryHealthAnalyzer, SecurityAnalyzer
from omega_ai.config import OmegaConfig
from omega_ai.improvers import CICDImprover, DocumentationImprover, SecurityImprover
from omega_ai.models import Finding, ImprovementResult


class ImprovementAgent(BaseAgent):
    """
    Orchestrates one full improve cycle:
    1. Run all analyzers to collect findings.
    2. Run all improvers on those findings.
    3. Return the list of improvement results.
    """

    def __init__(self, config: OmegaConfig) -> None:
        super().__init__(config)

    def _collect_findings(self) -> list[Finding]:
        analyzers = [
            DocumentationAnalyzer(self.repo),
            RepositoryHealthAnalyzer(self.repo),
            SecurityAnalyzer(self.repo),
        ]
        findings: list[Finding] = []
        for analyzer in analyzers:
            findings.extend(analyzer.analyze())
        return findings

    def _apply_improvements(self, findings: list[Finding]) -> list[ImprovementResult]:
        improvers = [
            DocumentationImprover(self.repo, dry_run=self.config.dry_run),
            SecurityImprover(self.repo, dry_run=self.config.dry_run),
            CICDImprover(self.repo, dry_run=self.config.dry_run),
        ]
        results: list[ImprovementResult] = []
        for improver in improvers:
            results.extend(improver.improve(findings))
        return results

    def run(self) -> list[ImprovementResult]:
        """Run one improvement cycle and return results."""
        findings = self._collect_findings()
        return self._apply_improvements(findings)
