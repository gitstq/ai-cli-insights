<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License">
  <img src="https://img.shields.io/badge/Status-Stable-brightgreen.svg" alt="Status">
</p>

<p align="center">
  <a href="README.md">简体中文</a> | <a href="README_EN.md">English</a> | <a href="README_TW.md">繁體中文</a>
</p>

<h1 align="center">🔍 AI CLI Insights</h1>

<p align="center">
  <strong>Analyze Your AI Assistant Command Line Usage Patterns and Optimize Coding Efficiency</strong>
</p>

<p align="center">
  <em>Deep insights into your interactions with Claude Code, Gemini CLI, GitHub Copilot CLI, and more</em>
</p>

---

## 🎉 Introduction

**AI CLI Insights** is a powerful command-line tool that helps you deeply understand your interaction patterns with AI coding assistants. With the explosive growth of AI-assisted programming tools (Claude Code, Gemini CLI, GitHub Copilot CLI, etc.), developers are increasingly relying on these tools, yet few truly understand their usage habits.

### 🎯 Problems We Solve

- 📊 **Usage Data Black Box**: Don't know how often you use AI assistants or how effective they are
- 🔍 **Pattern Blind Spots**: Unclear about your high-frequency task types and optimal working hours
- 📈 **Efficiency Optimization Challenges**: Lack of data support to improve AI-assisted programming habits
- 🔄 **Tool Switching Confusion**: Difficulty comparing effectiveness when using multiple AI tools

### ✨ Unique Features

- 🚀 **Zero Configuration**: Automatically discovers common AI CLI tool log locations
- 📊 **Rich Visualization**: Beautiful charts and statistics panels in the terminal
- 🧠 **Intelligent Pattern Recognition**: Automatically detects usage patterns and provides personalized suggestions
- 🔌 **Multi-Tool Support**: Supports Claude Code, Gemini CLI, and other AI assistants simultaneously
- 📤 **Multi-Format Export**: Supports Markdown and JSON format report exports

---

## ✨ Core Features

### 📊 Usage Statistics Analysis

| Feature | Description |
|---------|-------------|
| 📈 **Session Statistics** | Total sessions, commands, files modified, tokens used |
| ⏱️ **Duration Analysis** | Average session duration, active time distribution |
| 🔧 **Tool Comparison** | Usage comparison across different AI assistants |

### 🔍 Pattern Recognition

- 🌅 **Time Patterns**: Identify your peak working hours
- 📝 **Task Patterns**: Analyze the most common programming task types
- 📁 **Project Hotspots**: Discover the most frequently modified files and projects

### 💡 Smart Recommendations

Based on your usage data, get personalized efficiency optimization suggestions:

- 🎯 **Task Optimization**: Efficiency improvement plans for high-frequency tasks
- ⏰ **Time Management**: Work schedule optimization based on peak hours
- 🔧 **Tool Usage**: AI tool selection and usage strategies

### 🖥️ Beautiful Terminal Interface

```
╭────────────────────────────── AI CLI Insights ───────────────────────────────╮
│ 📊 AI CLI Usage Summary                                                      │
│                                                                              │
│ Sessions: 47  Commands: 312  Files Modified: 89  Tokens Used: 125.0K         │
│                                                                              │
│ Efficiency Score: ⚡ 78.5/100                                                │
╰──────────────────────────────────────────────────────────────────────────────╯
```

---

## 🚀 Quick Start

### 📋 Requirements

- Python 3.8 or higher
- pip package manager

### 📦 Installation

```bash
# Install with pip
pip install ai-cli-insights

# Or install from source
git clone https://github.com/gitstq/ai-cli-insights.git
cd ai-cli-insights
pip install -e .
```

### 🎮 Basic Usage

```bash
# Show help
aicli --help

# Analyze all discovered logs (demo mode)
aicli analyze --demo

# Analyze actual AI CLI logs
aicli analyze

# Specify log path
aicli analyze --path ~/.claude/history.json

# Export report
aicli export --format markdown --output report.md

# View quick summary
aicli summary

# Discover log file locations
aicli discover

# View supported AI tools
aicli providers
```

