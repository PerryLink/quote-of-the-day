from quote_of_the_day.fetcher import get_daily_quote

def test_get_daily_quote_returns_dict():
    quote = get_daily_quote()
    assert isinstance(quote, dict)
    assert "text" in quote
    assert "author" in quote
