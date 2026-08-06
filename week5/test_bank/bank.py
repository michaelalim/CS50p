def main():
    #get a greeting from the user
    greeting = input("Greeting: ").strip().title()

    #use check_greetings if there is the desired greetings
    print(f"${value(greeting)}")



def value(greetings):
    if greetings.startswith("Hello"):
        return 0
    elif greetings.startswith("How"):
        return 20
    elif greetings.startswith("What"):
        return 100
    else:
        return 100

main()
