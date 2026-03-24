"""Base class for all OMEGA AI analyzers."""

from __future__ import annotations

from abc import ABC, abstractmethod

from github import Repository

from omega_ai.models import Finding


class BaseAnalyzer(ABC):
    """Abstract base class for repository analyzers."""

    name: str = "base"

    def __init__(self, repo: Repository.Repository) -> None:
        self.repo = repo

    @abstractmethod
    def analyze(self) -> list[Finding]:
        """Run analysis and return a list of findings."""
