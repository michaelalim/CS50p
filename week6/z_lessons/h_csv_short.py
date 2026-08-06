import csv
import numpy as np
from PIL import Image

def main():
    with open("art_names.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            print(round(calculate_brightness(f"{row['english_name']} has a brightness level of {row['id']}.jpeg")))

def calculate_brightness(filename):
    with Image.open(filename) as image:
        brightness = np.mean(np.array(image.convert("L"))) / 255
    return brightness

if __name__ == "__main__":
    main()
