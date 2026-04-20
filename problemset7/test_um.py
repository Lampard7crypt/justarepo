from problemset7.um import count

def test1():
    assert count("curriculum") == 0

def test2():
    assert count("um, the uni is, um a few kms from here") == 2
def test3():
    assert count("column1") == 0
def test4():
    assert count("UM, come here tomoror okay") == 1
