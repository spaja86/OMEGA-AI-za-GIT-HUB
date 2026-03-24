"""CLI entry point for OMEGA AI."""

from __future__ import annotations

import sys

import click
from rich.console import Console

from omega_ai.config import OmegaConfig
from omega_ai.engine import OmegaEngine

console = Console()


@click.group()
def main() -> None:
    """OMEGA AI – autonomously improve GitHub repositories to the maximum."""


@main.command()
@click.option("--repo", required=True, envvar="GITHUB_REPOSITORY", help="owner/repo to improve")
@click.option(
    "--token",
    envvar="GITHUB_TOKEN",
    required=True,
    help="GitHub personal access token",
)
@click.option("--cycles", default=10, show_default=True, help="Maximum improvement cycles")
@click.option("--dry-run", is_flag=True, default=False, help="Analyse only, no commits")
def run(repo: str, token: str, cycles: int, dry_run: bool) -> None:
    """Run the OMEGA AI improvement engine on a repository."""
    try:
        config = OmegaConfig(
            github_token=token,
            repo_name=repo,
            max_improvement_cycles=cycles,
            dry_run=dry_run,
        )
    except Exception as exc:
        console.print(f"[red]Configuration error:[/red] {exc}")
        sys.exit(1)

    engine = OmegaEngine(config)
    engine.run()


@main.command()
@click.option("--repo", required=True, envvar="GITHUB_REPOSITORY", help="owner/repo to analyze")
@click.option(
    "--token",
    envvar="GITHUB_TOKEN",
    required=True,
    help="GitHub personal access token",
)
def analyze(repo: str, token: str) -> None:
    """Analyze a repository and report findings (no changes made)."""
    from github import Github

    from omega_ai.analyzers import DocumentationAnalyzer, RepositoryHealthAnalyzer, SecurityAnalyzer

    gh = Github(token)
    gh_repo = gh.get_repo(repo)

    analyzers = [
        DocumentationAnalyzer(gh_repo),
        RepositoryHealthAnalyzer(gh_repo),
        SecurityAnalyzer(gh_repo),
    ]

    findings = []
    for analyzer in analyzers:
        findings.extend(analyzer.analyze())

    if not findings:
        console.print("[green]Repository looks great – no issues found![/green]")
        return

    for finding in findings:
        color = {
            "critical": "bold red",
            "high": "red",
            "medium": "yellow",
            "low": "blue",
        }.get(finding.severity.value, "white")
        console.print(
            f"[{color}][{finding.severity.value.upper()}][/{color}] "
            f"[bold]{finding.title}[/bold] ({finding.category.value})"
        )
        console.print(f"  {finding.description}")
        if finding.suggested_fix:
            console.print(f"  [dim]Fix:[/dim] {finding.suggested_fix}")
        console.print()
