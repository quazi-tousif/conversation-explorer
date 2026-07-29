import json
import re

import requests


class SpotifyMetadataFetcher:

    def get_embed_url(self, spotify_url: str) -> str:

        parts = spotify_url.rstrip("/").split("/")

        resource_type = parts[-2]
        resource_id = parts[-1].split("?")[0]

        return (
            f"https://open.spotify.com/embed/"
            f"{resource_type}/{resource_id}"
        )


    def fetch_page(self, url: str) -> str:

        response = requests.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=10
        )

        response.raise_for_status()

        return response.text


    def extract_metadata(self, html: str) -> dict:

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


    def fetch(self, spotify_url: str) -> dict | None:

        try:

            embed_url = self.get_embed_url(
                spotify_url
            )

            html = self.fetch_page(
                embed_url
            )

            return self.extract_metadata(
                html
            )

        except (
            requests.RequestException,
            ValueError,
            KeyError,
            TypeError,
            IndexError
        ):

            return None