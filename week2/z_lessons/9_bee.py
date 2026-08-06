# only correctly formulated guess check on words dictionary
# I'm not sure how to remove words from dictionary as the while function is based on the len(words)

words = {"PAIR": 4, "HAIR": 4, "CHAIR": 5, "GRAPHIC": 7}

def main():
    print("Welcome to Spelling Bee!")
    print("Your letters are A I P C R H G")

    while (len(words) > 1):
        print(f"{len(words) - 1} words left!")
        guess = input("Guess a word: ")
        # TODO

        if guess == "GRAPHIC":
            words.clear()
            print("You've won by guessing the word using all letters!")
            return

        if(check_dict(guess)):
            points = words.pop(guess)
            print(f"Good guess! You scored {points} points")
        else:
            print("LOL nt")

    print("That's the game!")

def check_dict(guess):
    for word in words:
        if(guess == word):
            return True

    return False

main()
