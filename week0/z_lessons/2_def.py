#define main function
def main():

    #get user name
    name = input ("What's your name? ").strip().title()

    #call hello function with argument taken from name var
    hello(name)

#define hello function with user's name parameter; "=World" is if an argument was not given
def hello(user="World"):
    print (f"hello, {user}")

main()
