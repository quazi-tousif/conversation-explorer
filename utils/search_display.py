from models.message import Message


def print_search_results(
    results: list[Message]
):
    print("\n" + "=" * 60)
    print("Search Results")
    print("=" * 60)

    if not results:
        print("\nNo results found.")
        return

    print(
        f"\nFound {len(results)} result(s).\n"
    )

    for index, message in enumerate(
        results,
        start=1
    ):

        print("-" * 60)

        print(
            f"{index}. {message.sender}"
        )

        print(
            "Time :",
            message.timestamp
        )

        if message.text:

            print(
                "Text :",
                message.text
            )

        if message.share:

            print(
                "Platform :",
                message.share.platform
            )

            print(
                "URL      :",
                message.share.url
            )

            if message.share.creator:

                print(
                    "Creator  :",
                    message.share.creator
                )

            if message.share.title:

                print(
                    "Title    :",
                    message.share.title
                )

        if message.media:

            print(
                "Media :",
                len(message.media)
            )

        if message.reactions:

            print(
                "Reactions :",
                len(message.reactions)
            )

    print("-" * 60)