def main():
    #get a greeting from the user
    greeting = input("Greeting: ").strip().title()

    #use check_greetings if there is the desired greetings
    print(f"${check_greetings(greeting)}")



def check_greetings(greet):
    if greet.startswith("Hello"):
        return 0
    elif greet.startswith("How"):
        return 20
    elif greet.startswith("What"):
        return 100
    else:
        return 100

main()
