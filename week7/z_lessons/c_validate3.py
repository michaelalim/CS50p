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

# \d decimal digit
# \D not a decimal digit
# \s whitespace chars
# \S not a whitespace character
# \w word character (letters, numbers, underscore)
# \W not a word character

# A|B means A or B
# (...) group
# (?:...) non capturing version

# re.IGNORECASE
# re.MULTILINE
# re.DOTALL

import re

def main():
    email = input("What's your email? ").strip()

    if re.search(r"^(\w|\.  )+@(\w+\.)?\w+\.(edu|org|com|net|gov|ph)$", email, re.IGNORECASE):
        print("Valid")
    else:
        print("Invalid")
0
if __name__ == "__main__":
    main()

