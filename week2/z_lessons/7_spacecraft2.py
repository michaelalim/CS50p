distances = {
        "Voyager 1" : 163,
        "Voyager 2" : 136,
        "Pioneer 10" : 80,
        "New Horizons" : 58,
        "Pioneer 11" : 44
    }

def main():
    for name in distances.keys():
        print(f"{name} has travelled {convert(distances[name])}m")

        # to elaborate this is also like saying
        # print(f"i" or index 1, has travelled {distances[i]} which is the distance)

def convert(au):
    return au * 149597870700

main()
