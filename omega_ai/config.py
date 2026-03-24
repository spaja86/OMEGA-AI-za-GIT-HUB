"""Configuration model for OMEGA AI."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic import BaseModel, Field, field_validator

load_dotenv()


class OmegaConfig(BaseModel):
    """Central configuration for the OMEGA AI engine."""

    github_token: str = Field(default_factory=lambda: os.environ.get("GITHUB_TOKEN", ""))
    repo_name: str = Field(default_factory=lambda: os.environ.get("GITHUB_REPOSITORY", ""))
    max_improvement_cycles: int = Field(default=10, ge=1, le=1000)
    dry_run: bool = Field(default=False)
    output_dir: Path = Field(default=Path("omega_reports"))

    @field_validator("github_token")
    @classmethod
    def token_must_not_be_empty(cls, v: str) -> str:
        if not v:
            raise ValueError(
                "github_token must be set (GITHUB_TOKEN environment variable or direct value)"
            )
        return v

    @field_validator("repo_name")
    @classmethod
    def repo_name_format(cls, v: str) -> str:
        if v and "/" not in v:
            raise ValueError("repo_name must be in 'owner/repo' format")
        return v
