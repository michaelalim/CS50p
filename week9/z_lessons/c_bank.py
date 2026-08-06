balance = 0


def main():
    print("Balance:", balance)
    deposit(100)
    withdraw(25)
    print("Balance:", balance)

def deposit(amt):
    global balance
    balance += amt

def withdraw(amt):
    global balance
    balance -= amt


if __name__ == "__main__":
    main()
