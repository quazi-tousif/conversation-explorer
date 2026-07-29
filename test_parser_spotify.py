from parsers.instagram import InstagramParser


def main():

    parser = InstagramParser()

    item = {
        "share": {
            "link": (
                "https://open.spotify.com/track/"
                "3U4isOIWM3VvDubwSI3y7a"
            )
        }
    }

    share = parser.parse_share(item)

    print("=" * 60)
    print("Instagram Parser Spotify Test")
    print("=" * 60)

    if share is None:
        print("ERROR: No Share object returned.")
        return

    print("Platform:", share.platform)
    print("Title   :", share.title)
    print("Creator :", share.creator)
    print("URL     :", share.url)


if __name__ == "__main__":
    main()