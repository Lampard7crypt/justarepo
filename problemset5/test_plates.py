from problemset1and2.plates import is_valid

def test_length():
    assert is_valid("A") == False
    assert is_valid("HELLO, WORLD") == False
    assert is_valid("HI") == True
    assert is_valid("GREETING") == False

def test_start_with_two_letters():
    assert is_valid("CS50") == True
    assert is_valid("C50") == False
    assert is_valid("50") == False

def test_numbers_at_end():
    assert is_valid("CS50") == True
    assert is_valid("CS5A") == False
    assert is_valid("CS05") == False

def test_zero_in_middle():
    assert is_valid("CS05") == False

def test_punctuation():
    assert is_valid("CS.50") == False

def test_letters_after_numbers():
    assert is_valid("AAA22A") == False

def test_all_letters():
    assert is_valid("HELLO") == True

def test_all_numbers_start():
    assert is_valid("123456") == False
