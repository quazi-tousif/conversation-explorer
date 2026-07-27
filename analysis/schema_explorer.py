import json
from collections import defaultdict
from pathlib import Path
from pprint import pprint


class SchemaExplorer:

    def explore(self, export_folder: str):

        inbox = Path(export_folder)

        schemas = defaultdict(dict)

        for conversation in inbox.iterdir():

            if not conversation.is_dir():
                continue

            for file in conversation.glob("message_*.json"):

                with open(file, encoding="utf-8") as f:
                    data = json.load(f)

                for message in data["messages"]:

                    for key, value in message.items():

                        if not isinstance(value, dict):
                            continue

                        fingerprint = tuple(sorted(value.keys()))

                        if fingerprint not in schemas[key]:

                            schemas[key][fingerprint] = {
                                "count": 0,
                                "example": value
                            }

                        schemas[key][fingerprint]["count"] += 1

        return schemas

    def print_report(self, export_folder: str):

        schemas = self.explore(export_folder)

        print("=" * 70)
        print("SCHEMA EXPLORER")
        print("=" * 70)

        for key in sorted(schemas):

            print(f"\nKEY: {key}")
            print(f"Found {len(schemas[key])} schema(s)\n")

            for i, (fingerprint, info) in enumerate(
                schemas[key].items(),
                start=1
            ):

                print("-" * 60)

                print(f"Schema #{i}")
                print(f"Occurrences: {info['count']}")

                print("\nFields:")

                if fingerprint:

                    for field in fingerprint:
                        print("  •", field)

                else:
                    print("  (No fields)")

                print("\nExample:")

                pprint(info["example"], width=100)

                print()

    def find_shares_by_domain(self, export_folder: str, domain: str):

        inbox = Path(export_folder)

        matches = []

        for conversation in inbox.iterdir():

            if not conversation.is_dir():
                continue

            for file in conversation.glob("message_*.json"):

                with open(file, encoding="utf-8") as f:
                    data = json.load(f)

                for message in data["messages"]:

                    share = message.get("share")

                    if not isinstance(share, dict):
                        continue

                    link = share.get("link", "")

                    if domain.lower() in link.lower():

                        matches.append({
                            "conversation": data["title"],
                            "sender": message["sender_name"],
                            "timestamp": message["timestamp_ms"],
                            "share": share
                        })

        return matches


    def print_domain_report(self, export_folder: str, domain: str):

        matches = self.find_shares_by_domain(
            export_folder,
            domain
        )

        print("=" * 70)
        print(f"DOMAIN REPORT: {domain}")
        print("=" * 70)
        print(f"Matches found: {len(matches)}\n")

        for i, match in enumerate(matches, start=1):

            print("-" * 70)
            print(f"Match #{i}")
            print("Conversation:", repr(match["conversation"]))
            print("Sender:", repr(match["sender"]))
            print("Timestamp:", match["timestamp"])
            print("Share:")

            pprint(match["share"], width=100)
            print()