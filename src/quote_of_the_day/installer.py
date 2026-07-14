# src/quote_of_the_day/installer.py
from pathlib import Path

MARKER = "# Quote of the Day"
COMMAND = "quote-of-the-day"

def install():
    """自动集成到 shell 配置"""
    home = Path.home()
    shells = [home / ".bashrc", home / ".zshrc"]

    for shell_config in shells:
        if shell_config.exists():
            with open(shell_config, "r", encoding="utf-8") as f:
                content = f.read()
            if MARKER not in content:
                with open(shell_config, "a", encoding="utf-8") as f:
                    f.write(f"\n{MARKER}\n{COMMAND}\n")
                print(f"✓ 已添加到 {shell_config}")
            else:
                print(f"✓ {shell_config} 已配置")

def uninstall():
    """从 shell 配置中移除"""
    home = Path.home()
    shells = [home / ".bashrc", home / ".zshrc"]

    for shell_config in shells:
        if shell_config.exists():
            with open(shell_config, "r", encoding="utf-8") as f:
                content = f.read()
            new_content = content.replace(f"\n{MARKER}\n{COMMAND}\n", "")
            if new_content != content:
                with open(shell_config, "w", encoding="utf-8") as f:
                    f.write(new_content)
                print(f"✓ 已从 {shell_config} 移除")
            else:
                print(f"✓ {shell_config} 中未找到配置")
