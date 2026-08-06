with open("names.txt") as file:
    for line in sorted(file):
        # rstrip to remove next line on lines on the texts on names.txt
        print(f"Hello, {line.rstrip()}")
