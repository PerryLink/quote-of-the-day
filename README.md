# Quote of the Day

> A fresh quote every time you open your terminal.

[![PyPI version](https://badge.fury.io/py/quote-of-the-day.svg)](https://badge.fury.io/py/quote-of-the-day)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Tests](https://github.com/PerryLink/quote-of-the-day/actions/workflows/test.yml/badge.svg)](https://github.com/PerryLink/quote-of-the-day/actions)

A lightweight terminal tool that displays an elegant, colorful quote every time you open a new shell session.

## Features

- **Online-first** — Fetches fresh quotes from [quotable.io](https://quotable.io) API
- **Offline fallback** — Falls back to a built-in library of 20 curated quotes when offline
- **Daily consistency** — Shows the same quote throughout the day
- **Fast** — 2-second API timeout; never blocks terminal startup
- **Colorful** — Random colored borders (cyan / magenta / green / yellow)
- **Shell integration** — One command installs into bash / zsh

## Quick Start

```bash
pip install quote-of-the-day
```

Auto-display on every terminal open (recommended):

```bash
quote-of-the-day --install
```

## Usage

| Command | Description |
|---|---|
| `quote-of-the-day` | Display today's quote manually |
| `quote-of-the-day --install` | Install shell integration (auto-display) |
| `quote-of-the-day --uninstall` | Remove shell integration |

**Preview:**

```
╭──────────────────────────────────────────────────────────────────╮
│  "The only way to do great work is to love what you do."         │
│                                                                  │
│                                              — Steve Jobs        │
╰──────────────────────────────────────────────────────────────────╯
```

## Project Structure

```
quote-of-the-day/
├── src/
│   └── quote_of_the_day/
│       ├── __init__.py       # Package version
│       ├── __main__.py       # Entry point for python -m
│       ├── cli.py            # CLI argument parsing
│       ├── display.py        # Rich-based terminal rendering
│       └── data/
│           └── quotes.json   # Built-in offline quote library
├── tests/
│   ├── test_fetcher.py       # API fetcher unit tests
│   └── test_display.py       # Display logic unit tests
├── pyproject.toml
└── README.md
```

## Tech Stack

- **[Rich](https://github.com/Textualize/rich)** — Terminal formatting and colored panels
- **[Requests](https://requests.readthedocs.io)** — HTTP client for the quotable.io API
- **[pytest](https://pytest.org)** — Test framework

## License

Copyright 2026 PerryLink (novelnexusai@outlook.com)

Licensed under the [Apache License 2.0](LICENSE).

---

---

# 每日名言

> 每次打开终端，都多一份哲思。

[![PyPI version](https://badge.fury.io/py/quote-of-the-day.svg)](https://badge.fury.io/py/quote-of-the-day)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Tests](https://github.com/PerryLink/quote-of-the-day/actions/workflows/test.yml/badge.svg)](https://github.com/PerryLink/quote-of-the-day/actions)

一个轻量级终端工具，每次打开 shell 会话时，屏幕中央优雅浮现一句彩色边框名言。

## 核心特性

- **在线优先** — 优先从 [quotable.io](https://quotable.io) API 获取新鲜名言
- **本地回退** — 网络不可用时自动使用内置名言库（20 条精选）
- **每日固定** — 同一天始终显示相同名言
- **快速响应** — 2 秒 API 超时，不阻塞终端启动
- **彩色渲染** — 随机彩色边框（cyan / magenta / green / yellow）
- **Shell 集成** — 一条命令安装到 bash / zsh

## 快速开始

```bash
pip install quote-of-the-day
```

每次打开终端自动显示（推荐）：

```bash
quote-of-the-day --install
```

## 使用指南

| 命令 | 说明 |
|---|---|
| `quote-of-the-day` | 手动显示今日名言 |
| `quote-of-the-day --install` | 安装 Shell 集成（自动显示） |
| `quote-of-the-day --uninstall` | 卸载 Shell 集成 |

**效果预览：**

```
╭──────────────────────────────────────────────────────────────────╮
│  "The only way to do great work is to love what you do."         │
│                                                                  │
│                                              — Steve Jobs        │
╰──────────────────────────────────────────────────────────────────╯
```

## 项目结构

```
quote-of-the-day/
├── src/
│   └── quote_of_the_day/
│       ├── __init__.py       # 包版本信息
│       ├── __main__.py       # python -m 入口
│       ├── cli.py            # 命令行参数解析
│       ├── display.py        # 基于 Rich 的终端渲染
│       └── data/
│           └── quotes.json   # 内置离线名言库
├── tests/
│   ├── test_fetcher.py       # API 拉取单元测试
│   └── test_display.py       # 显示逻辑单元测试
├── pyproject.toml
└── README.md
```

## 技术栈

- **[Rich](https://github.com/Textualize/rich)** — 终端格式化与彩色面板
- **[Requests](https://requests.readthedocs.io)** — quotable.io API 的 HTTP 客户端
- **[pytest](https://pytest.org)** — 测试框架

## 许可证

Copyright 2026 PerryLink (novelnexusai@outlook.com)

本项目遵循 [Apache License 2.0](LICENSE) 开源协议。
