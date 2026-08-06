# generators

def main():

    n = int(input("What's n? "))

    for s in sheep(n):
        print(s)

def sheep(num):
    for i in range(num):
        yield "🐑" * (i + 1)

if __name__ == "__main__":
    main()
