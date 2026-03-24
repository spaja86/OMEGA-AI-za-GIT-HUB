"""Tests for data models."""

from omega_ai.models import Finding, ImprovementCategory, ImprovementResult, Severity


def test_finding_creation() -> None:
    f = Finding(
        category=ImprovementCategory.DOCUMENTATION,
        severity=Severity.HIGH,
        title="Missing README",
        description="No README found.",
    )
    assert f.category == ImprovementCategory.DOCUMENTATION
    assert f.severity == Severity.HIGH
    assert f.title == "Missing README"
    assert f.suggested_fix is None


def test_finding_with_fix() -> None:
    f = Finding(
        category=ImprovementCategory.SECURITY,
        severity=Severity.MEDIUM,
        title="No Dependabot",
        description="Dependabot not configured.",
        suggested_fix="Add .github/dependabot.yml",
    )
    assert f.suggested_fix == "Add .github/dependabot.yml"


def test_improvement_result_defaults() -> None:
    r = ImprovementResult(
        category=ImprovementCategory.CI_CD,
        title="Add CI workflow",
        description="Created ci.yml",
    )
    assert r.applied is False
    assert r.dry_run is False
    assert r.error is None


def test_improvement_result_applied() -> None:
    r = ImprovementResult(
        category=ImprovementCategory.CI_CD,
        title="Add CI workflow",
        description="Created ci.yml",
        applied=True,
        dry_run=True,
    )
    assert r.applied is True
    assert r.dry_run is True
