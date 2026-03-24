"""OMEGA AI engine – drives the improvement loop."""

from __future__ import annotations

import json

from rich.console import Console
from rich.table import Table

from omega_ai.agents.improvement_agent import ImprovementAgent
from omega_ai.config import OmegaConfig
from omega_ai.models import ImprovementResult

console = Console()


class OmegaEngine:
    """
    Runs the OMEGA AI improvement loop for a given number of cycles.

    Each cycle:
    1. Spins up an ImprovementAgent.
    2. Collects findings.
    3. Applies improvements.
    4. Persists the report.

    The loop stops early when no improvements are applied in a cycle.
    """

    def __init__(self, config: OmegaConfig) -> None:
        self.config = config

    def run(self) -> None:
        console.rule("[bold cyan]OMEGA AI – Starting improvement engine[/bold cyan]")
        console.print(f"  Repository : [green]{self.config.repo_name}[/green]")
        console.print(f"  Max cycles : [yellow]{self.config.max_improvement_cycles}[/yellow]")
        console.print(f"  Dry run    : [yellow]{self.config.dry_run}[/yellow]")
        console.print()

        all_results: list[ImprovementResult] = []

        for cycle in range(1, self.config.max_improvement_cycles + 1):
            console.rule(f"[bold]Cycle {cycle}[/bold]")
            agent = ImprovementAgent(self.config)
            results = agent.run()

            if not results:
                console.print("[green]No improvements needed – repository is optimal![/green]")
                break

            all_results.extend(results)
            self._print_results(results)

            applied = [r for r in results if r.applied]
            if not applied:
                console.print(
                    "[yellow]No improvements were applied in this cycle – stopping.[/yellow]"
                )
                break

        self._save_report(all_results)
        console.rule("[bold cyan]OMEGA AI – Done[/bold cyan]")

    def _print_results(self, results: list[ImprovementResult]) -> None:
        table = Table(title="Improvement Results", show_lines=True)
        table.add_column("Category", style="cyan")
        table.add_column("Title", style="bold")
        table.add_column("Applied", justify="center")
        table.add_column("Dry Run", justify="center")

        for r in results:
            applied_str = "[green]✔[/green]" if r.applied else "[red]✘[/red]"
            dry_str = "[yellow]✔[/yellow]" if r.dry_run else ""
            table.add_row(r.category.value, r.title, applied_str, dry_str)

        console.print(table)

    def _save_report(self, results: list[ImprovementResult]) -> None:
        output_dir = self.config.output_dir
        output_dir.mkdir(parents=True, exist_ok=True)
        report_path = output_dir / "omega_report.json"
        data = [r.model_dump() for r in results]
        report_path.write_text(json.dumps(data, indent=2, default=str))
        console.print(f"\n[dim]Report saved to {report_path}[/dim]")
