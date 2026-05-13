"""
Command-line interface for AI CLI Insights.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Optional

import click
from rich.console import Console

from ai_cli_insights import __version__
from ai_cli_insights.analyzer import CLIAnalyzer
from ai_cli_insights.models import AnalyticsReport
from ai_cli_insights.reporter import ReportGenerator, generate_demo_report

console = Console()


@click.group()
@click.version_option(version=__version__, prog_name="ai-cli-insights")
def main():
    """
    🔍 AI CLI Insights - Analyze your AI assistant command line usage patterns.
    
    Discover how you interact with Claude Code, Gemini CLI, GitHub Copilot CLI,
    and other AI coding assistants to optimize your productivity.
    
    \b
    Examples:
        aicli analyze              # Analyze all discovered logs
        aicli analyze --demo       # Show demo with sample data
        aicli analyze --path ~/.claude/history.json
        aicli export --format markdown --output report.md
        aicli summary              # Quick summary
    """
    pass


@main.command()
@click.option(
    "--path", "-p",
    type=click.Path(exists=False, path_type=Path),
    help="Path to a specific log file or directory to analyze.",
)
@click.option(
    "--demo",
    is_flag=True,
    help="Show demo report with sample data.",
)
@click.option(
    "--json", "-j",
    "output_json",
    is_flag=True,
    help="Output results as JSON.",
)
@click.option(
    "--no-chart",
    is_flag=True,
    help="Skip hourly activity chart.",
)
def analyze(path: Optional[Path], demo: bool, output_json: bool, no_chart: bool):
    """
    Analyze AI CLI usage and display insights.
    
    Scans default log locations for Claude Code, Gemini CLI, and other
    AI assistant logs, then generates comprehensive usage analytics.
    """
    if demo:
        report = generate_demo_report()
    else:
        analyzer = CLIAnalyzer(log_path=path)
        report = analyzer.analyze()
    
    if output_json:
        console.print_json(data=report.to_dict())
    else:
        generator = ReportGenerator(report)
        generator.print_summary()
        generator.print_tool_usage()
        generator.print_patterns()
        if not no_chart:
            generator.print_hourly_chart()
        generator.print_daily_activity()
        generator.print_recommendations()


@main.command()
@click.option(
    "--path", "-p",
    type=click.Path(exists=False, path_type=Path),
    help="Path to a specific log file or directory.",
)
def summary(path: Optional[Path]):
    """
    Display a quick summary of AI CLI usage.
    
    Shows total sessions, commands, and files modified across all
    detected AI assistant logs.
    """
    analyzer = CLIAnalyzer(log_path=path)
    summary_data = analyzer.get_summary()
    
    if "message" in summary_data:
        console.print(f"[yellow]{summary_data['message']}[/yellow]")
        console.print("\n[dim]Try using --demo flag to see sample data, or start using AI CLI tools![/dim]")
        return
    
    console.print("\n[bold blue]📊 AI CLI Usage Summary[/bold blue]\n")
    console.print(f"  Sessions: [cyan]{summary_data['total_sessions']}[/cyan]")
    console.print(f"  Commands: [cyan]{summary_data['total_commands']}[/cyan]")
    console.print(f"  Files Modified: [cyan]{summary_data['total_files_modified']}[/cyan]")
    console.print(f"  Providers: [cyan]{', '.join(summary_data['providers_used'])}[/cyan]")
    console.print(f"  First Session: [dim]{summary_data['first_session']}[/dim]")
    console.print(f"  Last Session: [dim]{summary_data['last_session']}[/dim]")


@main.command()
@click.option(
    "--format", "-f",
    type=click.Choice(["json", "markdown"]),
    default="markdown",
    help="Output format (default: markdown).",
)
@click.option(
    "--output", "-o",
    type=click.Path(path_type=Path),
    default=None,
    help="Output file path (default: ai-cli-report.{format}).",
)
@click.option(
    "--path", "-p",
    type=click.Path(exists=False, path_type=Path),
    help="Path to a specific log file or directory.",
)
@click.option(
    "--demo",
    is_flag=True,
    help="Export demo report with sample data.",
)
def export(format: str, output: Optional[Path], path: Optional[Path], demo: bool):
    """
    Export analytics report to a file.
    
    Generates a comprehensive report in JSON or Markdown format
    that can be shared or archived.
    """
    if demo:
        report = generate_demo_report()
    else:
        analyzer = CLIAnalyzer(log_path=path)
        report = analyzer.analyze()
    
    if output is None:
        output = Path(f"ai-cli-report.{format}")
    
    generator = ReportGenerator(report)
    
    if format == "json":
        generator.export_json(output)
    else:
        generator.export_markdown(output)
    
    console.print(f"[green]✓[/green] Report exported to: [cyan]{output}[/cyan]")


@main.command()
@click.option(
    "--path", "-p",
    type=click.Path(exists=False, path_type=Path),
    help="Path to a specific log file or directory.",
)
def discover(path: Optional[Path]):
    """
    Discover AI CLI log files on your system.
    
    Scans default locations for Claude Code, Gemini CLI, and other
    AI assistant log files.
    """
    from ai_cli_insights.parsers import ClaudeCodeParser, GeminiCLIParser
    
    parsers = [
        ClaudeCodeParser(path),
        GeminiCLIParser(path),
    ]
    
    console.print("\n[bold]🔍 Discovering AI CLI Log Files[/bold]\n")
    
    total_found = 0
    
    for parser in parsers:
        console.print(f"[bold cyan]{parser.provider.value}[/bold cyan]")
        
        if path:
            logs = parser.discover_logs(path)
        else:
            logs = parser.discover_logs()
        
        if logs:
            for log_file in logs:
                size = log_file.stat().st_size if log_file.exists() else 0
                console.print(f"  [green]✓[/green] {log_file} ({size:,} bytes)")
            total_found += len(logs)
        else:
            console.print("  [dim]No log files found[/dim]")
        
        # Show default locations
        console.print("  [dim]Default locations:[/dim]")
        for loc in parser.default_log_locations[:3]:
            exists = "✓" if loc.exists() else "✗"
            console.print(f"    [{ 'green' if loc.exists() else 'red' }]{exists}[/{ 'green' if loc.exists() else 'red' }] {loc}")
        console.print()
    
    console.print(f"[bold]Total log files found: {total_found}[/bold]")


@main.command()
def providers():
    """
    List supported AI CLI providers.
    
    Shows all AI coding assistants that AI CLI Insights can analyze.
    """
    from ai_cli_insights.models import AIProvider
    
    console.print("\n[bold]🤖 Supported AI CLI Providers[/bold]\n")
    
    providers_info = {
        AIProvider.CLAUDE_CODE: ("Claude Code", "Anthropic's AI coding assistant CLI"),
        AIProvider.GEMINI_CLI: ("Gemini CLI", "Google's AI assistant for terminal"),
        AIProvider.COPILOT_CLI: ("GitHub Copilot CLI", "GitHub's AI coding agent for terminal"),
        AIProvider.CURSOR: ("Cursor", "AI-powered code editor"),
        AIProvider.CODEX: ("Codex", "OpenAI's code generation model"),
        AIProvider.UNKNOWN: ("Unknown", "Generic AI assistant logs"),
    }
    
    for provider in AIProvider:
        name, desc = providers_info.get(provider, (provider.value, ""))
        console.print(f"  [cyan]{name}[/cyan] - [dim]{desc}[/dim]")


if __name__ == "__main__":
    main()
