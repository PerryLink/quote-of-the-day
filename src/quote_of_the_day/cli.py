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

if __name__ == "__main__":
    main()
