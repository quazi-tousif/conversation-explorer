import json
from pathlib import Path


ROOT = Path(
    "data/your_instagram_activity/messages/inbox"
)


def search_value(value, path=""):

    if isinstance(value, dict):

        for key, child in value.items():

            current_path = (
                f"{path}.{key}"
                if path
                else key
            )

            search_value(
                child,
                current_path
            )

    elif isinstance(value, list):

        for index, child in enumerate(value):

            search_value(
                child,
                f"{path}[{index}]"
            )

    elif isinstance(value, str):

        if "all of me" in value.lower():

            print("\n" + "=" * 70)
            print("FOUND")
            print("=" * 70)

            print("Path:", path)
            print("Value:", value)


for json_file in ROOT.rglob("*.json"):

    print("Checking:", json_file)

    try:

        with open(
            json_file,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(file)

        search_value(data)

    except Exception as error:

        print(
            "Could not read:",
            json_file,
            error
        )