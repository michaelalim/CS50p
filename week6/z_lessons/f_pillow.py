import sys

from PIL import Image

images = []

# [1:] making sure that arguments passed in does not include python file (in this example, f_pillow.py)
for arg in sys.argv[1:]:
    image = Image.open(arg)
    images.append(image)

images[0].save(
    "costume1.gif", save_all=True, append=[images[1]], duration=200, loop=0
)
