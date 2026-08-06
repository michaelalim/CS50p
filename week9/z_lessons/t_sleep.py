# will be crashing on around 1 million sheeps asked

def main():

    n = int(input("What's n? "))

    for s in sheep(n):
        print(s)

def sheep(num):
    flock = []
    for i in range(num):
        flock.append("🐑" * (i + 1))

    return flock

if __name__ == "__main__":
    main()
