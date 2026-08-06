from convert import convert
import pytest

def test_convert():
    assert convert(1) == 149597870700
    assert convert(2) == 299195741400
    # assert convert("cat") == "AU must be an int or a float"

def test_error():
    with pytest.raises(TypeError):
        convert("1")

def test_decimals():
    # pytest.approx allow tolerance for float to have different decimals at very small variance
    assert convert(.5) == pytest.approx(74798935350)
    assert convert(.001) == pytest.approx(149597870.691, abs = 0.1)
