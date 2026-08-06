# run with pytest 0_pytest.py
from calc import square
import pytest

def test_positive():
    assert square(2) == 4
    assert square(3) == 9

def test_negative():
    assert square(-2) == 4
    assert square(-3) == 9

def test_zero():
    assert square(0) == 0

def test_str():
    with pytest.raises(TypeError):
        square("cat")



# from calc import square

# def main():
#     test_square()

# def test_square():
#     # if square(2) != 4:
#     #     print("Square function error: 2 squared not showing 4.")
#     # if square(3) != 9:
#     #     print("Square function error: 3 squared not showing 9.")

#     try:
#         assert square(2) == 4
#     except AssertionError:
#         print("Square function error: 2 squared not showing 4.")

#     try:
#         assert square(3) == 9
#     except AssertionError:
#         print("Square function error: 3 squared not showing 9.")

#     try:
#         assert square(4) == 16
#     except AssertionError:
#         print("Square function error: 4 squared not showing 16.")

# if __name__ == "__main__":
#     main()
