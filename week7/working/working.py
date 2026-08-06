import re
import sys


def main():
    print(convert(input("Hours: ")))

# 9:00 AM to 5:00 PM
# 9 AM to 5 PM
# 9:00 AM to 5:30 PM
# 9 AM to 5:00 PM

def convert(s):
    pattern = r"(?P<start_hour>[1]?\d):?(?P<start_mins>[0-5]\d)?\s(?P<start_time>[ap])m\sto\s(?P<end_hour>[1]?\d):?(?P<end_mins>[0-5]\d)?\s(?P<end_time>[ap])m$"

    if matches := re.search(pattern, s, re.IGNORECASE):
        start_h = int(matches.group("start_hour"))
        end_h = int(matches.group("end_hour"))

        if not (1 <= start_h <= 12) or not (1 <= end_h <= 12):
            raise ValueError

        if matches.group("start_mins") != None:
            start_m = int(matches.group("start_mins"))
        else:
            start_m = 0
        if matches.group("end_mins") != None:
            end_m = int(matches.group("end_mins"))
        else:
            end_m = 0
        if matches.group("start_time").lower() == "p" and start_h != 12:
            start_h += 12
        if matches.group("end_time").lower() == "p" and end_h != 12:
            end_h += 12
        if matches.group("start_time").lower() == "a" and start_h == 12:
            start_h = 0
        if matches.group("end_time").lower() == "a" and end_h == 12:
            end_h = 0
        return f"{start_h:02}:{start_m:02} to {end_h:02}:{end_m:02}"
    else:
        raise ValueError

if __name__ == "__main__":
    main()
