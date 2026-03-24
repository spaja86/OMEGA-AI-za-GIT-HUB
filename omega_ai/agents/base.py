"""Base agent."""

from __future__ import annotations

from abc import ABC, abstractmethod

from github import Github, Repository

from omega_ai.config import OmegaConfig
from omega_ai.models import ImprovementResult


class BaseAgent(ABC):
    """Abstract base class for OMEGA AI agents."""

    def __init__(self, config: OmegaConfig) -> None:
        self.config = config
        self._client = Github(config.github_token)
        self._repo: Repository.Repository | None = None

    @property
    def repo(self) -> Repository.Repository:
        if self._repo is None:
            self._repo = self._client.get_repo(self.config.repo_name)
        return self._repo

    @abstractmethod
    def run(self) -> list[ImprovementResult]:
        """Execute the agent and return improvement results."""
