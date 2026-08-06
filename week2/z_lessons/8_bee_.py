# only correctly formulated guess check on words dictionary
# I'm not sure how to remove words from dictionary as the while function is based on the len(words)
# check 10_bee.py with the use of pop

words = {"PAIR": 4, "HAIR": 4, "CHAIR": 5, "GRAPHIC" : 7}

def main():
    print("Welcome to Spelling Bee!")
    print("Your letters are A I P C R H G")

    while (len(words) > 0):
        print(f"{len(words)} words left!")
        guess = input("Guess a word: ")
        # TODO

        if(check_dict(guess,len(words))):
            print("Good guess!")
        else:
            print("LOL nt")

    print("That's the game!")

def check_dict(guess, left):
    for word in words:
        if(guess == word):
            return True

    return False

main()
