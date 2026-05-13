"""
Gemini CLI log parser.
"""

import json
import re
from datetime import datetime
from pathlib import Path
from typing import List
from uuid import uuid4

from ai_cli_insights.models import AIProvider, CommandType, SessionStats
from ai_cli_insights.parsers.base import BaseParser


class GeminiCLIParser(BaseParser):
    """Parser for Gemini CLI logs."""

    @property
    def provider(self) -> AIProvider:
        return AIProvider.GEMINI_CLI

    @property
    def log_file_patterns(self) -> List[str]:
        return [
            "*.jsonl",
            "gemini-*.log",
            "conversation-*.json",
            "history.json",
        ]

    @property
    def default_log_locations(self) -> List[Path]:
        return [
            Path.home() / ".gemini" / "history",
            Path.home() / ".gemini" / "conversations",
            Path.home() / ".config" / "gemini" / "logs",
            Path.home() / ".local" / "share" / "gemini",
        ]

    def parse(self, content: str) -> List[SessionStats]:
        """Parse Gemini CLI log content."""
        sessions = []
        
        # Try JSONL format
        if self._is_jsonl(content):
            sessions.extend(self._parse_jsonl(content))
        # Try JSON format
        elif self._is_json(content):
            sessions.extend(self._parse_json(content))
        # Try plain text format
        else:
            sessions.extend(self._parse_text(content))
        
        return sessions

    def _is_jsonl(self, content: str) -> bool:
        """Check if content is JSONL format."""
        lines = content.strip().split("\n")
        if not lines:
            return False
        try:
            json.loads(lines[0])
            return True
        except (json.JSONDecodeError, IndexError):
            return False

    def _is_json(self, content: str) -> bool:
        """Check if content is JSON format."""
        try:
            json.loads(content)
            return True
        except json.JSONDecodeError:
            return False

    def _parse_jsonl(self, content: str) -> List[SessionStats]:
        """Parse JSONL formatted logs."""
        sessions = {}
        
        for line in content.strip().split("\n"):
            if not line.strip():
                continue
            try:
                entry = json.loads(line)
                session_id = self._extract_session_id(entry)
                
                if session_id not in sessions:
                    sessions[session_id] = self._create_session(session_id, entry)
                
                self._update_session(sessions[session_id], entry)
            except json.JSONDecodeError:
                continue
        
        return list(sessions.values())

    def _parse_json(self, content: str) -> List[SessionStats]:
        """Parse JSON formatted logs."""
        try:
            data = json.loads(content)
            
            if isinstance(data, list):
                sessions = {}
                for entry in data:
                    session_id = self._extract_session_id(entry)
                    if session_id not in sessions:
                        sessions[session_id] = self._create_session(session_id, entry)
                    self._update_session(sessions[session_id], entry)
                return list(sessions.values())
            elif isinstance(data, dict):
                session_id = self._extract_session_id(data)
                session = self._create_session(session_id, data)
                self._update_session(session, data)
                return [session]
        except json.JSONDecodeError:
            pass
        
        return []

    def _parse_text(self, content: str) -> List[SessionStats]:
        """Parse plain text formatted logs."""
        sessions = []
        current_session = None
        
        # Pattern for session/conversation start
        session_pattern = re.compile(
            r"(\d{4}-\d{2}-\d{2}[T\s]\d{2}:\d{2}:\d{2}).*(?:Session|Conversation)[:\s]+([a-f0-9-]+)",
            re.IGNORECASE
        )
        
        # Pattern for user input
        user_pattern = re.compile(
            r"(?:User|You|>)[:\s]+(.+?)(?=\n(?:Gemini|AI|Assistant)|$)",
            re.DOTALL
        )
        
        # Pattern for file operations
        file_pattern = re.compile(
            r"(?:created|modified|wrote|updated)[:\s]+[`'\"]?([^\s`'\"]+\.[a-zA-Z]+)[`'\"]?",
            re.IGNORECASE
        )
        
        for line in content.split("\n"):
            session_match = session_pattern.search(line)
            if session_match:
                if current_session:
                    sessions.append(current_session)
                timestamp_str, session_id = session_match.groups()
                try:
                    timestamp = datetime.fromisoformat(timestamp_str.replace(" ", "T"))
                except ValueError:
                    timestamp = datetime.now()
                current_session = SessionStats(
                    session_id=session_id,
                    provider=self.provider,
                    start_time=timestamp,
                )
                continue
            
            if current_session:
                user_match = user_pattern.search(line)
                if user_match:
                    cmd_text = user_match.group(1).strip()
                    cmd_type = self._classify_command(cmd_text)
                    current_session.commands.append({
                        "text": cmd_text[:200],
                        "type": cmd_type.value,
                        "timestamp": datetime.now().isoformat(),
                    })
                    current_session.command_types[cmd_type] = \
                        current_session.command_types.get(cmd_type, 0) + 1
                
                file_match = file_pattern.search(line)
                if file_match:
                    file_path = file_match.group(1)
                    if "modified" in line.lower() or "updated" in line.lower():
                        if file_path not in current_session.files_modified:
                            current_session.files_modified.append(file_path)
                    elif "created" in line.lower() or "wrote" in line.lower():
                        if file_path not in current_session.files_created:
                            current_session.files_created.append(file_path)
        
        if current_session:
            sessions.append(current_session)
        
        return sessions

    def _extract_session_id(self, entry: dict) -> str:
        """Extract session ID from log entry."""
        for key in ["session_id", "sessionId", "conversation_id", "id", "uuid", "chat_id"]:
            if key in entry:
                return str(entry[key])
        return str(uuid4())

    def _create_session(self, session_id: str, entry: dict) -> SessionStats:
        """Create a new session from log entry."""
        timestamp = datetime.now()
        
        for key in ["timestamp", "created_at", "startTime", "start_time", "date"]:
            if key in entry:
                try:
                    if isinstance(entry[key], (int, float)):
                        timestamp = datetime.fromtimestamp(entry[key])
                    else:
                        timestamp = datetime.fromisoformat(
                            str(entry[key]).replace("Z", "+00:00")
                        )
                except (ValueError, TypeError):
                    pass
                break
        
        return SessionStats(
            session_id=session_id,
            provider=self.provider,
            start_time=timestamp,
        )

    def _update_session(self, session: SessionStats, entry: dict) -> None:
        """Update session with log entry data."""
        # Extract commands from messages or contents
        messages_key = None
        for key in ["messages", "contents", "history", "turns"]:
            if key in entry:
                messages_key = key
                break
        
        if messages_key:
            for msg in entry[messages_key]:
                role = msg.get("role", msg.get("sender", ""))
                if role in ["user", "human", "USER"]:
                    content = msg.get("content", msg.get("text", ""))
                    if isinstance(content, str):
                        cmd_type = self._classify_command(content)
                        session.commands.append({
                            "text": content[:200],
                            "type": cmd_type.value,
                            "timestamp": msg.get("timestamp", datetime.now().isoformat()),
                        })
                        session.command_types[cmd_type] = \
                            session.command_types.get(cmd_type, 0) + 1
        
        # Extract file operations
        for key in ["files_modified", "files_created", "modified_files", "created_files", "files"]:
            if key in entry:
                files = entry[key]
                if isinstance(files, list):
                    for f in files:
                        if isinstance(f, str):
                            if "modified" in key:
                                if f not in session.files_modified:
                                    session.files_modified.append(f)
                            else:
                                if f not in session.files_created:
                                    session.files_created.append(f)
        
        # Extract token usage
        for key in ["tokens_used", "token_count", "total_tokens", "usage"]:
            if key in entry:
                try:
                    if isinstance(entry[key], dict):
                        session.tokens_used += entry[key].get("total", 0)
                    else:
                        session.tokens_used += int(entry[key])
                except (ValueError, TypeError):
                    pass

    def _classify_command(self, text: str) -> CommandType:
        """Classify command type based on text content."""
        text_lower = text.lower()
        
        if any(kw in text_lower for kw in ["create", "write", "generate", "implement", "build", "make"]):
            return CommandType.CODE_GENERATION
        elif any(kw in text_lower for kw in ["review", "check", "analyze", "audit", "inspect"]):
            return CommandType.CODE_REVIEW
        elif any(kw in text_lower for kw in ["debug", "fix", "error", "bug", "issue", "solve"]):
            return CommandType.DEBUGGING
        elif any(kw in text_lower for kw in ["refactor", "optimize", "improve", "clean", "restructure"]):
            return CommandType.REFACTORING
        elif any(kw in text_lower for kw in ["document", "doc", "comment", "readme", "documentation"]):
            return CommandType.DOCUMENTATION
        elif any(kw in text_lower for kw in ["explain", "what", "how", "why", "tell me", "describe"]):
            return CommandType.EXPLANATION
        elif any(kw in text_lower for kw in ["file", "read", "save", "delete", "move", "open"]):
            return CommandType.FILE_OPERATION
        elif any(kw in text_lower for kw in ["run", "execute", "command", "terminal", "shell", "bash"]):
            return CommandType.TERMINAL_COMMAND
        else:
            return CommandType.UNKNOWN
