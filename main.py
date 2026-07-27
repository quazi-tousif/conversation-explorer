from parsers.instagram import InstagramParser

parser = InstagramParser()

instagram = parser.load_export(
    "data/your_instagram_activity/messages/inbox"
)

print(f"Loaded {len(instagram.conversations)} conversations.")

largest = max(
    instagram.conversations,
    key=lambda c: len(c.messages)
)

print(f"Largest conversation: {largest.title}")
print(f"Messages: {len(largest.messages)}")