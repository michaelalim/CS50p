def main():

    #take a number from user (int)
    n = int(input("What's your number? "))

    #call is_even function and print answer
    if(is_even(n) == True):
        print(f"{n} is even.")
    else:
        print(f"{n} is odd.")

#define is even function
def is_even(num):

    #pythonic return of boolean, answer will be true or false nevertheless
    return n % 2 == 0

main()
