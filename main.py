from analytics.session import SessionAnalyzer
from analytics.flow import FlowAnalyzer
from parsers.instagram import InstagramParser
from models.search_query import SearchQuery
from search.engine import SearchEngine
from utils.search_display import print_search_results

def choose_conversation(conversations):

    print("=" * 60)
    print("Available Conversations")
    print("=" * 60)

    for index, conversation in enumerate(
        conversations,
        start=1
    ):

        print(
            f"{index}. "
            f"{conversation.title} "
            f"({len(conversation.messages)} messages)"
        )

    print()

    while True:

        choice = input(
            "Choose a conversation number: "
        ).strip()

        try:
            number = int(choice)

        except ValueError:

            print(
                "Please enter a valid number."
            )

            continue

        if 1 <= number <= len(conversations):

            return conversations[number - 1]

        print(
            f"Please choose a number between "
            f"1 and {len(conversations)}."
        )

search_engine = SearchEngine()


def search_menu():
    while True:

        print("\n" + "=" * 60)
        print("Search")
        print("=" * 60)

        print("1. Search text")
        print("2. Search Spotify links")
        print("3. Search shared links by platform")
        print("4. Search messages by sender")
        print("5. Search all conversations")
        print("6. Back")

        choice = input(
            "\nChoose an option: "
        ).strip()

        if choice == "1":

            keyword = input(
                "Enter text to search for: "
            ).strip()

            if not keyword:
                print("\nSearch cannot be empty.")
                continue

            query = SearchQuery(
                keyword=keyword
            )

            results = search_engine.search(
                conversation,
                query
            )

            print_search_results(results)

        elif choice == "2":

            query = SearchQuery(
                platform="Spotify"
            )

            results = search_engine.search(
                conversation,
                query
            )

            print_search_results(results)

        elif choice == "3":

            platform = input(
                "Enter platform "
                "(Spotify, YouTube, Instagram Reel, "
                "Instagram Post, Instagram Story, "
                "GIF, GitHub, Reddit): "
            ).strip()

            if not platform:
                print("\nPlatform cannot be empty.")
                continue

            query = SearchQuery(
                platform=platform
            )

            results = search_engine.search(
                conversation,
                query
            )

            print_search_results(results)

        elif choice == "4":

            sender = input(
                "Enter sender name: "
            ).strip()

            if not sender:
                print("\nSender cannot be empty.")
                continue

            query = SearchQuery(
                sender=sender
            )

            results = search_engine.search(
                conversation,
                query
            )

            print_search_results(results)

        elif choice == "5":

            query = SearchQuery()

            results = search_engine.search(
                instagram,
                query
            )

            print_search_results(results)

        elif choice == "6":

            break

        else:

            print(
                "\nInvalid option. "
                "Please choose 1-6."
            )


parser = InstagramParser()

instagram = parser.load_export(
    "data/your_instagram_activity/messages/inbox"
)


conversation = choose_conversation(
    instagram.conversations
)

search_menu()

analyzer = SessionAnalyzer()

flow = FlowAnalyzer()


sessions = analyzer.detect_sessions(
    conversation
)


starter_counts = flow.starter_counts(
    sessions
)

finisher_counts = flow.finisher_counts(
    sessions
)

average_messages = (
    flow.average_messages_by_starter(
        sessions
    )
)

average_duration = (
    flow.average_duration_by_starter(
        sessions
    )
)

largest_by_starter = (
    flow.largest_session_by_starter(
        sessions
    )
)

longest_by_starter = (
    flow.longest_session_by_starter(
        sessions
    )


)


print("\n" + "=" * 60)
print(conversation.title)
print("=" * 60)

print("\nTotal Sessions")
print(len(sessions))


print("\nAverage Messages / Session")

print(
    round(
        analyzer.average_session_length(
            conversation
        ),
        2
    )
)


longest = analyzer.longest_session(
    conversation
)

largest = analyzer.largest_session(
    conversation
)


print("\n" + "=" * 60)
print("Longest Session")
print("=" * 60)

print("Duration :", longest.duration)
print("Messages :", longest.message_count)
print("Starter  :", longest.starter)
print("Finisher :", longest.finisher)

print(
    "Msg/min  :",
    round(
        longest.messages_per_minute,
        2
    )
)

print(
    "Text Msg :",
    longest.text_message_count
)

print(
    "Media    :",
    longest.media_message_count
)

print(
    "Shares   :",
    longest.share_count
)

print(
    "Reactions:",
    longest.reaction_count
)

print(
    "Human   :",
    longest.human_message_count
)

print(
    "AI      :",
    longest.ai_message_count
)

print(
    "System  :",
    longest.system_message_count
)

print(
    "Reaction:",
    longest.reaction_notification_count
)

print(
    "Calls   :",
    longest.call_event_count
)


print("\nFirst Human Message")

if longest.first_human_message:
    print(longest.first_human_message.text)
else:
    print("No human text messages.")

print("\nLast Real Message")

if longest.last_human_message:
    print(longest.last_human_message.text)
else:
    print("No human text messages.")


print("\nMessages Per Sender")

for sender, count in (
    longest.messages_per_sender.items()
):

    print(
        sender,
        ":",
        count
    )


print("\n" + "=" * 60)
print("Largest Session")
print("=" * 60)

print("Duration :", largest.duration)
print("Messages :", largest.message_count)
print("Starter  :", largest.starter)
print("Finisher :", largest.finisher)

print(
    "Msg/min  :",
    round(
        largest.messages_per_minute,
        2
    )
)

print(
    "Text Msg :",
    largest.text_message_count
)

print(
    "Media    :",
    largest.media_message_count
)

print(
    "Shares   :",
    largest.share_count
)

print(
    "Reactions:",
    largest.reaction_count
)

print(
    "Human   :",
    largest.human_message_count
)

print(
    "AI      :",
    largest.ai_message_count
)

print(
    "System  :",
    largest.system_message_count
)

print(
    "Reaction:",
    largest.reaction_notification_count
)

print(
    "Calls   :",
    largest.call_event_count
)


print("\nFirst Real Message")

if largest.first_human_message:
    print(largest.first_human_message.text)
else:
    print("No human text messages.")


print("\nLast Real Message")

if largest.last_human_message:
    print(largest.last_human_message.text)
else:
    print("No human text messages.")

#==================================

print("\nMessages Per Sender")

for sender, count in (
    largest.messages_per_sender.items()
):

    print(
        sender,
        ":",
        count
    )


print("\n" + "=" * 60)
print("Conversation Flow")
print("=" * 60)


participants = sorted(

    set(starter_counts)
    |
    set(finisher_counts)

)


for sender in participants:

    print("\n" + "-" * 50)
    print(sender)

    print(
        "Started Sessions :",
        starter_counts.get(
            sender,
            0
        )
    )

    print(
        "Finished Sessions:",
        finisher_counts.get(
            sender,
            0
        )
    )

    print(
        "Avg Messages     :",
        round(
            average_messages[sender],
            2
        )
    )

    print(
        "Avg Duration(min):",
        round(
            average_duration[sender],
            2
        )
    )

    largest = (
        largest_by_starter[sender]
    )

    print(
        "Largest Session  :",
        largest.message_count,
        "messages"
    )

    longest = (
        longest_by_starter[sender]
    )

    print(
        "Longest Session  :",
        longest.duration
    )