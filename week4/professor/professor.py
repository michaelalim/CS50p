import random


def main():
    # get level using get_level, level would mean the number of digits being given by the program (e.g. level 3 would have ints of 100 to 999)
    level = get_level()

    # correct recorder
    correct = 0

    # count = 10 for 10 tests
    count = 10

    while count > 0:

        # try to have error handling
        try:

            # only 3 wrong allowed
            wrong = 3

            # generate number each instance (different number per test)
            x = generate_integer(level)
            y = generate_integer(level)

            # while wrong is not 0, do...
            while wrong != 0:

                # test (e.g.: 3 + 5 = ?)
                print(f"{x} + {y} = ", end="")

                # ask for answer
                answer = int(input())

                # if incorrect, 1 wrong used. if wrong is zero, reveal the answer and do another test, else if not yet 0, print "EEE" and make another try on same item
                if x + y != answer:
                    wrong -= 1

                    if wrong == 0:
                        print(f"{x} + {y} = {x + y}")
                        count -= 1
                        break
                    else:
                        print(f"EEE")
                        continue

                # else, its correct. +1 correct, -1 count, proceed to another test
                else:
                    correct += 1
                    count -= 1
                    break

            # print correct answer after 10 tests
            print(f"{correct}")

        # EOFError handler to accept ctrl + d
        except EOFError:
            print()
            break


def get_level():

    # make attempts on level, only acceptable numbers 1 to 3, any other, try again
    while True:
        try:
            level = int(input("Level: "))

            if level >= 1 and level <= 3:
                return level
            else:
                pass
        except ValueError:
            continue
        except KeyboardInterrupt:
            pass
        except EOFError:
            break


# return number based on level
def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(100, 999)


if __name__ == "__main__":
    main()
