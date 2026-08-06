import csv
import sys
from tabulate import tabulate

def main():

    if len(sys.argv) < 2:
        print("Too few command-line arguments")
        sys.exit(1)

    file = sys.argv[1].split(".")

    if file[1] != "csv":
        print("Not a CSV file")
        sys.exit(1)

    if len(sys.argv) > 2:
        print("Too many command-line arguments")
        sys.exit(1)

    with open(sys.argv[1]) as menu:
        reader = csv.DictReader(menu)
        print(tabulate(reader, headers = "keys", tablefmt="grid"))

if __name__ == "__main__":
    main()
