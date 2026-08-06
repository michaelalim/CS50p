#define main program
def main():
    #take a number from user
    n = float(input("Give me a number: "))

    #call square function with par n, print it, put commas as well as round it to two decimal places, ref 1_calculator.py
    print(f"The square of the number is: {square(n):,.2f}")


#define square function with argument num
def square(num):
    #return square of the argument (could also be pow(n, 2), or num * num)
    return num ** 2

#call main function
main()
