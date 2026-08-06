from numb3rs import validate

def test_validate():
    assert validate("255.255.255.255") == True
    assert validate("0.0.0.0") == True
    assert validate("0.000.000.000") == False
    assert validate("001.002.003.004") == False
    assert validate("199.199.199.199") == True
    assert validate("199.300.300.300") == False
    assert validate("255.255.255.255.255") == False
