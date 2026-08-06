# re validates pattern; e.g. email addressed with @ and .com or .org etc

# . any character except newline
# * 0 or more repetitions
# + 1 or more repetitions
# ? 0 or 1 repetition
# {m} m repetitions
# {m,n} m to n repetitions

# ^ matches the start of the string
# $ matches the end of the string or just before the newline at the end of the string

# [] set of characters
# [^] complementing the set

import re

name = input("What's your name? ").strip()

# this is same as matches = re.search...
# if matches:...
if (matches := re.search(r"^(.+), *(.+)$", name)):

    # last, first = matches.groups()

    # same as
    # last = matches.group(1)
    # first = matches.group(2)

    # most easily understandable code
    name = f"{matches.group(2)} {matches.group(1)}"

print(f"hello, {name}")

