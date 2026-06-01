# Quote of the Day — 完整项目设计文档

**日期**: 2026-03-04
**项目**: quote-of-the-day
**状态**: 已批准
**版本**: v2（含 GitHub Actions + PyPI 发布）

---

## 1. 项目概述

一个轻量级的 Python CLI 工具，在终端启动时显示每日名言，为开发者提供灵感和动力。

**核心卖点**: 终端每次打开都冷冰冰？`quote-of-the-day` 让每次开启终端都多一份哲思。

**目标受众**: Python 开发者、CLI 工具用户、技术极客

**核心特性**:
- 混合名言来源（优先在线 API，失败时回退到本地库）
- 自动集成到 shell 配置（`~/.bashrc` / `~/.zshrc`）
- 简洁美观的终端显示（使用 `rich` 库彩色 Panel）
- 每日固定（基于日期哈希，同一天始终显示相同名言）
- 快速响应（API 超时 2 秒，失败即回退，不阻塞终端启动）

---

## 2. 技术栈

| 技术 | 版本 | 用途 |
|------|------|------|
| Python | 3.8+ | 运行时 |
| requests | ^2.31.0 | HTTP API 调用 |
| rich | ^13.7.0 | 终端美化渲染 |
| Poetry | latest | 项目管理 & 打包 |
| pytest | ^7.4.0 | 单元测试 |
| GitHub Actions | — | CI/CD 自动化 |

---

## 3. 最终文件结构

```
quote-of-the-day/
├── .github/
│   └── workflows/
│       ├── test.yml              # push/PR 时自动运行 pytest
│       └── publish.yml           # 推送 v* tag 时自动发布到 PyPI
├── src/
│   └── quote_of_the_day/
│       ├── __init__.py           # 版本号
│       ├── __main__.py           # python -m quote_of_the_day 入口
│       ├── cli.py                # main() 函数 + --install/--uninstall 参数
│       ├── fetcher.py            # 名言获取（API + 本地回退 + 日期哈希）
│       ├── display.py            # Rich Panel 渲染
│       ├── installer.py          # Shell 自动集成（写入/删除 .bashrc/.zshrc）
│       └── data/
│           └── quotes.json       # 本地名言库（20 条精选）
├── tests/
│   ├── test_fetcher.py           # 测试 get_daily_quote()
│   └── test_display.py           # 测试 display_quote()
├── docs/
│   └── plans/
│       ├── 2026-03-04-quote-of-the-day-design.md
│       └── 2026-03-04-quote-of-the-day-implementation.md
├── pyproject.toml                # Poetry 配置 + 依赖
├── .gitignore
├── README.md                     # 含 badges、demo 说明、安装指南
└── LICENSE                       # MIT License
```

---

## 4. 架构设计

### 4.1 三层架构

```
┌─────────────────────────────────────┐
│          展示层 (display.py)         │
│  rich.Panel + 4色随机边框 + 居中     │
└─────────────────┬───────────────────┘
                  │ quote dict
┌─────────────────▼───────────────────┐
│          业务层 (fetcher.py)         │
│  日期哈希选取 + 错误处理             │
└──────┬──────────────────────────────┘
       │                │ 失败回退
┌──────▼──────┐  ┌──────▼──────────────┐
│  在线 API   │  │  本地 quotes.json   │
│ quotable.io │  │  (20条精选名言)     │
└─────────────┘  └─────────────────────┘
```

### 4.2 数据流程

```
用户打开终端
    ↓
Shell 配置自动调用 quote-of-the-day（由 installer.py 写入）
    ↓
cli.py::main() → 解析命令行参数
    │
    ├─ --install  → installer.py::install()
    ├─ --uninstall → installer.py::uninstall()
    └─ (无参数)   → 继续
    ↓
fetcher.py::get_daily_quote()
    ├─ 尝试 GET https://api.quotable.io/random（2秒超时）
    │   └─ 成功 → 返回 {"text": ..., "author": ...}
    └─ 失败（任何异常）→ 读取 quotes.json
        └─ 基于今日日期 MD5 哈希选取固定索引
    ↓
display.py::display_quote(quote)
    └─ rich.Panel(文字, border_style=随机颜色, width=min(80, terminal_width))
    ↓
终端居中输出名言面板
```

---

## 5. 核心组件详细设计

### 5.1 fetcher.py — 名言获取器（已完成）

**职责**: 返回格式统一的名言字典 `{"text": str, "author": str}`

