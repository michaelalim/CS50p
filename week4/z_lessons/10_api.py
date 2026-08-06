# accessing data being offered in the internet with a lot of large databases

import requests

def main():
    print("Search the art institute of Chicago!")
    artist = input("Artist: ")

    try:
        # searching the artwork from a particular artist given by the user, "q" as instructed by the website documentation
        response = requests.get(
            "https://api.artic.edu/api/v1/artworks/search",
            {"q": artist}
        )
        response.raise_for_status()

    except requests.HTTPError:
        print("Could not complete request.")
        return

    content = response.json()
    for artwork in content["data"]:
        print(f"* {artwork['title']}")


main()
