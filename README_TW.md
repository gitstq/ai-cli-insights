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
  <strong>分析你的AI助手命令列使用模式，最佳化程式設計效率</strong>
</p>

<p align="center">
  <em>深度洞察 Claude Code、Gemini CLI、GitHub Copilot CLI 等AI程式設計助手的使用習慣</em>
</p>

---

## 🎉 專案介紹

**AI CLI Insights** 是一款強大的命令列工具，幫助你深入了解自己與AI程式設計助手的互動模式。隨著AI輔助程式設計工具的爆發式成長（Claude Code、Gemini CLI、GitHub Copilot CLI等），開發者越來越依賴這些工具，但很少有人真正了解自己的使用習慣。

### 🎯 解決的痛點

- 📊 **使用資料黑盒子**：不知道自己用了多少次AI助手，效率如何
- 🔍 **模式盲區**：不清楚自己的高頻任務類型和最佳工作時段
- 📈 **效率最佳化困難**：缺乏資料支撐來改進AI輔助程式設計習慣
- 🔄 **工具切換困惑**：使用多個AI工具時難以對比效果

### ✨ 自研差異化亮點

- 🚀 **零設定啟動**：自動發現常見AI CLI工具的日誌位置
- 📊 **豐富的視覺化**：終端機內美觀的圖表和統計面板
- 🧠 **智慧模式識別**：自動檢測使用模式並給出個人化建議
- 🔌 **多工具支援**：同時支援Claude Code、Gemini CLI等多個AI助手
- 📤 **多格式匯出**：支援Markdown和JSON格式報告匯出

---

## ✨ 核心特性

### 📊 使用統計分析

| 功能 | 描述 |
|------|------|
| 📈 **工作階段統計** | 總工作階段數、指令數、檔案修改數、Token使用量 |
| ⏱️ **時長分析** | 平均工作階段時長、活躍時段分布 |
| 🔧 **工具對比** | 不同AI助手的使用情況對比 |

### 🔍 模式識別

- 🌅 **時段模式**：識別你的高峰工作時段
- 📝 **任務模式**：分析最常執行的程式設計任務類型
- 📁 **專案熱點**：發現修改最頻繁的檔案和專案

### 💡 智慧建議

基於你的使用資料，提供個人化的效率最佳化建議：

- 🎯 **任務最佳化建議**：針對高頻任務的效率提升方案
- ⏰ **時間管理建議**：基於高峰時段的工作安排最佳化
- 🔧 **工具使用建議**：AI工具選擇和使用策略

### 🖥️ 美觀的終端機介面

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

## 🚀 快速開始

### 📋 環境要求

- Python 3.8 或更高版本
- pip 套件管理器

### 📦 安裝

```bash
# 使用 pip 安裝
pip install ai-cli-insights

# 或從原始碼安裝
git clone https://github.com/gitstq/ai-cli-insights.git
cd ai-cli-insights
pip install -e .
```

### 🎮 基本使用

```bash
# 查看說明
aicli --help

# 分析所有發現的日誌（展示模式）
aicli analyze --demo

# 分析實際的AI CLI日誌
aicli analyze

# 指定日誌路徑
aicli analyze --path ~/.claude/history.json

# 匯出報告
aicli export --format markdown --output report.md

# 查看快速摘要
aicli summary

# 發現日誌檔案位置
aicli discover

# 查看支援的AI工具
aicli providers
```

---

## 📖 詳細使用指南

### 🔧 指令詳解

#### `aicli analyze` - 分析使用情況

```bash
# 基本分析
aicli analyze

# 使用展示資料
aicli analyze --demo

# 指定日誌路徑
aicli analyze --path /path/to/logs

# JSON格式輸出
aicli analyze --json

# 停用圖表
aicli analyze --no-chart
```

#### `aicli export` - 匯出報告

```bash
# 匯出Markdown報告
aicli export --format markdown --output report.md

# 匯出JSON報告
aicli export --format json --output report.json
```

