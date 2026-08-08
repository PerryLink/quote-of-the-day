# Quote of the Day 实现计划

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 构建一个轻量级的 Python CLI 工具,在终端启动时显示每日名言

**Architecture:** 三层架构 - 数据层(API + 本地回退)、业务层(日期哈希选择)、展示层(rich Panel 渲染)。优先使用 quotable.io API,失败时回退到本地 JSON 库。

**Tech Stack:** Python 3.8+, requests, rich, poetry

---

## ~~Task 1: 项目初始化~~ ✅ COMPLETED (commit 12b2ec9)

**Files:**
- Create: `pyproject.toml`
- Create: `.gitignore`
- Create: `README.md`
- Create: `LICENSE`

**Step 1: 创建 pyproject.toml**

```toml
[tool.poetry]
name = "quote-of-the-day"
version = "0.1.0"
description = "终端每日名言工具"
authors = ["PerryLink <novelnexusai@outlook.com>"]
readme = "README.md"
packages = [{include = "quote_of_the_day", from = "src"}]

[tool.poetry.dependencies]
python = "^3.8"
requests = "^2.31.0"
rich = "^13.7.0"

[tool.poetry.group.dev.dependencies]
pytest = "^7.4.0"

[tool.poetry.scripts]
quote-of-the-day = "quote_of_the_day.cli:main"

[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"
```

**Step 2: 创建 .gitignore**

```
__pycache__/
*.py[cod]
*$py.class
.pytest_cache/
dist/
build/
*.egg-info/
.venv/
venv/
```

**Step 3: 创建 README.md**

```markdown
# Quote of the Day

终端每日名言工具 - 每次打开终端时显示一句精美的名言

## 安装

```bash
pip install quote-of-the-day
```

## 使用

```bash
quote-of-the-day
```
```

**Step 4: 创建 LICENSE**

```
MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge...
```

**Step 5: 提交**

```bash
git add pyproject.toml .gitignore README.md LICENSE
git commit -m "chore: 初始化项目结构

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## ~~Task 2: 创建本地名言库~~ ✅ COMPLETED (commit 41ea7c4)

**Files:**
- Create: `src/quote_of_the_day/data/quotes.json`

**Step 1: 创建目录结构**

```bash
mkdir -p src/quote_of_the_day/data
```

**Step 2: 创建 quotes.json (精选 20 条名言)**

```json
[
  {"text": "The only way to do great work is to love what you do.", "author": "Steve Jobs"},
  {"text": "Innovation distinguishes between a leader and a follower.", "author": "Steve Jobs"},
  {"text": "Code is like humor. When you have to explain it, it's bad.", "author": "Cory House"},
  {"text": "First, solve the problem. Then, write the code.", "author": "John Johnson"},
  {"text": "Simplicity is the soul of efficiency.", "author": "Austin Freeman"},
  {"text": "Make it work, make it right, make it fast.", "author": "Kent Beck"},
  {"text": "Any fool can write code that a computer can understand. Good programmers write code that humans can understand.", "author": "Martin Fowler"},
  {"text": "Truth can only be found in one place: the code.", "author": "Robert C. Martin"},
  {"text": "The best error message is the one that never shows up.", "author": "Thomas Fuchs"},
  {"text": "Walking on water and developing software from a specification are easy if both are frozen.", "author": "Edward V. Berard"},
  {"text": "It's not a bug – it's an undocumented feature.", "author": "Anonymous"},
  {"text": "Before software can be reusable it first has to be usable.", "author": "Ralph Johnson"},
  {"text": "The most disastrous thing that you can ever learn is your first programming language.", "author": "Alan Kay"},
  {"text": "Programs must be written for people to read, and only incidentally for machines to execute.", "author": "Harold Abelson"},
  {"text": "Always code as if the guy who ends up maintaining your code will be a violent psychopath who knows where you live.", "author": "John Woods"},
  {"text": "Perfection is achieved not when there is nothing more to add, but rather when there is nothing more to take away.", "author": "Antoine de Saint-Exupery"},
  {"text": "Debugging is twice as hard as writing the code in the first place.", "author": "Brian Kernighan"},
  {"text": "The function of good software is to make the complex appear to be simple.", "author": "Grady Booch"},
  {"text": "Good code is its own best documentation.", "author": "Steve McConnell"},
  {"text": "Deleted code is debugged code.", "author": "Jeff Sickel"}
]
```

**Step 3: 提交**

```bash
git add src/quote_of_the_day/data/quotes.json
git commit -m "feat: 添加本地名言库

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## ~~Task 3: 实现名言获取器 (fetcher.py)~~ ✅ COMPLETED (commit ad20cdb)

**Files:**
- Create: `src/quote_of_the_day/__init__.py`
- Create: `src/quote_of_the_day/fetcher.py`
- Create: `tests/test_fetcher.py`

**Step 1: 创建 __init__.py**

```python
"""Quote of the Day - 终端每日名言工具"""
__version__ = "0.1.0"
```

**Step 2: 编写失败的测试**

