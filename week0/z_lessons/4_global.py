#global var emoticon
emoticon = ":<"

#define main funciton
def main():

    #make the emoticon globally accessible and editable
    global emoticon

    #call function say and put anybody there
    say("Is anybody there?")

    #reclass emoticon as computer is now happy
    emoticon = ":'>"

    #call function, saying hi to user, now should have happy emoticon
    say ("Oh, hello there!")

#define say()
def say(phrase):

    #print function
    print(phrase, emoticon)

#call main
main()

#Not desirable, as global variables could redefine other functions that are calling that global variable as well
#This is just for showcasing side effect replacing emoticon
