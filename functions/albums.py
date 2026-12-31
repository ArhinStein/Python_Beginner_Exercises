"""Practice returning a dictionary and using an optional argument."""


def make_album(artist_name, album_title, track_count=None):
    """Return a dictionary describing an album."""
    album = {"artist": artist_name.title(), "title": album_title.title()}
    if track_count is not None:
        album["track_count"] = track_count
    return album


def main():
    """Print an example album, then one entered by the user."""
    print(make_album("kojo antwi", "daddy anoma", track_count=12))

    artist_name = input("\nArtist name: ")
    album_title = input("Album title: ")
    print(make_album(artist_name, album_title))


if __name__ == "__main__":
    main()
