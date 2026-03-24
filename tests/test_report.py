"""Tests for the report utility."""

from omega_ai.models import ImprovementCategory, ImprovementResult
from omega_ai.utils.report import generate_markdown_report


def _result(title: str, applied: bool = True, dry_run: bool = False) -> ImprovementResult:
    return ImprovementResult(
        category=ImprovementCategory.DOCUMENTATION,
        title=title,
        description="desc",
        applied=applied,
        dry_run=dry_run,
    )


def test_report_contains_repo_name() -> None:
    results = [_result("Create README")]
    report = generate_markdown_report(results, "owner/repo")
    assert "owner/repo" in report


def test_report_applied_section() -> None:
    results = [_result("Create README", applied=True)]
    report = generate_markdown_report(results, "owner/repo")
    assert "Create README" in report
    assert "Applied Improvements" in report


def test_report_skipped_section() -> None:
    results = [_result("Create README", applied=False)]
    report = generate_markdown_report(results, "owner/repo")
    assert "Skipped" in report


def test_report_dry_run_label() -> None:
    results = [_result("Create README", applied=True, dry_run=True)]
    report = generate_markdown_report(results, "owner/repo")
    assert "dry run" in report.lower()


def test_report_empty_results() -> None:
    report = generate_markdown_report([], "owner/repo")
    assert "0" in report
