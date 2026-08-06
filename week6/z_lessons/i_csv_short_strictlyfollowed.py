import csv
import numpy as np
from PIL import Image

def main():
    with open("art_names.csv") as file, open("analysis.csv", "w") as analysis:
        reader = csv.DictReader(file)
        writer = csv.DictWriter(analysis, fieldnames=[reader.fieldnames] + ["brightness"])
        writer.writeheader()

        for row in reader:
            row["brightnss"] = calculate_brightness(f"{row['id']}.jpeg")
            writer.writerow(row)

            # another possible (longer) code

            # brightness = round(calculated_brightness(f"{row[id]}.jpeg"), 2)

            # writer.writerow(
            #     {
            #         "id":row["id"],
            #         "english_title":row["english_title"],
            #         "japanese_title":row["japanese_title"],
            #         "brightness":round(brightness,2)
            #     }
            # )

def calculate_brightness(filename):
    with Image.open(filename) as image:
        brightness = np.mean(np.array(image.convert("L"))) / 255
    return brightness

if __name__ == "__main__":
    main()
