#define main
def main():

    #get a phrase from user
    phrase = input()

    #split different phrases
    phrase = phrase.split()

    #print
    print(dotdotdot(phrase))

#define dotdotdot function
def dotdotdot(splitted):

    #join function used, ... will be added on the array list
    return "...".join(splitted)

#call main
main()
