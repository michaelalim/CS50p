import re

locations = {"+1": "Unites States and Canada",
              "+62": "Indonesia",
              "+585": "Nicaragua"}

def main():
    pattern = r"(?P<country_code>\+\d{1,3}) \d{3}-\d{3}-\d{4}"
    number = input("Number: ")

    if match := re.search(pattern, number):
        print(locations[match.group("country_code")])
    else:
        print("Invalid.")

main()
