"""Report generation utilities."""

from __future__ import annotations

from datetime import datetime, timezone

from omega_ai.models import ImprovementResult


def generate_markdown_report(results: list[ImprovementResult], repo_name: str) -> str:
    """Generate a Markdown summary report of improvement results."""
    now = datetime.now(tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    applied = [r for r in results if r.applied]
    skipped = [r for r in results if not r.applied]

    lines = [
        "# OMEGA AI Improvement Report",
        "",
        f"**Repository:** `{repo_name}`  ",
        f"**Generated:** {now}  ",
        f"**Total improvements:** {len(results)} ({len(applied)} applied, {len(skipped)} skipped)",
        "",
        "## Applied Improvements",
        "",
    ]

    if applied:
        for r in applied:
            prefix = "*(dry run)*" if r.dry_run else ""
            lines.append(f"- **[{r.category.value}]** {r.title} {prefix}")
            lines.append(f"  {r.description}")
    else:
        lines.append("_No improvements applied._")

    lines += ["", "## Skipped / Failed", ""]
    if skipped:
        for r in skipped:
            error_note = f" – Error: {r.error}" if r.error else ""
            lines.append(f"- **[{r.category.value}]** {r.title}{error_note}")
    else:
        lines.append("_None._")

    return "\n".join(lines)
