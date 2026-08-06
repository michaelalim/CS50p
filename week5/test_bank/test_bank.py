from bank import value

def test_check_greetings():
    assert value("Hello, brother") == 0
    assert value("What's up?") == 100
    assert value("How are you?") == 20
