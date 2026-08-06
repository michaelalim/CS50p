def main():
    history = []

    while True:
        action = input("Action: ").strip().title()

        # removing last index
        if action == "Undo":
            undone = history.pop()
            print(f"Removed: {undone}")

        # add end function
        elif action == "End":
            print("User ended.")
            history.clear()

            # return so infinite true would not continue
            return
        else:

            # anything else, add to list
            history.append(action)

        print(history)

main()
