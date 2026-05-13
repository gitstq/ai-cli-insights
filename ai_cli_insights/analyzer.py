"""
Core analyzer for AI CLI usage patterns.
"""

import json
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from ai_cli_insights.models import (
    AIProvider,
    AnalyticsReport,
    SessionStats,
    ToolUsage,
    UsagePattern,
)
from ai_cli_insights.parsers import ClaudeCodeParser, GeminiCLIParser


class CLIAnalyzer:
    """Main analyzer for AI CLI usage patterns."""

    def __init__(self, log_path: Optional[Path] = None):
        """Initialize analyzer with optional custom log path."""
        self.log_path = log_path
        self.parsers = [
            ClaudeCodeParser(log_path),
            GeminiCLIParser(log_path),
        ]
        self._sessions: List[SessionStats] = []
        self._analyzed = False

    def collect_sessions(self) -> List[SessionStats]:
        """Collect sessions from all parsers."""
        if self._analyzed:
            return self._sessions
        
        all_sessions = []
        for parser in self.parsers:
            if self.log_path:
                sessions = parser.parse_file(self.log_path)
            else:
                sessions = parser.parse_all()
            all_sessions.extend(sessions)
        
        self._sessions = all_sessions
        self._analyzed = True
        return self._sessions

    def analyze(self) -> AnalyticsReport:
        """Generate complete analytics report."""
        sessions = self.collect_sessions()
        
        if not sessions:
            return self._empty_report()
        
        # Calculate basic metrics
        total_commands = sum(len(s.commands) for s in sessions)
        total_tokens = sum(s.tokens_used for s in sessions)
        total_files = sum(len(s.files_modified) + len(s.files_created) for s in sessions)
        
        # Tool usage analysis
        tool_usage = self._analyze_tool_usage(sessions)
        
        # Pattern detection
        patterns = self._detect_patterns(sessions)
        
        # Activity analysis
        daily_activity = self._analyze_daily_activity(sessions)
        hourly_distribution = self._analyze_hourly_distribution(sessions)
        
        # Project analysis
        top_projects = self._analyze_projects(sessions)
        
        # Efficiency score
        efficiency_score = self._calculate_efficiency(sessions)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(
            sessions, tool_usage, patterns, efficiency_score
        )
        
        return AnalyticsReport(
            generated_at=datetime.now(),
            total_sessions=len(sessions),
            total_commands=total_commands,
            total_tokens=total_tokens,
            total_files_modified=total_files,
            tool_usage=tool_usage,
            patterns=patterns,
            daily_activity=daily_activity,
            hourly_distribution=hourly_distribution,
            top_projects=top_projects,
            efficiency_score=efficiency_score,
            recommendations=recommendations,
        )

    def _empty_report(self) -> AnalyticsReport:
        """Return empty report when no data is available."""
        return AnalyticsReport(
            generated_at=datetime.now(),
            total_sessions=0,
            total_commands=0,
            total_tokens=0,
            total_files_modified=0,
            tool_usage={},
            patterns=[],
            daily_activity={},
            hourly_distribution={},
            top_projects=[],
            efficiency_score=0.0,
            recommendations=[
                "No AI CLI usage data found. Start using Claude Code, Gemini CLI, or other AI assistants!",
                "Make sure log files are in the default locations (~/.claude, ~/.gemini, etc.)",
            ],
        )

    def _analyze_tool_usage(self, sessions: List[SessionStats]) -> Dict[AIProvider, ToolUsage]:
        """Analyze usage by AI provider."""
        provider_sessions: Dict[AIProvider, List[SessionStats]] = defaultdict(list)
        
        for session in sessions:
            provider_sessions[session.provider].append(session)
        
        tool_usage = {}
        for provider, prov_sessions in provider_sessions.items():
            total_commands = sum(len(s.commands) for s in prov_sessions)
            total_tokens = sum(s.tokens_used for s in prov_sessions)
            total_files = sum(len(s.files_modified) + len(s.files_created) for s in prov_sessions)
            
            # Calculate average session duration
            durations = [s.duration_seconds for s in prov_sessions if s.duration_seconds > 0]
            avg_duration = sum(durations) / len(durations) if durations else 0.0
            
            # Most used commands
            command_counter: Counter = Counter()
            for s in prov_sessions:
                for cmd in s.commands:
                    cmd_type = cmd.get("type", "unknown")
                    command_counter[cmd_type] += 1
            
            # Peak usage hours
            hours = [s.start_time.hour for s in prov_sessions]
            hour_counter = Counter(hours)
            peak_hours = [h for h, _ in hour_counter.most_common(3)]
            
            # First and last used
            timestamps = [s.start_time for s in prov_sessions]
            first_used = min(timestamps) if timestamps else None
            last_used = max(timestamps) if timestamps else None
            
            tool_usage[provider] = ToolUsage(
                provider=provider,
                total_sessions=len(prov_sessions),
                total_commands=total_commands,
                total_tokens_used=total_tokens,
                total_files_modified=total_files,
                avg_session_duration=avg_duration,
                most_used_commands=dict(command_counter.most_common(10)),
                peak_usage_hours=peak_hours,
                first_used=first_used,
                last_used=last_used,
            )
        
        return tool_usage

    def _detect_patterns(self, sessions: List[SessionStats]) -> List[UsagePattern]:
        """Detect usage patterns in sessions."""
        patterns = []
        
        # Pattern 1: Time-based patterns
        hours = [s.start_time.hour for s in sessions]
        hour_counter = Counter(hours)
        
        if hour_counter:
            peak_hour = hour_counter.most_common(1)[0][0]
            if 9 <= peak_hour <= 17:
                patterns.append(UsagePattern(
                    pattern_type="work_hours",
                    description=f"Peak usage during work hours ({peak_hour}:00)",
                    frequency=hour_counter[peak_hour],
                    confidence=0.8,
                    recommendations=[
                        "Consider using AI assistants for code review before committing",
                        "Schedule complex tasks during your peak productivity hours",
                    ],
                    related_commands=["code_review", "debugging"],
                ))
            elif peak_hour >= 20 or peak_hour < 6:
                patterns.append(UsagePattern(
                    pattern_type="night_owl",
                    description=f"Peak usage during late hours ({peak_hour}:00)",
                    frequency=hour_counter[peak_hour],
                    confidence=0.7,
                    recommendations=[
                        "Late-night coding sessions may benefit from AI assistance for catching errors",
                        "Consider using AI for documentation generation during these sessions",
                    ],
                    related_commands=["debugging", "code_generation"],
                ))
        
        # Pattern 2: Command type patterns
        cmd_types: Counter = Counter()
        for s in sessions:
            for cmd_type, count in s.command_types.items():
                cmd_types[cmd_type.value] += count
        
        if cmd_types:
            top_cmd = cmd_types.most_common(1)[0]
            patterns.append(UsagePattern(
                pattern_type="dominant_task",
                description=f"Most frequent task type: {top_cmd[0]} ({top_cmd[1]} times)",
                frequency=top_cmd[1],
                confidence=0.9,
                recommendations=self._get_task_recommendations(top_cmd[0]),
                related_commands=[top_cmd[0]],
            ))
        
        # Pattern 3: Session length patterns
        durations = [s.duration_seconds for s in sessions if s.duration_seconds > 0]
        if durations:
            avg_duration = sum(durations) / len(durations)
            if avg_duration > 1800:  # > 30 minutes
                patterns.append(UsagePattern(
                    pattern_type="long_sessions",
                    description=f"Average session duration: {avg_duration/60:.1f} minutes",
                    frequency=len([d for d in durations if d > 1800]),
                    confidence=0.7,
                    recommendations=[
                        "Consider breaking down complex tasks into smaller sessions",
                        "Use AI for session summaries to maintain context",
                    ],
                    related_commands=["code_generation", "refactoring"],
                ))
        
        # Pattern 4: File modification patterns
        files_modified = []
        for s in sessions:
            files_modified.extend(s.files_modified)
        
        if files_modified:
            file_counter = Counter(files_modified)
            if len(file_counter) > 0:
                top_file, count = file_counter.most_common(1)[0]
                patterns.append(UsagePattern(
                    pattern_type="hot_file",
                    description=f"Most modified file: {top_file} ({count} times)",
                    frequency=count,
                    confidence=0.6,
                    recommendations=[
                        f"Consider refactoring {top_file} if it's being modified frequently",
                        "This file might benefit from better modularization",
                    ],
                    related_commands=["refactoring", "code_review"],
                ))
        
        return patterns

    def _get_task_recommendations(self, task_type: str) -> List[str]:
        """Get recommendations based on dominant task type."""
        recommendations = {
            "code_generation": [
                "Consider using templates for repetitive code patterns",
                "Review generated code for consistency with your codebase style",
            ],
            "debugging": [
                "Add more unit tests to catch issues earlier",
                "Consider using static analysis tools alongside AI debugging",
            ],
            "refactoring": [
                "Great focus on code quality! Keep up the good work",
                "Consider documenting your refactoring decisions",
            ],
            "code_review": [
                "Excellent practice for maintaining code quality",
                "Consider creating review checklists for common issues",
            ],
            "documentation": [
                "Good documentation habits improve team collaboration",
                "Consider automating documentation updates",
            ],
            "explanation": [
                "Learning-focused usage - great for skill development",
                "Try experimenting with the concepts you learn",
            ],
        }
        return recommendations.get(task_type, ["Keep exploring AI capabilities!"])

    def _analyze_daily_activity(self, sessions: List[SessionStats]) -> Dict[str, int]:
        """Analyze activity by day."""
        daily: Counter = Counter()
        for s in sessions:
            date_str = s.start_time.strftime("%Y-%m-%d")
            daily[date_str] += len(s.commands)
        return dict(daily.most_common(30))

    def _analyze_hourly_distribution(self, sessions: List[SessionStats]) -> Dict[int, int]:
        """Analyze activity by hour."""
        hourly: Counter = Counter()
        for s in sessions:
            hourly[s.start_time.hour] += 1
        return dict(sorted(hourly.items()))

    def _analyze_projects(self, sessions: List[SessionStats]) -> List[Dict]:
        """Analyze most active projects/directories."""
        project_files: Dict[str, List[str]] = defaultdict(list)
        
        for s in sessions:
            for f in s.files_modified + s.files_created:
                # Extract project from file path
                parts = Path(f).parts
                if len(parts) > 1:
                    project = parts[0] if parts[0] != "." else parts[1] if len(parts) > 1 else "unknown"
                else:
                    project = "root"
                project_files[project].append(f)
        
        # Sort by number of files
        sorted_projects = sorted(
            project_files.items(),
            key=lambda x: len(x[1]),
            reverse=True
        )[:10]
        
        return [
            {"project": proj, "files_modified": len(files), "files": files[:5]}
            for proj, files in sorted_projects
        ]

    def _calculate_efficiency(self, sessions: List[SessionStats]) -> float:
        """Calculate an efficiency score based on usage patterns."""
        if not sessions:
            return 0.0
        
        score = 50.0  # Base score
        
        # Bonus for diverse command types
        all_cmd_types = set()
        for s in sessions:
            all_cmd_types.update(s.command_types.keys())
        score += min(len(all_cmd_types) * 5, 20)  # Up to 20 points
        
        # Bonus for file modifications (productive sessions)
        total_files = sum(len(s.files_modified) + len(s.files_created) for s in sessions)
        score += min(total_files * 0.5, 15)  # Up to 15 points
        
        # Bonus for consistent usage (multiple sessions)
        score += min(len(sessions) * 0.5, 10)  # Up to 10 points
        
        # Penalty for very short sessions (might indicate frustration)
        short_sessions = sum(1 for s in sessions if s.duration_seconds < 60 and len(s.commands) < 2)
        score -= min(short_sessions * 2, 15)  # Up to -15 points
        
        return max(0.0, min(100.0, score))

    def _generate_recommendations(
        self,
        sessions: List[SessionStats],
        tool_usage: Dict[AIProvider, ToolUsage],
        patterns: List[UsagePattern],
        efficiency_score: float,
    ) -> List[str]:
        """Generate personalized recommendations."""
        recommendations = []
        
        # Efficiency-based recommendations
        if efficiency_score < 50:
            recommendations.append(
                "💡 Your AI CLI efficiency score is low. Try using more diverse commands and completing tasks in sessions."
            )
        elif efficiency_score > 80:
            recommendations.append(
                "🌟 Great job! You're using AI CLI tools efficiently. Keep up the good work!"
            )
        
        # Tool diversity recommendations
        if len(tool_usage) == 1:
            recommendations.append(
                "🔄 You're only using one AI tool. Consider trying other AI assistants for different tasks."
            )
        
        # Pattern-based recommendations
        for pattern in patterns:
            recommendations.extend(pattern.recommendations[:1])  # One recommendation per pattern
        
        # Time-based recommendations
        if sessions:
            recent_sessions = [s for s in sessions if (datetime.now() - s.start_time).days < 7]
            if len(recent_sessions) < 3:
                recommendations.append(
                    "📅 You haven't used AI CLI tools much this week. Regular usage can boost productivity!"
                )
        
        return recommendations[:5]  # Limit to 5 recommendations

    def export_report(self, output_path: Path, format: str = "json") -> None:
        """Export report to file."""
        report = self.analyze()
        
        if format == "json":
            content = json.dumps(report.to_dict(), indent=2, default=str)
        else:
            content = str(report.to_dict())
        
        output_path.write_text(content, encoding="utf-8")

    def get_summary(self) -> Dict:
        """Get a quick summary of usage."""
        sessions = self.collect_sessions()
        
        if not sessions:
            return {"message": "No sessions found"}
        
        return {
            "total_sessions": len(sessions),
            "total_commands": sum(len(s.commands) for s in sessions),
            "providers_used": list(set(s.provider.value for s in sessions)),
            "total_files_modified": sum(len(s.files_modified) + len(s.files_created) for s in sessions),
            "first_session": min(s.start_time for s in sessions).isoformat(),
            "last_session": max(s.start_time for s in sessions).isoformat(),
        }
