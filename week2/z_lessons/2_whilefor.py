# ask user for how many meows they want, it will only break once they type in a number more than 0

def main():
    # make the user input a number of meow that's more than 0
    # while True:
    #     n = int(input("How many meows would you love to see? "))
    #     if n > 0:
    #         break

    # another solution is making another function, to show usage of return rather than break, use the number being returned by get_number() to meow()
    meow(get_number())

# define get_number()
def get_number():
    while True:
        n = int(input("How many meows would you love to see? "))
        if n > 0:
            return n

# define meow
def meow(meows):

    # for loop a number of meow
    for _ in range (meows):
        print("meow")

main()
