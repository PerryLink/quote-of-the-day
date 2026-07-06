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
