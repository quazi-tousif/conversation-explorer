import requests
import json
import re


SPOTIFY_URL = (
    "https://open.spotify.com/track/"
    "3U4isOIWM3VvDubwSI3y7a"
)


def get_embed_url(spotify_url: str) -> str:

    parts = spotify_url.rstrip("/").split("/")

    resource_type = parts[-2]
    resource_id = parts[-1].split("?")[0]

    return (
        f"https://open.spotify.com/embed/"
        f"{resource_type}/{resource_id}"
    )


def fetch_page(url: str) -> str:

    response = requests.get(
        url,
        headers={
            "User-Agent": "Mozilla/5.0"
        },
        timeout=10
    )

    response.raise_for_status()

    return response.text


def extract_metadata(html: str) -> dict:

    match = re.search(
        r'<script id="__NEXT_DATA__" type="application/json">'
        r'(.*?)'
        r'</script>',
        html
    )

    if not match:
        raise ValueError(
            "__NEXT_DATA__ was not found."
        )

    data = json.loads(match.group(1))

    entity = (
        data["props"]["pageProps"]
        ["state"]["data"]["entity"]
    )

    return {
        "type": entity.get("type"),
        "title": entity.get("title"),
        "name": entity.get("name"),
        "artists": [
            artist.get("name")
            for artist in entity.get("artists", [])
        ],
        "id": entity.get("id")
    }


print("=" * 60)
print("Spotify Page Metadata Test")
print("=" * 60)


embed_url = get_embed_url(SPOTIFY_URL)

print()
print("Original URL:")
print(SPOTIFY_URL)

print()
print("Embed URL:")
print(embed_url)


html = fetch_page(embed_url)

metadata = extract_metadata(html)


print()
print("Metadata")
print("-" * 60)
print("Type    :", metadata["type"])
print("Title   :", metadata["title"])
print("Name    :", metadata["name"])
print("Creator :", ", ".join(metadata["artists"]))
print("ID      :", metadata["id"])

print()
print("=" * 60)