#### `aicli discover` - 發現日誌檔案

```bash
# 發現所有AI CLI日誌
aicli discover

# 指定搜尋路徑
aicli discover --path ~/.config
```

### 📁 支援的日誌位置

| AI工具 | 預設日誌位置 |
|--------|-------------|
| Claude Code | `~/.claude/history/`, `~/.claude/conversations/` |
| Gemini CLI | `~/.gemini/history/`, `~/.config/gemini/logs/` |
| GitHub Copilot CLI | `~/.copilot/`, `~/.config/copilot/` |

### 📊 報告內容說明

產生的報告包含以下內容：

1. **📊 總體統計**：工作階段數、指令數、檔案修改數、Token使用量
2. **🔧 工具使用**：各AI工具的詳細使用統計
3. **🔍 使用模式**：自動識別的使用習慣模式
4. **📅 時間分布**：按小時和日期的活動分布
5. **💡 最佳化建議**：個人化的效率提升建議

---

## 💡 設計思路與迭代規劃

### 🎨 設計理念

AI CLI Insights 的設計遵循以下原則：

1. **隱私優先**：所有分析在本地進行，不上傳任何資料
2. **零設定**：自動發現日誌，開箱即用
3. **視覺化優先**：美觀的終端機輸出，直觀的資料展示
4. **可擴展**：模組化設計，易於新增新的解析器

### 🛠️ 技術選型

| 元件 | 技術 | 原因 |
|------|------|------|
| CLI框架 | Click | 成熟穩定，支援豐富的命令列功能 |
| 終端機UI | Rich | 美觀的終端機輸出，支援表格、面板、進度條 |
| 資料模型 | Pydantic | 類型安全，自動驗證，易於序列化 |
| 資料分析 | Pandas | 強大的資料處理能力 |

### 🗓️ 迭代規劃

#### v1.1 計劃功能

- [ ] 支援更多AI工具（Cursor、Codex等）
- [ ] 新增Web介面
- [ ] 支援自訂報告模板
- [ ] 新增效率趨勢圖表

#### v1.2 計劃功能

- [ ] 團隊協作分析
- [ ] 雲端資料同步
- [ ] AI驅動的深度洞察
- [ ] 與IDE整合

---

## 📦 打包與部署指南

### 🔨 本地開發

```bash
# 複製儲存庫
git clone https://github.com/gitstq/ai-cli-insights.git
cd ai-cli-insights

# 安裝開發依賴
pip install -e ".[dev]"

# 執行測試
pytest tests/ -v

# 程式碼格式化
black ai_cli_insights/
isort ai_cli_insights/

# 類型檢查
mypy ai_cli_insights/
```

### 📦 建置發布

```bash
# 建置套件
python -m build

# 上傳到PyPI
twine upload dist/*
```

### 🐳 Docker部署

```bash
# 建置映像檔
docker build -t ai-cli-insights .

# 執行容器
docker run -v ~/.claude:/root/.claude ai-cli-insights analyze
```

---

## 🤝 貢獻指南

我們歡迎所有形式的貢獻！

### 📝 提交PR

1. Fork本儲存庫
2. 建立特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交變更 (`git commit -m 'feat: 新增某個很棒的功能'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 建立Pull Request

### 🐛 回報問題

請使用 [GitHub Issues](https://github.com/gitstq/ai-cli-insights/issues) 回報問題，包含：

- 問題描述
- 重現步驟
- 預期行為
- 實際行為
- 環境資訊（Python版本、作業系統等）

### 📋 提交規範

使用 Angular 提交規範：

- `feat:` 新功能
- `fix:` 修復問題
- `docs:` 文檔更新
- `refactor:` 程式碼重構
- `test:` 測試相關
- `chore:` 建置/工具相關

---

## 📄 開源協議說明

本專案採用 **MIT License** 開源協議。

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
  如果這個專案對你有幫助，請給一個 ⭐️ Star！
</p>
