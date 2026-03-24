"""Documentation quality analyzer."""

from __future__ import annotations

from github import Repository

from omega_ai.analyzers.base import BaseAnalyzer
from omega_ai.models import Finding, ImprovementCategory, Severity

_README_NAMES = {"readme.md", "readme.rst", "readme.txt", "readme"}
_CONTRIBUTING_NAMES = {"contributing.md", "contributing.rst"}
_LICENSE_NAMES = {"license", "license.md", "license.txt"}


class DocumentationAnalyzer(BaseAnalyzer):
    """Checks that the repository has complete documentation."""

    name = "documentation"

    def __init__(self, repo: Repository.Repository) -> None:
        super().__init__(repo)
        self._root_files: set[str] = set()

    def _load_root_files(self) -> None:
        try:
            contents = self.repo.get_contents("")
            if isinstance(contents, list):
                self._root_files = {c.name.lower() for c in contents}
            else:
                self._root_files = {contents.name.lower()}
        except Exception:
            self._root_files = set()

    def analyze(self) -> list[Finding]:
        self._load_root_files()
        findings: list[Finding] = []

        if not self._root_files & _README_NAMES:
            findings.append(
                Finding(
                    category=ImprovementCategory.DOCUMENTATION,
                    severity=Severity.HIGH,
                    title="Missing README",
                    description=(
                        "No README file found. A README is the primary entry point for "
                        "anyone visiting the repository."
                    ),
                    suggested_fix=(
                        "Create a README.md with project description, installation "
                        "instructions, usage examples, and contribution guidelines."
                    ),
                )
            )
        else:
            findings.extend(self._check_readme_quality())

        if not self._root_files & _CONTRIBUTING_NAMES:
            findings.append(
                Finding(
                    category=ImprovementCategory.DOCUMENTATION,
                    severity=Severity.MEDIUM,
                    title="Missing CONTRIBUTING guide",
                    description="No CONTRIBUTING file found.",
                    suggested_fix="Add a CONTRIBUTING.md explaining how to contribute.",
                )
            )

        if not self._root_files & _LICENSE_NAMES:
            findings.append(
                Finding(
                    category=ImprovementCategory.DOCUMENTATION,
                    severity=Severity.HIGH,
                    title="Missing LICENSE",
                    description="No LICENSE file found. Repositories without a license are "
                    "legally all-rights-reserved by default.",
                    suggested_fix="Add a LICENSE file (MIT, Apache-2.0, etc.).",
                )
            )

        return findings

    def _check_readme_quality(self) -> list[Finding]:
        findings: list[Finding] = []
        try:
            readme = self.repo.get_readme()
            content = readme.decoded_content.decode("utf-8", errors="replace")
        except Exception:
            return findings

        if len(content) < 200:
            findings.append(
                Finding(
                    category=ImprovementCategory.DOCUMENTATION,
                    severity=Severity.MEDIUM,
                    title="README is too short",
                    description=(
                        f"README contains only {len(content)} characters. "
                        "It should include description, installation steps, and usage."
                    ),
                    suggested_fix="Expand the README with detailed documentation.",
                )
            )

        required_sections = ["installation", "usage", "license"]
        lower_content = content.lower()
        for section in required_sections:
            if section not in lower_content:
                findings.append(
                    Finding(
                        category=ImprovementCategory.DOCUMENTATION,
                        severity=Severity.LOW,
                        title=f"README missing '{section}' section",
                        description=f"The README does not contain a '{section}' section.",
                        suggested_fix=f"Add a '## {section.title()}' section to the README.",
                    )
                )

        return findings
