"""Documentation improver."""

from __future__ import annotations

from omega_ai.improvers.base import BaseImprover
from omega_ai.models import Finding, ImprovementCategory, ImprovementResult

_README_TEMPLATE = """\
# {repo_name}

> {description}

## Installation

```bash
# Clone the repository
git clone https://github.com/{full_name}.git
cd {repo_name}

# Install dependencies
pip install -r requirements.txt
```

## Usage

```python
# Example usage
```

## Contributing

Pull requests are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

## License

See [LICENSE](LICENSE) for details.
"""

_CONTRIBUTING_TEMPLATE = """\
# Contributing to {repo_name}

Thank you for your interest in contributing! Here's how to get started.

## Getting Started

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/my-feature`)
3. Commit your changes (`git commit -m 'Add my feature'`)
4. Push to the branch (`git push origin feature/my-feature`)
5. Open a Pull Request

## Code Style

- Keep commits small and focused
- Write clear commit messages
- Add tests for new functionality

## Reporting Issues

Please use the GitHub Issues tracker to report bugs or request features.
"""


class DocumentationImprover(BaseImprover):
    """Creates or improves documentation files."""

    name = "documentation"

    def improve(self, findings: list[Finding]) -> list[ImprovementResult]:
        results: list[ImprovementResult] = []
        doc_findings = [
            f for f in findings if f.category == ImprovementCategory.DOCUMENTATION
        ]

        for finding in doc_findings:
            if "README" in finding.title:
                results.append(self._create_readme())
            elif "CONTRIBUTING" in finding.title:
                results.append(self._create_contributing())

        return results

    def _create_readme(self) -> ImprovementResult:
        repo_name = self.repo.name
        full_name = self.repo.full_name
        description = self.repo.description or "An awesome project."
        content = _README_TEMPLATE.format(
            repo_name=repo_name,
            full_name=full_name,
            description=description,
        )
        applied = self._commit_file(
            "README.md",
            content,
            "docs: create comprehensive README [OMEGA AI]",
        )
        return ImprovementResult(
            category=ImprovementCategory.DOCUMENTATION,
            title="Create README.md",
            description="Generated a comprehensive README.md template.",
            applied=applied,
            dry_run=self.dry_run,
            details=content if self.dry_run else "",
        )

    def _create_contributing(self) -> ImprovementResult:
        content = _CONTRIBUTING_TEMPLATE.format(repo_name=self.repo.name)
        applied = self._commit_file(
            "CONTRIBUTING.md",
            content,
            "docs: add CONTRIBUTING guide [OMEGA AI]",
        )
        return ImprovementResult(
            category=ImprovementCategory.DOCUMENTATION,
            title="Create CONTRIBUTING.md",
            description="Generated a CONTRIBUTING.md guide.",
            applied=applied,
            dry_run=self.dry_run,
            details=content if self.dry_run else "",
        )
