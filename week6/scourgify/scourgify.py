import sys, csv

def main():

    if len(sys.argv) >  3:
        print("Too many command-line arguments")
        sys.exit(1)

    if len(sys.argv) < 3:
        print("Too few command-line arguments")
        sys.exit(1)

    try:
        with open(sys.argv[1]) as before, open(sys.argv[2], "w") as after:
            reader = csv.DictReader(before)
            writer = csv.DictWriter(after, fieldnames=["first", "last", "house"])
            writer.writeheader()
            for contact in reader:
                last, first = contact["name"].split(",")
                writer.writerow({"first": first.strip(), "last": last.strip(), "house": contact["house"]})


    except FileNotFoundError:
        print(f"Could not read {sys.argv[1]}")
        sys.exit(1)


if __name__ == "__main__":
    main()
