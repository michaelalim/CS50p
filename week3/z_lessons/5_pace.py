# This is a raise function practice for errorhandling

def main():
    pace = get_pace(miles = 26.2, minutes = 0)
    print(f"You need to run at a {round(pace, 2)} minutes.")

def get_pace(miles, minutes):
    if not minutes > 0:
        raise ValueError("Invalid value for minutes.")

    return minutes / miles

main()