---

## 📖 Detailed Usage Guide

### 🔧 Command Reference

#### `aicli analyze` - Analyze Usage

```bash
# Basic analysis
aicli analyze

# Use demo data
aicli analyze --demo

# Specify log path
aicli analyze --path /path/to/logs

# JSON format output
aicli analyze --json

# Disable charts
aicli analyze --no-chart
```

#### `aicli export` - Export Report

```bash
# Export Markdown report
aicli export --format markdown --output report.md

# Export JSON report
aicli export --format json --output report.json
```

#### `aicli discover` - Discover Log Files

```bash
# Discover all AI CLI logs
aicli discover

# Specify search path
aicli discover --path ~/.config
```

### 📁 Supported Log Locations

| AI Tool | Default Log Locations |
|---------|----------------------|
| Claude Code | `~/.claude/history/`, `~/.claude/conversations/` |
| Gemini CLI | `~/.gemini/history/`, `~/.config/gemini/logs/` |
| GitHub Copilot CLI | `~/.copilot/`, `~/.config/copilot/` |

### 📊 Report Contents

Generated reports include:

1. **📊 Overall Statistics**: Sessions, commands, files modified, tokens used
2. **🔧 Tool Usage**: Detailed usage statistics for each AI tool
3. **🔍 Usage Patterns**: Automatically identified usage habit patterns
4. **📅 Time Distribution**: Activity distribution by hour and date
5. **💡 Optimization Suggestions**: Personalized efficiency improvement recommendations

---

## 💡 Design Philosophy & Roadmap

### 🎨 Design Principles

AI CLI Insights follows these principles:

1. **Privacy First**: All analysis is done locally, no data is uploaded
2. **Zero Configuration**: Auto-discovers logs, works out of the box
3. **Visualization First**: Beautiful terminal output, intuitive data display
4. **Extensible**: Modular design, easy to add new parsers

### 🛠️ Technology Stack

| Component | Technology | Reason |
|-----------|------------|--------|
| CLI Framework | Click | Mature, stable, rich command-line features |
| Terminal UI | Rich | Beautiful terminal output, supports tables, panels, progress bars |
| Data Models | Pydantic | Type-safe, auto-validation, easy serialization |
| Data Analysis | Pandas | Powerful data processing capabilities |

### 🗓️ Roadmap

#### v1.1 Planned Features

- [ ] Support for more AI tools (Cursor, Codex, etc.)
- [ ] Add Web interface
- [ ] Support custom report templates
- [ ] Add efficiency trend charts

#### v1.2 Planned Features

- [ ] Team collaboration analysis
- [ ] Cloud data sync
- [ ] AI-driven deep insights
- [ ] IDE integration

---

## 📦 Build & Deployment Guide

### 🔨 Local Development

```bash
# Clone repository
git clone https://github.com/gitstq/ai-cli-insights.git
cd ai-cli-insights

# Install development dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/ -v

# Code formatting
black ai_cli_insights/
isort ai_cli_insights/

# Type checking
mypy ai_cli_insights/
```

### 📦 Build & Publish

```bash
# Build package
python -m build

# Upload to PyPI
twine upload dist/*
```

### 🐳 Docker Deployment

```bash
# Build image
docker build -t ai-cli-insights .

# Run container
docker run -v ~/.claude:/root/.claude ai-cli-insights analyze
```

---

## 🤝 Contributing Guide

We welcome all forms of contribution!

### 📝 Submitting PRs

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: add some amazing feature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Create a Pull Request

### 🐛 Reporting Issues

Please use [GitHub Issues](https://github.com/gitstq/ai-cli-insights/issues) to report issues, including:

- Issue description
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment info (Python version, OS, etc.)

### 📋 Commit Convention

Use Angular commit convention:

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test related
- `chore:` Build/tool related

---

## 📄 License

This project is licensed under the **MIT License**.

```
MIT License

Copyright (c) 2025 gitstq

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>

<p align="center">
  If this project helps you, please give it a ⭐️ Star!
</p>
