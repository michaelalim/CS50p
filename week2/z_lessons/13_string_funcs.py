SHOWS = [
    " Avatar, the last airbender",
    "Ben 10",
    "Arthur",
    " Spongebob Squarepants",
    "Phineas and ferb",
    "Kim possible",
    "Jimmy Neutron ",
    "the Proud family"
]

def main():

    # init a different table to append proper titled list
    cleaned_shows = []

    # small better understanding for using pythonic looping
    # show in this case is temporary, and does not replace the indices of the table
    # hence, doing show.strip().title() and then doing print on overall table will still show the original values
    # but when printing them one by one per loop, it will show the temporary value
    # not sure yet the workaround for this when using pythonic
    # but one way would be to use for _ in range(len(SHOWS)) then do loop replacing _
    for show in SHOWS:

        # this is the work around
        # 1. make a new list
        # 2. append temporary values to the list
        cleaned_shows.append(show.strip().title())

    # printing a list could have separated indices using .join (I actually used on one of the exercises before)
    print(', '.join(cleaned_shows))



main()
