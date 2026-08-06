def main():
    invited = ["Mario", "Luigi", "Daisy", "Yoshi"]

    # for index in 4 (range of list)
    # works the same like *for person in range(len(invited)):* but should have invited[person] on loop
    for person in invited:

        # prompt write letter function and print
        print(write_letter(person, "Princess Peach"))

def write_letter(receiver, sender):
    return f"""
    +~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
        Dear {receiver},

        You are cordially invited to a ball at
        Peach's Castle this evening, 7:00 PM.

        Sincerely,
        {sender}
    +~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~+
    """

main()
