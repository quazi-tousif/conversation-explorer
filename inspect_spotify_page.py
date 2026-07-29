import requests


url = (
    "https://open.spotify.com/embed/track/"
    "3U4isOIWM3VvDubwSI3y7a"
)


response = requests.get(
    url,
    timeout=10
)

response.raise_for_status()

print("=" * 70)
print("Spotify Embed Page Inspection")
print("=" * 70)

print(
    response.text[:10000]
)