```python
# tests/test_fetcher.py
from quote_of_the_day.fetcher import get_daily_quote

def test_get_daily_quote_returns_dict():
    quote = get_daily_quote()
    assert isinstance(quote, dict)
    assert "text" in quote
    assert "author" in quote
```

**Step 3: 运行测试验证失败**

```bash
pytest tests/test_fetcher.py -v
```

Expected: FAIL with "ModuleNotFoundError"

**Step 4: 实现最小功能**

```python
# src/quote_of_the_day/fetcher.py
import json
import hashlib
from datetime import date
from pathlib import Path
import requests

def get_daily_quote():
    """获取每日名言,优先API,失败时回退到本地库"""
    try:
        response = requests.get("https://api.quotable.io/random", timeout=2)
        if response.status_code == 200:
            data = response.json()
            return {"text": data["content"], "author": data["author"]}
    except:
        pass

    quotes_file = Path(__file__).parent / "data" / "quotes.json"
    with open(quotes_file, "r", encoding="utf-8") as f:
        quotes = json.load(f)

    today = date.today().isoformat()
    index = int(hashlib.md5(today.encode()).hexdigest(), 16) % len(quotes)
    return quotes[index]
```

**Step 5: 运行测试验证通过**

```bash
pytest tests/test_fetcher.py -v
```

Expected: PASS

**Step 6: 提交**

```bash
git add src/quote_of_the_day/__init__.py src/quote_of_the_day/fetcher.py tests/test_fetcher.py
git commit -m "feat: 实现名言获取器

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 4: 实现显示渲染器 (display.py)

**Files:**
- Create: `src/quote_of_the_day/display.py`
- Create: `tests/test_display.py`

**Step 1: 编写失败的测试**

```python
# tests/test_display.py
from quote_of_the_day.display import display_quote

def test_display_quote_accepts_dict():
    quote = {"text": "Test quote", "author": "Test Author"}
    display_quote(quote)
```

**Step 2: 运行测试验证失败**

```bash
pytest tests/test_display.py -v
```

Expected: FAIL

**Step 3: 实现最小功能**

```python
# src/quote_of_the_day/display.py
import random
from rich.console import Console
from rich.panel import Panel

def display_quote(quote):
    """使用 rich Panel 显示名言"""
    console = Console()
    colors = ["cyan", "magenta", "green", "yellow"]
    border_color = random.choice(colors)
    text = f'"{quote["text"]}"\n\n— {quote["author"]}'
    panel = Panel(text, border_style=border_color, expand=False, width=min(80, console.width))
    console.print(panel, justify="center")
```

**Step 4: 运行测试验证通过**

```bash
pytest tests/test_display.py -v
```

Expected: PASS

**Step 5: 提交**

```bash
git add src/quote_of_the_day/display.py tests/test_display.py
git commit -m "feat: 实现显示渲染器

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 5: 实现 CLI 入口 (cli.py)

**Files:**
- Create: `src/quote_of_the_day/cli.py`
- Create: `src/quote_of_the_day/__main__.py`

**Step 1: 实现 cli.py**

```python
# src/quote_of_the_day/cli.py
from .fetcher import get_daily_quote
from .display import display_quote

def main():
    """CLI 入口点"""
    quote = get_daily_quote()
    display_quote(quote)

if __name__ == "__main__":
    main()
```

**Step 2: 实现 __main__.py**

```python
# src/quote_of_the_day/__main__.py
from .cli import main

if __name__ == "__main__":
    main()
```

**Step 3: 测试 CLI**

```bash
python -m quote_of_the_day
```

Expected: 显示一个带彩色边框的名言面板

**Step 4: 提交**

```bash
git add src/quote_of_the_day/cli.py src/quote_of_the_day/__main__.py
git commit -m "feat: 实现 CLI 入口

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 6: 实现 Shell 集成安装器 (installer.py)

**Files:**
- Create: `src/quote_of_the_day/installer.py`
- Modify: `src/quote_of_the_day/cli.py`

**Step 1: 实现 installer.py**

```python
# src/quote_of_the_day/installer.py
from pathlib import Path

def install():
    """自动集成到 shell 配置"""
    home = Path.home()
    shells = [home / ".bashrc", home / ".zshrc"]
    line = "quote-of-the-day\n"

    for shell_config in shells:
        if shell_config.exists():
            with open(shell_config, "r") as f:
                content = f.read()
            if "quote-of-the-day" not in content:
                with open(shell_config, "a") as f:
                    f.write(f"\n# Quote of the Day\n{line}")
                print(f"✓ 已添加到 {shell_config}")
            else:
                print(f"✓ {shell_config} 已配置")

def uninstall():
    """从 shell 配置中移除"""
    home = Path.home()
    shells = [home / ".bashrc", home / ".zshrc"]

    for shell_config in shells:
        if shell_config.exists():
            with open(shell_config, "r") as f:
                lines = f.readlines()
            with open(shell_config, "w") as f:
                skip = False
                for line in lines:
                    if "# Quote of the Day" in line:
                        skip = True
                        continue
                    if skip and "quote-of-the-day" in line:
                        skip = False
                        continue
                    f.write(line)
            print(f"✓ 已从 {shell_config} 移除")
