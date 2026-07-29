from utils.spotify_metadata import SpotifyMetadataFetcher


def main():

    url = (
        "https://open.spotify.com/track/"
        "3U4isOIWM3VvDubwSI3y7a"
    )

    fetcher = SpotifyMetadataFetcher()

    metadata = fetcher.fetch(url)

    print("=" * 60)
    print("Spotify Metadata")
    print("=" * 60)

    if metadata is None:

        print("Could not retrieve Spotify metadata.")
        return

    for key, value in metadata.items():

        print(
            f"{key}: {value}"
        )


if __name__ == "__main__":
    main()