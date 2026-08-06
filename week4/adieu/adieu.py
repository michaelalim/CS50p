def main():

    # initiate an array named names for loop later
    names = []

    # initiate infinite loop
    while True:

        try:
            names.append(input("Name: "))

        except ValueError:
            pass

        except EOFError:
            print()
            break

        except KeyError:
            pass

    print(f"Adieu, adieu, to ", end="")

    if len(names) > 2:

        commas = names.pop(-1)

        for name in names:

            print(f"{name}, ", end="")

        print(f"and {commas}")

    elif len(names) == 2:

        print(f"{names[0]} and {names[1]}")

    elif len(names) == 1:

        print(f"{names[0]}")

    else:
        sys.exit("Invalid.")

main()
