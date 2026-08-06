from lib.artists import get_artists

def main():
    artist = input("Artist: ")
    artists_ = get_artists(query=artist, limit=3)

    # for artwork in artworks_:
    #     print(f"* {artwork}")

    for artist in artists_:
        print(f"* {artist}")



main()
