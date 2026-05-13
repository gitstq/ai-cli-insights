"""Tests for AI CLI Insights."""

from ai_cli_insights.models import AIProvider, CommandType, SessionStats, ToolUsage, UsagePattern
from ai_cli_insights.analyzer import CLIAnalyzer
from ai_cli_insights.reporter import ReportGenerator, generate_demo_report


def test_provider_enum():
    """Test AIProvider enum values."""
    assert AIProvider.CLAUDE_CODE.value == "claude-code"
    assert AIProvider.GEMINI_CLI.value == "gemini-cli"


def test_command_type_enum():
    """Test CommandType enum values."""
    assert CommandType.CODE_GENERATION.value == "code_generation"
    assert CommandType.DEBUGGING.value == "debugging"


def test_tool_usage_dataclass():
    """Test ToolUsage dataclass."""
    usage = ToolUsage(
        provider=AIProvider.CLAUDE_CODE,
        total_sessions=10,
        total_commands=50,
    )
    assert usage.provider == AIProvider.CLAUDE_CODE
    assert usage.total_sessions == 10
    assert usage.total_commands == 50


def test_usage_pattern_dataclass():
    """Test UsagePattern dataclass."""
    pattern = UsagePattern(
        pattern_type="test_pattern",
        description="Test description",
        frequency=10,
        confidence=0.8,
    )
    assert pattern.pattern_type == "test_pattern"
    assert pattern.confidence == 0.8


def test_demo_report():
    """Test demo report generation."""
    report = generate_demo_report()
    assert report.total_sessions > 0
    assert report.total_commands > 0
    assert len(report.tool_usage) > 0
    assert len(report.patterns) > 0


def test_report_to_dict():
    """Test report serialization."""
    report = generate_demo_report()
    data = report.to_dict()
    assert "total_sessions" in data
    assert "tool_usage" in data
    assert "patterns" in data


def test_analyzer_empty():
    """Test analyzer with no data."""
    analyzer = CLIAnalyzer()
    # Should not crash even with no data
    summary = analyzer.get_summary()
    assert "message" in summary or "total_sessions" in summary


def test_report_generator():
    """Test report generator."""
    report = generate_demo_report()
    generator = ReportGenerator(report)
    # Should not crash when generating reports
    generator.print_summary()
    generator.print_tool_usage()
    generator.print_patterns()
