from .fetcher import get_daily_quote
from .display import display_quote

def main():
    """CLI 入口点"""
    quote = get_daily_quote()
    display_quote(quote)

if __name__ == "__main__":
    main()
