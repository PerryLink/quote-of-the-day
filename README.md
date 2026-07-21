# 💬 Quote of the Day

> 每次打开终端，都多一份哲思。

[![PyPI version](https://badge.fury.io/py/quote-of-the-day.svg)](https://badge.fury.io/py/quote-of-the-day)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://github.com/YOUR_USERNAME/quote-of-the-day/actions/workflows/test.yml/badge.svg)](https://github.com/YOUR_USERNAME/quote-of-the-day/actions)

终端每日名言工具 — 每次打开终端时，屏幕中央优雅浮现一句彩色边框名言。

## ✨ 效果预览

```
╭──────────────────────────────────────────────────────────────────╮
│  "The only way to do great work is to love what you do."         │
│                                                                  │
│                                              — Steve Jobs        │
╰──────────────────────────────────────────────────────────────────╯
```

## 安装

```bash
pip install quote-of-the-day
```

## 使用

### 自动显示（推荐）

每次打开终端自动显示名言：

```bash
quote-of-the-day --install
```

### 手动运行

```bash
quote-of-the-day
```

### 卸载 shell 集成

```bash
quote-of-the-day --uninstall
```

## 特性

- 🌐 **在线优先**：优先从 [quotable.io](https://quotable.io) API 获取新鲜名言
- 📦 **本地回退**：网络不可用时自动使用内置名言库（20 条精选）
- 📅 **每日固定**：同一天始终显示相同名言
- ⚡ **快速响应**：2 秒 API 超时，不阻塞终端启动
- 🎨 **彩色渲染**：随机彩色边框（cyan / magenta / green / yellow）

## 许可证

[MIT License](LICENSE)
