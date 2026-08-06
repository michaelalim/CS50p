def main():
    with open("Alice.txt") as file:
        story = file.readlines()

    chapter1 = story[52:202]

    with open("Chapter1.txt", "w") as file:
        file.writelines(chapter1)

if __name__ == "__main__":
    main()
