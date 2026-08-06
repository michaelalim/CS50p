def main():

    # this will be the prompt
    x = get_int("What's x? ")
    print(f"x is {x}.")

def get_int(prompt):
    # add a loop while doing this
    while True:

        try:
            # input What's x? as argument
            # return if the answer is not error
            return int(input(prompt))
        except ValueError:
            # use pass instead of error prompt to just repeat question
            pass

main()
