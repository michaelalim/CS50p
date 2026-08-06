# import sys

# # prepare a list for checking
# letters = []

# def main():
#         # get an input from user
#     get_input = input("Input: ")

#     # if letter in the input is not a vowel, add it on the list
#     for letter in get_input:
#         if shorten(letter) == True:
#             letters.append(letter)
#         else:
#             continue

#     # print array, with no space in between
#     print("".join(letters))


# def shorten(word):
#     if word == " ":
#         return True
#     if not word.isalpha():
#         sys.exit(1)
#     elif not (word == "a" or word == "e" or word == "i" or word == "o" or word == "u"):
#         return True
#     else:
#         return False


# if __name__ == "__main__":
#     main()
