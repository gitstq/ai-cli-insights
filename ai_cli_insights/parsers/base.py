"""
Base parser interface for AI CLI log files.
"""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import List, Optional

from ai_cli_insights.models import AIProvider, SessionStats


class BaseParser(ABC):
    """Abstract base class for AI CLI log parsers."""

    def __init__(self, log_path: Optional[Path] = None):
        """Initialize parser with optional log path."""
        self.log_path = log_path

    @property
    @abstractmethod
    def provider(self) -> AIProvider:
        """Return the AI provider this parser handles."""
        pass

    @property
    @abstractmethod
    def log_file_patterns(self) -> List[str]:
        """Return patterns for log file discovery."""
        pass

    @property
    @abstractmethod
    def default_log_locations(self) -> List[Path]:
        """Return default log file locations for this provider."""
        pass

    @abstractmethod
    def parse(self, content: str) -> List[SessionStats]:
        """Parse log content and return session statistics."""
        pass

    def discover_logs(self, base_path: Optional[Path] = None) -> List[Path]:
        """Discover log files in default locations."""
        discovered = []
        search_paths = self.default_log_locations if base_path is None else [base_path]
        
        for search_path in search_paths:
            if search_path.exists() and search_path.is_file():
                discovered.append(search_path)
            elif search_path.exists() and search_path.is_dir():
                for pattern in self.log_file_patterns:
                    discovered.extend(search_path.glob(pattern))
        
        return list(set(discovered))

    def parse_file(self, file_path: Path) -> List[SessionStats]:
        """Parse a single log file."""
        try:
            content = file_path.read_text(encoding="utf-8", errors="ignore")
            return self.parse(content)
        except Exception as e:
            print(f"Error parsing {file_path}: {e}")
            return []

    def parse_all(self) -> List[SessionStats]:
        """Parse all discovered log files."""
        all_sessions = []
        for log_file in self.discover_logs():
            all_sessions.extend(self.parse_file(log_file))
        return all_sessions
