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
