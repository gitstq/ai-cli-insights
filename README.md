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
  <strong>分析你的AI助手命令行使用模式，优化编程效率</strong>
</p>

<p align="center">
  <em>深度洞察 Claude Code、Gemini CLI、GitHub Copilot CLI 等AI编程助手的使用习惯</em>
</p>

---

## 🎉 项目介绍

**AI CLI Insights** 是一款强大的命令行工具，帮助你深入了解自己与AI编程助手的交互模式。随着AI辅助编程工具的爆发式增长（Claude Code、Gemini CLI、GitHub Copilot CLI等），开发者越来越依赖这些工具，但很少有人真正了解自己的使用习惯。

### 🎯 解决的痛点

- 📊 **使用数据黑盒**：不知道自己用了多少次AI助手，效率如何
- 🔍 **模式盲区**：不清楚自己的高频任务类型和最佳工作时段
- 📈 **效率优化困难**：缺乏数据支撑来改进AI辅助编程习惯
- 🔄 **工具切换困惑**：使用多个AI工具时难以对比效果

### ✨ 自研差异化亮点

- 🚀 **零配置启动**：自动发现常见AI CLI工具的日志位置
- 📊 **丰富的可视化**：终端内美观的图表和统计面板
- 🧠 **智能模式识别**：自动检测使用模式并给出个性化建议
- 🔌 **多工具支持**：同时支持Claude Code、Gemini CLI等多个AI助手
- 📤 **多格式导出**：支持Markdown和JSON格式报告导出

---

## ✨ 核心特性

### 📊 使用统计分析

| 功能 | 描述 |
|------|------|
| 📈 **会话统计** | 总会话数、命令数、文件修改数、Token使用量 |
| ⏱️ **时长分析** | 平均会话时长、活跃时段分布 |
| 🔧 **工具对比** | 不同AI助手的使用情况对比 |

### 🔍 模式识别

- 🌅 **时段模式**：识别你的高峰工作时段
- 📝 **任务模式**：分析最常执行的编程任务类型
- 📁 **项目热点**：发现修改最频繁的文件和项目

### 💡 智能建议

基于你的使用数据，提供个性化的效率优化建议：

- 🎯 **任务优化建议**：针对高频任务的效率提升方案
- ⏰ **时间管理建议**：基于高峰时段的工作安排优化
- 🔧 **工具使用建议**：AI工具选择和使用策略

### 🖥️ 美观的终端界面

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

## 🚀 快速开始

### 📋 环境要求

- Python 3.8 或更高版本
- pip 包管理器

### 📦 安装

```bash
# 使用 pip 安装
pip install ai-cli-insights

# 或从源码安装
git clone https://github.com/gitstq/ai-cli-insights.git
cd ai-cli-insights
pip install -e .
```

### 🎮 基本使用

```bash
# 查看帮助
aicli --help

# 分析所有发现的日志（演示模式）
aicli analyze --demo

# 分析实际的AI CLI日志
aicli analyze

# 指定日志路径
aicli analyze --path ~/.claude/history.json

# 导出报告
aicli export --format markdown --output report.md

# 查看快速摘要
aicli summary

# 发现日志文件位置
aicli discover

# 查看支持的AI工具
aicli providers
```

---

## 📖 详细使用指南

### 🔧 命令详解

#### `aicli analyze` - 分析使用情况

```bash
# 基本分析
aicli analyze

# 使用演示数据
aicli analyze --demo

# 指定日志路径
aicli analyze --path /path/to/logs

# JSON格式输出
aicli analyze --json

# 禁用图表
aicli analyze --no-chart
```

#### `aicli export` - 导出报告

```bash
# 导出Markdown报告
aicli export --format markdown --output report.md

# 导出JSON报告
aicli export --format json --output report.json
```

#### `aicli discover` - 发现日志文件

```bash
# 发现所有AI CLI日志
aicli discover

# 指定搜索路径
aicli discover --path ~/.config
```

### 📁 支持的日志位置

| AI工具 | 默认日志位置 |
|--------|-------------|
| Claude Code | `~/.claude/history/`, `~/.claude/conversations/` |
| Gemini CLI | `~/.gemini/history/`, `~/.config/gemini/logs/` |
| GitHub Copilot CLI | `~/.copilot/`, `~/.config/copilot/` |

### 📊 报告内容说明

生成的报告包含以下内容：

1. **📊 总体统计**：会话数、命令数、文件修改数、Token使用量
2. **🔧 工具使用**：各AI工具的详细使用统计
3. **🔍 使用模式**：自动识别的使用习惯模式
4. **📅 时间分布**：按小时和日期的活动分布
5. **💡 优化建议**：个性化的效率提升建议

---

## 💡 设计思路与迭代规划

### 🎨 设计理念

AI CLI Insights 的设计遵循以下原则：

1. **隐私优先**：所有分析在本地进行，不上传任何数据
2. **零配置**：自动发现日志，开箱即用
3. **可视化优先**：美观的终端输出，直观的数据展示
4. **可扩展**：模块化设计，易于添加新的解析器

### 🛠️ 技术选型

| 组件 | 技术 | 原因 |
|------|------|------|
| CLI框架 | Click | 成熟稳定，支持丰富的命令行功能 |
| 终端UI | Rich | 美观的终端输出，支持表格、面板、进度条 |
| 数据模型 | Pydantic | 类型安全，自动验证，易于序列化 |
| 数据分析 | Pandas | 强大的数据处理能力 |

### 🗓️ 迭代规划

#### v1.1 计划功能

- [ ] 支持更多AI工具（Cursor、Codex等）
- [ ] 添加Web界面
- [ ] 支持自定义报告模板
- [ ] 添加效率趋势图表

#### v1.2 计划功能

- [ ] 团队协作分析
- [ ] 云端数据同步
- [ ] AI驱动的深度洞察
- [ ] 与IDE集成

---

## 📦 打包与部署指南

### 🔨 本地开发

```bash
# 克隆仓库
git clone https://github.com/gitstq/ai-cli-insights.git
cd ai-cli-insights

# 安装开发依赖
pip install -e ".[dev]"

# 运行测试
pytest tests/ -v

# 代码格式化
black ai_cli_insights/
isort ai_cli_insights/

# 类型检查
mypy ai_cli_insights/
```

### 📦 构建发布

```bash
# 构建包
python -m build

# 上传到PyPI
twine upload dist/*
```

### 🐳 Docker部署

```bash
# 构建镜像
docker build -t ai-cli-insights .

# 运行容器
docker run -v ~/.claude:/root/.claude ai-cli-insights analyze
```

---

## 🤝 贡献指南

我们欢迎所有形式的贡献！

### 📝 提交PR

1. Fork本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: 添加某个很棒的功能'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建Pull Request

### 🐛 报告问题

请使用 [GitHub Issues](https://github.com/gitstq/ai-cli-insights/issues) 报告问题，包含：

- 问题描述
- 复现步骤
- 期望行为
- 实际行为
- 环境信息（Python版本、操作系统等）

### 📋 提交规范

使用 Angular 提交规范：

- `feat:` 新功能
- `fix:` 修复问题
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具相关

---

## 📄 开源协议说明

本项目采用 **MIT License** 开源协议。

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
  如果这个项目对你有帮助，请给一个 ⭐️ Star！
</p>
