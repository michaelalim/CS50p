def main():

        # get percent function, argument is the prompt
        n = get_percent("Fraction: ")

        # try if n is a number, if yet, print with %
        try:
            print(f"{int(n)}%")

        # else, print without % | F or E
        except ValueError:
            print(n)

def get_percent(f):
    # infinite loop
    while True:

        # while true, ask the user a fraction, with a parameter "Fraction: " from the argument
        fraction = input(f)

        # try the following
            # x should be splittable with y using /
            # if not, value error, pass
            # if zero division, pass
            # pass means ask the user again but nothing happens

            # if x > y, or its more than 100%, skip this iteration
            # if x or y is less than 0, skip this iteration
            # do code
        try:
            x, y = fraction.split("/")

            if int(x) > int(y):
                continue

            if (int(x) < 0 or int(y) < 0):
                continue

            percent = round(float(x) / float(y) * 100, 0)

            if percent >= 99:
                return "F"
            elif percent <= 1:
                return "E"
            else:
                return int(percent)

        except ValueError:
            pass

        except ZeroDivisionError:
            pass

main()
