import sys
import pyfiglet
import random

figlet = pyfiglet.Figlet()

fonts = figlet.getFonts()


def main():

    if len(sys.argv) == 1:
        text = input("Input: ")
        print(pyfiglet.figlet_format(text, font=random.choice(fonts)))

    elif len(sys.argv) == 3 and sys.argv[1] in ["-f", "--font"]:
        if sys.argv[2] not in fonts:
            sys.exit("Invalid usage")

        text = input("Input: ")
        print(pyfiglet.figlet_format(text, font=sys.argv[2]))

    else:
        sys.exit("Invalid usage")


main()
