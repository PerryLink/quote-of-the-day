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
    except (requests.RequestException, ValueError, KeyError):
        pass

    quotes_file = Path(__file__).parent / "data" / "quotes.json"
    with open(quotes_file, "r", encoding="utf-8") as f:
        quotes = json.load(f)

    today = date.today().isoformat()
    index = int(hashlib.md5(today.encode()).hexdigest(), 16) % len(quotes)
    return quotes[index]
