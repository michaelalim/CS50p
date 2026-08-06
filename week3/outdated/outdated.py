months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def main():

    while True:
        try:
            date = input("Date: ").strip()

            if (date[0].isalpha()):
                month, to_split = date.split(" ", maxsplit = 1)
                day, year = to_split.split(", ")

                if (month.title() not in months or int(day) > 31):
                    continue
                else:
                    alpha_printing(month, day, year)
                    break

            elif (date[0].isnumeric()):
                month, day, year = date.split("/")

                if(int(month) > 12 or int(day) > 31):
                    continue
                else:
                    numeric_printing(month, day, year)
                    break

        except ValueError:
            continue

        except EOFError:
            print()
            break

def alpha_printing(m, d, y):
    for month in months:
        if m.title() == month:
            print(f"{y}-{int(months.index(m.title()) + 1):02}-{int(d):02}")

def numeric_printing(m, d, y):
    print(f"{y}-{int(m):02}-{int(d):02}")

main()
