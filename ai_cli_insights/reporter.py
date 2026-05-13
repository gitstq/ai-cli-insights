"""
Report generator for AI CLI Insights.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, BarColumn, TextColumn
from rich.table import Table
from rich.text import Text

from ai_cli_insights.models import AnalyticsReport, AIProvider, UsagePattern


class ReportGenerator:
    """Generate visual reports from analytics data."""

    def __init__(self, report: AnalyticsReport):
        """Initialize with analytics report."""
        self.report = report
        self.console = Console()

    def print_summary(self) -> None:
        """Print a summary panel."""
        summary_text = Text()
        summary_text.append("📊 AI CLI Usage Summary\n\n")
        summary_text.append(f"Sessions: {self.report.total_sessions}  ")
        summary_text.append(f"Commands: {self.report.total_commands}  ")
        summary_text.append(f"Files Modified: {self.report.total_files_modified}  ")
        summary_text.append(f"Tokens Used: {self._format_number(self.report.total_tokens)}\n\n")
        summary_text.append(f"Efficiency Score: ")
        
        score = self.report.efficiency_score
        if score >= 80:
            summary_text.append(f"🌟 {score:.1f}/100", style="bold green")
        elif score >= 50:
            summary_text.append(f"⚡ {score:.1f}/100", style="bold yellow")
        else:
            summary_text.append(f"📈 {score:.1f}/100", style="bold red")
        
        self.console.print(Panel(
            summary_text,
            title="[bold blue]AI CLI Insights[/bold blue]",
            border_style="blue",
        ))

    def print_tool_usage(self) -> None:
        """Print tool usage table."""
        if not self.report.tool_usage:
            self.console.print("[yellow]No tool usage data available.[/yellow]")
            return
        
        table = Table(title="🔧 Tool Usage Statistics", show_header=True, header_style="bold magenta")
        table.add_column("Provider", style="cyan")
        table.add_column("Sessions", justify="right")
        table.add_column("Commands", justify="right")
        table.add_column("Files", justify="right")
        table.add_column("Avg Duration", justify="right")
        table.add_column("Peak Hours", justify="right")
        
        for provider, usage in self.report.tool_usage.items():
            peak_hours = ", ".join(f"{h}:00" for h in usage.peak_usage_hours[:3])
            table.add_row(
                provider.value,
                str(usage.total_sessions),
                str(usage.total_commands),
                str(usage.total_files_modified),
                f"{usage.avg_session_duration/60:.1f} min",
                peak_hours or "N/A",
            )
        
        self.console.print(table)

    def print_patterns(self) -> None:
        """Print detected patterns."""
        if not self.report.patterns:
            self.console.print("[yellow]No patterns detected yet.[/yellow]")
            return
        
        self.console.print("\n[bold]🔍 Detected Usage Patterns[/bold]\n")
        
        for i, pattern in enumerate(self.report.patterns, 1):
            confidence_color = "green" if pattern.confidence >= 0.8 else "yellow" if pattern.confidence >= 0.6 else "red"
            
            pattern_text = Text()
            pattern_text.append(f"{i}. {pattern.description}\n")
            pattern_text.append(f"   Frequency: {pattern.frequency}  ")
            pattern_text.append(f"Confidence: ", style="dim")
            pattern_text.append(f"{pattern.confidence:.0%}", style=confidence_color)
            
            self.console.print(Panel(
                pattern_text,
                title=f"[bold]{pattern.pattern_type}[/bold]",
                border_style="dim",
            ))

    def print_recommendations(self) -> None:
        """Print recommendations."""
        if not self.report.recommendations:
            return
        
        self.console.print("\n[bold]💡 Recommendations[/bold]\n")
        
        for i, rec in enumerate(self.report.recommendations, 1):
            self.console.print(f"  {i}. {rec}")

    def print_hourly_chart(self) -> None:
        """Print a simple hourly activity chart."""
        if not self.report.hourly_distribution:
            return
        
        self.console.print("\n[bold]📅 Hourly Activity Distribution[/bold]\n")
        
        max_count = max(self.report.hourly_distribution.values()) if self.report.hourly_distribution else 1
        
        for hour in range(24):
            count = self.report.hourly_distribution.get(hour, 0)
            bar_length = int((count / max_count) * 30) if max_count > 0 else 0
            bar = "█" * bar_length
            
            # Color based on time of day
            if 6 <= hour < 12:
                color = "yellow"
            elif 12 <= hour < 18:
                color = "green"
            elif 18 <= hour < 22:
                color = "blue"
            else:
                color = "dim"
            
            self.console.print(f"  {hour:02d}:00 [{color}]{bar}[/{color}] {count}")

    def print_daily_activity(self, limit: int = 14) -> None:
        """Print daily activity summary."""
        if not self.report.daily_activity:
            return
        
        self.console.print(f"\n[bold]📆 Daily Activity (Last {limit} Days)[/bold]\n")
        
        sorted_days = sorted(self.report.daily_activity.items(), reverse=True)[:limit]
        
        table = Table(show_header=True, header_style="bold")
        table.add_column("Date", style="cyan")
        table.add_column("Commands", justify="right")
        table.add_column("Activity", style="green")
        
        max_commands = max(c for _, c in sorted_days) if sorted_days else 1
        
        for date, count in sorted_days:
            bar_length = int((count / max_commands) * 20) if max_commands > 0 else 0
            bar = "▓" * bar_length
            table.add_row(date, str(count), bar)
        
        self.console.print(table)

    def print_full_report(self) -> None:
        """Print complete report."""
        self.print_summary()
        self.print_tool_usage()
        self.print_patterns()
        self.print_hourly_chart()
        self.print_daily_activity()
        self.print_recommendations()

    def export_markdown(self, output_path: Path) -> None:
        """Export report as Markdown."""
        lines = [
            "# AI CLI Insights Report",
            "",
            f"**Generated:** {self.report.generated_at.strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "## 📊 Summary",
            "",
            f"- **Total Sessions:** {self.report.total_sessions}",
            f"- **Total Commands:** {self.report.total_commands}",
            f"- **Files Modified:** {self.report.total_files_modified}",
            f"- **Tokens Used:** {self._format_number(self.report.total_tokens)}",
            f"- **Efficiency Score:** {self.report.efficiency_score:.1f}/100",
            "",
            "## 🔧 Tool Usage",
            "",
        ]
        
        if self.report.tool_usage:
            lines.extend([
                "| Provider | Sessions | Commands | Files | Avg Duration |",
                "|----------|----------|----------|-------|--------------|",
            ])
            for provider, usage in self.report.tool_usage.items():
                lines.append(
                    f"| {provider.value} | {usage.total_sessions} | {usage.total_commands} | "
                    f"{usage.total_files_modified} | {usage.avg_session_duration/60:.1f} min |"
                )
        
        lines.extend(["", "## 🔍 Detected Patterns", ""])
        
        for pattern in self.report.patterns:
            lines.extend([
                f"### {pattern.pattern_type}",
                "",
                f"- **Description:** {pattern.description}",
                f"- **Frequency:** {pattern.frequency}",
                f"- **Confidence:** {pattern.confidence:.0%}",
                "",
            ])
        
        lines.extend(["## 💡 Recommendations", ""])
        for i, rec in enumerate(self.report.recommendations, 1):
            lines.append(f"{i}. {rec}")
        
        lines.extend(["", "---", "*Generated by AI CLI Insights*", ""])
        
        output_path.write_text("\n".join(lines), encoding="utf-8")

    def export_json(self, output_path: Path) -> None:
        """Export report as JSON."""
        content = json.dumps(self.report.to_dict(), indent=2, default=str)
        output_path.write_text(content, encoding="utf-8")

    def _format_number(self, num: int) -> str:
        """Format large numbers with K/M suffixes."""
        if num >= 1_000_000:
            return f"{num/1_000_000:.1f}M"
        elif num >= 1_000:
            return f"{num/1_000:.1f}K"
        return str(num)


def generate_demo_report() -> AnalyticsReport:
    """Generate a demo report with sample data."""
    from ai_cli_insights.models import ToolUsage, UsagePattern
    
    return AnalyticsReport(
        generated_at=datetime.now(),
        total_sessions=47,
        total_commands=312,
        total_tokens=125000,
        total_files_modified=89,
        tool_usage={
            AIProvider.CLAUDE_CODE: ToolUsage(
                provider=AIProvider.CLAUDE_CODE,
                total_sessions=32,
                total_commands=198,
                total_tokens_used=85000,
                total_files_modified=56,
                avg_session_duration=1200.0,
                most_used_commands={"code_generation": 45, "debugging": 38, "refactoring": 22},
                peak_usage_hours=[10, 14, 21],
            ),
            AIProvider.GEMINI_CLI: ToolUsage(
                provider=AIProvider.GEMINI_CLI,
                total_sessions=15,
                total_commands=114,
                total_tokens_used=40000,
                total_files_modified=33,
                avg_session_duration=900.0,
                most_used_commands={"explanation": 35, "code_review": 28, "documentation": 18},
                peak_usage_hours=[9, 15, 20],
            ),
        },
        patterns=[
            UsagePattern(
                pattern_type="work_hours",
                description="Peak usage during work hours (10:00)",
                frequency=45,
                confidence=0.85,
                recommendations=["Consider using AI for code review before committing"],
            ),
            UsagePattern(
                pattern_type="dominant_task",
                description="Most frequent task type: code_generation (67 times)",
                frequency=67,
                confidence=0.9,
                recommendations=["Consider using templates for repetitive code patterns"],
            ),
        ],
        daily_activity={
            "2025-05-13": 28,
            "2025-05-12": 35,
            "2025-05-11": 22,
            "2025-05-10": 41,
        },
        hourly_distribution={
            9: 12, 10: 28, 11: 18, 14: 25, 15: 20, 20: 15, 21: 22
        },
        top_projects=[
            {"project": "my-app", "files_modified": 23},
            {"project": "api-server", "files_modified": 18},
        ],
        efficiency_score=78.5,
        recommendations=[
            "🌟 Great job! You're using AI CLI tools efficiently. Keep up the good work!",
            "Consider using templates for repetitive code patterns",
            "Schedule complex tasks during your peak productivity hours",
        ],
    )
