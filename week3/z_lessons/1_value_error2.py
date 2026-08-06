def main():
    print(f"x is {get_int()}.")

def get_int():
    # add a loop while doing this
    while True:

        try:
            return int(input("What's x? "))
        except ValueError:
            print("x inputted is not an integer.")

main()
