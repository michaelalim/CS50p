from plates import is_valid

def test_is_valid():
    assert is_valid("sy12345") == False
    assert is_valid("123") == False
    assert is_valid("yup012") == False
    assert is_valid("!123a") == False
    assert is_valid("ab12cd") == False
    assert is_valid("cs50p") == False
    assert is_valid("AB-CD") == False
    assert is_valid("ha1234") == True

