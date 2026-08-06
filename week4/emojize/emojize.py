import emoji


def main():
    request = input("Input: ")
    # alias language on the documentation has no underscore
    icon = emoji.emojize(request, language="alias")

    print(f"Output: {icon}")


main()
