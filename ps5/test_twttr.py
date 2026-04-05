from twttr import shorten

def test_lowercase():
    assert shorten("twitter") == "twttr"

def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"

def test_numbers_and_punctuation():
    assert shorten("CS50!") == "CS50!"

def test_empty():
    assert shorten("") == ""
