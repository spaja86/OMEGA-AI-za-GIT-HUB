"""Base class for all OMEGA AI improvers."""

from __future__ import annotations

from abc import ABC, abstractmethod

from github import Repository

from omega_ai.models import Finding, ImprovementResult


class BaseImprover(ABC):
    """Abstract base class for repository improvers."""

    name: str = "base"

    def __init__(self, repo: Repository.Repository, dry_run: bool = False) -> None:
        self.repo = repo
        self.dry_run = dry_run

    @abstractmethod
    def improve(self, findings: list[Finding]) -> list[ImprovementResult]:
        """Apply improvements for the given findings and return results."""

    def _commit_file(
        self,
        path: str,
        content: str,
        commit_message: str,
    ) -> bool:
        """Create or update a file in the repository. Returns True on success."""
        if self.dry_run:
            return True
        try:
            existing = self.repo.get_contents(path)
            self.repo.update_file(
                path,
                commit_message,
                content,
                existing.sha,  # type: ignore[union-attr]
            )
        except Exception:
            try:
                self.repo.create_file(path, commit_message, content)
            except Exception:
                return False
        return True
