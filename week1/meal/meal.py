def main():
    # get time from user
    meal_time = input("What time is it? ").strip()

    # convert time to mathematical equation (e.g. 7:30 to 7.5) using convert() function
    # determine meal_time using meal_category() function
    meal_category(convert(meal_time))


def convert(time):

    # split the hours and minutes into two vars
    hours, minutes = time.split(":")

    # convert hours to float
    hours = float(hours)

    # consider if minutes has am/pm on it, convert first to 24 hours format
    if (minutes.endswith("a.m.")):
        minutes = minutes.removesuffix("a.m.")
    elif (minutes.endswith("am")):
        minutes = minutes.removesuffix("am")
    elif(minutes.endswith("p.m")):
        minutes = minutes.removesuffix("p.m")
        if hours != 12:
            hours += 12
    elif(minutes.endswith("pm")):
        minutes = minutes.removesuffix("pm")
        if hours != 12:
            hours += 12

    # convert minutes into a mathematical expression, 30 mins = .5 or half; convert minute to float
    minutes = float(minutes) / 60

    return hours + minutes

def meal_category(time):
    # categorize according to time
    if  7 <= time <= 8:
        print("breakfast time")
    elif 12 <= time <= 13:
        print("lunch time")
    elif 18 <= time <= 19:
        print("dinner time")

if __name__ == "__main__":
    main()

