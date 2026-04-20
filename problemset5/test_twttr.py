from problemset1and2.twttr import shorten

def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("HELLO") == "HLL"
    assert shorten("DAVID") == "DVD"
def test_lowercase():
    assert shorten("twttr") == "twttr"
    assert shorten("hello") == "hll"
    assert shorten("david") == "dvd"
def test_mixofnums():
    assert shorten("cs50") == "cs50"
    assert shorten("secret101") == "scrt101"
def test_punctuation():
    assert shorten("What's your name?") == "Wht's yr nm?"
    assert shorten("!@#$%,.") == "!@#$%,."
    assert shorten("Hello, World!") == "Hll, Wrld!"
