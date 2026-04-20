import pytest
from problemset3.fuel import convert, gauge
def test_convert():
    assert convert("1/2") == 50
    assert convert("1/4") == 25
def test_valueerror():
    with pytest.raises(ValueError):
        convert("abc")
def test_valueerror():
    with pytest.raises(ValueError):
        convert("-2/4")
def test_zerodiv():
    with pytest.raises(ZeroDivisionError):
        convert("3/0")
def test_gauge():
    assert gauge(24) == "24%"
def test_extreme():
    assert gauge(1) == "E"
    assert gauge(99) == "F"
def test_percent_symbol():
    assert gauge(4) == "4%"

