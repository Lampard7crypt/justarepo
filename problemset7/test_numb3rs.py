from problemset7.numb3rs import validate

def test_larger():
    assert validate("512.512.1000.1000") == False


def test_okay():
    assert validate("250.75.36.55") == True


def test_bigger():
    assert validate("25.298.2.258") == False
