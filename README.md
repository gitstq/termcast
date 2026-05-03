<div align="center">

# 🎬 TermCast

**Lightweight Terminal Recording & Demo Engine**

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)]()

Record terminal sessions, create YAML-driven automated demos, and export to **SVG**, **GIF**, and **Markdown** — all from a single CLI tool.

</div>

---

## English

### 🎉 About

**TermCast** is a lightweight, zero-dependency CLI tool for recording terminal sessions, creating automated demos, and exporting them to beautiful, shareable formats. Inspired by tools like asciinema and VHS, but built with a focus on simplicity, customizability, and beautiful output.

**Why TermCast?**
- 🎯 **Zero runtime dependencies** — Pure Python, no heavy frameworks
- 🎨 **10+ built-in themes** — Monokai, Dracula, Catppuccin, Tokyo Night, Nord, and more
- 📦 **Multi-format export** — SVG (vector), GIF (animated), Markdown (embeddable)
- 🎭 **YAML-driven demos** — Automate terminal presentations with scripts
- ⚡ **Fast & lightweight** — Records and exports in seconds
- 🔧 **Easy to extend** — Plugin-friendly architecture with custom theme support

### ✨ Core Features

| Feature | Description |
|---------|-------------|
| 📹 **Interactive Recording** | Record terminal sessions with full timing metadata |
| ▶️ **Accurate Playback** | Replay recordings with speed control (0.5x ~ 5x) |
| 🖼️ **SVG Export** | Beautiful vector graphics with window chrome and syntax colors |
| 🎞️ **GIF Export** | Animated GIFs for social media and documentation |
| 📝 **Markdown Export** | Embed terminal output directly in docs with code blocks |
| 🎭 **Demo Scripts** | YAML-driven automated demos with typing effects and delays |
| 🎨 **Theme System** | 10+ built-in themes + custom theme support |
| ℹ️ **Recording Info** | Inspect recording metadata, duration, and event count |

### 🚀 Quick Start

**Install:**

```bash
# Clone the repository
git clone https://github.com/gitstq/termcast.git
cd termcast

# No installation needed — just run directly
python3 termcast.py --help
```

**Record a session:**

```bash
# Interactive recording
python3 termcast.py record -o session.cast

# Record a specific command
python3 termcast.py record -o demo.cast -c "ls -la"
```

**Play back:**

```bash
python3 termcast.py play session.cast
python3 termcast.py play session.cast -s 2.0  # 2x speed
```

**Export:**

```bash
# Export to SVG
python3 termcast.py export session.cast -f svg -o demo.svg

# Export to GIF (requires Pillow)
pip install Pillow
python3 termcast.py export session.cast -f gif -o demo.gif

# Export to Markdown
python3 termcast.py export session.cast -f md -o demo.md
```

**Run a demo script:**

```bash
python3 termcast.py demo examples/demo.yaml
python3 termcast.py demo examples/demo.yaml --export svg  # Auto-export to SVG
```

### 📖 Detailed Usage

#### Recording Options

```bash
python3 termcast.py record [OPTIONS]

Options:
  -o, --output FILE    Output file path (default: session.cast)
  -t, --theme NAME     Color theme (default: monokai)
  --cols N             Terminal columns (default: 80)
  --rows N             Terminal rows (default: 24)
  --cursor STYLE       Cursor style: block, line, underline (default: block)
  -c, --command CMD    Record a specific command instead of interactive session
```

#### Export Options

```bash
python3 termcast.py export INPUT -f FORMAT [OPTIONS]

Formats:
  svg       Vector SVG with window chrome
  gif       Animated GIF (requires Pillow)
  md        Markdown code block

SVG Options:
  --width N         Custom width in pixels
  --height N        Custom height in pixels
  --padding N       Padding around content (default: 16)
  --title TEXT      Window title text

GIF Options:
  --fps N           Frame rate (default: 10)
  --scale FLOAT     Scale factor (default: 1.0)
```

#### Demo Script Format

```yaml
title: "My Awesome Demo"
description: "A demonstration of my CLI tool"
settings:
  cols: 80
  rows: 24
  theme: dracula

steps:
  - type: output
    text: "Welcome to the demo!"
    delay: 0.5

  - type: command
    command: "ls -la"
    prompt: "$ "
    delay: 0.8

  - type: type
    text: "echo 'Hello, World!'"
    prompt: "$ "
    char_delay: 0.03

  - type: wait
    duration: 1.0

  - type: clear

  - type: comment
    text: "This is a comment"
    style: "#"
```

### 💡 Design Philosophy & Roadmap

**Design Principles:**
- **Simplicity First** — Minimal dependencies, intuitive CLI interface
- **Beautiful Output** — Every export should look professional and shareable
- **Extensibility** — Easy to add new themes, exporters, and demo features

