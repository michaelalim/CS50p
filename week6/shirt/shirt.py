# python shirt.py open.png save.png

import sys
from PIL import Image, ImageOps

def main():
    with Image.open("shirt.png") as shirt, Image.open(sys.argv[1]) as char:

        new, new_format = sys.argv[2].split(".")

        if new_format == "jpg":
            new_format = "jpeg"

        # i'm pretty sure this isnt the solution but I cant find a way of doing this im sorry
        if char.format.lower() != new_format.lower():
            print("Input and output have different extensions")
            print(char.format.lower())
            print(new_format.lower())
            sys.exit(1)

        char = ImageOps.fit(char, shirt.size)
        char.paste(shirt, (0, 0), shirt)
        char.save(sys.argv[2])
        Image.Image.close


if __name__ == "__main__":
    main()
