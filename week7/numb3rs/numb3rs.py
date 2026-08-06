import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))
    sys.exit(0)

def validate(ip):
    pattern = r"^(?:(?P<hundredths_num>[1-2])?(?P<tenths_num>[1-9])?(?P<ones_num>\d)\.){3}[1-2]?[1-9]?\d$"
    if match := re.search(pattern, ip):
        add1, add2, add3, add4 = ip.split(".")

        if (int(add1) > 255 or int(add2) > 255 or int(add3) > 255 or int(add4) > 255):
            return False
        else:
            return True
    else:
        return False

if __name__ == "__main__":
    main()
