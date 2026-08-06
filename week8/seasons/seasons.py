import sys, inflect
p = inflect.engine()
from datetime import date

class Seasons:
    def __init__(self, day):
        self._day = day

    def calculate_minutes(self):
        # Expect YYYY-MM-DD exactly
        try:
            y, m, d = self._day.split("-")
            birthdate = date(int(y), int(m), int(d))
        except ValueError:
            # For invalid input, exit cleanly with code 0 (no output)
            sys.exit("Invalid input")

        delta = date.today() - birthdate
        minutes = int(delta.days * 24 * 60)
        return p.number_to_words(minutes).capitalize().replace(" and", "")

    @classmethod
    def get_birthdate(cls):
        birthdate = input("Date of birth: ")
        return cls(birthdate)

def main():
    birthday = Seasons.get_birthdate()
    minutes = birthday.calculate_minutes()
    # prints answer
    print(f"{minutes} minutes")

if __name__ == "__main__":
    main()
