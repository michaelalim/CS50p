def main():
    # get an input from user
    get_input = input("Input: ")

    # prepare a list for checking
    letters = []

    # if letter in the input is not a vowel, add it on the list
    for letter in get_input:
        if not (letter.lower() == "a" or letter.lower() == "e" or letter.lower() == "i" or letter.lower() == "o" or letter.lower() == "u"):
            letters.append(letter)

    # print array, with no space in between
    print("".join(letters))

main()
