"""CI/CD improver – creates GitHub Actions workflows."""

from __future__ import annotations

from omega_ai.improvers.base import BaseImprover
from omega_ai.models import Finding, ImprovementCategory, ImprovementResult

_CI_WORKFLOW_PYTHON = """\
name: CI

on:
  push:
    branches: ["main", "master"]
  pull_request:
    branches: ["main", "master"]

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.10", "3.11", "3.12"]

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
          cache: "pip"

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install -r requirements-dev.txt

      - name: Lint with flake8
        run: flake8 . --max-line-length=100

      - name: Check formatting with black
        run: black --check .

      - name: Run tests
        run: pytest --cov --cov-report=xml

      - name: Upload coverage
        uses: codecov/codecov-action@v4
        with:
          files: coverage.xml
        continue-on-error: true
"""

_OMEGA_AI_WORKFLOW = """\
name: OMEGA AI – Repository Improvement

on:
  schedule:
    # Run every Monday at 06:00 UTC
    - cron: "0 6 * * 1"
  workflow_dispatch:
    inputs:
      dry_run:
        description: "Dry run (no changes committed)"
        required: false
        default: "true"
        type: boolean

permissions:
  contents: write
  issues: write
  pull-requests: write

jobs:
  improve:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: "pip"

      - name: Install OMEGA AI
        run: |
          python -m pip install --upgrade pip
          pip install -e .

      - name: Run OMEGA AI
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          GITHUB_REPOSITORY: ${{ github.repository }}
        run: |
          omega-ai run \\
            --repo "$GITHUB_REPOSITORY" \\
            ${{ inputs.dry_run == 'true' && '--dry-run' || '' }}
"""


class CICDImprover(BaseImprover):
    """Creates CI/CD workflow files."""

    name = "ci_cd"

    def improve(self, findings: list[Finding]) -> list[ImprovementResult]:
        results: list[ImprovementResult] = []
        ci_findings = [f for f in findings if f.category == ImprovementCategory.CI_CD]

        for finding in ci_findings:
            if "CI" in finding.title or "workflow" in finding.title.lower():
                results.append(self._create_ci_workflow())
                results.append(self._create_omega_workflow())
                break

        return results

    def _create_ci_workflow(self) -> ImprovementResult:
        applied = self._commit_file(
            ".github/workflows/ci.yml",
            _CI_WORKFLOW_PYTHON,
            "ci: add Python CI workflow [OMEGA AI]",
        )
        return ImprovementResult(
            category=ImprovementCategory.CI_CD,
            title="Create CI workflow",
            description="Added .github/workflows/ci.yml for automated testing.",
            applied=applied,
            dry_run=self.dry_run,
            details=_CI_WORKFLOW_PYTHON if self.dry_run else "",
        )

    def _create_omega_workflow(self) -> ImprovementResult:
        applied = self._commit_file(
            ".github/workflows/omega_ai.yml",
            _OMEGA_AI_WORKFLOW,
            "ci: add OMEGA AI improvement workflow [OMEGA AI]",
        )
        return ImprovementResult(
            category=ImprovementCategory.CI_CD,
            title="Create OMEGA AI workflow",
            description="Added .github/workflows/omega_ai.yml for automated improvements.",
            applied=applied,
            dry_run=self.dry_run,
            details=_OMEGA_AI_WORKFLOW if self.dry_run else "",
        )
