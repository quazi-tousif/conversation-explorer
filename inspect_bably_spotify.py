import json
from pathlib import Path


INBOX = Path(
    "data/your_instagram_activity/messages/inbox"
)

TARGET = "sabikunnaharbably3_1825953068794177"


def main():

    folder = INBOX / TARGET

    print("=" * 70)
    print("Inspecting Bably's Instagram export")
    print("=" * 70)

    if not folder.exists():
        print("\nBably folder not found:")
        print(folder)
        return

    files = sorted(folder.glob("message_*.json"))

    print(f"\nFound {len(files)} JSON file(s).")

    matches = 0

    for file in files:

        print(f"\nChecking: {file}")

        try:

            with open(
                file,
                "r",
                encoding="utf-8"
            ) as f:

                data = json.load(f)

        except Exception as error:

            print("Could not read file:", error)
            continue

        messages = data.get("messages", [])

        for message in messages:

            text = message.get("content")

            if not isinstance(text, str):
                text = ""

            text_lower = text.lower()

            if (
                "spotify" in text_lower
                or "all of me" in text_lower
                or "john legend" in text_lower
            ):

                matches += 1

                print("\n" + "-" * 70)
                print(f"Match #{matches}")
                print("-" * 70)

                print("\nSender:")
                print(message.get("sender_name"))

                print("\nTimestamp:")
                print(message.get("timestamp_ms"))

                print("\nContent:")
                print(message.get("content"))

                print("\nFull raw message:")
                print(
                    json.dumps(
                        message,
                        indent=4,
                        ensure_ascii=False
                    )
                )

    print("\n" + "=" * 70)
    print(f"Total matches: {matches}")
    print("=" * 70)


if __name__ == "__main__":
    main()