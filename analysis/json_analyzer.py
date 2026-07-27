import json
from pathlib import Path
from pprint import pprint


class JSONAnalyzer:

    def collect_message_keys(self, export_folder: str):

        inbox = Path(export_folder)

        keys = set()

        for conversation in inbox.iterdir():

            if not conversation.is_dir():
                continue

            for file in conversation.glob("message_*.json"):

                with open(file, encoding="utf-8") as f:
                    data = json.load(f)

                for message in data["messages"]:
                    keys.update(message.keys())

        return sorted(keys)

    def collect_examples(self, export_folder: str):

        inbox = Path(export_folder)

        examples = {}
        counts = {}

        for conversation in inbox.iterdir():

            if not conversation.is_dir():
                continue

            for file in conversation.glob("message_*.json"):

                with open(file, encoding="utf-8") as f:
                    data = json.load(f)

                for message in data["messages"]:

                    for key, value in message.items():

                        counts[key] = counts.get(key, 0) + 1

                        if key in examples:
                            continue

                        if value is None:
                            continue

                        if value == "":
                            continue

                        if value == []:
                            continue

                        examples[key] = value

        return examples, counts

    def print_report(self, export_folder: str):

        examples, counts = self.collect_examples(export_folder)

        print("=" * 70)
        print("INSTAGRAM MESSAGE STRUCTURE REPORT")
        print("=" * 70)

        for key in sorted(counts):

            print(f"\nKEY: {key}")
            print(f"Appears in: {counts[key]} messages")

            if key in examples:

                print("Example:")

                pprint(examples[key], width=100)

            else:

                print("Example: <None>")