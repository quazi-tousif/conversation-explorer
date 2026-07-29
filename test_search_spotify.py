from parsers.instagram import InstagramParser
from search.engine import SearchEngine
from models.search_query import SearchQuery


print("=" * 70)
print("Spotify Metadata Search Test")
print("=" * 70)


parser = InstagramParser()
engine = SearchEngine()

conversation_folder = (
    "data/your_instagram_activity/messages/inbox/"
    "sabikunnaharbably3_1825953068794177"
)

conversation = parser.load_conversation(
    conversation_folder
)


# ------------------------------------------------------------
# Search by Spotify title
# ------------------------------------------------------------

print()
print("-" * 70)
print("Search: All of Me")
print("-" * 70)

query = SearchQuery(
    keyword="All of Me"
)

results = engine.search(
    conversation,
    query
)

print("Results:", len(results))

for message in results:

    if message.share:

        print(
            f"- {message.share.title} | "
            f"{message.share.creator}"
        )


# ------------------------------------------------------------
# Search by Spotify creator
# ------------------------------------------------------------

print()
print("-" * 70)
print("Search: John Legend")
print("-" * 70)

query = SearchQuery(
    keyword="John Legend"
)

results = engine.search(
    conversation,
    query
)

print("Results:", len(results))

for message in results:

    if message.share:

        print(
            f"- {message.share.title} | "
            f"{message.share.creator}"
        )


print()
print("=" * 70)