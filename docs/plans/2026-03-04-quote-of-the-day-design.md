# Quote of the Day - 项目设计文档

**日期**: 2026-03-04
**项目**: quote-of-the-day
**状态**: 已批准

## 1. 项目概述

一个轻量级的 Python CLI 工具,在终端启动时显示每日名言,为开发者提供灵感和动力。

**核心特性**:
- 混合名言来源(优先 API,失败时回退到本地库)
- 自动集成到 shell 配置
- 简洁美观的终端显示(使用 rich 库)

## 2. 架构设计

### 2.1 三层架构

**数据层 - 名言获取**
- 优先使用 quotable.io API 获取在线名言
- API 失败时回退到本地 JSON 文件(内置 50-100 条精选名言)
- 超时机制: 2 秒
- 每日固定: 基于日期哈希,同一天显示相同名言

**业务层 - 核心逻辑**
- 名言选择策略: 日期哈希算法
- 错误处理: 网络失败、API 限流、本地文件损坏
- 缓存机制: 可选的本地缓存

**展示层 - 终端渲染**
- 使用 rich.Panel 组件
- 彩色边框(随机选择: cyan, magenta, green, yellow)
- 居中显示,自适应终端宽度(最大 80 字符)
- 格式: 名言文本 + 作者署名

## 3. 项目结构

```
quote-of-the-day/
├── src/
│   └── quote_of_the_day/
│       ├── __init__.py
│       ├── __main__.py          # 入口点
│       ├── cli.py               # CLI 命令处理
│       ├── fetcher.py           # 名言获取(API + 本地回退)
│       ├── display.py           # Rich 渲染逻辑
│       ├── installer.py         # Shell 集成安装脚本
│       └── data/
│           └── quotes.json      # 本地名言库
├── tests/
│   ├── test_fetcher.py
│   └── test_display.py
├── pyproject.toml
├── README.md
└── LICENSE
```

## 4. 核心组件

### 4.1 fetcher.py - 名言获取器

**职责**:
1. 尝试从 quotable.io API 获取随机名言(2 秒超时)
2. 如果失败,从本地 quotes.json 随机选择
3. 使用日期哈希确保每天显示相同名言
4. 返回格式: `{"text": "...", "author": "..."}`

**API 端点**: `https://api.quotable.io/random`

### 4.2 display.py - 显示渲染器

**使用 rich.panel.Panel**:
- 边框样式: 随机选择(cyan, magenta, green, yellow)
- 对齐方式: center
- 宽度: 自适应终端宽度,最大 80 字符
- 格式: 名言文本 + 作者署名

### 4.3 installer.py - Shell 集成

**功能**:
- 自动检测并修改 shell 配置文件:
  - `~/.bashrc` (Bash)
  - `~/.zshrc` (Zsh)
- 添加行: `quote-of-the-day`
- 提供卸载功能

## 5. 数据流程

```
用户打开终端
    ↓
Shell 配置自动调用 quote-of-the-day
    ↓
fetcher.py 尝试 API 调用
    ↓
成功? → 返回在线名言
    ↓
失败? → 从本地 quotes.json 读取
    ↓
display.py 使用 rich.Panel 渲染
    ↓
显示在终端中央
```

## 6. 错误处理策略

- **网络超时**: 2 秒超时后自动回退到本地库
- **API 限流**: 捕获 429 错误,回退到本地库
- **本地文件损坏**: 显示友好错误提示,建议重新安装
- **Shell 集成失败**: 提供手动集成说明

## 7. 安装与使用

### 7.1 安装方式

```bash
pip install quote-of-the-day
quote-of-the-day --install  # 自动集成到 shell
```

### 7.2 使用方式

- **自动**: 每次打开终端自动显示
- **手动**: 运行 `quote-of-the-day` 命令

## 8. 技术栈

- **语言**: Python 3.8+
- **依赖库**:
  - `requests`: HTTP 请求
  - `rich`: 终端美化
- **打包工具**: Poetry
- **测试框架**: pytest

## 9. 下一步

- 创建详细的实现计划
- 实现核心功能
- 编写测试
- 发布到 PyPI
