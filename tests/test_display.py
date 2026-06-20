from quote_of_the_day.display import display_quote

def test_display_quote_accepts_dict():
    quote = {"text": "Test quote", "author": "Test Author"}
    display_quote(quote)  # 不应抛出异常
