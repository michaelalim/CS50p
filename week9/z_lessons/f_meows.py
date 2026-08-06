# run mypy f_meows.py to check incompatibility of data type


def meow(num: int) -> str:
    """
    Meow n times

    :param num: number of times to meow
    :type num: int
    :raise TypeError: If n is not an int:
    :return: A string of n meows, one per line
    :rtype: str
    """
    return "meow\n" * num

number: int = int(input("Number: "))
meows: str = meow(number)
print(meows, end="")

"""
This is a docstring
Python ignores everything inside here
"""
