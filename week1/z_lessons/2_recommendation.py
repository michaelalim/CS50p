def main():

    #get input from user on difficulty
    difficulty = input("Difficulty: Difficult or Casual? ").strip().title()

    #if answer written is not in the choices
    if not (difficulty == "Difficult" or difficulty == "Casual"):
        print("Error: Input either Difficult or Casual")

        #stop program if error on difficulty is main
        return

    #get input from user for player count
    players = input("No. of Players: Single or Multiplayer? ").strip().title()

    #if answer written is not in the choices as well
    if not (players == "Single" or players == "Multiplayer"):
        print("Error: Input either Single or Multiplayer.")

        #stop program if error is made
        return

    if (difficulty == "Difficult" and players == "Single"):
        recommend("Baldur's Gate")
    if (difficulty == "Casual" and players == "Single"):
        recommend("Elden Ring")
    if (difficulty == "Difficult" and players == "Multiplayer"):
        recommend("Checkmate on Alice in Borderland")
    if (difficulty == "Casual" and players == "Multiplayer"):
        recommend("League of Legends")


def recommend(game):
    print("Maybe you would like", game)

main()
