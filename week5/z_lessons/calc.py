def main():
    x = int(input("What's x? "))
    print(f"The square of {x} is {square(x):,}.")

def square(num):
    return int(num * num)

if __name__ == "__main__":
    main()
