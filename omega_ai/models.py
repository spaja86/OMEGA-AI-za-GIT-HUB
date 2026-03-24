"""Shared data models for OMEGA AI."""

from __future__ import annotations

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ImprovementCategory(str, Enum):
    DOCUMENTATION = "documentation"
    CODE_QUALITY = "code_quality"
    SECURITY = "security"
    CI_CD = "ci_cd"
    TESTING = "testing"
    DEPENDENCIES = "dependencies"
    REPOSITORY_HEALTH = "repository_health"


class Finding(BaseModel):
    """A single finding produced by an analyzer."""

    category: ImprovementCategory
    severity: Severity
    title: str
    description: str
    file_path: str | None = None
    line_number: int | None = None
    suggested_fix: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)


class ImprovementResult(BaseModel):
    """Result of applying one improvement action."""

    category: ImprovementCategory
    title: str
    description: str
    applied: bool = False
    dry_run: bool = False
    details: str = ""
    error: str | None = None
