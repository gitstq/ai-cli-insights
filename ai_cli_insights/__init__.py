"""
AI CLI Insights - Analyze your AI assistant command line usage patterns.

A powerful tool to analyze and visualize how you interact with AI coding assistants
like Claude Code, Gemini CLI, GitHub Copilot CLI, and more.
"""

__version__ = "1.0.0"
__author__ = "gitstq"
__license__ = "MIT"

from ai_cli_insights.analyzer import CLIAnalyzer
from ai_cli_insights.models import SessionStats, ToolUsage, UsagePattern
from ai_cli_insights.reporter import ReportGenerator

__all__ = [
    "CLIAnalyzer",
    "SessionStats", 
    "ToolUsage",
    "UsagePattern",
    "ReportGenerator",
]
