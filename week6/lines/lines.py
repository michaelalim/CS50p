import sys

def main():

    num = 0

    if len(sys.argv) > 2:
        print("Too many command-line arguments")
        sys.exit(1)

    try:
        with open(sys.argv[1]) as file:
            lines = file.readlines()

            for line in lines:
                if (line.strip() != "" and not line.strip().startswith("#")):
                    num += 1

            print(num)

    except IndexError:
        print("Too few command-line arguments")
        sys.exit(1)

    except FileNotFoundError:
        print("File does not exist")
        sys.exit(1)

    _, ext = sys.argv[1].split(".")

    if ext != "py":
        print("Not a Python file")
        sys.exit(1)



if __name__ == "__main__":
    main()
