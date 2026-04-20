from problemset1and2.bank import value

def test_uppercase():
    assert value("HELLO") == 0
    assert value("HEY") == 20
    assert value("MORNING") == 100
    assert value("HI") == 20

def test_lowercase():
    assert value("hello") == 0
    assert value("hey") == 20
    assert value("morning") == 100
    assert value("hi") == 20


def test_integers():
    assert value("101") == 100
    assert value("12") == 100
    assert value("13") == 100
    assert value("65") == 100
