def main():
    x = input("camelCase: ")

    # call convert_word function and print along the way
    convert_word(x)

# function to do conversion from camel to snake case
def convert_word(word):
    # print snake_case: with end "" so that it wont do next line
    print("snake_case: ", end="")

    # for each letter in word given:
    for letter in word:

        # if uppercase, convert that to _ + lowercase
        if (letter.isupper()):
            print(f"_{letter.lower()}", end="")

        # else, retain that letter
        else:
            print(letter, end="")

    # do next line after loop
    print("")
main()
