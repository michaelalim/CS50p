def main():

    # coke price
    to_pay = 50

    # do a loop while you owe seller something
    while (to_pay > 0):

        # get coin from user
        paid = int(input("Insert Coin: "))

        # if user paid a valid amount of coin, less it on the price
        if (paid == 5 or paid == 10 or paid == 25):
            to_pay -= paid

        # if user, after deducting, still has balance, there is still amount due. Else, dont print
        if (to_pay > 0):
            print(f"Amount Due: {to_pay}")

    # print change (on positive amount)
    print(f"Change Owed: {abs(to_pay)}")


main()