```

**Step 2: 修改 cli.py 添加参数**

```python
# src/quote_of_the_day/cli.py
import sys
from .fetcher import get_daily_quote
from .display import display_quote
from .installer import install, uninstall

def main():
    """CLI 入口点"""
    if len(sys.argv) > 1:
        if sys.argv[1] == "--install":
            install()
            return
        elif sys.argv[1] == "--uninstall":
            uninstall()
            return

    quote = get_daily_quote()
    display_quote(quote)
```

**Step 3: 测试安装功能**

```bash
python -m quote_of_the_day --install
```

Expected: 显示配置成功消息

**Step 4: 提交**

```bash
git add src/quote_of_the_day/installer.py src/quote_of_the_day/cli.py
git commit -m "feat: 实现 Shell 集成安装器

Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>"
```

---

## Task 7: 完善 README 文档

**Files:**
- Modify: `README.md`

**Step 1: 更新 README（含 badges + 完整使用说明）**

```markdown
# 💬 Quote of the Day

> 每次打开终端，都多一份哲思。

[![PyPI version](https://badge.fury.io/py/quote-of-the-day.svg)](https://badge.fury.io/py/quote-of-the-day)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Tests](https://github.com/YOUR_USERNAME/quote-of-the-day/actions/workflows/test.yml/badge.svg)](https://github.com/YOUR_USERNAME/quote-of-the-day/actions)

终端每日名言工具 - 每次打开终端时，屏幕中央优雅浮现一句彩色边框名言。

## ✨ 效果预览

<!-- 录制 GIF 后替换此处 -->
```
╭──────────────────────────────────────────────────────────╮
│  "The only way to do great work is to love what you do." │
│                                                          │
│                                        — Steve Jobs      │
╰──────────────────────────────────────────────────────────╯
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

- 🌐 **在线优先**: 优先从 quotable.io API 获取新鲜名言
- 📦 **本地回退**: 网络不可用时自动使用内置名言库
- 📅 **每日固定**: 同一天始终显示相同名言
- ⚡ **快速响应**: 2 秒 API 超时，不阻塞终端启动
- 🎨 **彩色渲染**: 随机彩色边框（cyan / magenta / green / yellow）

## 许可证

MIT License
```

**Step 2: 替换 YOUR_USERNAME**

将 README 中的 `YOUR_USERNAME` 替换为实际 GitHub 用户名。

**Step 3: 提交**

```bash
git add README.md
git commit -m "docs: 完善 README，添加 badges 和效果预览

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## Task 8: 添加 GitHub Actions CI 测试

**Files:**
- Create: `.github/workflows/test.yml`

**Step 1: 创建目录**

```bash
mkdir -p .github/workflows
```

**Step 2: 创建 test.yml**

```yaml
name: Tests

on:
  push:
    branches: ["**"]
  pull_request:
    branches: ["**"]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.8", "3.11"]

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install requests rich pytest
          pip install -e .

      - name: Run tests
        run: pytest tests/ -v
```

**Step 3: 提交**

```bash
git add .github/workflows/test.yml
git commit -m "ci: 添加 GitHub Actions 自动测试

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## Task 9: 添加 PyPI 自动发布流

**Files:**
- Create: `.github/workflows/publish.yml`

**Step 1: 创建 publish.yml**

```yaml
name: Publish to PyPI

on:
  push:
    tags:
      - "v*"

jobs:
  publish:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install Poetry
        run: pip install poetry

      - name: Build package
        run: poetry build

      - name: Publish to PyPI
        uses: pypa/gh-action-pypi-publish@release/v1
        with:
          password: ${{ secrets.PYPI_API_TOKEN }}
```

**Step 2: 配置说明**

在 GitHub 仓库 Settings → Secrets and variables → Actions 中添加:
- `PYPI_API_TOKEN`: PyPI 账号的 API Token

发布命令: `git tag v0.1.0 && git push origin v0.1.0`

**Step 3: 提交**

```bash
git add .github/workflows/publish.yml
git commit -m "ci: 添加 PyPI 自动发布工作流

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## 完成

所有任务完成后,项目结构如下:

```
quote-of-the-day/
├── .github/
│   └── workflows/
│       ├── test.yml
│       └── publish.yml
├── src/
│   └── quote_of_the_day/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── fetcher.py
│       ├── display.py
│       ├── installer.py
│       └── data/
│           └── quotes.json
├── tests/
│   ├── test_fetcher.py
│   └── test_display.py
├── docs/
│   └── plans/
│       ├── 2026-03-04-quote-of-the-day-design.md
│       └── 2026-03-04-quote-of-the-day-implementation.md
├── pyproject.toml
├── .gitignore
├── README.md
└── LICENSE
```

**验收标准**:
- `python -m quote_of_the_day` 能正常显示彩色名言面板
- `quote-of-the-day --install` 能成功写入 shell 配置
- 所有测试通过 (`pytest -v`)
- GitHub Actions CI 绿色
- 推送 `v*` tag 后自动发布到 PyPI
