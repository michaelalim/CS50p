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

def main():
    email = input("What's your email? ").strip()

    # a-z, A-Z, 0-9, and _ included
    if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.edu$", email):
        print("Valid")
    else:
        print("Invalid")

if __name__ == "__main__":
    main()