**逻辑**:
1. 发起 GET `https://api.quotable.io/random`，超时 2 秒
2. HTTP 200 → 从 `data["content"]` 和 `data["author"]` 构建返回值
3. 任何异常（网络、非200、解析失败）→ 捕获并静默回退
4. 读取 `data/quotes.json`，用 `hashlib.md5(today.encode())` 计算索引

### 5.2 display.py — 显示渲染器

**职责**: 使用 `rich.Panel` 将名言渲染为终端彩色面板

**实现要点**:
- 颜色池: `["cyan", "magenta", "green", "yellow"]`，`random.choice()` 选取
- 宽度: `min(80, console.width)`，自适应终端
- 文本格式: `"[italic]{text}[/italic]\n\n— {author}"`
- 对齐: `justify="center"`

### 5.3 cli.py — CLI 入口

**职责**: 解析参数，分发到对应模块

**参数**:
- `--install`: 调用 `installer.install()`
- `--uninstall`: 调用 `installer.uninstall()`
- `--version`: 显示版本号（来自 `__version__`）
- 无参数: 获取并显示名言

### 5.4 installer.py — Shell 集成

**职责**: 在 shell 配置文件中写入/删除 `quote-of-the-day` 调用行

**支持的 shell**: Bash (`~/.bashrc`)、Zsh (`~/.zshrc`)

**写入格式**:
```bash
# Quote of the Day
quote-of-the-day
```

**安全机制**: 写入前检查是否已存在 `quote-of-the-day`，避免重复写入

### 5.5 __main__.py — 模块入口

允许 `python -m quote_of_the_day` 直接运行

---

## 6. GitHub Actions

### 6.1 test.yml

```yaml
触发: push 到任意分支, pull_request
矩阵: Python 3.8, 3.11
步骤: checkout → setup-python → pip install -e ".[dev]" → pytest -v
```

### 6.2 publish.yml

```yaml
触发: push tags 匹配 v*
步骤: checkout → setup-python → pip install poetry → poetry build → pypa/gh-action-pypi-publish
需要 Secret: PYPI_API_TOKEN
```

---

## 7. 错误处理策略

| 场景 | 处理方式 |
|------|----------|
| API 网络超时 | 2秒后自动捕获，静默回退到本地库 |
| API 返回非200 | `if response.status_code == 200` 判断，否则回退 |
| API 返回格式异常 | `except Exception` 捕获，回退 |
| 本地 quotes.json 不存在 | 应终止并显示友好错误（`rich.print("[red]本地名言库丢失..."）` |
| Shell 配置文件不存在 | 跳过该 shell，不报错 |
| 终端宽度过小 | `min(80, console.width)` 自动适配 |

---

## 8. 测试策略

### test_fetcher.py（已存在）
- `test_get_daily_quote_returns_dict`: 验证返回 dict 且含 `text`/`author` 键

### test_display.py（待创建）
- `test_display_quote_accepts_dict`: 验证函数接受合法输入不抛异常
- 使用 `rich.Console(force_terminal=True)` 捕获输出

---

## 9. README 设计

结构:
1. **标题 + emoji logo** + 一句话标语
2. **Badges**: PyPI 版本 | Python 3.8+ | License MIT | CI 状态
3. **Demo**: GIF 占位（`docs/demo.gif`，后续录制）
4. **安装**: `pip install quote-of-the-day`
5. **使用**: 手动运行 + Shell 自动集成 + 卸载
6. **特性列表**
7. **贡献指南**

---

## 10. 实现顺序（剩余任务）

| 顺序 | 任务 | 文件 |
|------|------|------|
| 4 | 实现显示渲染器 | `display.py` + `test_display.py` |
| 5 | 实现 CLI 入口 | `cli.py` + `__main__.py` |
| 6 | 实现 Shell 安装器 | `installer.py` + 更新 `cli.py` |
| 7 | 完善 README | `README.md` |
| 8 | 添加 GitHub Actions | `.github/workflows/test.yml` |
| 9 | 添加 PyPI 发布流 | `.github/workflows/publish.yml` |

---

## 11. 验收标准

- [ ] `python -m quote_of_the_day` 能正常运行并显示彩色名言面板
- [ ] `quote-of-the-day --install` 能成功写入 shell 配置
- [ ] 所有测试通过（`pytest -v`）
- [ ] GitHub Actions CI 绿色
- [ ] 项目可通过 `poetry publish` 发布到 PyPI
