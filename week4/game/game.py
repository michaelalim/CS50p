import random


def main():
    # infinite loop on getting level, if level is 0 or less than 0, ask for another level
    while True:
        try:
            level = int(input("Level: "))

            if level > 0:
                break

        except ValueError:
            pass
        except EOFError:
            break

    # make a random guesser after determining the level
    random_int = random.randint(1, level)

    # infinite loop for guessing
    while True:
        try:
            guess = int(input("Guess: "))

            # if guess is less or equal 0, make another guess, continue the loop, dont mind further code
            if guess <= 0:
                continue

            # decision
            if guess == random_int:
                print("Just right!")
                break
            elif guess > random_int:
                print("Too large!")
            else:
                print("Too small!")

        except ValueError:
            pass
        except EOFError:
            break


main()
