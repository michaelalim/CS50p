def main():
    # get image name.type from user
    filename = input("File name: ").strip().lower()

    # error-handling; included gif, jpg, jpeg, png, pdf, txt, and zip
    if not (filename.endswith(".gif") or filename.endswith(".jpg") or filename.endswith("jpeg") or filename.endswith(".png") or filename.endswith(".pdf") or filename.endswith(".txt") or filename.endswith("zip")):
        print("application/octet-stream")
        return

    # put filetype of what user entered on var filetype accordingly, split from rightmost, maxsplit 1, splitting with ., so the filetype will be left.
    filename, filetype = filename.rsplit(".", maxsplit = 1)

    # make jpeg into jpg accordingly
    if (filetype == "jpg"):
        filetype = "jpeg"

    # corresponding output "image/filetype" if image, and "application/filetype" if application
    if (filetype == "gif" or filetype == "jpeg" or filetype == "png"):
        print(f"image/{filetype}")
    elif (filetype == "txt"):
         print(f"text/plain")
    else:
        print(f"application/{filetype}")

main()
