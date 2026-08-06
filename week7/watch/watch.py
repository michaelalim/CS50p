import re

def main():
    print(parse(input("HTML: ")))

def parse(s):

    pattern = r'<iframe src="?(?:https?://)?(?:www\.)?youtube\.com/embed/(?P<link>[^"]+)"?'

    if matches := re.search(pattern, s):
        return f"https://youtu.be/{matches.group("link")}"


if __name__ == "__main__":
    main()
