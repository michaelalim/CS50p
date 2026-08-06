import random

def main():
    winner_with_replacement = random.choices(["jack", "queen", "king"], k = 2) # can also do weights = [100, 0, 0] to always choose jack
    winner_without_replacement = random.sample(["jack", "queen", "king"], k = 2)

    # can also do random.seed(0) to set randomness into one instance for example it will always be king king at 0th instance making it easier to debug if there's a problem

    print(f"Choices: {winner_with_replacement}") # repeats, e.g. could be queen, queen
    print(f"Sample: {winner_without_replacement}") # never repeats answer

main()
