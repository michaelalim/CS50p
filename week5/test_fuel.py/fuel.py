def main():
    # get percent function, argument is the prompt
    n = convert(input("Fraction: "))

    print(gauge(n))


def convert(fraction):
    while True:
        try:
            x, y = fraction.split("/")

            if int(x) < 0:
                return convert(input("Fraction: "))
            else:

                percent = round(float(x) / float(y) * 100, 0)

                return percent

        except ValueError:
            pass

        except ZeroDivisionError:
            return convert(input("Fraction: "))


def gauge(percentage):
    if int(percentage) >= 99:
        return "F"
    elif int(percentage) <= 1:
        return "E"
    else:
        return int(percentage)


if __name__ == "__main__":
    main()
