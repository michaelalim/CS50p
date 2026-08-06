def main():
    while True:
        au = input("AU: ")
        try:
            au = float(au)
            break
        except ValueError:
            continue

    print(f"{au} AU is {convert(au)} m")

def convert(measurement):
    if not isinstance(measurement, (int, float)):
        raise TypeError("AU must be an int or a float")

    return measurement * 149597870700

if __name__ == "__main__":
    main()
