from PIL import Image, ImageFilter

def main():
    with Image.open("in.jpeg") as ud_img:
        # shows size of image
        print(ud_img.size)

        # shows format (in this case, jpeg)
        print(ud_img.format)

        # rotates image by 180
        ud_img.rotate(180)
        ud_img.save("out.jpeg")

        # add blur filter
        ud_img.filter(ImageFilter.BLUR)
        ud_img.save("blurred.jpeg")

        # add finding edges filter
        ud_img.filter(ImageFilter.FIND_EDGES)
        ud_img.save("edge.jpeg")


if __name__ == "__main__":
    main()