**Roadmap:**
- [ ] Web-based player for sharing recordings
- [ ] MP4/WebM video export
- [ ] Terminal sharing service integration
- [ ] Custom theme editor CLI
- [ ] CI/CD integration for automated demo generation
- [ ] VS Code extension for inline recording

### 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/my-feature`
3. Commit your changes: `git commit -m "feat: add my feature"`
4. Push to the branch: `git push origin feat/my-feature`
5. Submit a Pull Request

**Commit Convention:** Follow [Conventional Commits](https://www.conventionalcommits.org/) — `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`

### 📄 License

[MIT License](LICENSE) © 2026 gitstq

---

## 简体中文

### 🎉 项目介绍

**TermCast** 是一款轻量级、零依赖的终端录屏与演示引擎 CLI 工具。灵感来源于 asciinema 和 VHS 等终端录制工具，但专注于简洁性、可定制性和精美的输出效果。

**为什么选择 TermCast？**
- 🎯 **零运行时依赖** — 纯 Python 实现，无需安装繁重的框架
- 🎨 **10+ 内置主题** — Monokai、Dracula、Catppuccin、Tokyo Night、Nord 等
- 📦 **多格式导出** — SVG（矢量图）、GIF（动画）、Markdown（可嵌入）
- 🎭 **YAML 驱动演示** — 用脚本自动化终端演示，支持打字效果和延迟
- ⚡ **快速轻量** — 录制和导出在几秒内完成
- 🔧 **易于扩展** — 插件友好架构，支持自定义主题

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📹 **交互式录制** | 录制终端会话，保留完整时间元数据 |
| ▶️ **精准回放** | 支持倍速回放（0.5x ~ 5x） |
| 🖼️ **SVG 导出** | 精美矢量图，带窗口装饰和语法高亮色彩 |
| 🎞️ **GIF 导出** | 动画 GIF，适合社交媒体和文档嵌入 |
| 📝 **Markdown 导出** | 将终端输出以代码块形式嵌入文档 |
| 🎭 **演示脚本** | YAML 驱动的自动化演示，支持打字机效果 |
| 🎨 **主题系统** | 10+ 内置主题 + 自定义主题支持 |
| ℹ️ **录制信息** | 查看录制元数据、时长和事件数 |

### 🚀 快速开始

**安装：**

```bash
# 克隆仓库
git clone https://github.com/gitstq/termcast.git
cd termcast

# 无需安装 — 直接运行
python3 termcast.py --help
```

**录制会话：**

```bash
# 交互式录制
python3 termcast.py record -o session.cast

# 录制指定命令
python3 termcast.py record -o demo.cast -c "ls -la"
```

**回放：**

```bash
python3 termcast.py play session.cast
python3 termcast.py play session.cast -s 2.0  # 2倍速
```

**导出：**

```bash
# 导出为 SVG
python3 termcast.py export session.cast -f svg -o demo.svg

# 导出为 GIF（需要 Pillow）
pip install Pillow
python3 termcast.py export session.cast -f gif -o demo.gif

# 导出为 Markdown
python3 termcast.py export session.cast -f md -o demo.md
```

**运行演示脚本：**

```bash
python3 termcast.py demo examples/demo.yaml
python3 termcast.py demo examples/demo.yaml --export svg  # 自动导出为 SVG
```

### 📖 详细使用指南

#### 录制选项

```bash
python3 termcast.py record [选项]

选项:
  -o, --output FILE    输出文件路径（默认: session.cast）
  -t, --theme NAME     颜色主题（默认: monokai）
  --cols N             终端列数（默认: 80）
  --rows N             终端行数（默认: 24）
  --cursor STYLE       光标样式: block, line, underline（默认: block）
  -c, --command CMD    录制指定命令（替代交互式会话）
```

#### 演示脚本格式

```yaml
title: "我的精彩演示"
description: "CLI 工具演示"
settings:
  cols: 80
  rows: 24
  theme: dracula

steps:
  - type: output
    text: "欢迎来到演示！"
    delay: 0.5

  - type: command
    command: "ls -la"
    prompt: "$ "
    delay: 0.8

  - type: type
    text: "echo '你好，世界！'"
    prompt: "$ "
    char_delay: 0.03

  - type: wait
    duration: 1.0

  - type: clear

  - type: comment
    text: "这是一条注释"
    style: "#"
```

### 💡 设计思路与迭代规划

**设计理念：**
- **简洁优先** — 最少依赖，直观的 CLI 界面
- **精美输出** — 每次导出都应看起来专业且可分享
- **可扩展性** — 轻松添加新主题、导出器和演示功能

**迭代计划：**
- [ ] Web 播放器，用于分享录制
- [ ] MP4/WebM 视频导出
- [ ] 终端分享服务集成
- [ ] 自定义主题编辑器 CLI
- [ ] CI/CD 集成，自动化演示生成
- [ ] VS Code 扩展，支持内联录制

### 🤝 贡献指南

欢迎贡献！请遵循以下步骤：

1. Fork 本仓库
2. 创建功能分支：`git checkout -b feat/my-feature`
3. 提交更改：`git commit -m "feat: add my feature"`
4. 推送分支：`git push origin feat/my-feature`
5. 提交 Pull Request

**提交规范：** 遵循 [Conventional Commits](https://www.conventionalcommits.org/) — `feat:`、`fix:`、`docs:`、`refactor:`、`test:`、`chore:`

### 📄 开源协议

[MIT License](LICENSE) © 2026 gitstq

---

## 繁體中文

### 🎉 專案介紹

**TermCast** 是一款輕量級、零依賴的終端錄製與展示引擎 CLI 工具。靈感來自 asciinema 和 VHS 等終端錄製工具，但專注於簡潔性、可自訂性和精美的輸出效果。

**為什麼選擇 TermCast？**
- 🎯 **零執行期依賴** — 純 Python 實作，無需安裝繁重的框架
- 🎨 **10+ 內建主題** — Monokai、Dracula、Catppuccin、Tokyo Night、Nord 等
- 📦 **多格式匯出** — SVG（向量圖）、GIF（動畫）、Markdown（可嵌入）
- 🎭 **YAML 驅動展示** — 用腳本自動化終端展示，支援打字效果和延遲
- ⚡ **快速輕量** — 錄製和匯出在幾秒內完成
- 🔧 **易於擴充** — 外掛友善架構，支援自訂主題

### ✨ 核心特性

| 特性 | 描述 |
|------|------|
| 📹 **互動式錄製** | 錄製終端工作階段，保留完整時間元資料 |
| ▶️ **精準回放** | 支援倍速回放（0.5x ~ 5x） |
| 🖼️ **SVG 匯出** | 精美向量圖，帶視窗裝飾和語法高亮色彩 |
| 🎞️ **GIF 匯出** | 動畫 GIF，適合社群媒體和文件嵌入 |
| 📝 **Markdown 匯出** | 將終端輸出以程式碼區塊形式嵌入文件 |
| 🎭 **展示腳本** | YAML 驅動的自動化展示，支援打字機效果 |
| 🎨 **主題系統** | 10+ 內建主題 + 自訂主題支援 |
| ℹ️ **錄製資訊** | 查看錄製元資料、時長和事件數 |

### 🚀 快速開始

**安裝：**

```bash
# 複製倉庫
git clone https://github.com/gitstq/termcast.git
cd termcast

# 無需安裝 — 直接執行
python3 termcast.py --help
```

**錄製工作階段：**

```bash
# 互動式錄製
python3 termcast.py record -o session.cast

# 錄製指定命令
python3 termcast.py record -o demo.cast -c "ls -la"
```

**回放：**

```bash
python3 termcast.py play session.cast
python3 termcast.py play session.cast -s 2.0  # 2倍速
```

**匯出：**

```bash
# 匯出為 SVG
python3 termcast.py export session.cast -f svg -o demo.svg

# 匯出為 GIF（需要 Pillow）
pip install Pillow
python3 termcast.py export session.cast -f gif -o demo.gif

# 匯出為 Markdown
python3 termcast.py export session.cast -f md -o demo.md
```

**執行展示腳本：**

```bash
python3 termcast.py demo examples/demo.yaml
python3 termcast.py demo examples/demo.yaml --export svg  # 自動匯出為 SVG
```

### 💡 設計理念與迭代規劃

**設計理念：**
- **簡潔優先** — 最少依賴，直覺的 CLI 介面
- **精美輸出** — 每次匯出都應看起來專業且可分享
- **可擴充性** — 輕鬆新增主題、匯出器和展示功能

**迭代計畫：**
- [ ] Web 播放器，用於分享錄製
- [ ] MP4/WebM 影片匯出
- [ ] 終端分享服務整合
- [ ] 自訂主題編輯器 CLI
- [ ] CI/CD 整合，自動化展示生成
- [ ] VS Code 擴充功能，支援內嵌錄製

### 🤝 貢獻指南

歡迎貢獻！請遵循以下步驟：

1. Fork 本倉庫
2. 建立功能分支：`git checkout -b feat/my-feature`
3. 提交變更：`git commit -m "feat: add my feature"`
4. 推送分支：`git push origin feat/my-feature`
5. 提交 Pull Request

**提交規範：** 遵循 [Conventional Commits](https://www.conventionalcommits.org/)

### 📄 開源協議

[MIT License](LICENSE) © 2026 gitstq
