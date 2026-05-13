"""
Data models for AI CLI Insights.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional


class AIProvider(Enum):
    """Supported AI CLI providers."""
    CLAUDE_CODE = "claude-code"
    GEMINI_CLI = "gemini-cli"
    COPILOT_CLI = "copilot-cli"
    CURSOR = "cursor"
    CODEX = "codex"
    UNKNOWN = "unknown"


class CommandType(Enum):
    """Types of commands sent to AI assistants."""
    CODE_GENERATION = "code_generation"
    CODE_REVIEW = "code_review"
    DEBUGGING = "debugging"
    REFACTORING = "refactoring"
    DOCUMENTATION = "documentation"
    EXPLANATION = "explanation"
    FILE_OPERATION = "file_operation"
    TERMINAL_COMMAND = "terminal_command"
    UNKNOWN = "unknown"


@dataclass
class ToolUsage:
    """Usage statistics for a specific AI tool."""
    provider: AIProvider
    total_sessions: int = 0
    total_commands: int = 0
    total_tokens_used: int = 0
    total_files_modified: int = 0
    avg_session_duration: float = 0.0
    most_used_commands: Dict[str, int] = field(default_factory=dict)
    peak_usage_hours: List[int] = field(default_factory=list)
    first_used: Optional[datetime] = None
    last_used: Optional[datetime] = None

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            "provider": self.provider.value,
            "total_sessions": self.total_sessions,
            "total_commands": self.total_commands,
            "total_tokens_used": self.total_tokens_used,
            "total_files_modified": self.total_files_modified,
            "avg_session_duration": self.avg_session_duration,
            "most_used_commands": self.most_used_commands,
            "peak_usage_hours": self.peak_usage_hours,
            "first_used": self.first_used.isoformat() if self.first_used else None,
            "last_used": self.last_used.isoformat() if self.last_used else None,
        }


@dataclass
class SessionStats:
    """Statistics for a single CLI session."""
    session_id: str
    provider: AIProvider
    start_time: datetime
    end_time: Optional[datetime] = None
    commands: List[Dict] = field(default_factory=list)
    files_created: List[str] = field(default_factory=list)
    files_modified: List[str] = field(default_factory=list)
    tokens_used: int = 0
    success_rate: float = 1.0
    command_types: Dict[CommandType, int] = field(default_factory=dict)

    @property
    def duration_seconds(self) -> float:
        """Calculate session duration in seconds."""
        if self.end_time:
            return (self.end_time - self.start_time).total_seconds()
        return 0.0

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            "session_id": self.session_id,
            "provider": self.provider.value,
            "start_time": self.start_time.isoformat(),
            "end_time": self.end_time.isoformat() if self.end_time else None,
            "commands": self.commands,
            "files_created": self.files_created,
            "files_modified": self.files_modified,
            "tokens_used": self.tokens_used,
            "success_rate": self.success_rate,
            "command_types": {k.value: v for k, v in self.command_types.items()},
            "duration_seconds": self.duration_seconds,
        }


@dataclass
class UsagePattern:
    """Identified usage patterns and insights."""
    pattern_type: str
    description: str
    frequency: int
    confidence: float
    recommendations: List[str] = field(default_factory=list)
    related_commands: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            "pattern_type": self.pattern_type,
            "description": self.description,
            "frequency": self.frequency,
            "confidence": self.confidence,
            "recommendations": self.recommendations,
            "related_commands": self.related_commands,
        }


@dataclass
class AnalyticsReport:
    """Complete analytics report."""
    generated_at: datetime
    total_sessions: int
    total_commands: int
    total_tokens: int
    total_files_modified: int
    tool_usage: Dict[AIProvider, ToolUsage]
    patterns: List[UsagePattern]
    daily_activity: Dict[str, int]
    hourly_distribution: Dict[int, int]
    top_projects: List[Dict]
    efficiency_score: float
    recommendations: List[str]

    def to_dict(self) -> dict:
        """Convert to dictionary for serialization."""
        return {
            "generated_at": self.generated_at.isoformat(),
            "total_sessions": self.total_sessions,
            "total_commands": self.total_commands,
            "total_tokens": self.total_tokens,
            "total_files_modified": self.total_files_modified,
            "tool_usage": {k.value: v.to_dict() for k, v in self.tool_usage.items()},
            "patterns": [p.to_dict() for p in self.patterns],
            "daily_activity": self.daily_activity,
            "hourly_distribution": self.hourly_distribution,
            "top_projects": self.top_projects,
            "efficiency_score": self.efficiency_score,
            "recommendations": self.recommendations,
        }
