from um import count
import pytest

def test_count():
    assert count("yummy") == 0
    assert count(":) um. :(") == 1
    assert count("Um um uM") == 3
    assert count("hello, um, world") == 1
    assert count("um, hello, um, world") == 2
    assert count("um...") == 1
