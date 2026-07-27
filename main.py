from parsers.instagram import InstagramParser

parser = InstagramParser()

instagram = parser.load_export(
    "data/your_instagram_activity/messages/inbox"
)

largest = max(
    instagram.conversations,
    key=lambda c: len(c.messages)
)

print(f"Loaded {len(instagram.conversations)} conversations.\n")

for conversation in instagram.conversations[:5]:
    print("-" * 50)
    print("Title:", conversation.title)
    print("Thread:", conversation.thread_path)
    print("Still participant:", conversation.is_still_participant)
    print("Magic words:", conversation.magic_words)