def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # look for errors, instead of confirming validity, to return invalid immediately

    # 2 minimum, 6 maximum
    # this first before s[0] and s[1] so no error
    if not (len(s) >= 2 and len(s) <= 6):
        return False

    # start at two letters
    if not (s[0].isalpha() and s[1].isalpha()):
        return False

    # no numbers in between letters
    check = ""
    for letter in s:
        if letter.isalpha():
            if not (check == "" or check.isalpha()):
                return False
        check = letter

    check2 = ""
    for letter in s:
        if (letter.isnumeric() and check2.isalpha() and int(letter) == 0):
            return False
        check2 = letter

    # is alphanum
    for letter in s:
        if not letter.isalnum():
            return False

    return True

if __name__ == "__main__":
    main()
